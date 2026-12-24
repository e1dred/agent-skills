# EffectCraft reference: rendering, export, templates and Essential Graphics

Part of the effectcraft skill. The short front page is `../SKILL.md`. Per-id status in `command-catalogue.md`.

## Rendering one frame (the quick check)

```
effectcraft-cli --project p.ecproj render-frame --time 1 --max-side 320 --out frame.png
# rendered 320x180 at 1.000s in 19.6 ms -> frame.png
```

- `--time S` is in seconds; `--frame N` is the alternative; `--max-side PX` or `--scale K` sets size; `--transparent` keeps alpha; `--comp C` picks the comp (`-` or the active comp by default). The output is a PNG that can be opened and looked at.
- In commands: `comp.saveFrameAs {path, time, scale}` (PNG, returns `{width, height, time}`), `comp.saveFrameAsPsd {path, time}` (3 layers at 1 s, 640×360), `comp.saveFrameAsExr {path, time}` (OpenEXR with per-layer channels, e.g. `BG.R…`, `Blob.R…`, `Title.R…`), `comp.copyFrame` (not a file: goes to a separate clipboard that `edit.paste` does not see).
- `render.saveCurrentPreview {comp, path}` writes a numbered PNG sequence (`preview_00000.png` … `preview_00071.png`, 640×360, 594 KB; the name in the path becomes a numbered sequence).
- `render.backend {backend:"cpu"}` reported `active: "cpu"`, renderer `Software Rendering` in a session with no GPU attached; `--gpu` was not exercised.

## Rendering a comp to a file

```
effectcraft-cli --project p.ecproj render --out out.mp4 --format h264 --start 0 --end 1 --resolution quarter
# Main -> out.mp4 (160×90, 24 frames, H.264 - Match Render Settings - 15 Mbps), 4.1 KB
```

- Formats: `h264 hevc av1 prores uncompressed webm png jpeg tiff exr tga gif wav aiff`; `--resolution full|half|third|quarter|K`; `--quality best|draft`; `--channels rgb|rgba`; `--audio auto|on|off`; `--start/--end` seconds or `--work-area`; `--fps N`; `--jpeg-quality`, `--bitrate`, `--prores`, `--profile`, `--level`, `--rate-control`, `--video-quality`, `--keyint`, `--webm-codec`, `--audio-bitrate`, `--opus-app`, `--exr-compression`, `--exr-depth`. PNG and JPEG output is written as a numbered sequence (`name_00000.png`). `--queue` renders the queue items; `--allow-missing` renders items whose footage is missing; `--allow-missing-effects` renders although effects are not installed; `--progress` prints stderr progress lines. A relative `--out` is relative to the working directory.
- `--template T.ectemplate [--values V.json]` with `render` / `render-frame` renders a template instance.

## The render queue (`renderQueue.*`, `render.*`)

The queue is saved in the project (`render_queue`), with `render_prefs` and `render_templates`; an item is a comp + Render Settings + Output Module(s), plus a log file beside the output (`<out>_RenderLog.txt`).

| Task | Verified behavior |
|---|---|
| `renderQueue.add {comp, format:"h264", output, resolution?, start?, end?, …}` | `renderQueue.add` is the workhorse: `items 0 → 1` (id 1, frames 24 on a 1 s range, 160×90 at quarter), creates `<out>_RenderLog.txt`; the saved `render_queue` gains one Queued item, `logPath: q1_RenderLog.txt`. It also takes `comps?: [id\|name, …]` (one item each); read the full parameter doc from `commands` or `command.describe` |
| `renderQueue.list`, `renderQueue.formats`, `renderQueue.templates` | Read back items with settings, logPath, last_output; the codec/profile tables; the template names (`defaults`, builtin "Lossless" etc.) |
| `renderQueue.render {wait:true}` | Really renders: 24 JPEG files `q1b_00000.jpg … q1b_00023.jpg`, 160×90, checked with ffprobe. Returns when done with `wait:true` |
| `renderQueue.stop` | Stops a render started with `wait:false`; reply `{"stopped":true}` and the output file was never written |
| `renderQueue.setRender {item?, index?, render: bool}` | Turns an item on/off; `renderQueue.list` shows `render:false`, status `Unqueued` |
| `renderQueue.setRenderSettings {index, quality?, resolution?, …}` | Returned item shows `Quality draft`, `Resolution Quarter`; saved `settings.quality: Draft` |
| `renderQueue.setOutputModule {index, module?, format?, quality?, …}` | Switches the item's output module (e.g. to `jpeg` quality 80; `output format: JpegSequence`) |
| `renderQueue.setOutput {index, module?, path?}` | Changes output path and log path (`q1` → `q1b`) |
| `render.addOutputModule {item, format, output}` | Adds a second output module to the item: `extraOutputs [] → [PNG Sequence RGB]`; the item must exist in the queue |
| `render.preRender {comp, output, format}` | Only queues a new item (queue 1 → 2); writes no file |
| `renderQueue.move {index, to}` / `renderQueue.duplicate {index}` / `renderQueue.remove {index}` | 1-based indexes: order swapped, a new item duplicated, item removed |
| `renderQueue.saveTemplate {kind: "renderSettings"\|"outputModule", name, item}`, `deleteTemplate`, `setTemplateDefault {kind, slot: "movie", name}`, `applyTemplate {index, renderSettings?, outputModule?}` | Saved/deleted/read back (`renderQueue.templates` lists a saved `TestRS` as `builtin:false`; saved in `render_templates`); default slot `defaults.renderSettings.Movie`; applied template settings show on the item |
| `renderQueue.setLog {index, log: errorsOnly\|plusSettings\|plusPerFrameInfo}`, `renderQueue.setNotify {notify}`, `renderQueue.setOverflowFolders {folders}` | Log level on the item; notify and overflow folders saved in `render_prefs` |

Most queue commands take an `items?: [id, …]` list (bulk move/remove/set settings/set output module/apply template/setRender/setLog) and `renderQueue.setOutput` a `folder?` for a folder per output; `renderQueue.render` documents `allowMissing` (default true; CLI and MCP default to false). What was verified for these additions is in `newer-commands.md`.

## Built-in templates and the Library

- `templates.list` returns 8 builtin templates (`lower-third`, `title-card`, `logo-reveal`, `kinetic-type`, …) with `thumbnails:true`. `templates.thumbnail {id}` → `{id, width:256, height:144, rgb:<hex>}`. `templates.create {id, projectPath}` writes a project (`{comp:1, template:"Lower Third", footage:[]}`, 145 KB) that opens normally.
- `templates.saveAs` / `templates.delete` refuse headless: `no settings store: user templates are unavailable` (user templates need the app's settings store).
- `library.list {}` → `{available:true, packages:[], folder:"<home>/.config/effectcraft/Plug-ins/Library"}`; `library.missing` → `{effects:[]}`; `library.loadInstalled` → `{loaded:[], errors:[]}`. `library.refresh {catalog:"file://…/index.json", wait:true}` validates a local index (the JSON needs a `"schema"` field; a missing file refuses `cannot read …: No such file or directory`) and returns `{packages:0}`. `library.preview/install/update/uninstall` download release assets and were **not run** (no downloads); they are recorded as refused, not proved.

## Essential Graphics (`essential.*`)

Fully scriptable headless on a comp. A control is added with `essential.addProperty`; it must be linked to a layer property with `essential.linkProperty` to appear as an override; `essential.set` changes a value **only on an imported template instance**.

| Step | Commands and read-back |
|---|---|
| Primary comp and name | `essential.setPrimary {comp}` → `editor.state.essential_primary` 0 → 1; `essential.setName {comp, name}` → saved `kind.essential.name` |
| Properties | `essential.addProperty {layer, path, name}` (e.g. `transform/position` as `Pos`) → `controls: [] → [122]`; `as: "font"` / `"scale"` changes the control type; `essential.canAdd {layer, path}` → `{ok:true, type:"slider"}` (reader) |
| Links and mirrors | `essential.linkProperty {control, layer, path}` → `{control, layer, prop}`; `unlinkProperty`; `essential.addMirror {control, name}` → `{control, of}` |
| Media, groups, comments | `essential.addMedia {layer: <footage layer>, name}` (needs a footage layer: `Media Replacement needs a footage layer`); `addGroup`, `addComment`, `rename`, `move {control, group}`, `remove` |
| List | `essential.list {comp}` → the control tree with ids, kinds, values |
| Export / import | `essential.exportTemplate {comp, path, name}` writes an `.ectemplate` (119 KB: 5 controls, 2 items); `essential.templateInfo {path}` reads it back; `essential.importTemplate {path, comp, addToComp:true}` returns `{comp, items:[…], layer}` — `layer` is the instance precomp layer to pass on |
| Instance values | `essential.instance {layer}` lists controls (`essential/egNNN` paths) with values; `essential.set {layer, control: id\|name, value \| item}` sets one (verified on an imported instance: Position `[60,60,0]`); `essential.pushToComp` pushes overrides into the source comp; `essential.revert` restores them; `essential.soloSupported {on:true}` |

Error recipe: `the layer is not a precomp with Essential Properties` — `essential.set` / `pushToComp` / `revert` work only on the layer returned by `essential.importTemplate … addToComp:true`, not on an ordinary precomp.

## Media Browser, storage, jobs

- `mediaBrowser.list {path}` → entries of a real folder plus places and actions (`actions: []` headless); `mediaBrowser.go {path}`; `mediaBrowser.addFavorite` / `removeFavorite {path}` persist in the session listing; `mediaBrowser.fileInfo {path}` → footage metadata (codec, duration, size); `mediaBrowser.import {paths, addToComp:true}` → imported items. `mediaBrowser.action {action:"openFolder"}` refuses `unknown Media Browser action \`openFolder\``. `list` also takes `collapseSequences?`.
- `storage.info` → `{available:false}` headless; `storage.persist` and `storage.clear` refuse `browser storage is only managed in the web app`.
- `jobs.list` → `{running:[], finished:[]}`; `jobs.wait` → `{finished:[]}`; `jobs.cancel {job: "render"}`: a render started with `renderQueue.render {wait:false}` showed in `jobs.list` as running; cancel returned `{cancelled:true}`, the saved queue item's status became `UserStopped` and no output file was written. With nothing running it returns `{cancelled:false}`.
