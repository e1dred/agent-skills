# EffectCraft reference: views, guides, workspaces, shortcuts, preferences, help and tutorials

Part of the effectcraft skill. The short front page is `../SKILL.md`. Per-id status in `command-catalogue.md`. Many `window.*` and `app.*` ids are frontend-only: they answer `{"frontend": "<id>"}` and need the running app (`live-and-mcp.md`).

## The viewer and 3D views (`view.*`)

| Task | Commands and read-back |
|---|---|
| 3D view | `view.set3DView {view: activeCamera\|default\|front\|left\|top\|back\|right\|bottom\|custom1..3, layer?}`; shortcuts `view.3d.activeCamera`, `.default`, `.front`, `.left`, `.top`, `.back`, `.right`, `.bottom`, `.custom1`, `.custom2`, `.custom3`, `.last`; read with `view.get3D` (view, camera eye/forward/zoom, active camera layer, lights). `view.setPaneView {pane: 1, view: "top"}` set `views [activeCamera,top,front,right]`; `view.layout {views: 2}` (`editor.state.view_layout 1 → 2`) |
| Look at / reset | `view.lookAtSelected {layers}` (returns camera poi/position; `select a layer first` without), `view.lookAtAll`, `view.reset3DView` (`view.get3D` camera eye `[0,0,-500] → [320,180,-10000]`, forward `[0,0,1]`), `view.set3DViewCamera {view:"custom1", eye, poi}` (`get3D` shows the set eye and tilted forward), `view.assign3dShortcut {slot:"F10"}` → shortcut `F10` bound to Front |
| Guides | `view.addGuide {orientation: vertical\|horizontal, position}`, `view.addPercentGuide {orientation, position: 25}`, `view.moveGuide {index, position}` (**0-based**; moved to 111.11 % inside a 360 px comp), `view.removeGuide {index}` (**0-based**), `view.clearGuides`, `view.convertGuides {to: "percent"\|"pixel"}`, `view.exportGuides {path}` writes JSON (`effectcraftGuides: 1`, guides, width/height), `view.importGuides {path}` reads it back (`{imported:2}`; comp guides are restored in the saved file). Guides persist in the comp `kind.guides` |
| Region and snapping | `view.setRegionOfInterest {rect}` → `editor.state.region_of_interest [10,10,100,100]`; `view.snapping {value}`, `view.snappingOptions {edgesExtended}` |
| Display color | `view.displayColorManagement {value}`, `view.simulateOutput {profile: "rec709"}`, `view.customRgb {name, red: [x, y], gamma: 2.2, …}` — **only `name/red/gamma`** (no green/blue/white keys; CIE is via `from`); `view.displayColor` reads display color management, simulation profile, custom RGB definition and locked viewer |
| Resolution and viewer state | `view.res.full/half/third/quarter/custom/auto` now **persist in the comp** (`kind.resolution`: Full/Half/Third/Quarter; `custom {factor:2}` → Half; `auto` removes it), read from the saved project. `view.shareViewOptions {value}` → `editor.state.share_view_options`. `view.channel`, `view.exposure {stops}`, `view.resetExposure`, `view.fastPreviewMode {mode}`, `view.fastPreviews.off/adaptive/draft/fastDraft/wireframe`, `view.channel.red/green/blue/alpha/redColorized/greenColorized/blueColorized/rgbStraight` → saved or in `editor.state.viewer` (`channel`, `exposure`, `fast_previews`) |
| Snapshots and locked viewer | `view.takeSnapshot {scale}` → `{width, height, time}`; `view.showSnapshot {value:true}` returns true after a snapshot in the same run and refuses `take a snapshot first (Shift+F5)` alone. `view.splitLockedViewer {comp, view:"front"}` → `editor.state.locked_viewer {comp, view}`; `view.closeLockedViewer` → `{"closed":true}` (before: `no locked viewer`) |
| Frontend only | `view.zoomIn`, `view.zoomOut`, `view.rulers`, `view.panelBackground`, `view.guides`, `view.snapToGuides`, `view.lockGuides`, `view.grid`, `view.snapToGrid`, `view.options`, `view.layerControls`, `view.fullScreen`, `view.newViewer` — `{"frontend": …}` |
| Not proved | `view.extendedViewer {value}` toggles (true → false) but nothing in `editor.state` or the project records it |

## Windows (`window.*`)

`window.panel`, `window.workspace`, `window.saveWorkspace`, `window.saveWorkspaceAs`, `window.editWorkspaces`, `window.resetWorkspace` are frontend only. `window.assignWorkspaceShortcut {slot:"Shift+F10", workspace:"Animation"}` works headless: `shortcuts.list` shows the key and `replaced: [Default]`. `window.scriptPanel` refuses `no ScriptUI panel \`Test.jsx\``; `window.restoreScriptPanels` returns `{opened:[], failed:[]}`. `window.scriptPanel`/`restoreScriptPanels` are detailed in `scripting.md`.

## App (`app.*`)

- All frontend except `app.capabilities`: `app.about`, `app.settings`, `app.gpuInfo`, `app.hide`, `app.hideOthers`, `app.showAll`, `app.quit`, `app.commandPalette`, `app.keyboardShortcuts`, `app.templates`, `app.find` → `{"frontend": "<id>"}`. Use `prefs.get`, `shortcuts.list`, `renderQueue.templates` for the data behind those panels. `app.quit` was exercised over the live bridge and closed the control port.
- `app.capabilities` (reader): version, command count (770), 308 effects, export formats, parity claim (~91 %).

## Shortcuts (`shortcuts.*`)

- `shortcuts.list {query?}` → commands with their keys, defaults and scope (e.g. query "Save"); `shortcuts.conflicts` → `[]` (none).
- `shortcuts.set {command, keys:"Cmd+Shift+K"}` takes effect **in the same process only** for the running session (`shortcuts.list` shows it; a new process reads the default `Cmd+S`). `shortcuts.reset {command}` restores the default in-process.
- `shortcuts.preset {op: new\|select\|duplicate\|delete\|rename, name}` → presets `["EffectCraft Default","TestPreset"]`.
- `shortcuts.export {path}` writes a JSON preset; `shortcuts.import {path}` loads one (`{preset:"Imported"}`) — after exporting a preset with Save on `Cmd+Shift+K` and importing it, a **new process** listed `Cmd+Shift+K` (preset `Custom`). Imported shortcuts do persist across processes.

## Preferences and playback (`prefs.*`, `playback.*`)

- `prefs.get {key?}` reads the settings store headless (`general.undoLevels` → 32; with no key the whole tree). `prefs.pages` lists pages with items, labels, options.
- `prefs.set {key, value}` is in-process only: the getter read 77 in the same run; a separate process was not checked for `prefs.set` itself. `prefs.reset {page:"general"}` restored 32 in-process. `prefs.open {page}` is frontend (`app.settings`).
- `playback.settings.get {}` → options and the plan `{start, end, fps, step}`; `playback.settings.set {values:{loop:false}}` read back `loop true → false` in-process (in-process). `playback.toggle`, `playback.audio`, `playback.cacheWhenIdle`, `playback.scrubAudio` are frontend only.

## Help, log files and tutorials

- `help.docs` → URL to the README; `help.docs {page}` maps each doc page (scripting, expressions, effects, agents) to its file. `help.discord`, `help.website`, `help.appPage`, `help.github`, `help.onlineTutorials`, `help.reportIssue`, `help.sibling {app}` return real URLs. `help.systemInfo` / `help.systemReport` return version, CPU, cores, caches, export formats.
- `help.exportRepro {path}` writes a replay script (`repro.jsonl`, steps: n) — replay it with `effectcraft-cli replay` (`scripting.md`).
- **`help.enableLogging {on}`, `help.revealLogFile`:** the log path is **fixed to `/tmp/Logs/EffectCraft Log.txt` regardless of `HOME`**; `enableLogging` creates that file outside any isolated HOME. On 0.27.0 it was accepted and returned `{enabled:true, path:"/tmp/Logs/EffectCraft Log.txt"}`; that path is private inside the Flatpak and no host file appeared, and no getter reads it back — status **not proved**; it was not run on purpose outside the Flatpak.
- `help.inAppTutorials` is frontend only.
- `learn.list` returns the built-in tutorials with `id, title, minutes, steps`; `learn.start {id:"animate-title"}` → `learn.state` is at step 0; `learn.step {action:"next"}` → step 1 ("Type a title"); `learn.stop` → state null.
