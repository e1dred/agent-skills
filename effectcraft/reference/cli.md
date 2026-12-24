# EffectCraft reference: the command line

Part of the effectcraft skill. The short front page is `../SKILL.md`. Verified on **EffectCraft 0.27.0** (Linux Flatpak, `effectcraft-cli 0.27.0`).

## What it is

`effectcraft-cli` is the headless front end of the same engine the app runs: every menu item, every panel action and every agent tool is an engine **command** with an id such as `layer.newText` or `prop.set`. The 0.27.0 list has **770 commands** and **308 effects**. The CLI, the MCP server and the app's control channel run the same commands with the same parameter names.

```
effectcraft-cli <info|commands|exec|run|props|get|set|render-frame|render|script|replay|mcp> [args] [--json]
```

Options accepted anywhere: `--project F.ecproj` (open this project), `--demo` (built-in demo project), `--empty` (start from the empty template), `--save` (write back to the project file), `--save-as F` (write to a new file), `--bridge PORT`, `--json`, `--gpu`.

- **Flatpak:** install the wrapper link `effectcraft-cli` as described in `SKILL.md` (Setup). Each run is handed only the folders of the files named on its command line; a path that appears only inside a script or JSON file is not shared, so keep such files and the paths they name inside the same shared folder. Inside the Flatpak `/tmp` is private to the sandbox; write outputs to the shared folder, not `/tmp`.
- **No project given:** `info` and `run` start in an untitled project that already holds the built-in demo content (a "Lower Third" composition). Use `file.newProject` first, or `--project`, for anything you intend to keep.

## Subcommands

| Subcommand | What it does |
|---|---|
| `info` | Project + engine summary: version, settings, items, active comp, layers, render queue. Works with no project (shows the untitled default). |
| `commands [--filter TEXT] [--enabled]` | The whole catalog as 770 lines (id, label, shortcut, params doc). `--filter` narrows; the JSON form on the same data is the catalog file this skill was generated from. |
| `exec <command-id> [--params JSON]` | Run one command. `exec --list` lists them (same as `commands`). |
| `run <id> <json> [<id> <json> …]` | Run commands in order in one process. `run --args-file F` takes one argument per line. |
| `run --commands FILE\|-` | Read steps from a JSON array of `{"command": ID, "params": {...}}` (or `"id"` for `"command"`), or one such object per line (JSON Lines); `-` reads standard input. Repeatable; up to 100000 steps. |
| `props <comp> <layer> [--flat] [--time S]` | The layer's property tree with paths (effect params, mask paths, text, transform). |
| `get <comp> <layer> <path> [--time S]` | Read one property: value, keys, interpolation, expression. |
| `set <comp> <layer> <path> <value> [--time S] [--expression E]` | Set a property (writes the project; add `--save`). |
| `render-frame [--comp C] [--time S \| --frame N] [--max-side PX \| --scale K] [--out F.png] [--transparent]` | Render one frame to PNG. Prints `rendered WxH at S s in N ms -> <file>` on **stderr**. |
| `render --out FILE [--comp C] [--format F] [--start S --end S] [--work-area] [--fps N] [--resolution full\|half\|third\|quarter\|K] [--quality best\|draft] [--channels rgb\|rgba] [--jpeg-quality N] [--bitrate KBPS] [--prores PROFILE] [--audio auto\|on\|off] [--allow-missing] \| --queue` | Render a composition or the queue. Formats: `h264 hevc av1 prores uncompressed webm png jpeg tiff exr tga gif wav aiff`. `--queue` renders the render queue; `--allow-missing` renders items with missing footage; `--allow-missing-effects` renders although effects are not installed; `--progress` adds stderr progress lines; `--exr-compression`, `--exr-depth`, `--profile`, `--level`, `--rate-control`, `--video-quality`, `--keyint`, `--webm-codec`, `--audio-bitrate`, `--opus-app` tune codecs. `--template T.ectemplate [--values V.json]` renders one template instance. |
| `script FILE.jsx [F.ecproj]` or `script --eval CODE` | Run JavaScript with the After Effects-style object model (`app.project`, comps, layers, properties). `writeLn` output is printed; errors exit 1 with file:line:col. See `scripting.md`. |
| `replay SCRIPT.jsonl [--keep-going]` | Replay a repro script (`journal.export`): per-step ok/error, the first failure; exits 1 on a failed step, an unmet expectation or a panic. |
| `bench [--comp C] [--time S] [--scale K] [--n N] [--play N] [--gpu [--adv3d]]`, `bench --ops`, `bench --roto …` | Per-layer and per-effect render timings; everyday-operation timings on a generated project; Roto Brush tracker accuracy on synthetic clips. Not tested here. |
| `mcp [--headless] [--when-closed …] [--autosave] [--automation-read-root DIR] [--automation-write-root DIR] [--bridge PORT]` | MCP server (JSON-RPC over stdio). See `live-and-mcp.md`. |

`<comp>` is an id or a name; `-` is the active comp. `<layer>` is an id, `#n` (1 = top layer in the stack) or a name.

## `run`: the session you script with

Every `exec` and every `run` is a new process. Selection, the layer clipboard, the effect clipboard, undo history, recent lists, the open Footage panel and the "last applied" pointers **do not survive between commands** and are not saved with the project. Put dependent steps in one `run --commands` (or `run id json …`); they share one process and one in-memory state.

```
effectcraft-cli --project p.ecproj run --commands steps.json --save
```

```json
[{"command":"file.newProject","params":{}},
 {"command":"comp.new","params":{"name":"Main","width":640,"height":360,"frameRate":24,"duration":3}},
 {"command":"layer.newSolid","params":{"name":"BG","color":"#3d405b","width":640,"height":360}},
 {"command":"layer.newText","params":{"text":"Hello","position":[320,180],"size":48,"fill":"#f4f1de","name":"Title"}}]
```

(Observed: comp 1, solid layer 4, text layer 27, a 48 KB `.ecproj` written. Ids depend on what came before, so read them back rather than assuming.)

- **A failing step ends the run.** Steps before it keep their effects and are printed; the error goes to stderr and the exit code is 1. The step number is **0-based**:

  ```
  effectcraft-cli run: layer.slip: invalid parameters for `layer.slip`: select a footage or precomp layer (without time remapping) (step 2)
  ```

- **Parameters are validated before the command runs.** An unknown key is named with the accepted list, for example `invalid parameters for \`layer.newText\`: unknown parameter(s) \`layer\`; accepted: text, name, position, box, vertical, edit, font, style, size, fill, …`. A precondition error ("select a layer first", "no effect applied yet") comes from the command itself and is wrapped the same way.
- `set` prints `{"result": <the property read-back>, "saved": "<path>"}` with `--save`. `get` prints the property JSON.
- With no `--json`, each step's result of `run` is printed as pretty JSON on stdout; `--json` prints compact JSON. Errors go to stderr. `render-frame` and `render` progress lines go to **stderr** (stdout is empty on success).
- `--save` writes the project file in place at the end of a successful run; `--save-as F` writes to a new file. `file.save` / `file.saveAs` inside the script return `{bytes, path}`.
- `run --commands -` reads the steps from standard input (used over MCP and by wrappers).

## Reading state back

- `comp.info` → background (rgb), duration, frameRate, width, height, and every layer with `id, name, type, index, in, out, start, stretch, blendMode, parent, trackMatte, label, switches`, plus comp-level flags. Text content is not in it. Fast and cheap.
- `project.summary` → activeComp, bitDepth, dirty, items (id, name, type, label, parent for real items; comps also size, layers, duration, frameRate), and `renderer` (`active: "cpu" | "gpu"`, adapter, gpuAcceleration). Item comments are not in the summary; `item.metadata` has them.
- `prop.get {layer, path, time?}` → `{value, animated, keys[{time, compTime, layerTime, value, in, out}], expression, type, name, match, uid, layer, time}`. The value is the **stored** value: an expression is returned in `expression` but does not change `value`.
- `props <comp> <layer> --flat` → one line per property path with type and value (`transform/position`, `effects/#1/blurriness`, `text/sourceText`, `masks/#1/path`, `contents/…`).
- `editor.state` → active comp, selected layers and props, current track, content fill options, viewer state, essential primary, and other UI state (details per family files).
- Saved `.ecproj` is plain JSON: `items.<id>.kind` holds each composition, its `layers[]` (with `switches`, `effects`, `masks`, `transform`, keyframes) and comp fields such as `work_area`, `markers`, `guides`, `renderer`, `essential`. Diff the file, or a field of it, before and after. Numbers are often in ticks: **254016000000 ticks per second** (`254016000000` = 1 s, a 3 s comp ends at `761,904,000,000`).
- `document`-style whole-project reads: there is no single command for it; `project.summary` + `comp.info` + `editor.state` + saved JSON cover what the tests needed.

## Project file and formats

- `.ecproj` is the native project (JSON). `.ecprojx` is an XML form (`file.saveCopyAsXml`). `file.save` writes in place; `file.saveAs` to a path; `file.saveCopy` writes a copy and leaves the open project alone; `file.incrementAndSave` writes `"<name> 2.ecproj"` beside it.
- `file.open` returns `{path, repaired, savedBy}`; `savedBy` names the version that wrote the file (0.27.0 writes `"0.27.0"`).
- The CLI does not create or modify anything under `$HOME` on a headless run in an isolated `HOME`; the one exception found is `help.enableLogging`, which writes a fixed `/tmp/Logs/EffectCraft Log.txt` regardless of `HOME` (see `app-views-and-settings.md`). In the Flatpak, `$XDG_CONFIG_HOME` inside the sandbox is `~/.var/app/ai.storyteller.effectcraft/config` on the host.
- `--gpu` and `bench` were not exercised; `render.backend {backend:"cpu"}` reported `Software Rendering` (no GPU attached in that session).

## Limits seen in testing

- No `--keep-going` in `run`: one bad step ends the batch. To try several risky commands, give each its own `run`, or use `replay --keep-going`.
- `--demo` and `--empty` were not separately tested; `file.openDemoProject` was (see `project-and-media.md`).
- The CLI starts a headless engine only. A running app window is a separate route (`live-and-mcp.md`).
