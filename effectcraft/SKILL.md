---
name: effectcraft
description: Use when compositing or making motion graphics in EffectCraft — importing footage, building compositions and layers, text, shapes, masks, keyframes, expressions, 3D cameras, motion tracking, roto, the 308 effects, Essential Graphics, JSX scripting, rendering to MP4/PNG/EXR — when running effectcraft-cli, or when connecting to the EffectCraft app (storytold) on this machine
---

# EffectCraft

Field notes from headless testing, last tested on **EffectCraft 0.27.0** (Linux Flatpak, `ai.storyteller.effectcraft`). EffectCraft is an After Effects–style compositing and motion-graphics app; every menu item, panel action and agent tool is an engine **command** (770 commands, 308 effects), and the CLI, the MCP server and the app's control channel run the same ones. If `effectcraft-cli --version` reports a newer build, re-check ids and parameters here before relying on them (`reference/newer-commands.md`).

> Not re-checked: most per-command notes were collected before 0.27.0 on earlier native binaries. The 0.27.0 Flatpak re-checked the 4 added ids, the 51 changed ids, the ids that had no readable result (4 became verified, 5 still have none, 6 could not be set up headless), the 308-effect list (63 effects changed parameters; 62 render identically, `ec.distort.ccpageturn` differs visibly) and a 7-project render regression (identical except text, which renders slightly thinner); see `reference/newer-commands.md`.

## Setup

- **CLI:** `effectcraft-cli` from the release tarball (self-contained, headless; opens no window). Never launch the `effectcraft` app binary unless the user asks for the window.
- **Flatpak:** link the repository wrapper once as `effectcraft-cli`: `mkdir -p ~/.local/bin && ln -s <repo>/tools/craft-cli ~/.local/bin/effectcraft-cli`. Each run is handed only the folders of the files named on its command line, for that run; paths written only inside a script or JSON file are not shared, and `/tmp` inside the Flatpak is private to the sandbox — keep outputs under the shared folder. A skill copied alone has no repo `tools/` folder: run `flatpak run --command=effectcraft-cli --filesystem=<folder> ai.storyteller.effectcraft …`, one `--filesystem` per folder. The Flatpak's own permissions grant read-write access to `xdg-documents`, `xdg-pictures` and `xdg-videos`, and read-only access to `xdg-data/craft-fonts` (the shared craft fonts) and `xdg-data/ArtCraft/versions`; it has no Music access (`flatpak info --show-permissions ai.storyteller.effectcraft`). Details: `<repo>/tools/README.md`.
- **Headless run:** `effectcraft-cli --project p.ecproj run --commands steps.json [--save | --save-as out.ecproj]` with a JSON array or JSON Lines of `{"command": id, "params": {...}}`; `exec <id> [--params JSON]` runs one; `run id json …` also works. Subcommands `info`, `commands`, `props`, `get`/`set`, `render-frame`, `render`, `script`, `replay`, `mcp`, `bench`: `reference/cli.md`.
- **One process per call:** every `exec` and every `run` is a new process. Selection, clipboards, undo history and "last applied" pointers are **not saved**; chain dependent steps (select → act, copy → paste, edit → undo, apply → set) in one `run --commands`, or pass `layers`/`layer` explicitly.
- **MCP / live app:** `effectcraft-cli mcp [--headless]` (JSON-RPC over stdio). Plain `mcp` reaches an open window only while the ArtCraft Launcher's AI agents switch is on; without the Launcher it runs headless. The tested live route: start the app with `--control PORT` (Flatpak: `flatpak run ai.storyteller.effectcraft --control PORT`), then `effectcraft-cli mcp --bridge PORT` (37 tools; the CLI reads the app's token file itself). `--bridge` is marked deprecated but works. Details: `reference/live-and-mcp.md`.
- **Isolate state:** the headless CLI writes nothing under an empty `HOME`; the one exception is `help.enableLogging`, which creates a fixed `/tmp/Logs/EffectCraft Log.txt` regardless of `HOME` — do not call it in tests. In the Flatpak `$XDG_CONFIG_HOME` is `~/.var/app/ai.storyteller.effectcraft/config` on the host.

## Where things are

| File in `reference/` | Read it for |
|---|---|
| `cli.md` | Subcommands, `run`/`exec` forms and exit codes, reading state back, the project file |
| `project-and-media.md` | file, project, item, footage, proxies, exchange formats, comp, markers, edit (undo/clipboard/split), time |
| `layers-and-masks.md` | Creating layers, switches, align/arrange, layer timing and remap, masks and vertices, shapes and paths, layer styles, text and text animators |
| `properties-and-animation.md` | `prop.*`, keyframes `keys.*`, animation presets `anim.*`, expressions `expr.*` |
| `effect-commands.md` | `effect.apply` and friends, parameter paths, plug-ins and helpers, effect traps |
| `effects.md` | All 308 effects by category: what was moved, the pixel diff and the state each was proved in |
| `render-export.md` | `render-frame`, `render`, the render queue and its templates, built-in templates, Essential Graphics, media browser, library, storage, jobs |
| `3d-tracking-and-paint.md` | Camera, lights, materials, motion tracking, Warp Stabilizer, Roto Brush, object matte, face, content-aware fill, Puppet, paint, Liquify, Motion Sketch |
| `scripting.md` | JSX `script`, `script.run`, ScriptUI, `engine.batch`, `journal`/`replay` |
| `live-and-mcp.md` | Bridge and MCP routes, what the live window adds, the live-window test |
| `app-views-and-settings.md` | `view.*` (3D views, guides, viewer state), `window.*`, `app.*`, shortcuts, preferences, playback, help, tutorials |
| `command-catalogue.md` | Every id (770) by family, with status, short params doc and the evidence |
| `newer-commands.md` | What changed between versions and what was verified each time |
| `log.md` | Dated log of what was tested when; what is still unverified |

## The project model (verified)

- `.ecproj` is plain JSON (`file.saveCopyAsXml` writes `.ecprojx`). Comp and layer data live in `items.<id>.kind`; time is in **ticks**: 254,016,000,000 per second. Files are stamped `"savedBy": "0.27.0"`.
- A fresh project: `file.newProject`, then `comp.new {name,width,height,frameRate,duration}` → comp id 1; layer ids advance by type (a Solid got id 4, a Text got 27). Read ids back; do not hard-code them across projects.
- Read state: `comp.info` (layers with `id, name, type, index, in, out, start, stretch, blendMode, parent, trackMatte, label, switches`), `project.summary`, `prop.get` / `props --flat` (paths such as `transform/position`, `text/sourceText`, `effects/#1/blurriness`, `masks/#1/path`), `editor.state`, or fields of the saved file.
- Address layers by id, `#n` (1 = top) or name; masks by index, uid or name; effects by their 1-based stack position `effects/#n/<param>`.
- Several comps can be open and the active one may not be the one you expect: `comp.open {comp:"Main"}` in the same run before naming its layers (otherwise `no layer "Title"`).

## CLI essentials (verified on the Flatpak)

```
effectcraft-cli --version                                    # effectcraft-cli 0.27.0
effectcraft-cli --project p.ecproj info                      # items, active comp, layers, queue
effectcraft-cli --project p.ecproj run --commands steps.json --save
effectcraft-cli --project p.ecproj props Main Title --flat   # every property path of a layer
effectcraft-cli --project p.ecproj get Main Title transform/opacity
effectcraft-cli --project p.ecproj set Main Title transform/rotation 15 --save
effectcraft-cli --project p.ecproj render-frame --time 1 --max-side 320 --out frame.png
effectcraft-cli --project p.ecproj render --out out.mp4 --format h264 --start 0 --end 1 --resolution quarter
effectcraft-cli script hello.jsx p.ecproj                    # or: --project p.ecproj script --eval 'app.project.numItems'
```

- **A failing step aborts the run.** Earlier steps keep their effects and are printed; then stderr carries `effectcraft-cli run: layer.slip: invalid parameters for \`layer.slip\`: select a footage or precomp layer (without time remapping) (step 2)` and the exit code is 1. The step number is **0-based**. Unknown parameters are named with the accepted list before the command runs.
- `render-frame` prints `rendered 320x180 at 1.000s in 19.6 ms -> frame.png` on stderr; `render` prints the output size, frame count, codec and a timing line there too. Both write real files — open them.
- `script` prints `writeLn` output; errors exit 1 as `effectcraft-cli script: bad.jsx:3:7: boom`.

## Traps (verified)

- **New process per call.** `select a layer first`, `no effect applied yet`, `no effects on the clipboard`, `nothing to undo`, `no recent …` mean the selection, clipboard, undo history or pointer is empty: put the producer and the consumer in one run, or pass `layers`/`layer`/`keys` explicitly.
- **`effect.apply` accepts only `{effect, layers?}`.** Anything else is rejected. Set parameters with `prop.set {layer, path:"effects/#n/<param>", value}`; nested ids keep their slash (`effects/#1/stabilization/result`). Removing an effect renumbers the ones after it.
- **Layer-reference effect parameters need numeric layer ids**; a name silently does nothing. **Enum values are raw zero-based option values** (Color Difference Key `view: 7` = Final Output; Add Grain `viewingMode: 2` = Final Output; Invert's `blend` is Blend with Original, 100 = unchanged). **Point spaces differ**: most centers are normalized 0–1; Mirror center, Corner Pin / Perspective Pin corners, Line Removal points and Liquify strokes are **layer pixels**. Colors are `[r,g,b,a]` floats 0–1.
- **Effects that need input do nothing on a flat base:** 7 of 9 3D Channel effects need EXR Z / object-ID passes; Mesh Warp needs a viewer-edited `mesh`; Tracked Shape Matte needs Mocha shape data; Auto Color/Levels/Contrast and Equalize do nothing on footage that already spans the full range; Roto Brush, Paint and Write-on need strokes; Scribble/Stroke need a mask; Warp Stabilizer needs `warp.analyze {wait:true}`. Generators and layer-replacing effects drop the footage (diff 100–130) — look at the frame, not only the number.
- **`prop.set` with `time` inserts a key only on an already animated property**; on a static one it just sets the value. Animate first (`prop.addKey`, which on a static property creates the animation with that key, or `prop.toggleAnimation`). `prop.get` returns the stored value; an expression shows only in `.expression`, and `expr.errors` is the way to check one.
- **`keys.selectAll` selects all keys in the project when there are any** (returned 4 and `keys.info` listed them; `layers:["Title"]` narrowed it to 2). On a project with no keys in reach it returns 0 and selects nothing, so `keys.select {keys:[{layer, prop, time}]}` in the same run as the key command is the safer route; `keys.selectEqual` / `selectPrevious` / `selectFollowing` act on the current key selection.
- **`text.setSelection` rejects the documented `{select:"all"}`** (`unknown parameter \`select\`; accepted: layer, start, end`). Text editing is a session: `text.edit` → `setSelection`/`insert`/`delete`/`moveCaret` → `text.endEdit` in one run; afterwards `moveCaret` refuses `not editing text`.
- **Markers:** `markers.set` needs `new:true` for a new marker (`give the marker \`index\` (0-based) or \`at\`` without it). A locked layer's `deleteAllMarkers` silently does nothing — `layer.markersLock {value:false}` first.
- **Layer timing:** `layer.timing {op: moveInToTime|moveOutToTime}` uses the **CTI** and shifts the whole layer (`start`/`delta` did nothing); `trimOutToTime` landed one frame over. `layer.slip*` clamps (`clamped:true`) unless both in and out are trimmed, and refuses text/solid/shape layers. `layer.freezeOnLastFrame` moves the last remap key to the last frame and holds it.
- **Selections are per process:** chain `mask.selectVertices` → move/delete and `keys.select` → move/delete/ease in one run. `mask.setRoundness` only on a closed rectangle (`the path is not a closed rectangle or rounded rectangle`); `path.setFirstVertex` needs a selected vertex on a closed path.
- **`effect.pickColor` refuses** (`not a colour parameter of this effect`): no eyedropper-mapped parameter was found in the shipped set. `effect.pickCryptomatte` needs a Cryptomatte source — on a flat layer it answers `this layer has no Cryptomatte channels (a multi-layer OpenEXR with Cryptomatte, or a 3D precomp)`; on a layer with Cryptomatte channels `effect.pickCryptomatte` writes the matte at render time and stays `pending:true` until then. No wasm plug-in or helper was installed; `effect.plugins.load` validates the module ABI (`no \`memory\`` / `no \`ec_alloc\``).
- **No settings store headless:** `templates.saveAs` / `templates.delete` refuse `no settings store: user templates are unavailable`; `file.installScript*`, `effect.plugins.install` and `file.executeFile` need an app settings folder or the Allow Scripts pref (`this session has no settings folder …`); `storage.*` refuses `browser storage is only managed in the web app`. `file.runScript`, `script` and `script.run` work without any pref.
- **Proxies and fills:** `file.createProxy` only queues a render-queue item; the proxy file exists after the queue renders. Content-aware Fill writes under the project folder but records the footage path with an extra folder level — `footage.check` relinks it.
- **In-memory settings:** `shortcuts.set`, `prefs.set`, `playback.settings.set` read back only in the same run (an imported shortcut preset did persist to a new process). `help.enableLogging` writes `/tmp/Logs/EffectCraft Log.txt` regardless of `HOME`.
- **Camera orbit/pan/dolly** take `mode`, `cursor`, `point` and return `pivot`; `camera.orbit` keeps the orbit radius around the POI. A cursor mode without a cursor falls back to the POI; an unknown mode is refused (`unknown mode \`sideways\``).
- **Essential Graphics:** `essential.set` / `pushToComp` / `revert` work only on the layer returned by `essential.importTemplate … addToComp:true` (`the layer is not a precomp with Essential Properties`).
- **Guide and keyframe parameters:** guide `index` is 0-based in `view.moveGuide` / `view.removeGuide`. Several key commands take `keys?` lists and `layer.select` keeps the given order; see `reference/newer-commands.md`.

## Verify before reporting

1. Render a frame (`render-frame --time … --max-side 320 --out x.png`) and look at it; for an effect, compare with a render of the same project without it.
2. Read the field back — `prop.get`, `comp.info`, `editor.state` or the saved `.ecproj` — not just the command's reply. A reply alone is not proof: notes count as verified only once a field read confirms them.
3. Confirm the output file exists and has a plausible size/type (`ls`, `file`); a log line is not a file.
4. Seconds vs ticks: `prop.get` times are seconds; the saved JSON is ticks (254,016,000,000/s). A 3 s 24 fps comp ends at 2.9583 s (frame 71), not 3.0.

## Evidence status

`reference/command-catalogue.md` gives every id's status against the 0.27.0 command list; `reference/effects.md` every effect; `reference/log.md` says what was tested when.
