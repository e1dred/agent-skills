# EffectCraft reference: project, media, composition, edit and time

Part of the effectcraft skill. The short front page is `../SKILL.md`. Per-id status: `command-catalogue.md`.

## Project (file, project)

`file.newProject` → `comp.new {name,width,height,frameRate,duration}` gives comp id 1; the next layer ids advance by type (a Solid got id 4, a Text got id 27).

| Task | Commands |
|---|---|
| New, open, demo | `file.newProject`, `file.open {path}`, `file.openDemoProject`, `file.openRecent` (defaults to the most recent project), `file.recoveryInfo`, `file.autoSave` |
| Save | `file.save`, `file.saveAs {path}`, `file.saveCopy {path}`, `file.incrementAndSave` (`"<name> 2.ecproj"`), `file.saveCopyAsXml`, `file.revert` (reloads the saved file) |
| Close / quit | `file.close {comp}` closes a comp; `file.closeProject` ends the in-memory project — a later `file.save` then refuses `no path: use file.saveAs {path}` |
| Project settings | `file.projectSettings {bitDepth, colorEngine, workingSpace}` → saved `bit_depth`, `color_engine`, `working_space`. With `colorEngine:"ocio"` the working space must be `acescg` or `aces2065` (`the OCIO built-in config's working spaces are acescg and aces2065`); `file.cycleBitDepth` cycles 8 → 16 → 32 bpc |
| Project items | `project.summary`, `project.rename {item,name}`, `project.move {items, folder}`, `project.setLabel {items,label}`, `project.setComment {items,comment}` (stored; read it with `item.metadata`), `project.setProjectComment {comment}`, `project.duplicate`, `project.newFolder {name}`, `project.delete {items}` (a folder deletes with its contents), `project.usage`, `project.usedIn`, `project.select {items}` |
| Item data | `item.metadata {item}` → item fields plus `project` totals; `project.summary` does not show comments |

- `project.deleteWithoutConfirmation` is a frontend request (`{"frontend": …}`).
- `project.select {items:["Main"]}` is needed in the same run by commands that act on the Project panel selection: `file.reduceProject` refuses alone (`select compositions in the Project panel`), `footage.relink`, `footage.overlayEdit`, `footage.rippleInsertEdit` need the item **id** (`missing \`item\` (a footage item id)` and `no footage: pass \`item\`` when a name was given).
- `file.openDemoProject` loads the built-in demo (a "Lower Third" 1920×1080 29.97 comp plus a Background solid and more): `project.summary` showed activeComp 517. A demo has no path, so `--save` refuses `no path: use file.saveAs`.

## Import, footage and proxies

| Task | Commands |
|---|---|
| Import files | `file.import {paths}`, `file.importMultiple {paths}` (also csv/obj data items), `file.importSolid {name,color,width,height}`, `file.importPlaceholder {name,width,height,frameRate,duration}` |
| Footage panel | `footage.open {item}` then, **in the same run**, `footage.info`, `footage.setTime`, `footage.setIn`, `footage.setOut`, `footage.clearInOut` (the panel is per-process; `footage.info` without an open item returns null) |
| Relink and check | `footage.check {wait:true}`, `footage.relink {item: <id>, path}`, `file.findMissing {what:"footage"}`, `file.relinkFootage {folder, dryRun}` (starts a background job), `file.reloadFootage`, `file.revealInFinder` (in a run with the item selected) |
| Interpret | `file.interpretFootage {frameRate, alpha: straight\|premultiplied\|ignore…}` in a run with the item selected (`select footage` without); `file.applyInterpretation`, `file.rememberInterpretation`, `file.interpretProxy` |
| Replace | `file.replaceFootage {path}`, `file.replaceWithSolid`, `file.replaceWithPlaceholder`, `file.replaceWithLayeredComp`, `file.replaceWithPrecomp` (run with the target selected) |
| Proxies | `file.setProxy {path}` (needs an existing file), `file.useProxy {on}`, `file.setProxyNone`, `file.createProxy {comp, path, kind:"still", resolution}` |
| Timeline edit from footage | `footage.overlayEdit {item:<id>, comp, in, out, at}`, `footage.rippleInsertEdit {item:<id>, comp, in, out, at}` (uses the CTI as well; past the comp end it refuses `the current time is past the end of the composition`) |
| Exchange | `file.exportLottie` / `file.importLottie`, `file.exportAep` / `file.importAep`, `file.exportTimeline` / `file.importTimeline` (xml, fcpxml, otio, edl, aaf, omf), `file.importProject` (merges into a folder named after the file), `file.timelineFormats` |
| Housekeeping | `file.collectFiles {folder}`, `file.consolidateFootage`, `file.removeUnusedFootage`, `file.reduceProject`, `file.checkOutput {path}` (warns when a path is this project's footage, which is never overwritten), `file.watchFolder {folder}` / `file.watchFolder.poll` (stop with `{stop:true}`), `file.runScript`, `file.runStartupScripts`, `file.runShutdownScripts`, `file.scripts.list` |
| Scripts install | `file.installScript`, `file.installScriptUIPanel`, `file.uninstallScript` refuse headless: `this session has no settings folder to install scripts into` |

Facts and traps:

- `file.import`: `importAs?: footage|composition|compositionLayerSizes` applies to Photoshop, **PhotoCraft**, PDF, Illustrator and EPS files; `layer?`, `page?`, `sequence?`, `alphabetical?`, `preserveSequenceRuns?`, `frameRate?`, `addToComp?`, `newComp?`, `background?`. A PSD imported as `composition` became comp + `frame Layers` folder; a **.pcraft** imported as `composition` became comp + `layered Layers` folder with the warning `Layered PhotoCraft import uses saved pixels. Some masks, effects and profiles are unsupported; use Footage for the saved appearance.` The same .pcraft opened as `footage` is the flat saved picture.
- **Layered formats stay flat unless asked:** `file.import` of a PSD makes one Image item; `file.replaceWithLayeredComp` turns it into a comp plus a `… Layers` folder.
- **`file.createProxy`** returns `{comp,item,kind:still,output}` and queues a render_queue item (Queued, PNG Sequence with Alpha, to the proxy path) — the proxy file exists only after the queue renders; save the project to see the queue entry.
- **Content-aware Fill path trap:** `layer.newContentAwareFill` writes its PNGs under the project folder (`Fill/…`), but the footage item records a path with one extra folder level in front of it (relative to the project folder), so `footage.missing` can list them until `footage.check` relinks. Check the real path before reporting a fill missing.
- `file.executeFile` needs the pref: `scripts can't execute files unless Settings ▸ Scripting & Expressions ▸ Allow Scripts to Write Files and Access Network is on`. `file.runScript` runs the same .jsx (or a .json steps file) without it: `{ok:true, output, result}`.
- `file.importVanishingPoint` always refuses: `Vanishing Point Exchange (.vpe) files can't be imported: the format has no public specification, and EffectCraft only implements documented formats`.
- `file.importRecent` / `file.clearRecentFootage` refuse when there is no recent footage (`no recent footage` headless).
- `file.exportAep` refuses without `allowLosses:true` (`exporting would lose footage items: 9, project settings: 3`); `dryRun:true` returns the report only. AEP export wrote 149 KB and re-imported as 5 comps. `file.exportTimeline` with `otio` warned that the text layer was left out; the XML export kept all 3 clips. Read the reply's warnings before trusting an interchange file.
- `file.newCompFromSelection {single:true, dimensionsFrom}` needs footage selected in the same run. `file.newFromTemplate` is frontend only.

## Compositions (comp)

| Task | Commands |
|---|---|
| Create / open | `comp.new {name,width,height,frameRate,duration}`, `comp.open {comp}`, `comp.close {comp}` (keeps the item), `comp.info`, `comp.revealInProject`, `comp.openInEssentialGraphics`, `comp.activateRecent` (not proved) |
| Settings | `comp.settings {width?,height?,frameRate?,duration?,background?}` (returns only size/fps/duration, not background), `comp.scale {factor}`, `comp.renderer {renderer:"classic3D"\|"advanced3D"}` (returns `advanced3d`; saved field `Classic3D`/`Advanced3D`), `comp.setSwitch {switch, value}` |
| Time range | `comp.workArea {start,end}`, `comp.trimToWorkArea`, `comp.workAreaToSelection {layers}`, `comp.setPosterTime` (uses the CTI, no params), `comp.responsiveTime {op}` (returns `{start,end}` only) |
| Markers | `comp.addMarker {time, comment, …}`, `comp.deleteAllMarkers`, `markers.list`, `markers.set`, `markers.delete`, `markers.convert`, `markers.nested` |
| Frames and presets | `comp.saveFrameAs {path, time, scale}` (PNG), `comp.saveFrameAsPsd` (3 layers at 1 s), `comp.saveFrameAsExr` (per-layer channels R,G,B,A,`<Layer>.R…`), `comp.copyFrame` (goes to a separate clipboard, not `edit.paste`), `comp.savePreset {name,width,height,pixelAspect,frameRate}` (per-process only: `comp.presets` lists it in the same run, not saved), `comp.deletePreset`, `comp.cropToLayerBounds {layers}`, `comp.cropToRegionOfInterest` (needs a viewer ROI; refused headless) |
| VR | `comp.vr.createEnvironment {comp,size}`, `comp.vr.environments`, `comp.vr.setView {comp,orientation}`, `comp.vr.extractCubemap {comp,faceSize}` |

- `comp.info` is the read-back for nearly every comp command; `items.<id>.kind` in the saved file is the durable check.
- `comp.flowchart`, `comp.miniFlowchart` are frontend (`{"frontend": …}`).
- A project can hold several open comps (`openComps`): `file.open` / opening a project may leave a **different comp active than the one you expect** — call `comp.open {comp:"Main"}` in the same run before naming its layers; otherwise a layer name fails with `no layer "Title"`. Watch for this on copied projects whose active comp is not the one named.
- `comp.activateRecent` returns null even with a comp; there is no readable recent-comp list headless.
- Markers live on the comp (`kind.markers: [{time in ticks, comment}]`) and on layers (`layer.addMarker`). `markers.set` for a new marker needs **`new:true`**: without it the refusal is `give the marker \`index\` (0-based) or \`at\``. `markers.list` returns `{index, time, comment, chapter, label, url, duration, cuePoint}`; `markers.convert {layer, index}` moves a layer marker to the comp (and `toLayer?` the other way); `markers.nested {layer}` reads a marker on the precomp's own comp (add it there first).

## Layers: moving, copying, clipping time

Layer creation, transform and switches are in `layers-and-masks.md`. This section covers clipboard, split, work area and undo.

| Task | Commands (all in ONE run when a clipboard, selection or undo step is involved) |
|---|---|
| Undo / redo | `edit.undo {steps?, expect?}`, `edit.redo {steps?, expect?}` (return how many were undone/redone and refuse when `expect` is not the current state id), `edit.history.list`, `edit.history.goto {index\|id\|steps}` (takes `expect`), `edit.history {steps}`, `edit.purgeUndo` |
| Copy / cut / paste | `edit.copy {layers}`, `edit.cut {layers}`, `edit.paste`, `edit.duplicate {layers}`, `edit.clear {layers, path?}`, `edit.copyWithPropertyLinks`, `edit.copyWithRelativePropertyLinks`, `edit.copyExpressionOnly`, `edit.pasteSvg {svg, name}`, `edit.pasteReversedKeyframes {layers, path, time}` |
| Text clipboard | `edit.pasteTextMatchFormatting {text}` (after copying text from an edit session), `edit.pasteTextFormattingOnly` (not proved: refuses `copy some text first`; formatting is not readable back) |
| Split and trim | `edit.splitLayer {layers}` (splits at the CTI; at t=0 returns `[]`), `edit.liftWorkArea {layers}` (gap kept), `edit.extractWorkArea {layers}` (gap closed) |
| Select and label | `edit.selectAll`, `edit.deselectAll`, `edit.label {layers,label}`, `edit.selectLabelGroup` (select layers first) |
| Purge | `edit.purge {what: all\|memoryAndDisk\|memory\|disk\|3d\|image\|snapshot\|wait?}` |

- Copy/cut/paste carry layers in the given order; a copied layer pasted without a new name becomes `"<name> 2"`. `copyWithPropertyLinks` writes expressions like `comp("Main").layer("Blob").transform("Position")`; the relative form writes `thisComp.layer("Blob")…`.
- `edit.undo` and `edit.redo` act on the process-local undo line: an edit and its undo must be in one `run`. `edit.history.goto {index:1}` jumps to a state id from `edit.history.list`.
- `edit.editOriginal` needs a footage item or layer selected; `edit.selectLabelGroup` needs a selection.
- `edit.purgeUndo` leaves `edit.undo` refusing `not available right now: nothing to undo`.

## Time and the playhead

All of these move or read the CTI and return the resulting time (seconds) in one way or another; every one was verified from the reply or `info.project.time`.

- **Absolute / step:** `time.set {time}` → `{display:"0:00:01:00", frame:24, time:1.0}`; `time.step {frames}` (negative steps back); `time.start` (0); `time.end` (last frame: 2.9583 on a 3 s 24 fps comp, not 3.0); `time.workAreaStart`, `time.workAreaEnd` (last frame inside the work area).
- **Relative:** `time.nextFrame`, `time.previousFrame`, `time.forward10`, `time.back10`.
- **To edges and keys:** `time.go {to: nextInOut\|prevInOut\|layerIn\|layerOut\|nextKey\|prevKey\|start\|end\|workStart\|workEnd}` (all ten targets tried in one run); `time.layerIn` / `time.layerOut` need a layer selected in the same run; `time.nextInOut` / `time.previousInOut` use every layer's In/Out; `time.nextKey` / `time.previousKey` jump between the selected layer's keys.
- 24 fps: one frame is 0.04167 s. The CTI snaps to frames.

## Error → setup (this family)

| Error text | Setup |
|---|---|
| `select a layer first`, `select footage`, `select footage in the Project panel`, `select compositions in the Project panel` | `layer.select`, `project.select {items:[…]}` in the same run |
| `no layer "Title"` | the active comp is not the one holding it: `comp.open {comp:"Main"}` in the same run, or address by id |
| `not available right now: no composition is open` | `comp.open {comp}` in the same run |
| `open footage in the Footage panel first` | `footage.open {item}` in the same run |
| `give the marker \`index\` (0-based) or \`at\`` | pass `new:true` to `markers.set` (or `comp.addMarker`) |
| `no effect applied yet`, `no effects on the clipboard`, `nothing to undo`, `no recent …` | a per-process pointer is empty: do the producer and the consumer in one run |
| `no path: use file.saveAs {path}` | the project was never saved (or `file.closeProject` ran): save with `file.saveAs` |
| `the current time is past the end of the composition` | `time.set` inside the comp before `footage.rippleInsertEdit` |
| `exporting would lose …: pass allowLosses` | `{allowLosses:true}` or `{dryRun:true}` |
| `the OCIO built-in config's working spaces are acescg and aces2065` | use one of those working spaces with `colorEngine:"ocio"` |
| `scripts can't execute files unless … Allow Scripts … is on` | use `file.runScript`, or turn the pref on |
