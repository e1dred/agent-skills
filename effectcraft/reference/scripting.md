# EffectCraft reference: scripting (JSX), ScriptUI and engine helpers

Part of the effectcraft skill. The short front page is `../SKILL.md`. Per-id status in `command-catalogue.md`.

## Running a script

```
effectcraft-cli script FILE.jsx [F.ecproj]     # or:  effectcraft-cli --project F.ecproj script FILE.jsx
effectcraft-cli --project F.ecproj script --eval 'app.project.numItems'
```

- The engine is an After Effects-style object model: `app.project`, `app.project.item(i)` (composition/footage/folder), `comp.layer(i)` or `comp.layer("Name")`, `layer.transform.opacity`, `property.valueAtTime(t, preExpression)`, `layer.matchName` (`"ADBE Text Layer"`, `"ADBE AV Layer"`), and so on.
- `writeLn(...)` prints to standard output before the exit; numbers and strings are printed plainly. A script walking `app.project.item(1)` printed `comp=Main layers=2`, `1: Title ADBE Text Layer`, `2: BG ADBE AV Layer`, and `opacity at 0.25s = 50`; `script --eval 'app.project.numItems'` printed `3`.
- **Errors exit 1 and name file:line:column**: `effectcraft-cli script: bad.jsx:3:7: boom` (a thrown `Error`), `effectcraft-cli script: bad2.jsx:2:9: ReferenceError: undefinedThing is not defined`. Lines printed by `writeLn` before the error stay printed. With `--save-as`, the project file is written even when the script then fails.
- **`script FILE.jsx F.ecproj` does not save its edits back** to the project file: save inside the script or with a following command (`file.save`/`file.saveAs`). A script exercising text, shapes, properties, `addKey` and an error produced identical output on the native binary and the Flatpak (`file:line:col` with exit 1).
- `file.runScript {path}` runs the same kind of .jsx as a command and returns `{ok:true, output, result}` without needing the Allow Scripts preference; a `.json` steps file also runs through it. `file.executeFile` is the one gated by the preference (`scripts can't execute files unless Settings ▸ Scripting & Expressions ▸ Allow Scripts to Write Files and Access Network is on`).
- `script.run {code}` runs code inside a `run --commands` session and returns `{ok, result, output, error}`. A syntax error came back as `{ok:false, error:{message:"SyntaxError: abrupt end (native)", file:"script", line:null, column:null}}` and **did not stop the run** (exit 0); check `ok` yourself. This is the way to have script values and engine commands in one process.
- `script.settings.save {section, key, value}` / `script.settings.get {section, key}` round-trip values for scripts (`{have:true, value:"v1"}`). Saved in the app settings store, not the project.
- `script.runTasks {}` runs the tasks due from `app.scheduleTask` at this moment; nothing was due in a headless run (`{ran:0, next:null, errors:[], output:[]}`). An `app.scheduleTask` inside `script.run` ran inline instead (`output: "task ran"`), so no due task was reachable — **not proved**.

## ScriptUI in the headless engine

`script.run` can build `new Window("palette", …)`; the window exists in the engine, not on screen, so it can be driven and read back entirely headless:

| Command | Verified |
|---|---|
| `scriptui.list {}` | Windows from scripts: `[{window, title, kind:"palette", script, modal, size}]` |
| `scriptui.get {window}` | Full root tree: children (by name/id/#id/text), bounds, values |
| `scriptui.set {window, widget:"field", value:"xyz"}` | Sets a widget value; the script read `field.text` back as `"xyz"` |
| `scriptui.click {window, widget:"go"}` | Runs the control's `onClick`; the button's text changed to `"clicked"` |
| `scriptui.mouse {window, widget, type:"click"}` | Dispatches a MouseEvent; the button's `onClick` ran and its text became `"clicked"` |
| `scriptui.resize {window, size:[300,200]}` | The script read the window size back as 300×200 |
| `scriptui.close {window, result:0}` | `scriptui.list` is empty afterwards; the script continues past `show()` |
| `scriptui.fileDialogs {}`, `scriptui.fileDialog` | `fileDialogs` → `[]` (none waiting). `fileDialog` needs a script blocked in `File.openDialog` plus the frontend loop (`no such file dialog (give \`id\` from scriptui.fileDialogs)`) — frontend only |
| `window.scriptPanel {name}`, `window.restoreScriptPanels` | `scriptPanel` refused `no ScriptUI panel \`Test.jsx\`` (looks in the app's shipped panel folder; a user ScriptUI Panels folder in HOME was not seen); `restoreScriptPanels` → `{opened:[], failed:[]}` |

## Engine helpers and inspection

- `engine.batch {steps:[{command, params}, …]}` runs steps atomically and returns `{results:[…], steps:1}`; `$N` result references are supported. A failure rolls the batch back — use it for a group of edits that must all land.
- `command.list` → every command with `id, label, menu, params, shortcut, enabled`; `command.describe {command:"renderQueue.add"}` → the full parameter doc and schema. Both are the read form of the catalog (`effectcraft-cli commands`).
- `editor.state` → the live engine state used as read-back all over this skill: active comp, selected layers and props (`selected_layers`, `selected_props`), `project_selection`, `current_track`, `essential_primary` / `essential_solo`, `content_fill`, `puppet`, `paint`, viewer state (`viewer.channel`, `viewer.exposure`, `viewer.fast_previews`, `viewer.show_snapshot`), `view_layout`, `share_view_options`, `locked_viewer`, `region_of_interest`, `snapping`, `displayColor`, `puppet`, `mask_interp`, and more. Fields move when their command runs; fields the engine keeps in memory are not saved to the project.
- `cache.diskStats {}` → `{enabled:false}` headless.
- `scopes.analyze {comp, time, scope:"histogram"}` → a 256-bin histogram plus width/height for the frame.
- `journal.export {}` returns `{script: <JSONL replay script stamped with the app version, commands only>}`; `help.exportRepro {path}` writes a `repro.jsonl` (steps: n). Replay either with `effectcraft-cli replay SCRIPT.jsonl [--keep-going]`, which reports per-step ok/error and the first failure, exits 1 on a failed step, an unmet expectation or a panic.
- `timeline.revealMask` is frontend only (`{"frontend":"timeline.revealMask"}`, engine-supplied creation identity).
