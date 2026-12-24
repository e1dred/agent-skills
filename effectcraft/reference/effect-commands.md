# EffectCraft reference: effect commands

Part of the effectcraft skill. The short front page is `../SKILL.md`. What the 308 effects themselves do, and which were proved: `effects.md`. Per-id status in `command-catalogue.md`.

## Listing and applying

- `effect.list {}` returns all **308** effects with id, name, category, `float`/`gpu`, and every parameter (`id, name, type, default, options[{label, value}], min, max, sliderMin, sliderMax, decimals`). Enum option values are zero-based. `effect.apply` takes the effect **id** (`ec.blur.gaussian`) or its name (`"Gaussian Blur"`).
- `effect.apply {effect, layers?}` → `{effect: "ec.blur.gaussian", effects: [<uid>], paths: ["effects/#1"]}`. **It accepts only these two keys**: anything else is rejected (`unknown parameter(s) … accepted: effect, layers`). Without `layers` it uses the selected layers (`select a layer first`). It works on text, solid, shape and footage layers.
- **Set a parameter afterwards** with `prop.set {layer, path: "effects/#n/<param>", value}`; `n` is the effect's 1-based position in the layer's effect stack (`effects/#1`, `effects/#2`, …; a second instance appends as `effects/#2`). Nested parameter ids keep their slash: `effects/#1/advanced/method`, `effects/#1/stabilization/result`, `effects/#1/tweaking/intensity`. Read back with `prop.get` or `props --flat`.
- `effect.remove {layer, effect: <index|uid|name>}` removes one (returns 1); **later effect numbers shift down**, so re-read `props` before the next `effects/#n` path. `effect.removeAll {layers}` clears the stack. `effect.reorder {layer, effect: 4, index: 1}` moves an effect to a new 1-based position. `effect.duplicate {layer, effect: 1}` returns the new uid and appends `"<name> 2"` (e.g. at `effects/#2`). `effect.toggle {layer, effect: 2, value: false}` disables it (`props` shows `enabled: true → False`). `effect.reset {layer, effect}` returns the parameters to defaults (brightness 50 → 0.0). `effect.swapTintColors {layer, effect}` was proved on Tint (`black [0,0,0]→[1,1,1]`, `white [1,1,1]→[0,0,0]`). `effect.warning {layer, effect}` → `{effect, warning}` (null when fine).
- **Per-process pointers:** `effect.applyLast {layers}`, `effect.copy {layer, effect}`, `effect.paste {layers}` all work inside one `run` and refuse alone (`no effect applied yet`, `no effects on the clipboard`). `effect.paste` returns `{effects:[uid]}`.
- `effect.setLabel {layer, effect, label}` takes a color name or 0–16; `"Blur"` was refused. The label reads back from the saved project (`label: "Blue"`).

## Special parameters, plug-ins and helpers

| Command | Result |
|---|---|
| `effect.editDropdown {layer, prop: <param uid>, items: ["A","B","C"]}` | Sets a dropdown/custom item list and returns `{items, prop}`. **`prop` must be the parameter uid** (an `effects/#n/<param>` path was refused) |
| `effect.pickColor {layer, effect, param, x, y}` | Refused: `invalid parameters for \`effect.pickColor\`: not a colour parameter of this effect` — it needs a parameter flagged for picking (`param` by id; `prop` is not accepted). No eyedropper-mapped parameter was found in the shipped effect set |
| `effect.pickCryptomatte {layer, effect, x, y, mode?, probeOnly?}` | With no Cryptomatte source it refuses `this layer has no Cryptomatte channels (a multi-layer OpenEXR with Cryptomatte, or a 3D precomp)`; with Cryptomatte channels it writes the matte at render time and returns `{changed:false, pending:true}`. **Not proved**. `effect.cryptomatteAt` is the read form (`{pending:true}`) |
| `effect.plugins.list` | `{api:2, helpers:true, wasm:true, plugins:[]}` |
| `effect.plugins.load {path}` | Validates the wasm ABI: a module without `memory` fails `the module exports no \`memory\``; one without `ec_alloc` fails `the module exports no \`ec_alloc\` (or with the wrong signature)`. No real plug-in was available to load |
| `effect.plugins.install {path}` | Refused: `this session has no settings folder to install plug-ins into` (still refused after creating `~/.config/effectcraft` in the test HOME) |
| `effect.helpers.list`, `effect.helpers.scan {path?}`, `effect.helpers.load {path}` | `list` → `{helpers:[], blocked:[]}`; `scan` → `{paths:[…], loaded:[], errors:[]}`; `load` refuses `no effect helper loads \`…\` (installed helpers: Effect ▸ Scan for Effect Helpers)`. No helper was installed |
| `effect.manage`, `effects.copyPresetsFolderPath` | frontend only (`{"frontend": "<id>"}`) |

## Traps

- **`effect.apply` takes no parameters** — any attempt to pass a parameter in the apply call is rejected; apply, then `prop.set` each parameter in the same run (a new process resets nothing in the project, but separate steps cost extra processes).
- **Layer-reference parameters want numeric layer ids.** Parameters such as `layer`, `blendWithLayer`, `blurLayer`, `secondLayer`, `layerToReveal`, `displacementMapLayer`, `audioLayer`, `textureLayer`, `noiseSourceLayer`, `backside`, `environment`, `lightSource`-style layers returned `null` when given a name and silently did nothing; with the id the output changed. Read ids from `comp.info`.
- **Enum values are raw zero-based option values**, not labels or 1-based indexes (e.g. Keying `Color Difference Key` `view: 7` = Final Output, `Add Grain` `viewingMode: 2` = Final Output, `Invert` `blend: 0`).
- **Some scalar parameters have no min/max** (Twirl `angle`, Two-Point Bend `bend`, `redPhase`): a generic "move toward the limit" rule skips them; set them explicitly.
- **Point spaces differ per effect**: most centers are normalized 0–1 (`center: [0.3, 0.32]`), but `Mirror` `center`, `Corner Pin` `ul/ur/ll/lr`, `Perspective Pin` corners, `Line Removal` `pointA/pointB` and Liquify `liquify.stroke` points are **layer pixels** (0.1/0.9 on a corner pin collapses the layer to a dot). Colors are `[r,g,b,a]` floats 0–1.
- **Layer-replacing effects** (generators, Fill/Eyedropper Fill, Roto Brush, Paint on transparent, Write-on) drop the footage: a diff around 100–130 is normal — look at the frame, not only the number.
- **Warp Stabilizer** does nothing until `warp.analyze {layer, wait:true}` runs after `effect.apply`; `track.warpStabilizer {layer, wait:true}` does apply + analyze + returns frames. See `3d-tracking-and-paint.md`.
- **Key Cleaner** does nothing on an unkeyed layer; chain it after Keylight (`effects/#2/…`).
- `effect.apply` with a name that has a space works (`"Gaussian Blur"`); pass the id when in doubt — `effect.list` is the authority.
- Read-back checklist: `props --flat` shows the effect group's parameters and `enabled`; the saved project keeps `effects` under the layer; a frame render is the final proof that the parameter changed the picture.
