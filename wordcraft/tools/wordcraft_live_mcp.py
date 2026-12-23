#!/usr/bin/env python3
"""wordcraft_live_mcp.py -- an MCP server (stdio, JSON-RPC 2.0) for the RUNNING WordCraft app.

It speaks the app's control protocol directly (docs/control-protocol.md): one `auth` line
per connection, then one JSON object per line. It replaces `wordcraft-cli mcp --connect`,
which WordCraft 0.20.0 refuses (#3695, #5819). Python standard library only.

Start WordCraft with a control port first:  wordcraft --control 47822
Then run this file as an MCP server:        python3 -I wordcraft_live_mcp.py

Environment:
  WORDCRAFT_PORT      control port (default 47822)
  WORDCRAFT_KEY_FILE  token file (default: $XDG_CONFIG_HOME/wordcraft/control-key.local-<port>,
                      or ~/.config/wordcraft/control-key.local-<port>; when that file does not
                      exist, the newest ~/.var/app/ai.storyteller.wordcraft/config/wordcraft/control-key.*:
                      the Flatpak names the file after its instance id, not the port)
  WORDCRAFT_HOST      optional; only 127.0.0.1 is accepted
"""
import base64
import json
import os
import re
import select
import shutil
import socket
import sys
import tempfile

PROTOCOLS = {"2024-11-05", "2025-03-26", "2025-06-18"}
LATEST = "2025-06-18"
HOST = "127.0.0.1"
VERSION = "0.1.0"
SERVER_NAME = "wordcraft-live"
TIMEOUT = 120.0

INSTRUCTIONS = (
    "Drives the RUNNING WordCraft app: the user sees every edit in their window. "
    "Start WordCraft with a control port first: wordcraft --control PORT (or set "
    "WORDCRAFT_CONTROL_PORT); point this server at it with WORDCRAFT_PORT. "
    "Tools work on the active document unless `doc` names an open document. "
    "save_document binds the document to the path you give it; render_page and "
    "screenshot return a PNG image."
)


class ControlError(Exception):
    """An error from the app, the connection, or the configuration."""


class OutcomeUnknown(ControlError):
    """The request may have been delivered but its reply was lost."""


# Commands that only read; everything else is treated as mutating for retry purposes.
READ_ONLY_COMMANDS = {
    "document.text", "document.inspect", "document.layout", "document.selection",
    "document.paragraph", "link.targets", "list.get", "fields.selected",
    "review.comments", "review.changes", "styles.inspect", "styles.list",
    "file.properties", "file.options", "outline.state", "view.state",
    "tools.templates", "layout.section", "layout.pageSetup", "proof.packs",
}


def _port():
    raw = os.environ.get("WORDCRAFT_PORT", "47822")
    try:
        port = int(raw)
    except ValueError:
        raise ControlError("WORDCRAFT_PORT must be a number, got %r" % raw)
    if not 1 <= port <= 65535:
        raise ControlError("WORDCRAFT_PORT must be 1-65535, got %d" % port)
    return port


def _key_path():
    explicit = os.environ.get("WORDCRAFT_KEY_FILE")
    if explicit:
        return os.path.expanduser(explicit)
    base = os.environ.get("XDG_CONFIG_HOME") or os.path.expanduser("~/.config")
    path = os.path.join(base, "wordcraft", "control-key.local-%d" % _port())
    if not os.path.exists(path):  # the Flatpak app: control-key.<flatpak instance id>, one per running app
        folder = os.path.expanduser("~/.var/app/ai.storyteller.wordcraft/config/wordcraft")
        try:
            keys = [e for e in os.scandir(folder) if e.name.startswith("control-key.") and e.is_file(follow_symlinks=False)]
        except OSError:
            keys = []
        if keys:
            return max(keys, key=lambda e: e.stat().st_mtime).path
    return path


def _check_host():
    host = os.environ.get("WORDCRAFT_HOST")
    if host and host != HOST:
        raise ControlError(
            "WORDCRAFT_HOST must be 127.0.0.1: the app's control channel listens on "
            "loopback only (got %r)" % host
        )


def _read_token():
    path = _key_path()
    try:
        with open(path, "r", encoding="utf-8") as f:
            token = f.read().strip()
    except FileNotFoundError:
        raise ControlError(
            "control key file not found: %s; start WordCraft with --control %d "
            "(or set WORDCRAFT_KEY_FILE)" % (path, _port())
        )
    except OSError as e:
        raise ControlError("cannot read control key file %s: %s" % (path, e))
    if not re.fullmatch(r"[0-9a-fA-F]{64}", token):
        raise ControlError(
            "control key file %s does not contain a 64-digit hex token; start "
            "WordCraft with --control %d so it writes a new key" % (path, _port())
        )
    return token


class ControlClient:
    """Lazy control-channel connection with auth, idle reconnects and retry rules."""

    def __init__(self):
        self.sock = None
        self.file = None
        self.seq = 0

    def close(self):
        for obj in (self.file, self.sock):
            try:
                if obj is not None:
                    obj.close()
            except OSError:
                pass
        self.file = None
        self.sock = None

    def _alive(self):
        if self.sock is None:
            return False
        try:
            ready, _, _ = select.select([self.sock], [], [], 0)
            if ready:
                return bool(self.sock.recv(1, socket.MSG_PEEK))
            return True
        except (OSError, ValueError):
            return False

    def _connect(self):
        _check_host()
        port = _port()
        token = _read_token()  # re-read on every connection: the app writes a new key on restart
        try:
            sock = socket.create_connection((HOST, port), timeout=TIMEOUT)
        except ConnectionRefusedError:
            raise ControlError(
                "WordCraft is not running with --control %d: start WordCraft with "
                "--control %d, then retry (connection refused on 127.0.0.1:%d)"
                % (port, port, port)
            )
        except OSError as e:
            raise ControlError(
                "cannot reach WordCraft on 127.0.0.1:%d (%s); start WordCraft with "
                "--control %d" % (port, e, port)
            )
        sock.settimeout(TIMEOUT)
        self.sock = sock
        self.file = sock.makefile("rwb")
        self.seq += 1
        auth = {"id": self.seq, "method": "auth", "params": {"token": token}}
        try:
            self.file.write((json.dumps(auth) + "\n").encode())
            self.file.flush()
            line = self.file.readline()
        except OSError as e:
            self.close()
            raise ControlError(
                "WordCraft closed the connection during auth (%s); start WordCraft "
                "with --control %d" % (e, port)
            )
        if not line:
            self.close()
            raise ControlError(
                "WordCraft closed the connection during auth; the key may be stale "
                "(start WordCraft with --control %d, which writes a new key)" % port
            )
        try:
            reply = json.loads(line)
        except ValueError:
            self.close()
            raise ControlError("bad auth reply from WordCraft: %r" % line[:200])
        if not reply.get("ok"):
            error = reply.get("error", "authentication required")
            self.close()
            raise ControlError(
                "authentication failed: %s (the key file %s may be stale; start "
                "WordCraft with --control %d for a new key)"
                % (error, _key_path(), port)
            )

    def rpc(self, method, params=None, mutating=False):
        retried = False
        while True:
            if not self._alive():
                self.close()
                self._connect()
            self.seq += 1
            payload = json.dumps(
                {"id": self.seq, "method": method, "params": params or {}}
            ) + "\n"
            sent = False
            try:
                self.file.write(payload.encode())
                self.file.flush()
                sent = True
                line = self.file.readline()
            except (OSError, ValueError) as e:
                self.close()
                if not sent or not mutating:
                    if not retried:
                        retried = True
                        continue
                    raise ControlError("connection to WordCraft failed: %s" % e)
                if mutating:
                    raise OutcomeUnknown(
                        "outcome unknown: the connection to WordCraft failed after the "
                        "request was sent (%s); inspect the document before retrying" % e
                    )
                raise ControlError("connection to WordCraft failed: %s" % e)
            if not line:
                self.close()
                if mutating:
                    raise OutcomeUnknown(
                        "outcome unknown: WordCraft closed the connection after the "
                        "request was sent; inspect the document before retrying"
                    )
                if not retried:
                    retried = True
                    continue
                raise ControlError("WordCraft closed the connection")
            try:
                reply = json.loads(line)
            except ValueError:
                self.close()
                raise ControlError("bad reply from WordCraft: %r" % line[:200])
            if not reply.get("ok"):
                raise ControlError(reply.get("error") or "WordCraft returned an error")
            return reply.get("result")


CLIENT = ControlClient()


def _exec(command, params=None, doc=None, mutating=None):
    if not isinstance(command, str) or not command:
        raise ControlError("command must be a command id")
    payload = {"command": command, "params": params or {}}
    if doc is not None:
        payload["doc"] = doc
    if mutating is None:
        mutating = command not in READ_ONLY_COMMANDS
    return CLIENT.rpc("engine.execute", payload, mutating=mutating)


def _text(obj, is_error=False):
    if isinstance(obj, str):
        text = obj
    else:
        text = json.dumps(obj, ensure_ascii=False)
    return {"content": [{"type": "text", "text": text}], "isError": is_error}


def _image(path, cleanup_dir):
    try:
        with open(path, "rb") as f:
            data = base64.b64encode(f.read()).decode("ascii")
    finally:
        shutil.rmtree(cleanup_dir, ignore_errors=True)
    return {"content": [{"type": "image", "data": data, "mimeType": "image/png"}]}


def _temp_png():
    # The app writes the image; the Flatpak app cannot see the host's /tmp, but it sees its own data folder at the same host path
    data = os.path.expanduser("~/.var/app/ai.storyteller.wordcraft/data")
    folder = tempfile.mkdtemp(prefix="wordcraft-live-mcp-", dir=data if os.path.isdir(data) else None)
    os.chmod(folder, 0o700)
    return folder, os.path.join(folder, "page.png")


def _doc_arg(args):
    doc = args.get("doc")
    if doc is None:
        return None
    if not isinstance(doc, int) or isinstance(doc, bool) or doc < 0:
        raise ControlError("doc must be a whole number from 0 up")
    return doc


# ---------------------------------------------------------------- tools

def tool_list_commands(args):
    search = args.get("query")
    result = CLIENT.rpc("engine.commands", {"search": search} if search else {})
    if isinstance(result, dict):
        rows = result.get("commands", [])
    else:
        rows = result or []
    out = []
    for row in rows:
        if isinstance(row, dict):
            out.append({k: row.get(k) for k in
                        ("id", "label", "location", "shortcut", "params", "enabled")})
    return _text(out)


def tool_execute(args):
    command = args.get("command")
    params = args.get("params") or {}
    if not isinstance(params, dict):
        raise ControlError("params must be an object")
    return _text(_exec(command, params, _doc_arg(args)))


def tool_insert_table(args):
    values = args.get("values")
    if not isinstance(values, list) or not values:
        raise ControlError("values must be a non-empty array of rows")
    if not all(isinstance(r, list) for r in values):
        raise ControlError("each row in values must be an array of cells")
    if len(values) > 1000:
        raise ControlError("at most 1000 rows")
    cols = len(values[0])
    if cols == 0 or cols > 63:
        raise ControlError("a table needs 1-63 columns")
    if any(len(r) != cols for r in values):
        raise ControlError("all rows must have the same number of cells")
    doc = _doc_arg(args)
    style = args.get("style") or "GridTable1Light"
    if not isinstance(style, str):
        raise ControlError("style must be a table style name")
    _exec("insert.table", {"rows": len(values), "cols": cols, "style": style}, doc)
    for r, row in enumerate(values):
        for c, cell in enumerate(row):
            text = "" if cell is None else str(cell)
            _exec("text.insert", {"text": text}, doc)
            if not (r == len(values) - 1 and c == cols - 1):
                _exec("caret.right", {}, doc)
    block = None
    if args.get("header"):
        inspect = _exec("document.inspect", {}, doc, mutating=False)
        for i, b in enumerate(inspect.get("blocks", [])):
            if isinstance(b, dict) and b.get("type") == "table":
                block = i  # the table we just made is the last one matching
        if block is not None:
            _exec("caret.set", {"pos": {"story": "body", "path": [block, 0, 0, 0],
                                        "off": 0}}, doc)
            _exec("table.selectRow", {}, doc)
            _exec("table.repeatHeader", {}, doc)
            _exec("select.collapse", {}, doc)
            _exec("caret.docEnd", {}, doc)
    return _text({"rows": len(values), "cols": cols, "table": block})


def tool_batch(args):
    commands = args.get("commands")
    if not isinstance(commands, list) or not commands:
        raise ControlError("commands must be a non-empty array")
    doc = _doc_arg(args)
    keep_going = bool(args.get("keepGoing"))
    results = []
    failed = False
    for index, item in enumerate(commands):
        if not isinstance(item, dict) or not isinstance(item.get("command"), str):
            results.append({"index": index, "ok": False,
                            "error": "each command needs a command id"})
            failed = True
            if not keep_going:
                break
            continue
        try:
            value = _exec(item["command"], item.get("params") or {}, doc)
            results.append({"index": index, "command": item["command"],
                            "ok": True, "result": value})
        except ControlError as e:
            results.append({"index": index, "command": item["command"],
                            "ok": False, "error": str(e)})
            failed = True
            if not keep_going:
                break
    return _text({"results": results}, is_error=failed)


def tool_new_document(args):
    template = args.get("template") or "blank"
    if template not in ("blank", "sample", "letter", "resume", "report"):
        raise ControlError("template must be blank|sample|letter|resume|report")
    _exec("file.new", {"template": template})
    active = None
    try:
        documents = _exec("view.switchWindows", {}, mutating=False)
        for document in documents.get("documents", []):
            if document.get("active"):
                active = document.get("id")
    except ControlError:
        pass
    return _text({"id": active, "template": template})


def tool_open_document(args):
    path = args.get("path")
    if not isinstance(path, str) or not path:
        raise ControlError("path is required")
    params = {"path": path}
    if args.get("password"):
        params["password"] = args["password"]
    return _text(_exec("file.open", params))


def tool_save_document(args):
    params = {}
    path = args.get("path")
    if path is not None:
        if not isinstance(path, str) or not path:
            raise ControlError("path must be a file path")
        params["path"] = path
    return _text(_exec("file.save", params, _doc_arg(args)))


def tool_type_text(args):
    text = args.get("text")
    if not isinstance(text, str):
        raise ControlError("text is required")
    params = {"text": text}
    if args.get("paragraphs"):
        params["paragraphs"] = True
    return _text(_exec("text.insert", params, _doc_arg(args)))


def tool_select_text(args):
    text = args.get("text")
    if not isinstance(text, str) or not text:
        raise ControlError("text is required")
    params = {"text": text}
    if args.get("occurrence") is not None:
        occurrence = args["occurrence"]
        if not isinstance(occurrence, (int, float)) or occurrence < 1:
            raise ControlError("occurrence must be 1 or more")
        params["occurrence"] = occurrence
    return _text(_exec("select.text", params, _doc_arg(args), mutating=False))


def tool_get_text(args):
    return _text(_exec("document.text", {}, _doc_arg(args), mutating=False))


def tool_inspect_document(args):
    return _text(_exec("document.inspect", {}, _doc_arg(args), mutating=False))


def tool_render_page(args):
    page = args.get("page") or 1
    scale = args.get("scale") or 1
    if not isinstance(page, (int, float)) or page < 1:
        raise ControlError("page must be 1 or more")
    if not isinstance(scale, (int, float)) or scale <= 0:
        raise ControlError("scale must be positive")
    folder, path = _temp_png()
    params = {"page": page, "scale": scale, "path": path}
    doc = _doc_arg(args)
    if doc is not None:
        params["doc"] = doc
    try:
        CLIENT.rpc("ui.render", params, mutating=False)
        if not os.path.exists(path):
            raise ControlError("WordCraft did not write the page image")
        return _image(path, folder)
    except Exception:
        shutil.rmtree(folder, ignore_errors=True)
        raise


def tool_list_documents(args):
    return _text(_exec("view.switchWindows", {}, mutating=False))


def tool_parity(args):
    return _text(CLIENT.rpc("ui.parity", {}, mutating=False))


def tool_screenshot(args):
    folder, path = _temp_png()
    try:
        CLIENT.rpc("ui.screenshot", {"path": path}, mutating=False)
        if not os.path.exists(path):
            raise ControlError("WordCraft did not write the screenshot")
        return _image(path, folder)
    except Exception:
        shutil.rmtree(folder, ignore_errors=True)
        raise


def _modifiers(args):
    mods = {}
    for name in ("shift", "alt", "ctrl"):
        if args.get(name):
            mods[name] = True
    if args.get("cmd") or args.get("command"):
        mods["command"] = True
    return mods


def tool_click(args):
    x = args.get("x")
    y = args.get("y")
    if not isinstance(x, (int, float)) or not isinstance(y, (int, float)):
        raise ControlError("x and y are required numbers")
    params = {"x": x, "y": y}
    if args.get("button"):
        params["button"] = args["button"]
    if args.get("count"):
        params["count"] = args["count"]
    params.update(_modifiers(args))
    return _text(CLIENT.rpc("ui.click", params, mutating=True))


def tool_key(args):
    key = args.get("key")
    if not isinstance(key, str) or not key:
        raise ControlError("key is required")
    params = {"key": key}
    params.update(_modifiers(args))
    return _text(CLIENT.rpc("ui.key", params, mutating=True))


SMALL_UI_KEYS = ("title", "dirty", "document", "documents", "windows",
                 "window", "caret", "size")


def tool_ui_inspect(args):
    result = CLIENT.rpc("ui.inspect", {}, mutating=False)
    if args.get("full"):
        return _text(result)
    if not isinstance(result, dict):
        return _text(result)
    small = {k: result[k] for k in SMALL_UI_KEYS if k in result}
    small["keys"] = sorted(result.keys())
    return _text(small)


TOOL_DEFS = [
    ("list_commands", "Every WordCraft command: id, label, ribbon location, shortcut and params. Filter with `query`.",
     {"type": "object", "properties": {"query": {"type": "string", "description": "Case-insensitive filter on id/label/location"}}, "required": []}, tool_list_commands),
    ("execute", "Run one command by id with params, e.g. {command:\"format.bold\"} or {command:\"insert.table\", params:{rows:3, cols:4}}. To insert a table that is already filled, use `insert_table`.",
     {"type": "object", "properties": {"command": {"type": "string", "description": "Command id"},
                                       "doc": {"type": "integer", "minimum": 0, "description": "Id of the open document to work on; the active document when left out."},
                                       "params": {"type": "object", "description": "Command parameters"}},
      "required": ["command"]}, tool_execute),
    ("insert_table", "Insert a table at the caret, filled from `values` in one call (an array of rows, each an array of cells; all rows the same length, up to 1000 rows and 63 columns). Set `header` to make the first row a repeating header row.",
     {"type": "object", "properties": {"doc": {"type": "integer", "minimum": 0, "description": "Id of the open document to work on; the active document when left out."},
                                       "header": {"type": "boolean", "description": "First row is a header row that repeats on each page"},
                                       "style": {"type": "string", "description": "Table style name (default GridTable1Light)"},
                                       "values": {"type": "array", "items": {"type": "array", "items": {"type": ["string", "number", "boolean", "null"]}}, "description": "Rows of cells"}},
      "required": ["values"]}, tool_insert_table),
    ("batch", "Run commands in order; stops at the first error unless keepGoing. `doc` sends every command to that open document.",
     {"type": "object", "properties": {"commands": {"type": "array", "items": {"type": "object", "properties": {"command": {"type": "string"}, "params": {"type": "object"}}, "required": ["command"]}},
                                       "doc": {"type": "integer", "minimum": 0, "description": "Id of the open document to work on; the active document when left out."},
                                       "keepGoing": {"type": "boolean"}},
      "required": ["commands"]}, tool_batch),
    ("new_document", "Start a document: blank, sample, letter, resume or report. It opens beside the documents already open and becomes the active one.",
     {"type": "object", "properties": {"template": {"type": "string", "description": "blank|sample|letter|resume|report"}}, "required": []}, tool_new_document),
    ("open_document", "Open a .docx, .doc, .odt, .rtf, .md, .tex, .html, .txt or .json file, or any other text file as plain text. It opens beside the documents already open and becomes the active one.",
     {"type": "object", "properties": {"path": {"type": "string", "description": "File path"},
                                       "password": {"type": "string", "description": "Password, if the file is protected"}},
      "required": ["path"]}, tool_open_document),
    ("save_document", "Save the document (format from the extension: docx, pdf, odt, rtf, html, md, tex, txt, png). This binds the document to the path. Omitting `path` writes over the document's current file.",
     {"type": "object", "properties": {"doc": {"type": "integer", "minimum": 0, "description": "Id of the open document to work on; the active document when left out."},
                                       "path": {"type": "string", "description": "File path; omit to save in place"}},
      "required": []}, tool_save_document),
    ("type_text", "Type at the caret (replacing the selection). Use \\n for line breaks inside text; use execute text.newParagraph for new paragraphs, or `paragraphs: true` to split lines into paragraphs.",
     {"type": "object", "properties": {"doc": {"type": "integer", "minimum": 0, "description": "Id of the open document to work on; the active document when left out."},
                                       "paragraphs": {"type": "boolean"}, "text": {"type": "string", "description": "Text"}},
      "required": ["text"]}, tool_type_text),
    ("select_text", "Select the n-th occurrence of some text in the document. This moves the user's selection, and a following type_text replaces it.",
     {"type": "object", "properties": {"doc": {"type": "integer", "minimum": 0, "description": "Id of the open document to work on; the active document when left out."},
                                       "occurrence": {"type": "number", "description": "1-based"}, "text": {"type": "string", "description": "Text to find"}},
      "required": ["text"]}, tool_select_text),
    ("get_text", "Body text with tracked deletions omitted.",
     {"type": "object", "properties": {"doc": {"type": "integer", "minimum": 0, "description": "Id of the open document to work on; the active document when left out."}}, "required": []}, tool_get_text),
    ("inspect_document", "Structure: blocks with text, styles, formatting runs, lists, tables, sections, parts, selection, pages.",
     {"type": "object", "properties": {"doc": {"type": "integer", "minimum": 0, "description": "Id of the open document to work on; the active document when left out."}}, "required": []}, tool_inspect_document),
    ("render_page", "Render a page to PNG to look at the result.",
     {"type": "object", "properties": {"doc": {"type": "integer", "minimum": 0, "description": "Id of the open document to work on; the active document when left out."},
                                       "page": {"type": "number", "description": "1-based page"},
                                       "scale": {"type": "number", "description": "Pixels per point (default 1)"}}, "required": []}, tool_render_page),
    ("list_documents", "The open documents in the order they were opened: id, title, path, dirty (unsaved changes) and active (the one commands work on by default).",
     {"type": "object", "properties": {}, "required": []}, tool_list_documents),
    ("parity", "WordCraft's command coverage of the word-processor feature catalog.",
     {"type": "object", "properties": {}, "required": []}, tool_parity),
    ("screenshot", "Screenshot of the whole WordCraft window (desktop app only).",
     {"type": "object", "properties": {}, "required": []}, tool_screenshot),
    ("click", "Click at window coordinates (desktop app only). This acts on the window the user sees and can change their document; get coordinates from screenshot or ui_inspect first.",
     {"type": "object", "properties": {"alt": {"type": "boolean"}, "button": {"type": "string", "description": "left (default) or right"},
                                       "cmd": {"type": "boolean"}, "command": {"type": "boolean"},
                                       "count": {"type": "number", "description": "1-3 clicks"}, "ctrl": {"type": "boolean"},
                                       "shift": {"type": "boolean"}, "x": {"type": "number", "description": "x"}, "y": {"type": "number", "description": "y"}},
      "required": ["x", "y"]}, tool_click),
    ("key", "Press a key with modifiers (desktop app only), e.g. {key:\"B\", cmd:true}.",
     {"type": "object", "properties": {"alt": {"type": "boolean"}, "cmd": {"type": "boolean"}, "command": {"type": "boolean"},
                                       "ctrl": {"type": "boolean"}, "key": {"type": "string", "description": "Key name"}, "shift": {"type": "boolean"}},
      "required": ["key"]}, tool_key),
    ("ui_inspect", "UI state: tab, panes, dialog, page rectangles on screen, caret (desktop app only). By default a small summary; pass full:true for everything.",
     {"type": "object", "properties": {"full": {"type": "boolean", "description": "Return the whole ui.inspect result (large) instead of the small summary"}}, "required": []}, tool_ui_inspect),
]

TOOLS = [{"name": name, "description": desc, "inputSchema": schema}
         for name, desc, schema, fn in TOOL_DEFS]
TOOL_MAP = {name: fn for name, desc, schema, fn in TOOL_DEFS}


def call_tool(name, arguments=None):
    """Run one tool; always returns an MCP tool result dict (never raises)."""
    fn = TOOL_MAP.get(name)
    if fn is None:
        return _text("unknown tool: %s" % name, is_error=True)
    if arguments is None:
        arguments = {}
    if not isinstance(arguments, dict):
        return _text("arguments must be an object", is_error=True)
    try:
        return fn(arguments)
    except ControlError as e:
        return _text(str(e), is_error=True)
    except (KeyError, TypeError, ValueError) as e:
        return _text("bad arguments for %s: %s" % (name, e), is_error=True)
    except Exception as e:  # never let one tool kill the server
        return _text("%s failed: %s" % (name, e), is_error=True)


def _send(message):
    sys.stdout.write(json.dumps(message, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def _error(msg_id, code, text):
    _send({"jsonrpc": "2.0", "id": msg_id, "error": {"code": code, "message": text}})


def _handle(msg):
    method = msg.get("method")
    msg_id = msg.get("id")
    params = msg.get("params") or {}
    if method == "initialize":
        asked = params.get("protocolVersion") if isinstance(params, dict) else None
        version = asked if asked in PROTOCOLS else LATEST
        _send({"jsonrpc": "2.0", "id": msg_id, "result": {
            "protocolVersion": version,
            "capabilities": {"tools": {"listChanged": False}},
            "serverInfo": {"name": SERVER_NAME, "version": VERSION},
            "instructions": INSTRUCTIONS,
        }})
        return
    if method == "ping":
        _send({"jsonrpc": "2.0", "id": msg_id, "result": {}})
        return
    if method == "tools/list":
        _send({"jsonrpc": "2.0", "id": msg_id, "result": {"tools": TOOLS}})
        return
    if method == "tools/call":
        if not isinstance(params, dict):
            _error(msg_id, -32602, "invalid params")
            return
        result = call_tool(params.get("name"), params.get("arguments"))
        _send({"jsonrpc": "2.0", "id": msg_id, "result": result})
        return
    _error(msg_id, -32601, "method not found: %s" % method)


def serve():
    for raw in sys.stdin.buffer:
        line = raw.decode("utf-8", "replace").strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except ValueError:
            _error(None, -32700, "parse error")
            continue
        if not isinstance(msg, dict):
            _error(None, -32600, "invalid request")
            continue
        if "id" not in msg:
            # notifications/initialized and other notifications: no reply
            continue
        try:
            _handle(msg)
        except Exception as e:
            _error(msg.get("id"), -32603, "internal error: %s" % e)


if __name__ == "__main__":
    serve()
