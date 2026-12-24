# CLI and headless modes

First tested on `vectorcraft-cli` 0.21.0 (Linux); last on 0.27.0 (Linux Flatpak). `vectorcraft-cli` with no arguments prints usage;
every subcommand below was exercised headless on 2026-11-04.

## Subcommands

| Command | What it does | Verified |
|---|---|---|
| `vectorcraft-cli commands` | prints the command catalogue as JSON: `{id,label,menu,params,shortcut,enabled,disabled_reason}` | yes (1740 entries in 0.27.0) |
| `vectorcraft-cli run [--in FILE] [--cmd ID [--params JSON]]… [--commands FILE\|-] [--export FILE]… [--scale N] [--width N] [--height N] [--background V] [--allow-plugin-grants]` | batch: open or create a document, run steps in order, export at the end | yes |
| `vectorcraft-cli convert IN OUT …` | open IN, export OUT in the format the extension picks (`--compress` added in 0.26.0) | yes (24 writable formats in 0.27.0) |
| `vectorcraft-cli info FILE` | JSON summary: warnings, title, colour mode, units, artboards, object counts, fonts | yes |
| `vectorcraft-cli bench FILE [--size WxH] [--iters N]` | ms per frame (warm, multithreaded/single) | not run |
| `vectorcraft-cli perf [--paths N] [--deep]` | performance budgets on a synthetic document | not run |
| `vectorcraft-cli mcp [--headless] [--when-closed launch\|headless\|error] [--automation-read-root DIR]… [--automation-write-root DIR]… [--allow-plugin-grants]` | MCP server on stdio (`--connect ADDR` deprecated; `--safe-mode mcp` serves headless and takes no `--connect`) | yes (0.27.0, 34 tools) |

`--automation-read-root` / `--automation-write-root` confine the files commands may open, place,
relink or write (save, export, package, library saves). Either one implies `--headless`. A live app
enforces the same roots when started as `vectorcraft --control PORT --automation-read-root …`.

From 0.26.0, `vectorcraft-cli --safe-mode SUBCOMMAND …` runs any subcommand with no plug-ins: none
loads or runs, and plug-in commands report that Safe Mode is on (`--safe-mode mcp` serves a headless
session and takes no `--connect`). `--allow-plugin-grants` (on `run` and `mcp`) lets `plugin.install`'s
`grant` and `allowHeavy` take effect without a person approving them; it implies `--headless` and
cannot be combined with the automation roots.

## `run` step formats

`--commands FILE` accepts:

- a JSON array of `{"command": "id", "params": {…}}` (alias `"id"` for `"command"`), or
- JSON Lines, one object per line (what this round used).

`--cmd ID` with `--params JSON` may be repeated; `--export FILE` steps are interleaved where they
appear. A `.ait` export target is written as `file.saveAsTemplate` would.

Output: one JSON object per step: `{"command": "...", "result": <any>, "step": "cmd"}`.
On failure the process exits 1 and stderr names the step:

```
vectorcraft-cli: step 2 (text.point): unknown command `text.point`; did you mean `text.fonts`?
vectorcraft-cli: step 3 (shape.rectangle): invalid parameters for `shape.rectangle`: missing number `x`
```

There is **no** `--keep-going`: the failing step ends the run, and later steps never execute. To
test a list of commands independently, run one process per command (this round's harness did).

Parameter checking happens before execution and is precise: `missing number \`x\``,
`missing \`name\` (see gradient.presets.list)`, `` `index` must be a whole number ``,
`kind must be graphic, fillColor, …`. Preconditions are runtime errors instead:
`command \`object.align\` is not available right now: nothing selected`.

## Document lifecycle in a run

- With no `--in`, the run starts from a new untitled document: 612×792 pt, one artboard, one
  layer; ids start at 1 for the layer, objects from 2.
- `document.open {path}` swaps the active document; ids restart. `file.new` does the same for a
  blank one. `file.close {index?}` closes the active document, after which `document.inspect`
  refuses with `no document open` (observed).
- `document.save {path}` / `file.saveAs {path}` write and change the document's path;
  `file.saveCopy` writes without changing the document; `document.serialize` returns bytes.
- Isolated state: set `HOME` and the XDG vars to a scratch folder. The CLI reads/writes
  preferences, swatch/brush/gradient libraries and presets there.

## Open/read vs export/write in one process

`run` can open a file, edit it, and export the result (`--in F --cmd … --export out.svg`). All
paths must be under an automation root if the MCP server was started with roots; the CLI itself
has no sandbox unless roots are given.

## Live app

Tested 2026-11-11 (0.24.0) and 2026-11-30 (0.25.1) on a hidden display: `vectorcraft --control PORT` (add
`--automation-read-root DIR --automation-write-root DIR` to confine files), then
`vectorcraft-cli mcp --connect 127.0.0.1:PORT` and its MCP tools `command_run`, `ui_inspect`,
`doc_inspect`, `answer_dialog`, `press_key`, `ui_screenshot` (the old names `run_command`, `inspect_ui`,
`screenshot` still work). The 555 `ui: true` ids run only here
  (headless they refuse: "is a desktop UI command"; 0.26.0 text: `` `<id>` is a desktop UI command (`ui: true`): it needs the open VectorCraft window: open VectorCraft, let agents use it (Let AI agents use this window in Preferences › AI Integrations, or with the suite's AI-MCP flag the ArtCraft Launcher's Settings › AI agents switch) and run `vectorcraft-cli mcp` without --headless or automation roots ``). Ask before putting a window on the user's
screen; for tests use a private headless compositor with its own D-Bus so dialogs stay hidden.

- **0.25.3 (2026-12-07):** `--connect` still works (prints a deprecation notice; token in
  `VECTORCRAFT_CONTROL_TOKEN`, 64 hex), also from the 0.25.2 CLI. From 0.26.0 the plain-`mcp` route is
  documented as: Preferences › AI Integrations ("Let AI agents use this window" and Allow Agent Control
  on); the ArtCraft Launcher › Settings › AI agents switch applies only with the suite's AI-MCP flag.
  The saved closed-app choice applies only while agents are ON and the app is closed (`--when-closed`
  overrides); with agents off the session is headless and `--when-closed` is ignored. Not tested on
  0.25.3 (no window/Launcher): a window open with agents off silently worked without a window.
  Tested on 0.26.0: see the 0.26.0 live notes below.
  `agent_folders` refuses on a `--control` window. `select_tool` takes `tool`, not `id` (a wrong key is
  ignored). The save-changes dialog's `choice` is `save`, `dontSave` or `cancel`.
- **Errors:** a refused `run_command` comes back as a tool result with `isError: true`, not as a
  JSON-RPC error. Check `isError`, or every refusal looks like success.
- **Read-backs:** `inspect_ui` holds the window state (`view.zoom`, `view.center`, `ui.view.grid`,
  `ui.dock_tab`, `ui.shortcut_set` …); use it before/after view, window and shortcut commands.
- **Native file dialogs wedge the channel.** `css.exportFile`, `file.export.png`,
  `shortcuts.export/import`, `ui.actionSet.load`, `ui.checkScript`, `ui.importSvgFilter`,
  `ui.loadAllStyles`, `ui.loadParaStyles`, `ui.runScript`, `ui.shortcutImportDialog`,
  `window.{brush,graphicStyle,swatch,symbol}Library.other` and `edit.autoSpellCheck` open one;
  `answer_dialog {action:"cancel"}`, Escape, `file.cancelExport` and `file.cancelOpen` do not close
  it (`{cancelled: 0}`), and every later command reports the dialog. Use the headless command with
  a `path` instead (`document.export`, `shortcuts`/`prefs` export with data), or restart the app.
  On 0.26.0, `window.workspace.export {name, path}`, `window.workspace.import {path}` and
  `screenshot {path}` act directly when `path` is given (a screenshot path must be inside the write
  root); without `path` they show a chooser (not run on 0.26.0).
- App dialogs are listed by `ui_inspect` → `dialogs` with `{key, fields}`; fill or cancel them with
  `answer_dialog {set:[{field, value}…], action:"confirm"|"cancel"}`. On 0.26.0,
  `ui.transform.scalePercentage` returns `{dialog:"object.scale"}` (fields `copy`, `corners`,
  `objects`, `patterns`, `preview`, `strokes`, `sx`, `sy`, `uniform`) and `window.workspace.options`
  returns `{dialog:"workspaceOptions"}` (fields `stroke`, `type`; `"preferences"` = follow
  Preferences); `window.workspace.new {name}` shows no dialog and returns `{workspace}`. On 0.26.0
  the MCP `answer_dialog` tool with `set` and `action` in ONE call worked cleanly (`{"dialog":{fields...},"result":null}`, no error); in 0.25.2 the CLI reported "no hosted dialog
  is open" after a one-call answer — use two calls there (`{set:[…]}`, then `{action:"confirm"}`). A killed app leaves a "Recover Unsaved Work" dialog
  at the next start: answer `set choice:"discard"`, then confirm. Read-backs over 8 MiB fail
  ("response exceeds 8388608 bytes"): use `document.inspect {depth:0}` or `{ids:[id], childLimit:0}`.
- `ui.preferences` does not exist; the preferences dialog is `edit.preferences`.
- `window.panel.layout {action: {Float: {panel: "layers", rect: …}}}` — the action is a tagged
  enum and `Float` needs `rect`.

0.25.1 live notes (2026-11-30): `ui.action.new` **starts recording**, so call `ui.action.stop` before the next action id; action indexes must come from the result. `ui.layerDelete` and `retype.*` destroy the fixture: give each its own throwaway object. Dialog ids return `null`; read `inspect_ui.dialogs` (`{key,fields}`) and answer `{"action":"cancel"}`. `screenshot {window:true,path:"<absolute path>",max_side}` needs an absolute path (relative ones fail: the AppImage's cwd is outside the automation root). `file.export.svg.browser` would launch a browser; do not run it.

0.25.2 live notes (2026-12-03): Ctrl+0 (`press_key {key:"0", mods:{ctrl:true}}`) fits the artboard, the same as `view.fitArtboard`. The zoom ids keep the current view center (`view.zoomIn`/`zoomOut`/`actualSize`), or move to the selection (`addon.arrange.zoomSelection`); only `view.setZoom {zoom, center:[x,y]}` takes a point. Pointer-anchored wheel zoom cannot be driven: the channel has no wheel or drag events. `press_key` only taps, so a key cannot be held down. `select_tool` is an MCP tool, not a `run_command` id. A `screenshot` taken right after a command can show the previous frame: wait 2–5 s and re-take it. Every `file.new` opens another tab. Thin 0.25 pt sharp corners draw cleanly at 800 %.

0.26.0 live notes (2026-12-17, private display, isolated HOME; plain `mcp` route): the agents switch is the file `$XDG_CONFIG_HOME/vectorcraft/agents.json` — write `{"connectAgents":true,"allowAgentControl":true}` (`prefs.agents` is `ui: true` and refused to agent clients) and launch the app plainly; it opens with no document (Welcome screen) and listens on 127.0.0.1:47905 by default, publishing `agent-connection.json` (`{version, pid, port, tokenFile, app}`) and `agent-control.token` there. Plain `vectorcraft-cli mcp` then drives the open window with no token (34 tools, same names): `agent_folders` → `{read_folder, write_folder}` = `~/Documents/ArtCraft/Agents/VectorCraft` (default), and reads/writes outside it fail `automation path rejected: outside the write root <folder>: <file>` or `outside the read root <folder>: <name>`; the session's `screenshot {window:true, path}` must land inside the agent folders too. With agents off, plain `mcp` is a session without a window and `--when-closed` is ignored. With agents ON and the app closed, `initialize`/`tools/list` answer at once and the first command gives the result: `--when-closed headless` runs headless; `error` → `VectorCraft isn't running: open it, then try again.`; `launch` (and the default) → `VectorCraft isn't running, and this install can't start it from here: open VectorCraft, then try again.` (the portable AppImage was not started by the CLI). `--safe-mode mcp` serves a headless session (`plugin.safeMode` → `{active:true, source:"flag"}`); `--allow-plugin-grants` on `mcp` implies headless, and with a root fails `--allow-plugin-grants can't be used with --automation-read-root or --automation-write-root: a server confined to folders has no plug-in store to record a grant in`. `--connect` still works on 0.26.0 (new CLI, and the 0.25.3 CLI against the 0.26.0 app; 34 tools); an app started `--control PORT` prints `control token: <64 hex>` in its log; `agent_folders` refuses on a `--control` window. One-call `answer_dialog {set, action}` worked cleanly through the MCP tool. Floating panels (`assetExport`, `threeD`) are not in the main-window capture: they show in `ui_inspect` → `ui.dock.layout.floating` and `screenshot {window:true, viewport:"assetExport"|"threeD"}`. `type.createFont` opens a non-modal Create Font overlay (not in `dialogs`/`floating`; Escape and `window.panel.close` do not close it). `window.workspace.export {name, path}` needs a user workspace (``no user workspace `Essentials` `` for a built-in; make one with `window.workspace.new {name}`, which returns `{workspace}` and shows no dialog); `.import {path}` of a taken name adds a copy (`Example Workspace 2`). The default agent port 47905 is not isolated by an isolated `HOME`.
