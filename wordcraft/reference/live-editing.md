# WordCraft reference: live editing

Part of the wordcraft skill. The short front page is `../SKILL.md`; the sections below are unchanged from the single-file guide.

## Live MCP server for 0.20.0 and later (`tools/wordcraft_live_mcp.py`)

WordCraft 0.20.0 changed the control channel: a connection must open with `{"method":"auth","params":{"token":KEY}}`
(reply `{"authenticated":true}`), later requests carry no key, and the app closes a connection that is idle for 30 s or
sends anything else first (`authentication required`). The 0.20.0 CLI refused `mcp --connect`; a 0.19.1 CLI still connects
but sends the key inside each request, so every call fails with `authentication required`. Since 0.22.0 `wordcraft-cli mcp` can also reach the open window without the Launcher (see **Setup** in `../SKILL.md`): it serves the
same tools plus `agent_folders`, confined to the agent folder, and a freshly started app has no document until `new_document`. The window
publishes `agent-connection.json` and `agent-control.token` in its settings folder while the switch is on. This server still works on
0.22.0 (Flatpak: 18 tools, read-backs, errors; `screenshot` fails with two documents open: `the document changed while the capture was queued`).
Set As Default live: `format.setDefault {"props":{…},"scope":"new"}` wrote `Normal.dotx` into the (isolated) settings
folder, `new_document` then started with that font, `defaults.reset` deleted the file; open documents did not change.

- Run: start the app with `--control PORT`, then `python3 -I tools/wordcraft_live_mcp.py` as an MCP server
  (`WORDCRAFT_PORT`, default 47822; `WORDCRAFT_KEY_FILE` overrides the key path; loopback only). Shell use:
  `WORDCRAFT_PORT=PORT IMGDIR=DIR python3 -I tools/wcmcp.py '[["tool",{args}],…]'` (images saved as `IMGDIR/img_N.png`).
- Tested 2026-12-04 on 0.20.0 (app on a private headless display, 39 checks): all 18 tools with read-backs, reconnect after
  the 30 s idle close, a restart of the app (new key re-read), clear errors with the app stopped (`WordCraft is not running
  with --control PORT: start WordCraft with --control PORT, then retry`), a missing or corrupt key file, a wrong port.
  An edit whose reply is lost is not sent again: the tool answers `outcome unknown … inspect the document before retrying`.
- `engine.commands` live lists 691 ids (0.22.0): the 686 of the CLI plus `ui.print`, `ui.printCancel`, `ui.printPage`,
  `ui.printSettings`, `ui.printSubmit`. `ui.inspect` is a method, not a command (`execute ui.inspect` → `unknown command`).
- `file.close` live: `{"save":true}` saves, then closes; `{"force":true}` discards; neither on a dirty document →
  `unsaved changes: pass save or force (…)`, and the document stays open.
- Several windows (0.20.0): closing the first document's window leaves the others open with their documents.
  `ui.screenshot` with two document windows open failed on the headless test display (`the document changed while the
  capture was queued`); with one window it works.
- `ui_inspect` returns a small summary (title, dirty, documents, windows, caret) by default; `full:true` gives everything.
- Not done: the `auth.challenge` handshake (plain token sent over loopback),
  `doc` on background documents.

The notes below were written with the 0.11–0.19 CLI bridge; the tool names and arguments carry over to the live server.

## Live mode, verified before 0.20.0 (WordCraft, app started with `--control 47822`, blank document open)

> Re-checked on the current app (port 47826, a blank unsaved document): `type_text`, `execute para.style`, `select_text` + `format.bold`, `get_text`, `inspect_document`, `ui_inspect`, `render_page`, `design.scaleFontSizes` (the caret grew with the text), `file.closeDocument`. Not re-checked: `batch`, `key`, `click`, `new_document`, `save_document`.
> Traps: `screenshot` answers "the window is minimized" when it is, and returns the window as a PNG (1520×960 for a 760×480 window, ribbon included) once the window is visible; through `wcmcp.py` `render_page` saves its PNG as `./img_N.png` in the **working folder of the client** (it left `img_1.png` in the repo): run it from a scratch folder. The MCP tool returns the image inline and saves nothing. The MCP bridge itself (`type_text`, `select_text`, `execute`, `get_text`, `render_page`, `screenshot`) was re-checked on port 47822.
> Screenshot failures on a Linux Wayland desktop (0.15.0, 2026-11-03): a window that is minimised, fully covered or on another workspace gets no new frames, so `screenshot` answers "no frame was presented before the screenshot timeout". After the window was minimised and restored, it kept answering "the window is minimized" even while visible and focused (`ui_inspect` focused true): the app had not seen the restore. Restarting WordCraft fixed it; then `screenshot` returned the window at 3384×2118. Ask the person to keep the window visible on the current workspace.

- Connect: `WORDCRAFT_PORT=47822 IMGDIR=DIR python3 -I tools/wcmcp.py '[["tool",{args}],…]'` (the helper now SAVES image
  results such as `screenshot` and `render_page` to `IMGDIR/img_N.png`; before, they were dropped as `<image>`).
  If `ui_inspect` shows `"title":"Document1"` and `"dirty":false` the user's blank document is attached.
- MCP tools (exact args): `execute {command,params}`, `batch {commands,keepGoing}`, `type_text {text,paragraphs}`,
  `select_text {text,occurrence (1-based)}`, `get_text`, `inspect_document`, `render_page {page,scale}` (the engine's
  page, 612×792 at scale 1), `screenshot` (the whole app window, ~2500 px: downscale with PIL before viewing),
  `new_document {template: blank|sample|letter|resume|report}` (built-in templates, untested), `save_document {path}`,
  `key {key,cmd,shift,alt}`, `click {x,y,count}`, `ui_inspect` (summary; `full:true` for the HUGE window state), `list_commands`,
  `list_documents`, `insert_table {values,header}`.
- Worked live: `para.style` Heading 1 → `type_text` → `text.newParagraph` → `type_text {"paragraphs":true}` with `\n`
  (makes real paragraphs there, unlike `text.insert`) → `select_text` + `format.bold` / `format.italic`. The user sees
  each step; the title bar shows "Edited" and `ui_inspect.dirty` turns `true`.
- **Trap: a failed `select_text` ("`italic` not found") leaves the PREVIOUS selection, and the next `format.*` hits it.**
  I asked for occurrence 2 of a word that occurs once and italicised the previous word. Check each result for
  `ERROR`, use `occurrence` correctly, and undo with `execute edit.undo`.
- A floating mini formatting toolbar appears over the text whenever something is selected, so screenshots can hide the
  paragraph being edited: `execute select.collapse` (or a `render_page` image) gives a clean look.
- `file.saveACopy` does NOT exist (`unknown command`). Since 0.20.0 `file.save {"path":ABS,"copy":true}` writes a copy and keeps the
  document's own file (before 0.20.0 `copy` was ignored and this was a Save As). Older apps: export instead:
  `execute file.exportPdf {"path":ABS}` (written, text extracted correctly). `file.save`/`file.saveAs`/`save_document`
  would bind the open document to that file and clear the Edited state: only do that when the user asks.
- Leave the user's document as found: it stays dirty with my test text; tell them to close it without saving.
- **Showing the user a long text (notes, a report) in their live window, 2026-10-27, 0.11.0 app on port 47826:** convert it first (`pandoc notes.md -o notes.docx`: headings, bullets and inline code come out styled), then `open_document {"path":ABS}` through `wcmcp.py` (it answered `{encrypted,paragraphs,words,path}`) and check with `render_page {"page":1,"scale":1.2}` (1-based here, unlike `draw.*`; the reply carries `pages`). Check `ui_inspect` first: the open replaced a blank, not-dirty `Document1`; never do this over a dirty document. Keep the converted file in scratch; the user saves it with Save As if they want it.
