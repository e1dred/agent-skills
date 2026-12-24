# EffectCraft reference: properties, keyframes, animation presets and expressions

Part of the effectcraft skill. The short front page is `../SKILL.md`. Which ids are proved: `command-catalogue.md`.

## Properties (`prop.*`)

Property paths are the tree `props <comp> <layer> --flat` prints: `transform/position`, `transform/scale`, `transform/rotation`, `transform/opacity`, `transform/anchor`, `text/sourceText`, `effects/#1/blurriness`, `masks/#1/path`, `contents/…`. Effect parameters are `effects/#n/<param>` (nested ids keep their slashes, e.g. `effects/#1/stabilization/result`); masks are `masks/#n/path` or `masks/"Mask 1"/path`.

| Command | Verified behavior |
|---|---|
| `prop.get {layer, path, time?}` | Returns `{value, animated, keys[], expression, type, name, match, uid, layer, time}`. `match` is the parameter id. With `time` it evaluates interpolation. **`value` is the stored value** — `expression` is returned beside it and does not replace it |
| `prop.set {layer, path, value, time?, merge?}` | Sets the value; returns it. **With `time` on an already animated property it inserts a key** (position keys 2 → 3 at 0.75). On a property that is not animated it only sets the static value (`prop.set {path:"transform/opacity", time:0, value:100}` left `animated:false`, `keys:[]`). Takes `selected?`, `offset?`, `editAllSelected?`, `proportional?`, `dims?`, `follow?`, `factor?`, `addend?` |
| `prop.toggleAnimation {layer, path}` | Turns animation on/off; on → one key exists |
| `prop.addKey {layer, path, time, value}` | Adds a key at a layer time (returns the key index; takes `snapToFrame?`, default true). On a non-animated property it makes it animated with that key (opacity key at 0, then `prop.set {time:0.5, value:100}` gave a 50.0 read-back at 0.25 s) |
| `prop.toggleKey {layer, path}` | Removes the single key at the CTI |
| `prop.reset {layer, path}` | Clears expression and value to the default at the CTI |
| `prop.setExpression {layer, path, expression}`, `prop.convertExpressionToKeyframes {layer, path}` | Stores the expression text (read back in `prop.get.expression`); converting wrote 72 keys |
| `prop.pickWhip {layer, path, target:{layer, path}}` | Stores `thisComp.layer("Blob").transform.rotation` and returns it |
| `prop.select {layer, path}`, `prop.deselect` | Selection only: `editor.state.selected_props [] → [[27,48]]`; needs to be chained with the next command in one run |
| `prop.separateDimensions {layer, value:true}` | Splits `transform/position` into `positionX`/`positionY`, carrying keys |
| `prop.renameGroup`, `prop.setGroupEnabled`, `prop.duplicateGroup`, `prop.removeGroup`, `prop.moveGroup` | Work on effect groups (or masks/shape items/animators); `Transform` is fixed: `prop.moveGroup` on it refuses `` `Transform` is a fixed group (only effects, masks, shape items and animators) ``; `duplicateGroup` returns `{prop}` |
| `prop.editGradient` | frontend only (`{"frontend":"prop.editGradient"}`); needs a gradient contents path |

- Every `exec` is a new process: property selection (`prop.select`, `keys.select`) is not saved and does not survive between commands. Chain select → act in one `run --commands`, or use commands that take `layer`/`path`/`time` directly (`prop.set`, `prop.addKey`, `keys.set`, `keys.setEase`, `keys.setSpatialTangents`).
- `props --flat` is the fastest way to learn the exact path, type and uid of a parameter before calling `prop.set` or `effect.editDropdown` (which takes a parameter **uid**, not a path).

## Keyframes (`keys.*`)

| Command | Verified behavior |
|---|---|
| `keys.select {keys:[{layer, prop: uid\|path, time}], add?, toggle?, selectProperties?}` | Returns the count selected (also accepts `index?` (0-based stored key) and `comp?`) |
| `keys.selectAll {layers?, visible?}` | Selects every key of the project (or of `layers` / `visible: [{layer, prop}]`). Returned 4 and `keys.info` listed the 4 keys (Title position ×2, Blob opacity ×2); `layers:["Title"]` → 2. On a project with no keys in reach it returns 0 and `keys.info` stays `[]`; `keys.select` is the reliable route |
| `keys.selectEqual`, `keys.selectPrevious`, `keys.selectFollowing`, `keys.deselectAll` | Work on the current key selection (equal keys: 1; previous/following: 3 = the key and two neighbors); `keys.deselectAll` → `keys.info []` |
| `keys.info` | Lists all keys with `{layer, prop, path, compTime, layerTime, value, in, out, temporal, spatial, inEase, outEase, …}` — the read-back for most key commands |
| `keys.move {delta}`, `keys.nudge {frames}`, `keys.nudgeForward`, `keys.nudgeBackward`, `keys.nudgeForward10`, `keys.nudgeBackward10` | Move selected keys by seconds or frames (nudgeForward +1 frame, nudgeForward10 +10) |
| `keys.delete` | Deletes the selected keys (last key of a property leaves it unanimated) |
| `keys.set {layer, path, time, newTime?, value?}` | Moves a key and/or changes its value directly by time — no selection needed |
| `keys.setEase {layer, path, time, side: in\|out, speed, influence}` | Sets ease on one key side (Linear → Bezier); selection alone is not enough |
| `keys.setSpatialTangents {layer, path, time, in, out}` | Sets spatial in/out tangents |
| `keys.easyEase`, `keys.easyEaseIn`, `keys.easyEaseOut`, `keys.toggleHold`, `keys.interpolation {interpolation}`, `keys.velocity {inSpeed, inInfluence, outSpeed, outInfluence}` | All act on the selected keys: in/out Linear → Bezier or Hold as asked; `keys.velocity` turned Linear into Bezier with 80 % influence. `keys.interpolation` also takes `continuousBezier`, `autoBezier`, `spatial`, `roving` |
| `keys.copy`, `keys.paste {layers, path, time}` | Copy and paste share the process clipboard: paste keeps relative spacing (keys at 0 and 2 pasted at 2.5 → 2.5 and 4.0) |
| `keys.wiggle {apply: temporal\|spatial, noise: smooth, dimensions, frequency, magnitude}` | Took 3 selected position keys to 9 |
| `keys.smooth {tolerance}` | 7 keys → 3 with 4 selected; refuses with fewer than 3: `select at least 3 keyframes of a property` |
| `keys.timeReverse`, `keys.transform {timeScale, timeAnchor}`, `keys.exponentialScale`, `keys.quickOffset {delta}` | Reverse/scale key timing; `exponentialScale` gives two selected Scale keys nonzero speeds; `quickOffset` offsets selected keys per layer (`[{Title,0},{Blob,0.5}]`) |
| `keys.setLabel {label}`, `keys.selectLabelGroup {scope}` | Key labels (color names); `selectLabelGroup` selects matching keys |
| `keys.setMuted {muted}`, `keys.toggleTransform {layers, prop}` | Mute state is not shown by `prop.get`; `toggleTransform` turns a transform property's animation on with one key |
| `keys.audioToKeyframes {comp}`, `keys.rpfCameraImport {path, comp}` | Creates an Audio Amplitude null (72 frames on a 3 s comp; silent audio gave `peak:0.0`); imports camera keyframes from a JSON list whose entries need `frame` **and** `position:[x,y,z]` (plain x/y/z keys refused) |

`keys.delete`, `keys.interpolation`, `keys.velocity` and `keys.select` accept a `keys?: [{layer, prop, time | index}]` list, so keys can be addressed without a selection; see `newer-commands.md`.

## Animation presets (`anim.*`)

- `anim.savePreset {path, name}` (a property selected) writes a real `.ecpreset` (`{properties:1, effects:0, textAnimators:0}`, 36 KB) — verified by the file existing.
- `anim.applyPreset {path, layers}` and `anim.applyBuiltinPreset {preset, layers}` apply it (`fadeIn` on Title added 2 opacity keys). `anim.applyRecentPreset {path}` works; the **index** form refuses (`no recent preset #0`) because the recent list is per process. `anim.clearRecentPresets` refuses `not available right now: no recent animation presets`.
- `anim.addKeyframe` adds a key at the CTI to a property selected in the same run (`{keys:1}`); `anim.reveal {kind:"keyframes"}` returns `{props:[…]}` for animated properties.
- `anim.builtinPresets` lists presets by category (category `Text` returned `[]`); `anim.browsePresets` is frontend only.

## Expressions (`expr.*`)

- `expr.errors {comp, time?}` → `{count, errors:[{layer, layerName, message, path}]}`. A typo gave `count:1`, message `ReferenceError: thisIsNotDefined is not defined`. Clean comp: `{count:0}`. This is the way to check an expression: `prop.get` returns the stored value and the expression text, not the evaluated result.
- `expr.languageMenu` returns the snippet list (categories with label + text).
- `prop.setExpression` stores the text; `prop.reset` clears it; `prop.convertExpressionToKeyframes` bakes it into keys (72 keys on a 3 s 24 fps comp).
- Layer-level `layer.expressions {layers, enabled}` returns a count of enabled expressions, not a list.
