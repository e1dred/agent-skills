---
name: vectorcraft
description: Use when drawing, editing, tracing or converting vector artwork — shapes, paths, Pathfinder, type, fills/gradients/patterns, appearance and effects, layers, artboards, symbols, transform and align, SVG/PDF/AI/EPS/DXF/PSD import and export — when running vectorcraft-cli, or when connecting to the VectorCraft app (storytold) on this machine
---

# VectorCraft

Field notes from the first full headless round, last tested on **VectorCraft 0.27.0**
(Linux Flatpak `ai.storyteller.vectorcraft`, `vectorcraft-cli` 0.27.0). VectorCraft is a vector illustration app written in Rust; the
CLI, the MCP server and the app's control channel run the same engine commands. If
`vectorcraft-cli --version` reports a newer build, re-check the ids and params here before relying
on them — the catalogue grows fast (0.17.0 had 811 ids, 0.21.0 911, 0.21.1 918, 0.22.0 933, 0.24.0 1421, 0.25.1 1641, 0.25.2 1641, 0.25.3 1686, 0.26.0 1719, 0.27.0 1740; see
`reference/newer-commands.md`).

## Setup

- **CLI:** `~/AppImages/vectorcraft-cli` (self-contained; opens no window in `run`, `convert`,
  `info`, `bench`, `perf`). Never launch the `.appimage` unless the user asks for the window.
- **Flatpak:** link the repo wrapper once as `vectorcraft-cli`: `mkdir -p ~/.local/bin && ln -s <repo>/tools/craft-cli ~/.local/bin/vectorcraft-cli`. Each run shares only the folders of files named on its command line, for that run; paths written only inside a script or JSON file are not shared. A skill copied alone has no repo `tools/` folder: use `flatpak run --command=vectorcraft-cli --filesystem=<folder> ai.storyteller.vectorcraft …` instead, one `--filesystem` per folder it needs. Details: `<repo>/tools/README.md`.
- **Headless batch:** `vectorcraft-cli run --commands FILE` (or `-` for stdin) with a JSON array
  or JSON Lines of `{"command": id, "params": {...}}` steps; also `--cmd ID --params JSON`
  repeated, and `--in FILE` / `--export OUT` steps. Prints one JSON object per step:
  `{"command","result","step"}`. **An unknown or failing command aborts the whole run with exit 1**
  — there is no `--keep-going` here, so put risky commands last or run them alone.
- **Convert one file:** `vectorcraft-cli convert IN OUT [--scale N] [--artboard I|--range R]
  [--outline-text] [--decimals 1-7] [--hidden-objects layer|omit|visible] [--compress]`; 0.25.3 added
  `--width N`, `--height N`, `--background V` (also on `run`) and writes `.dwg` and `.pct`; 0.26.0 adds
  `--compress` (gzip for native `.vectorcraft`/`.drawcraft` output; reopens normally).
- **Inspect a file:** `vectorcraft-cli info FILE` → warnings, title, colour mode, units, artboards,
  object counts, fonts. `bench FILE` and `perf` time the renderer.
- **MCP:** `vectorcraft-cli mcp [--headless] [--when-closed launch|headless|error]
  [--automation-read-root DIR] [--automation-write-root DIR] [--allow-plugin-grants]`. Plain `mcp`
  reaches the open window while agents may use it: Preferences › AI Integrations, "Let AI agents use
  this window" and Allow Agent Control on; with the suite's AI-MCP flag, ArtCraft Launcher › Settings
  › AI agents. **Tested on 0.26.0:** the switch is the file `$XDG_CONFIG_HOME/vectorcraft/agents.json`
  with `{"connectAgents":true,"allowAgentControl":true}` (`prefs.agents` is `ui: true`, refused to
  agent clients); the app then publishes `agent-connection.json` and listens on 127.0.0.1:47905 by
  default (that port is not isolated by an isolated `HOME`; the Flatpak chose other ports, so read the port from that file). The window session (34 tools, no token
  in the client) has `agent_folders` = `~/Documents/ArtCraft/Agents/VectorCraft` and is confined to
  it: reads and writes outside fail `automation path rejected: outside the write root <folder>:
  <file>` (or `outside the read root …`), the `screenshot {path}` of that session included. With
  agents off the session is headless and `--when-closed` is ignored. With agents ON and the app
  closed, `initialize` and `tools/list` answer and the first command reports the choice: `headless`
  runs headless; `error` → `VectorCraft isn't running: open it, then try again.`; `launch` (the
  default) → `VectorCraft isn't running, and this install can't start it from here: open VectorCraft,
  then try again.` The roots confine open, place and save (headless sessions).
  `vectorcraft-cli --safe-mode SUBCOMMAND …` runs any subcommand with no plug-ins (plug-in commands
  report Safe Mode); `--safe-mode mcp` serves headless and takes no `--connect`. `--allow-plugin-grants`
  (on `run` and `mcp`) lets `plugin.install`'s grant and `allowHeavy` take effect without a person
  approving them (it implies `--headless` and cannot be combined with the automation roots).
- **Live app:** plain `vectorcraft-cli mcp` with the agents switch on is the tested 0.26.0 route
  (above). `vectorcraft --control PORT` (on the Flatpak, `flatpak run ai.storyteller.vectorcraft --control PORT`; tested on the 0.27.0 Flatpak; with `--automation-read-root` / `--automation-write-root`
  to confine) still works: the app prints `control token: <64 hex>` to its standard output (terminal or
  process stdout, not the log file; under `--control` no `agent-connection.json` is written), then
  `vectorcraft-cli mcp --connect 127.0.0.1:PORT` with `VECTORCRAFT_CONTROL_TOKEN` set to it works
  with the 0.26.0 CLI and with the 0.25.3 CLI (34 tools, same names; `agent_folders` refuses on a
  `--control` window). `--connect` still works but is deprecated: "plain `vectorcraft-cli mcp` finds the
  open VectorCraft window while agents may use it (Preferences › AI Integrations)"; the Flatpak CLI has
  no `--bridge`. `VECTORCRAFT_CONTROL_TOKEN_FILE` is accepted as well. The
  555 `ui: true` ids (view, window, panels, align buttons, recent files…) run only there; 0.26.0's
  14 live ids and the `object.repeater.tool` click are listed in `newer-commands.md`. Refusals
  arrive as `isError` tool results; a native file dialog cannot be
  cancelled and blocks later commands (see `cli.md`). Do not open a window on the user's screen
  without being asked.
- **Isolate state:** the CLI can write preferences/libraries under `$HOME` (headless `run` keeps no
  UI preferences, but `text.spelling.importDictionary` saves `Custom Dictionary.txt` under
  `$XDG_CONFIG_HOME/vectorcraft`; the app saves `agents.json`, `agent-connection.json` and
  `agent-control.token` there too). In the Flatpak, `$XDG_CONFIG_HOME` is `~/.var/app/ai.storyteller.vectorcraft/config`
  (checked with `sh` inside the Flatpak), so look for those files under `~/.var/app/ai.storyteller.vectorcraft/config/vectorcraft`;
  tested 2026-12-21: `agents.json` there is read and the other two are written. **The Flatpak cannot write the default agent
  folder** (`~/Documents/ArtCraft/…`; it only has Pictures): `save_file` answers with a byte count but no file appears on the host.
  Start it with `flatpak run --filesystem=xdg-documents ai.storyteller.vectorcraft`, and check that the file exists. For tests set
  `HOME`, `XDG_CONFIG_HOME`, `XDG_DATA_HOME`, `XDG_CACHE_HOME` to a scratch folder (this round
  did exactly that).

## Where things are

| File in `reference/` | Read it for |
|---|---|
| `cli.md` | Subcommands, run/commands forms, output shape, exit codes, automation roots, headless vs live |
| `drawing.md` | Shapes, `path.create`, Pathfinder, Shape Builder, Shaper, Live Paint, brushes, envelope/mesh distort |
| `type.md` | Point/area/path type, ranges, styles, threading, tabs, lists, fonts |
| `paint-appearance.md` | Fills/strokes, swatches, gradients (incl. freeform), patterns, appearance stack, effects, transparency, graphic styles |
| `layers-artboards-symbols.md` | Layers/sublayers, artboards, symbols and instances, datasets/variables, guides |
| `transform-align.md` | move/rotate/scale/reflect/shear/transform, setBounds, align, distribute, pathfinder-style stacking |
| `import-export.md` | open, save, export and convert in every readable/writable format, place, PDF, print, package |
| `command-catalogue.md` | Every id (1740), grouped by family, with this round's status and the field that changed |
| `newer-commands.md` | What each version from 0.17.0 to 0.27.0 added and changed |
| `log.md` | Dated log of what was tested when, and what is still unverified |

## The document model (verified)

- A new document is 612×792 pt, one artboard ("Artboard 1"), one layer ("Layer 1"). Object ids
  start at 2 (1 is the layer); `shape.rectangle {x,y,width,height} → {"id":2}`.
- `document.inspect` is the cheap read: artboards, layers with children (bounds, fill, stroke),
  `selection`, `objects`, `paint` (current fill/stroke), `revision`, `dirty`, `history`.
- `document.json` is the complete document model — layers (objects nested in `kind.children`),
  artboards, swatches, symbols, graphic styles, guides, units. Diff this before/after for exact
  evidence. Floating-point noise is common; compare with tolerance when writing tests.
- `select.set {ids:[…]}`, `select.all`, `select.none` drive every command that defaults to
  "the selection". Most commands also take `ids` / `id` explicitly — prefer that when scripting.
- Read one object: `document.node {id}`, or `document.inspect {ids:[…]}`; find by name/kind/text:
  `document.find {name|kind|text}`.

## CLI essentials (verified)

```
vectorcraft-cli commands                     # the whole catalogue as JSON (1740 entries)
vectorcraft-cli info drawing.svg             # warnings, artboards, object counts, fonts
vectorcraft-cli convert in.svg out.pdf --artboard 0
# a script of steps, one JSON object per line:
{"command":"shape.rectangle","params":{"x":100,"y":100,"width":200,"height":120}}
{"command":"text.create","params":{"x":100,"y":400,"text":"Hello","size":24}}
{"command":"document.export","params":{"path":"out.svg","format":"svg"}}
```

- A failing step ends the run: `vectorcraft-cli: step 2 (text.point): unknown command …; exit 1`.
  Parameters are checked before the command runs: `invalid parameters for \`shape.rectangle\`:
  missing number \`x\``, `missing \`name\` (see …)`.
- `document.export` picks the format from the extension unless `format` is given; it returns
  `{path, format, bytes, warnings}`. The `--export` steps of `run` do the same thing.

## Traps

- **No `--keep-going`.** One bad command kills the batch; errors name the step index. Put a
  possibly-failing command in its own run, or use MCP (where each command is a call).
- **Unknown-parameter checks were not uniform up to 0.25.3 (0.26.0 added keys to many ids; the next release may too).** `shape.polygon`, pathfinder, etc. refused
  `unknown parameter \`X\``; but `document.export`/`serialize`, `object.setBounds`, `text.setStyle`,
  `paint.editGradient`, `paint.setGradientGeom`, `object.expand`, `object.rasterize`,
  `flattener.preview` and `print.setup` (nested keys) accepted unknown keys silently and ignored
  them (rc 0). Do not take rc 0 as proof a parameter existed (shown on 0.25.3; recheck on a new version); a precondition error
  ("nothing selected", "give color…") can also come before the unknown-key check.
- **0.26.0 added parameter keys to many ids.** Read the id's `params` string (`vectorcraft-cli commands`) before passing options; see the 0.26.0 sections of `reference/newer-commands.md`.
- **0.27.0 added keys too (old 0.26.0 refuses them as `unknown parameter`):** `select` on `shape.*` (`arc, circleThroughPoints, curvatureCircle, ellipse, flare, line, polarGrid, polygon, rectangle, rectangularGrid, spiral, star, threePointArc`), `connector.create`, `path.freehand`, `path.blob` and `stroke.widthPoint.*`/`widthProfile.set`; `includeClipGroups` on `object.ungroup`; `preserveSelection` on `layer.target`; `characterSets` on `document.setFontSettings` / `characterSet` on `document.fontCoverage`; `editing` on `select.all`; mode `replace` on `select.anchorsMany`; `start`/`end` on `type.changeCase`; `transformAgainFollowsHistory` on `edit.undo`/`edit.redo`; `cyanAngle` and the other CMYK keys on `object.vectorHalftone`; `ids` on `object.repeat.expand`/`release`; `profileStart` on `stroke.set`; and 15 new preferences (see `newer-commands.md` 0.27.0).
- **Commands act on the selection.** "nothing selected", "select a clip group", "select a text
  object", "no anchor points selected" are preconditions, not parameter errors — select the right
  object first (`select.set`, or pass `ids`).
- **Positioning is in points for the document, not screen pixels.** `shape.rectangle` x/y is the
  top-left; rotate/scale origins default to the bounding-box centre.
- **A closed path refuses `path.close`/`path.join`** ("path is already closed"). `path.create`
  defaults to `closed: false` only if you leave it out — pass `closed: true` deliberately.
- **`object.scale` scales both axes when `sy` is omitted** (`sx:150` doubled a 200×120 rectangle
  to 300×180): pass `sy` when you mean one axis.
- **`document.open` replaces the active document but the run continues**; a script that opens a
  file and then edits must account for the new document's ids.
- **Static symbols can't take instance appearances.** `symbol.instance.setAppearance` refuses
  (`… is a static symbol: set its Symbol Type to Dynamic`) until `symbol.options {type:"dynamic"}`.
- **`object.pattern.make` enters pattern-editing mode**; finish with `object.pattern.done`
  (`saveCopy` while still editing). `object.pattern.edit` needs the document to have a pattern.
- **Effects are live.** `effect.apply {effect:"stylize.dropShadow"}` records an appearance effect;
  `effect.expandAppearance` bakes it, and refuses when the appearance is basic.
- **Exporting `.txt` writes the type only** (one line per type object), not a dump of the art.
- **Colours are `#rrggbb`** (or `[r,g,b]`, `{c,m,y,k}`, `{gray}`, `{l,a,b}`). Since 0.21.1
  `#rrggbbaa` / `#rgba` are refused (`bad color "#ff000080"` from `paint.*`; Live Paint gap options say "`#ff000080` is not a colour"); set opacity separately.
- **Hidden layers**: exports keep hidden layers, as SVG `data-*` attributes; `convert` has
  `--hidden-objects layer|omit|visible` for `.ai` output.
- **Font design (0.26.0, headless):** `document.importFontOutlines` opens a new drawing (one `U+XXXX`
  artboard per character) and saves settings under `document.json` → `unknown.vectorcraftFontDesign`;
  `document.setFontSettings` replaces them (omitting `features` drops `glyphMetrics`/
  `trueTypeBearings`); `pairs` is a string `"AV -60, To -30"`; `document.groupKerning` does not save
  (no undo step) — pass its `pairs` to `setFontSettings`; `document.exportFont` needs a `family`
  unless saved and exporting over the source font needs `acknowledgeLoss:true`. **0.27.0 adds:**
  `importFontOutlines` reads WOFF2 (a WOFF2 collection is refused); `exportFont` formats `csv`
  (spacing proof) and `web` (ZIP: WOFF2, WOFF, CSS, HTML, returned in `files`);
  `document.exportFontSpecimen` (US Letter PDF); `document.exportFontCollection {format:"ttc"|"otc",
  documents?, path?}` (two to four open drawings, same family, different styles — the original
  Untitled-1 is open document 0, imports are 1, 2…; one drawing refuses "Choose two to four
  drawings of one family for the collection."); `document.addGlyphArtboard {character, autoSpace?} →
  {index}`, `document.addGlyphArtboards {characters|characterSet} → {indices, unsupported}`,
  `document.assignFontGlyphs {indices, characters, …} → {changed, renamed, uncheckedGlyphs}`,
  `document.fontCharacterSetCoverage {} → {sets:[{name, custom, total, mapped, missing}]}`,
  `document.auditFontOutlines {} → {issues, weightError, componentError}` (an empty added artboard
  is reported as "This glyph artboard has no filled outline."), `setFontSettings {characterSets}`
  (custom sets named by `fontCoverage {characterSet}`). `suggestKerning {sequence}` needs one
  character per mapped artboard — omit `sequence` to use the saved mapping.
- **Repeater (0.26.0):** `object.repeater.make {ids:[boundary, shape…], boundary?}` must list the
  boundary in `ids` (error: "the boundary 2 is not one of the objects"); the new repeater stays
  selected, so `object.repeater.options {}` without `ids` edits it. `path.editSegment {operation:
  "delete"}` on an open path **splits the object into two objects** — re-read ids.
- **0.27.0 traps:** saved `.vectorcraft` files and templates now embed a PNG preview by default
  (`preview?: true`; about +29–33 KB: 36687 → 65995 B; `preview:false` gives the old size, identical
  apart from `generator`); `document.inspect`/`document.node` `strokeOptions` gain `profileStart`.
  `document.editSvgSource` needs the `uid`, `revision` and `identity` that `document.svgSource`
  returned in the SAME session — the identity is per-document and changes every run, so a static
  `run --commands` script cannot hard-code it (drive `command_run` over MCP headless, or the live
  window, in one session): a stale revision refuses "The document changed. Refresh SVG Source
  before editing." and a valid edit returns `{changed: 1}` with history "Edit SVG Source" and
  exports the explicit id (`id="box" data-vc-explicit-id="true" class="c1"`).
  `object.mesh.slidePoint` moves the point along its mesh line only (the target sets how far: `row` follows x, `column` follows y; a target off the line is accepted), and refuses an endpoint, or a target too far along the line, with "the
  point cannot slide on this line within the tolerance and work limit" (200×120 rect at (100,100), rows/cols 3, index 5:
  `row`→(170,160) and `column`→(200,175) accepted). `addon.pathtools.centerline` works headless
  without turning its `showCenterlineCommand` menu preference on, and refuses very small shapes
  ("could not decode image: a component is too small to have a centerline"). 15 new preferences
  (187 → 202 keys): `selectNewlyDrawnObjects` (default true) made no difference to headless
  `shape.*` commands, which still select new art — use the new `select: false` parameter;
  old 0.26.0 refuses a 0.27.0 `prefs.export` file (`unknown preference \`drawingSpacingGuides\``).
- **Spelling dictionary** (`text.spelling.importDictionary`) is persisted to
  `$XDG_CONFIG_HOME/vectorcraft/Custom Dictionary.txt` even headless `run`; use an isolated `HOME`.
- **`print.ppd`** drops a PageSize keyword literally `Custom` and sizes outside 3..14400 pt silently
  (no warning field).
- **Live app traps (0.26.0):** the open-window `mcp` session is confined to the agent folders (above);
  the default agent-control port 47905 is not isolated by an isolated `HOME` (check `ss -ltn`);
  floating panels (`assetExport`, `threeD`) appear only in `ui_inspect` →
  `ui.dock.layout.floating` and `screenshot {window:true, viewport:"assetExport"|"threeD"}`, not in
  the main-window capture; `type.createFont` opens a non-modal overlay, not a dialog (Escape and
  `window.panel.close` do not close it); `window.workspace.export {name, path}` needs a user
  workspace (make one with `window.workspace.new {name}`).

## Verify before reporting

1. `vectorcraft-cli info out.svg` for warnings, artboards, object counts and fonts; read `warnings` in the `document.export` result too.
2. Convert to PDF (`vectorcraft-cli convert in.svg out.pdf --artboard 0`) and look at it at full size; glyph alternates were only confirmed this way.
3. A failing step ends the run, so confirm the output file exists and reflects the last step before saying it is done.

## Evidence status of this skill

Coverage differs by id and version: `reference/command-catalogue.md` gives each id's status, and `reference/log.md` says what was tested when.
