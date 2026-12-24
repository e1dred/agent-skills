# EffectCraft reference: camera, lights, 3D, tracking, roto, paint and puppet

Part of the effectcraft skill. The short front page is `../SKILL.md`. Per-id status in `command-catalogue.md`.

## Camera, light, material

| Task | Commands and verified results |
|---|---|
| Camera moves | `camera.orbit {yaw?, pitch?, …}` → position `[458.92,180,-787.85]`, poi `[320,180,0]` on a 640×360 comp with the camera at z −800 (the orbit radius is kept); `camera.pan {dx:50, dy:10}` → poi/position `[275,171,0]` / `[275,171,-800]`; `camera.dolly {amount:100}` → position z `-884 → -785`, poi z 100 |
| Orbit/pan/dolly modes | All three take `mode?`, `cursor?: [x, y]` (comp px), `point?: [x, y, z]` and return `pivot`. `camera.orbit` modes `aroundCameraPoi` (default; alias `aroundCameraTarget`), `aroundCursor`, `aroundScene`; `camera.pan` modes `underCursor`, `cameraPoi` (default); `camera.dolly` modes `towardsCursor`, `toCursor`, `toCameraPoi`. With `cursor:[100,80]` the cursor modes return `pivot:[122,90,0]` (the cursor point in comp space) and move about it; a mode without a cursor falls back to the POI; an unknown mode is refused (`unknown mode \`sideways\``); `point` only has an effect with a cursor mode |
| Camera from the view | `camera.fromView {comp}` needs a 3D view first (`switch to a 3D view first`): run `view.3d.front` (or another) in the same run |
| Focus | `camera.setFocusToLayer {camera, layer}` → `cameraOptions/focusDistance 888.89 → 800.0`; `camera.linkFocusToPoi {comp, camera}` and `camera.linkFocusToLayer {comp, camera, layer}` set an expression on focusDistance |
| Rigs | `camera.orbitNull {comp, layer}` creates a null at the camera POI; `camera.stereoRig {comp, configuration:"stereoPair"}` builds left/right comps, layers and a master (needs a 3D comp); `camera.fromModel {layers:[<model layer>]}` adds a camera from a glTF camera node (`the model has no cameras` on an OBJ cube) |
| Camera tracker | `effect.apply ec.perspective.cameratracker` then `camera.analyze {layer, wait:true}` → `frames:72, analyzed:true, averageError 0.1118`, 58 points; `camera.solveStatus`, `camera.points {layer, time}`, `camera.selectPoints {points:[2,3]}` (reads `selected:true`), `camera.createFromSolve {kind: camera\|solid\|null\|shadowCatcher, points}`, `camera.setGroundPlane {points, layer}`, `camera.deletePoints {points:[5], wait:true}` (58 → 57), `camera.create {layer}`, `camera.cancel` stops a running analysis (`{"stopped":true}`), `camera.exportBlender {path, layer, comp}` wrote a 206 KB Python script for 72 frames / 58 points |
| Light | `light.fromModel {layers}` adds a light from a glTF KHR_lights_punctual node (`the model has no lights` without one); `light.controlWithCamera {layers, camera, on:true}` → `{controlled:true, lights:[…]}`, saved light parent = camera and `auto_orient: Off`; `light.environmentBackground {layer}` → `{layer, light, source}`, needs `lightOptions/source` set on an Environment light first (`has no Source or set an Environment Layer`) |
| Material | `material.set {layers, metallic, roughness, emissive?}` (primitive: metallic/roughness/emissive; footage/solid/text/shape: metal) → `{set:2}`, saved `Cube metallic 0 → 80, roughness 50 → 20`; `material.reset {layers}`; `material.revealSource {layer}` → `{item}`, sets project selection; `material.duplicateAssign {layers:[source, target,…]}` takes the first layer as source (`{assigned:1}`) |

`layer.newCamera {preset:"35mm"}`, `layer.newLight {kind:"Point"}`, `layer.new3dPrimitive`, `layer.newPrimitive`, `layer.newModel` are in `layers-and-masks.md`. `camera.linkFocusToLayer` / `linkFocusToPoi` were verified by the focusDistance expression; the actual depth of field is an effect (`ec.blur.cameralens`, etc.).

## Motion tracking (`track.*`, `warp.*`)

Trackers are created on a footage layer; the read-back is `track.status {layer}` (tracker id, points, settings, trackers list).

| Task | Commands (verified) |
|---|---|
| Create | `track.new {layer, kind: "transform"\|"stabilize"}` → `{tracker:83, points:1, name:"Tracker 1"}` (track.status lists it and the layer gets a tracker group); `track.motion {layer}` → motion tracker; `track.stabilize {layer}` → stabilizer tracker; `track.property {layer, source}` → property tracker, source must have pixels (a null or solid gives `has no pixels to track`) |
| Configure | `track.select {layer, tracker}`, `track.setType {layer, kind: "stabilize"}`, `track.setTarget {layer, target: "Null"\|<layer id>}` (`settings.target 71`), `track.options {channel: "luminance", blur: 4}`, `track.setPoint {point: 1, center: [300,150]}` (center 160,90 → 300,150), `track.maskMethod {method: "position"}`, `track.status` |
| Run | `track.analyze {layer, direction: "forward", wait:true}` → `{frames:71, running:false, end:2.958}`; track point keys 0 → 72. `track.stop` stops a `wait:false` analysis (`{"stopped":true}`); `track.apply {layer, dimensions:"xy"}` → `{frames:72}` and saved Null layer position keys; `track.reset` (track point keys → 0); `track.delete` |
| Mask tracking | `track.mask {layer, mask: 1, method: "position", wait:true}` → `{frames:71, start:0, end:2.958}`; saved clip mask path keys are added. Needs a mask on the layer |
| Camera solve | `track.camera {layer, shotType: "fixed", wait:true}` — one-shot camera solve for a footage layer (status `analyzed:true`) |
| Warp Stabilizer | `track.warpStabilizer {layer, wait:true}` applies the Warp Stabilizer effect and analyzes (`{effect, frames:72}`; effect added, `warp.status analyzed:true`). Or `effect.apply` then `warp.analyze {layer, wait:true}` → `{effect, frames, status:{analyzed:true, autoScale:117.57, …}}`; `warp.status {layer}` → analyzed, warp matrix, features, inliers; `warp.cancel` stops a `wait:false` analysis (`{"stopped":true}`) |
| Face measurements | `track.extractFaceMeasurements {layer}` refuses `the layer has no Face Track Points` unless face tracking ran first |

Dialog ids: `track.editTargetDialog`, `track.optionsDialog` are frontend only.

## Roto Brush, object matte, face, content-aware fill

- **Roto Brush** (`roto.*`): `roto.stroke {layer, points, …}` auto-adds the Roto Brush effect and returns `{effect, strokes, span:[0,20], kind:'fg'}`; `roto.options {diameter, view, overlayOpacity}`, `roto.propagate {layer, direction:"forward", wait:true}` (status computed 0..20), `roto.span {start, end}`, `roto.freeze` / `roto.unfreeze`, `roto.clearStrokes {layer}` → `{removed:1, strokes:0}`, `roto.cancel` (stops a running propagation, `{"stopped":true}`), `roto.status {layer, frame, compute:true}` → `{area: 10491, centroid:[160.42,67.25], computed:[…]}` (read-ok). `roto.models` lists the built-in classical model plus SAM 2 entries with their folder and `active` flag. `roto.model.select`: `sam2.1-hiera-tiny` → `{active:"classical", model:"sam2.1-hiera-tiny"}` with `roto.models` showing it `selected:true` (active stays classical because the model is not installed; a bogus id is refused; the already-active `classical` returned `{model:"classical", active:null}`); `roto.model.install` refuses anything that is not the published file (`this is not the published MobileSAM file (size or SHA-256 differs)`); `roto.model.download` was not run (downloads weights); `roto.model.remove` on a built-in refuses `unknown model \`classical\` (see roto.models)`.
- **Object Matte** (`objectMatte.*`): `objectMatte.apply {layer, point, box, track:true}` auto-adds the effect (`{effect, span:[-30,30], track:true}`; `objectMatte.status` pending until propagated), `objectMatte.propagate {layer, direction, wait:true}`, `objectMatte.freeze` / `unfreeze` (status.frozen flips), `objectMatte.status`.
- **Face** (`face.*`): `face.models` lists classical + mediapipe-face; `face.model.select`: `mediapipe-face` → recorded, `face.models` shows `selected:true` (active classical, not installed), bogus id refused; the already-active `classical` call returned `{model:"classical", active:null}`; `face.model.install` hash-checks (`this is not the published MediaPipe Face Landmarker file (size or SHA-256 differs)`); `face.model.download` not run; `face.model.remove` on a built-in refuses `unknown model`.
- **Content-aware Fill** (`contentFill.*`): `contentFill.set {method: "object", range: "workArea"\|"entire", alphaExpansion, lightingCorrection}` (range is exactly those two values; echoed in `editor.state.content_fill`); `contentFill.generate {layer, method, range, wait:true}` needs a Subtract mask first (`the layer has no transparent area to fill`) and wrote 72 PNGs `fill_00000.png … fill_00071.png` at 320×180. Also `layer.newContentAwareFill {layer, method, wait:true}` (same mask requirement; wrote into `Fill/…`).

## Puppet, paint, liquify, motion sketch

| Family | Commands (verified) |
|---|---|
| Puppet (`puppet.*`) | `puppet.addPin {layer, kind: position\|advanced\|bend\|starch\|overlap, position}` → `{pin:232, mesh:226, rest:[320,180]}`; `puppet.movePin {pin, position}` (status pin `[320,180] → [350,180]`); `puppet.removePin {pin}` → `{removed:1}`; `puppet.setPin {pin, scale, rotation}` (accepted; advanced pins only for `amount`; `puppet.info` deformed vertices changed after `scale:90, rotation:5`); `puppet.mesh {mesh, density, expansion}` (`editor.state.puppet` density 50 → 8.0); `puppet.info {layer}`; `puppet.recordPin {pin, samples:[[t,x,y],…], start}` → `{keys:3, …}` (saved Mesh 1 position keys); `puppet.follow {leader, pins:[…], delay, amount}` → saved follower pin expression (`// Follow-Through: trails "Puppet Pin 1" by 0.1 s`); `puppet.recordOptions {speed, smoothing, showMesh}`. `puppet.selectPins` is **not proved** (the reply echoes `{pins:[…]}` only; `puppet.info` and `editor.state` expose no pin selection) |
| Paint (`paint.*`) | `paint.stroke {layer, points, diameter}` → `{effect:224, stroke:226}`, saved Paint effect with `Brush 1`; `paint.removeStroke {layer, stroke}` (Brush 1 removed from the saved effect); `paint.options {color:[r,g,b,a], diameter, hardness, …}` (read from `editor.state.paint`); `paint.brushPreset {preset:1}` → `{name:"Hard Round 3 px"}`, diameter becomes 3; `paint.presets`; `paint.setCloneSource {layer, point}` (`clonePoint [50,50]`, `cloneSource 4`) |
| Liquify (`liquify.*`) | `liquify.stroke {layer, tool: warp\|turbulence\|twirlClockwise\|twirlCounterClockwise\|pucker\|bloat\|shiftPixels\|reflection\|clone\|reconstruction\|freeze\|thaw, points, size?, pressure?, jitter?, cloneOffset?}` — points are in **effect space pixels**; needs a Liquify effect instance (`ec.distort.liquify`) on the layer; strokes count 1 → 2; `liquify.clear {layer, effect?}` resets the count (next stroke restarts at 1); `effect` also accepts `@uid` |
| Motion Sketch (`motion.sketch`) | `motion.sketch {layer, points:[[t,x,y], …], start}` → `{keys:8}`, saved position keys on the layer |

## Error → setup (this family)

| Error | Setup |
|---|---|
| `switch to a 3D view first` | `view.3d.front` (or another 3D view) in the same run before `camera.fromView` / `view.lookAtSelected` |
| `the model has no cameras` / `the model has no lights` | use a glTF with a camera node / `KHR_lights_punctual` light (an OBJ cube has neither) |
| `the environment light has no Source or set an Environment Layer` | set `lightOptions/source <layerId>` on the Environment light first |
| `the layer has no transparent area to fill` | add a Subtract mask before `contentFill.generate` / `layer.newContentAwareFill` |
| `the layer has no Face Track Points` | face tracking first |
| `has no pixels to track` | `track.property` source must be footage, not a null or solid |
| `this is not the published … file (size or SHA-256 differs)` | model install accepts only the official weights |
| `unknown model \`classical\` (see roto.models)` | built-in models cannot be removed |
| `select a layer first` (`view.lookAtSelected`) | pass `layers`, or select one |
| `no \`item\` (a footage item id)` / `no footage: pass \`item\`` | footages edits need numeric item ids |
