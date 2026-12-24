# EffectCraft reference: layers, masks, shapes, paths and text

Part of the effectcraft skill. The short front page is `../SKILL.md`. Which ids are proved or refused: `command-catalogue.md`.

## Creating layers

| Command | What it makes (read back from `comp.info` / saved project) |
|---|---|
| `layer.newText {text, name?, position?, size?, fill?, …}` | A Text layer. Accepts the text attribute list in **Text** below. A text layer's name follows its text until a `name` is given or it is renamed |
| `layer.newSolid {name, color, width, height}` | A Solid layer plus a solid footage item in a `Solids` folder |
| `layer.newNull {name?}` | A Null layer (parenting helper) |
| `layer.newShape {kind: "rect"\|"ellipse"\|"star"\|…, name?, size?, position?, fill?}` | A Shape layer with one shape item |
| `layer.newAdjustment {name?}` | An Adjustment layer (`switches.adjustment: true`) |
| `layer.addItem {item: <id\|name>, time?, duration?, …}` | A Footage layer from a project item |
| `layer.newLight {kind: "Point"\|…}` | A Light layer ("Light 1") |
| `layer.newCamera {preset: "35mm"}` | A Camera layer ("Camera 1") |
| `layer.newModel {path}` | A 3D model layer from .obj/.glb/.gltf/.fbx/.stl (a missing path gives the OS I/O error) |
| `layer.new3dPrimitive {kind: "cube", width, height, depth}` / `layer.newPrimitive {kind: "sphere", radius}` | 3D shape layers |
| `layer.create {op, layers}` | `shapesFromText` makes a Shape layer from a text layer's outlines; `masksFromText` needs a text layer; `editableText` refuses unless it is a Photoshop layer |

Ids advance by layer type: in a fresh project `layer.newSolid` returned layer 4 (footage item 3) and `layer.newText` returned 27. Read ids back; never hard-code them across projects.

`layer.setComment {layers, comment}` stores on the layer (`items.1.kind.layers.<name>.comment`); `comp.info` does not show it. `layer.settings {layer, name?, color?}` renames and sets the label color; `layer.rename {layer, name}`; `edit.label {layers, label}`.

## Layer properties and switches

- `layer.setTransform {layers, prop, value}` sets Position (vector), Scale, Rotation, Opacity, Anchor Point …; `prop` is the transform property id (`position`, `scale`, `rotation`, `opacity`, `anchor`). `layer.transform {layers, op: reset\|center\|fit\|fitWidth\|fitHeight\|flipH\|flipV}` (takes `offsetPosition` with `delta`, and `layer?`); measured results of each op on a 640×360 text layer: reset 100/0/100, center same, fit scale 227.6, fitWidth 227.6, fitHeight 759.9, flipH x −759.9, flipV y −759.9.
- `layer.quickSetAnchor {layers, point: "topLeft"\|…}` moves anchor and compensates position (`[0,0] → [-80,-80]`, position `[160,180] → [80,100]` on an 160×160 blob); `layer.centerAnchor` centers the anchor (`Blob` anchor stays `[0,0]` when the content is already centerd; text anchor `[0,0] → [0,-22.875]` with position y 180 → 157.125).
- Stacking: `layer.setBlendMode {layers, mode}` (e.g. `"Screen"`), `layer.setParent {layers, parent}`, `layer.setTrackMatte {layers, matte, kind: "luma"\|"alpha"}` (`comp.info trackMatte` → `{kind:"Luma Matte", layer:66}`), `layer.trackMatte {layers, op: "above"\|"below"}` (auto-mattes with the neighbor; `below` refuses on the bottom layer: `there is no layer below`).
- Switches: `layer.setSwitch {layers, switch, value}` (e.g. `guide`, `locked`, `solo`), `layer.quality {quality: "draft"\|"best"}`, `layer.sampling {sampling: "bicubic"\|"bilinear"}`, `layer.frameBlending {mode: "frameMix"\|…}`, `layer.hideOtherVideo` / `layer.showAllVideo` / `layer.unlockAll` (saved `switches.video` / `locked` change), `layer.autoOrient {layers, mode: "alongPath"\|"off"\|…}`, `layer.expressions {layers, enabled}` (returns `{expressions: n}`).
- 3D: `layer.environment {layers, on:true}` makes the layer 3D (`three_d`); `layer.castsShadows {layers, value:true}` refused on a 2D layer (`select a 3D layer`) and verified through `props materialOptions/castsShadows 0 → 1` after `layer.environment`. `layer.cameraSettings` (e.g. `preset:"50mm"` → `cameraOptions/zoom 888.9`) and `layer.lightSettings {intensity:75}` return null; read the values from `props`.
- Arrange: `layer.arrange {layers, to: "front"\|"back"\|"forward"\|"backward"}`; align `layer.align {layers, edge: "left"\|…}` and `layer.distribute {layers, mode: "vcenter"\|…}`; `layer.nudge {layers, x, y}`. All verified from `comp.info` order/index or returns `{moved:[…]}`.
- Selection: `layer.select {layers}`, `layer.selectNext {add?}`, `layer.selectPrevious {add?}`, `layer.extendSelectionNext`, `layer.extendSelectionPrevious`. Selection is per process and is not saved; most commands take `layers`/`layer` directly — prefer that.
- `layer.tree {layer, depth}` returns the property tree (needs a layer: `no \`layer\` given and no layer selected`); `layer.revealExpressionErrors {comp}` → `{errors:[]}`; `layer.channels {layer}` lists channels of a multi-layer EXR (needs one added as a layer).
- ui-only: `layer.openSource`, `layer.openLayer` answer `{"frontend": …}` / `{"frontend":"window.panel"}`; `layer.revealInFinder` / `layer.revealSource` return a file URL or `{item, items}` and change the project-panel selection (`editor.state.project_selection [] → [3]`) but no file manager runs.

## Layer timing

| Command | Verified behavior |
|---|---|
| `layer.timing {layers, op}` | `moveInToTime` / `moveOutToTime` use the **CTI** and shift the whole layer (at CTI 1 s: in 0–3 → 1–4); the `start`/`delta` parameters did nothing. `trimInToTime` / `trimOutToTime` trim to the CTI; `trimOutToTime` at CTI 2.0 set out to 2.0417 (one frame over) |
| `layer.moveInToStart`, `layer.moveOutToEnd`, `layer.moveEarlier`, `layer.moveLater`, `layer.moveEarlier10`, `layer.moveLater10` | Move to the comp start/end, or by one frame / ten frames |
| `layer.timeStretch {layers, percent}` | stretch 100 → 200, out 3 → 4.5417; `layer.stretchInToTime`, `layer.stretchOutToTime` stretch to the CTI (100 → 66.67 etc.); `layer.timeReverse` flips stretch to −200 |
| `layer.enableTimeRemap {layers, value:true}` | Needs a footage or comp layer (text refused); creates a `timeRemap` scalar with 2 keys `[0→0, 3→3]` |
| `layer.freezeFrame`, `layer.freezeOnLastFrame` | `freezeFrame` leaves one remap key at the CTI; `freezeOnLastFrame` moves the last remap key 3.0 → 2.9583 and sets its out interpolation to Hold; `prop.get` at 3.0 reads 2.9583 |
| `layer.slip {layers, delta}`, `layer.slipBack`, `layer.slipForward` | **Clamp** (`clamped:true`) unless both in and out are trimmed (`layer.timing trimInToTime`/`trimOutToTime` first); refuse text/solid/shape layers (`select a footage or precomp layer`); verified by rendered frames differing |
| `layer.sequence {layers, duration?}` | Staggers the listed layers in order (Title 0–3, Blob 3–6, BG 6–9 for 3 s layers); `duration` was ignored on 3 s layers |
| `layer.quickOffset {layers, delta}` | Each later layer moves cumulatively; needs 2+ layers |
| `layer.markersLock`, `layer.addMarker`, `layer.deleteAllMarkers`, `layer.updateMarkersFromSource` | Layer markers are saved under the layer. **A locked layer's `deleteAllMarkers` silently does nothing** (returns null, marker stays) — unlock with `layer.markersLock {value:false}` first. `updateMarkersFromSource` returns `{added:0}` on a source with no markers |
| `layer.replaceSource {layer, item}`, `layer.precompose {layers, name, mode: "move"\|…}`, `layer.unprecompose {layer}` | Replace swaps the source item; precompose makes a new comp (returned) and layer; unprecompose returns `{layers:[…], warnings:[]}` |
| `layer.autoTrace {layer}`, `layer.sceneEditDetection {layer, mode, wait?}` | `autoTrace` returns `{frames, masks}`; `sceneEditDetection` with `wait:true` returns `{cuts:[], layers:[…]}` and `jobs.list` shows the finished `sceneDetect` task |
| `layer.newContentAwareFill {layer, method, wait:true}`, `layer.alignVideoToData {layer, data}` | Content-aware fill needs a Subtract mask first (`the layer has no transparent area to fill: draw a mask (Subtract)`); `alignVideoToData` needs a CSV/JSON data footage passed as `data` (`no data footage: import a JSON/CSV/TSV file and pass \`data\``) and returns `{samples, shift, startTime}` |

## Masks

Masks are addressed by index, uid, `@uid` or name (`mask: 124` or `"Mask 1"`). Paths read as `masks/#1/path` or `masks/"Mask 1"/path` (`props --flat` prints `masks/mask/path`, which `prop.get` does not accept).

| Task | Commands (verified read-back) |
|---|---|
| Create | `layer.addMask {layer, shape: rect\|ellipse\|rounded\|polygon\|star, rect?, fitToLayer?, roundness?, mode?}` (takes `fitToLayer`; `layer.mask.shape` takes `bounds`/`keep`); `mask.new {layer, vertices, closed?}`; `layer.mask.shape {layer, mask, rect\|bounds, shape: rect\|ellipse\|keep}` (an ellipse became a 4-vertex diamond: `[[100,50],[150,100],[100,150],[50,100]]`) |
| Edit a mask | `layer.setMask {layer, mask, mode?, inverted?}`; `layer.mask.set {field: feather\|opacity\|expansion, value}`; `layer.mask.reset`; `layer.mask.mode {mode}`; `layer.mask.invert {value}`; `layer.mask.lock {value}`; `layer.mask.lockOthers`; `layer.mask.unlockAll {layers}`; `layer.mask.motionBlur {mode: "on"\|"off"}`; `layer.mask.featherFalloff {mode: "linear"\|"smooth"}`; `layer.mask.hideLocked`; `layer.mask.selectNext` / `layer.mask.selectPrevious`; `layer.mask.remove`; `layer.mask.removeAll {layers}` |
| Vertices | `mask.addVertex {layer, mask, point, index}` (returns index), `mask.setVertex {index, point}`, `mask.insertVertex {segment, t}`, `mask.deleteVertices`, `mask.moveVertices {delta}`, `mask.convertVertex {index, smooth}`, `mask.setClosed {closed}`, `mask.selectVertices {vertices:[{layer,mask,index}]}` — **vertex selection lives only in the process**: select and move/delete in one `run` (alone `moveVertices` refuses `select mask vertices first`) |
| Feathers | `mask.featherPoint.add {segment, t, radius}` → `{index}`; `mask.featherPoint.list`; `mask.featherPoint.set {index, radius}`; `mask.featherPoint.remove {index}` → `{remaining}` |
| Animate | `mask.interpolate {layer, mask, times, keyframeRate}` made 23 keys (mask path keys 2 → 25); `mask.interpolationOptions {keyframeRate}` (null = auto) |
| Roundness | `mask.setRoundness {layer, mask, roundness}` only on a closed rectangle (`the path is not a closed rectangle or rounded rectangle`) |

## Shape layers and paths

- `layer.addShapeItem {layer, kind, group?, paint?}` creates an item in a Shape layer's contents and returns `{uid, path}`: `group|rect|ellipse|star|polygon|path|fill|stroke|gfill|gstroke|trim|repeater|round|offset|pucker|twist|zigzag|wiggle|wiggler|merge|frontColor|bevelColor|sideColor|backColor`. `shape.newPath {layer, vertices, closed, fill}` makes a group + path; `shape.newShape {layer, kind, size, position}` makes a group.
- `shape.fillStroke {layers, fillType: "solid"\|"linear"\|"radial", fill?, stroke?, strokeWidth?}` — a gradient `fillType` turns the fill into a Gradient Fill that needs stops and returns `fill: null`; still verify from `props`. `shape.dashes.add / remove {layer, prop}`, `shape.stroke.taper {layer, prop, startLength, endLength, startWidth, endWidth}`, `shape.stroke.wave {layer, prop, amount, cycles}`, `shape.toolOptions` (defaults for new shapes).
- Path commands act on a **selected path** (`prop.select {layer, path:"masks/#1/path"}` or a contents path, in the same run):
  - `path.toggleClosed` (no params; a vertex selection is not enough), `path.rotoBezier {value}`, `path.convertToBezier {layer, mask}` (mask `roto_bezier` true → false), `path.freeTransform {layer, mask, scale?, rotation?, offset?}` (returns `{vertices:4}`; `{vertices:0}` with nothing selected), `path.setFirstVertex` (needs a selected vertex on a closed path; open paths refuse: `open paths always start at their first vertex`), `path.groupShapes` / `path.ungroupShapes` (need shape items selected: `select shape items (Contents …) in the timeline`; two property selections alone were not enough).
- `paths.pointsFollowNulls {layer, path}`, `paths.nullsFollowPoints {layer, path}`, `paths.tracePath {layer, path}` each create Null layers at the vertices and return their ids (`tracePath` names the null `Trace Blob: Mask 1`).

## Layer styles (nine styles)

`layer.style.list {layer}` lists the nine styles and whether each is on: `dropShadow`, `innerShadow`, `outerGlow`, `innerGlow`, `bevelEmboss`, `satin`, `colorOverlay`, `gradientOverlay`, `stroke`. Each has a command of that name (`layer.style.dropShadow {layers}`, `layer.style.stroke`, …) returning the style uid; also `layer.style.add {style}`, `layer.style.remove {layer, style}`, `layer.style.toggle {layer, style, value}`, `layer.style.removeAll`, `layer.style.showAll`, `layer.style.globalLight {comp, angle?, altitude?}` (read `{angle:120, altitude:30}`, set `{angle:135, altitude:45}`), and `layer.style.convertToEditable` (refuses without rasterized Photoshop layer styles: `no Photoshop layer styles to convert`). `layer.style.options` is frontend only.

## Text

- **Content and attributes:** `layer.setText {layer, text?, font?, style?, size?, fill?, stroke?, applyFill?, applyStroke?, strokeWidth?, tracking?, leading?, baselineShift?, hScale?, vScale?, tsume?, fauxBold?, …}` (its parameter doc lists the full OpenType set and takes `layers?` / `selected?` to act on all selected unlocked text layers; `range? [start,end]` limits to characters). `prop.get text/sourceText` is the read-back; size/fill/tracking are accepted but do not show in `--flat`. `layer.newText` accepts the same attribute list (not a `layer` key).
- **Edit session:** `text.edit {layer}` opens an editor session returning `{layer, anchor, caret, end, start}`; then in the **same run** `text.setSelection {start, end}` (the documented `{select:"all"}` is **rejected**: `unknown parameter(s) \`select\`; accepted: layer, start, end (doc: {layer?, start, end?} | {anchor, caret} | {select: "all"} (character indices))`), `text.insert {text}`, `text.delete`, `text.deleteSurrounding {before, after}`, `text.moveCaret {to: "wordLeft"\|"end"\|…}`, `text.endEdit` (after it `text.moveCaret` refuses `not available right now: not editing text`).
- **Read:** `text.presets` (animator presets such as Typewriter), `text.animatorProperties` (anchor, position, scale, skew, rotation, opacity, …), `text.fonts {query}` (returns `count`, `families[{family, styles, origin}]`; "Inter" was found as a bundled font; other families depend on the fonts on the machine — "DejaVu" returned 4 families on the 0.27.0 Flatpak test system), `text.fontFeatures {layer}`, `text.animatorFontAxes {layer}`.
- **Animators and selectors:** `layer.addTextAnimator {layer, properties:["opacity","position"]}`, `layer.addTextSelector {layer, animator, kind:"range"\|"wiggly"}`, `layer.addTextAnimatorProperty {layer, animator, property:"scale"}`, `layer.enablePerChar3D {layer, enabled}`, `layer.applyTextPreset {layer, preset:"typewriter"}`, `text.addSelector {layer, animator, kind:"wiggly"}`, `text.removeAllAnimators {layers}` — all verified from the property tree.

## Error → setup (this family)

| Error | Setup |
|---|---|
| `select a layer first`, `select layers or properties first` | `layer.select` or `prop.select` in the same run, or pass `layers`/`layer` |
| `select mask vertices first`, `select keyframes first` | `mask.selectVertices` / `keys.select` in the same run |
| `select shape items (Contents …) in the timeline` | `prop.select {layer, prop: <shape uid>}` first |
| `the path is not a closed rectangle or rounded rectangle` | `mask.setRoundness` only on a closed rect |
| `open paths always start at their first vertex` | close the path before `path.setFirstVertex` |
| `select a footage or precomp layer` | `layer.slip*` needs footage/precomp, not text, solid or shape |
| `the layer has no transparent area to fill: draw a mask (Subtract)` | add a Subtract mask before `layer.newContentAwareFill` / `contentFill.generate` |
| `select at least 3 keyframes of a property` | `keys.smooth` needs 3+ keys |
| `no \`layer\` given and no layer selected` | pass `layer` to `layer.tree` |
| `the layer has no Face Track Points` | face tracking first (`track.extractFaceMeasurements`) |
