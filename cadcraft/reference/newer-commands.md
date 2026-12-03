# CadCraft reference: newer and changed commands

Part of the cadcraft skill. The short front page is `../SKILL.md`; the sections below are unchanged from the single-file guide.

## 0.20.0 (checked 2026-11-11, from 0.18.0; 0.19.0 not tested on its own)
- Catalogue: 457 ids, unchanged (ids and parameter docs). The 28-output regression harness is identical apart from the output path inside `*.info.json`.

## 0.18.0 changes (verified headless 2026-11-06; geometry read back with `list`)
- Catalogue: 457 ids, added 0, removed 0, parameters changed 5 (`break`, `breakatpoint`, `chprop`, `properties.set`, `trim`).
- Regression: seven drawings built with the 0.17.1 and 0.18.0 CLIs (28 outputs); every DXF, PNG and PDF identical. The `info` JSON differs only in the default `view.height` (exactly 0.9375× the old value in all five drawings, a new default window aspect), and the log files differ only in the output path.
- **`break` keeps the object's handle:** `break {"handle":"100","p1":[30,0],"p2":[70,0]}` on a 0-100 line answered `{handles:["100","101"]}`: handle 100 is now 0-30 and the new handle 101 is 70-100 (AutoCAD's behaviour; 0.17.1 renumbered both).
- **`trim` keeps its handle:** `trim {"handle":"100","pick":[80,0],"edges":["101"]}` answered `{handles:["100"]}` and line 100 went from 0-100 to 0-50.
- **`breakatpoint`:** `{"handle":"100","at":[40,0]}` answered `{handles:["100","101"]}`: 0-40 and 40-100 (two lines, as before; the handles are named in the result now).
- **`properties.set` and `chprop` return `{changed,locked,message?}`:** on a line on a locked layer, `properties.set {"handles":["100"],"color":"green"}` answered `{changed:0, locked:1, message:"1 object was on a locked layer. Nothing was changed."}` and `properties {"handles":["100"]}` still reported `color:"ByLayer"`. During REFEDIT, objects outside the working set are skipped the same way.
- Other behaviour: MINSERT (block reference repeated in rows and columns), XCLIP/XCLIPFRAME, DVIEW view twist on model views and layout viewports, SHX/big fonts and linetype shapes, raster images in screen and PNG output, FIND as a window, TEXTEDIT on the shortcut menu, plot format from the path extension, `fix(mcp)` render takes `background` and `plotStyle`.
- `cadcraft-cli roundtrip FILE` opens, saves and reopens a drawing and reports what changed (open → save → reopen loss report).
## 0.15 changes (2026-10-31; `solid`, `chprop` and the DXF change were run, the rest is read from `commands`)
- `solid {"points":[[x,y],…]}` draws a 2D solid: three or four points for the first, two more for each next one chained on its last two corners → `{"handles":[…]}` (a SOLID entity in the DXF).
- `chprop {"handles":[…],"layer"?,"color"?,"linetype"?,…}` is `properties.set` that leaves out objects on locked layers → `{changed,locked}` (0.18.0 adds `message`, see below); moving one circle to layer L2 with colour 3 was read back from the DXF (`8 L2`, `62 3`).
- **Help text only:** `ellipse.axis` accepts a point instead of a distance for the other half-axis; `bedit` gained `save` and `check` for switching blocks in the Block Editor.
- **DXF change:** an MTEXT written for a dimension now has group 72 = 5 ("by style") where 0.14.0 wrote 1; nothing else in the dimension drawings changed.

## 0.17.1 changes (verified headless 2026-11-04; DXF read back)
- **Raster images:** `imageattach {"path":"/abs/pic.png","width":100}` (alias `image`, and `attach {path}`, which was "not available yet" before) attaches a PNG; the image list shows pixels, size and status `Loaded`. A **bare relative name is refused** ("file not found"): pass an absolute path or a `data:` URI.
- **`minsert {block, rows:2, columns:3, rowSpacing:20, columnSpacing:20}`** writes a real MINSERT (DXF 70=3, 71=2, 44/45=20).
- **`xclip`** clips block/xref references only (an image answers "select block or xref references"); a query before any clip returns `boundary:null, enabled:false`. `{"option":"new","rectangle":…}` set a 4-point boundary. **`xclipframe`** 2 → 1 read back.
- **`dview {"twist":30}`** and **`view.set {"twist":15}`** rotate the view (`view.get` twist 0 → 15 → 30).
- **`find` takes `types:["MTEXT"]` and `handles:["100"]`** and returns `matches`.
- Regression: PDFs and DXF entities identical to 0.17.0; saved DXF gains DIMSTYLE group 51 = 0.0 (+10 bytes).

## 0.17 changes (verified headless 2026-11-02; DXF and outputs read back)
- **`oops {}`** brings back what the last ERASE, BLOCK or -WBLOCK removed → `{restored:1}` (tested after `erase` and after `-wblock`).
- **`-wblock {"path","handles"|"name","base"?}`** writes the objects to a new drawing and **erases them** from this one (→ `{path,bytes,entities}`); follow it with `oops {}` to keep them. Write it `--cmd=-wblock {…}` (leading dash).
- **`plot {"device":"CADCraft PNG"|"CADCraft SVG"|"CADCraft PDF"|<a PLOTTERMANAGER plotter>|"None"}`** picks the output format: PNG gave a 3508×2480 A4-landscape page at 300 dpi, SVG a vector file. The PNG call that ran: `plot {"path":"/abs/p.png","layout":"Model","device":"CADCraft PNG","fit":true}`. `publish` takes `device` too but always writes PDF.
- **`saveas {"path","portableFonts":true}`** (and DXF `export`) swaps Linux fonts for their Windows equivalents in that file: a text style on "Liberation Sans" was saved as `arial.ttf`, with the original name kept in the style's extended data (group 1000 `FONT`); "DejaVu Sans" (no Windows equivalent) stayed as it was. Use it for DXFs going to AutoCAD on Windows.
- `info` has a new `readNotes` list (empty for drawings CadCraft wrote).

## Newer commands (verified headless and live)
- `blocks.description {"name","description"}` → `{block,description}`; `description` is required (an empty string clears it; there is no read form). `block {…,"description":"…"}` sets it at creation (it is stored in the DXF). Up to 255 characters, one line.
- `layout.saveas {"name"?,"path"}` (also `layout {"option":"saveas","name","path"}`) → `{name,path,bytes}`; a path with no extension gets `.dwt`; `.dwg` and `.dxf` are accepted. It writes wherever the path says: use a scratch folder.
- `vports.named {"name"?,"delete"?,"p1"?,"p2"?,"layout"?}`: no name lists `{current,configurations:[{name,viewports}]}`; a name restores a saved configuration (an unknown name is an error); on a layout it puts one viewport per tile over p1–p2 or the printable area. Save one first: `-vports {"option":"2","arrangement":"vertical"}` then `-vports {"option":"save","name":"TwoUp"}`.
- Traps: a `--cmd` value starting with `-` must be written `--cmd=-vports {…}` (the CLI reads a separate `-vports` as a flag); `"{last}"` works in headless `run` but a live `execute` needs the real handle (`"100"`).
- 2026-10-28 (2): live `screenshot` re-checked with the window visible: a 2204×1380 PNG written to a temp folder (the tool prints the path).
- 2026-10-31: CLI refreshed (0.14.0 → 0.15.1); the relay-lamp example plus eight drawings (shapes and text, dimensions, hatch, blocks, properties, copy/move/offset/mirror) built with the old and new CLI: DXF, PNG and PDF identical except the dimension MTEXT group 72 above; `solid` and `chprop` verified (they do not exist in 0.14.0).
- 2026-11-01: CLI refreshed to 0.16.0; beginner wiring guide (hex layer colours, solid triangles, hop crossings, net check with arcs).
- 2026-11-01 (2): full re-run, old (0.15.1) vs new (0.16.0) CLI: six drawings (shapes, text styles and justification, layers and linetypes, dimensions and hatch, blocks and inserts, copy/rotate/mirror/scale/offset) plus `examples/relay_lamp.py`: DXF entity, table and block sections, `info` and PDF pages identical. Live bridge not re-checked (the app was not running).
- 2026-11-02: CLI refreshed (0.16.0 → 0.17.0); full re-run old vs new (six drawings plus relay-lamp): entities, tables and PDF identical; `info` adds `readNotes`, the text drawing's DXF grew 34 bytes outside the entity, table and block sections (not examined). New commands run: oops, -wblock, plot devices, portableFonts.

## 0.21.0 (checked 2026-11-28, from 0.20.1)

`cadcraft-cli commands` lists **483 ids** (457): 26 added, none removed, 26 with changed parameters. 52 ids run headless (46 pass, 6 odd, 0 fail). Regression of the six sample drawings, old vs new: entities the same; the PDF renders differ slightly (a point marker is now a clean disc, a dashed linetype starts at a different phase, shapes sit a little further right on the page).

- **UCS family (new):** `ucs`, `ucs.3point`, `ucs.origin`, `ucs.view`, `ucs.world`, `ucs.z`, `ucsicon`. Every call returns `{ucs:{name,origin,xAxis,yAxis,world}}`; `ucs {"option":"z","angle":90}` rotates it. Named UCS is `{"option":"named","action":"save|restore|delete|list","name":…}` (`option:"save"` alone is refused). `ucs {}` is an error (there is no plain getter: read the state from any UCS call's return). The `x|y|zaxis|face` options say "not available yet".
- **`dist`** now returns `{distance, angle, angleFromXY, dx, dy, dz, ucs:{…}, message}`; with the UCS rotated 90° the world delta (100,50) shows as (50,-100) under `ucs` (re-run here on both CLIs; 0.20.1 has no `ucs` at all).
- **Block libraries (new, headless):** `blocklibrary`, `blocklibraries`, `blocklibimport`, `blockspalette` (returns `{blocks:[{name,description,references}], truncated}`); `blocklibraries add` writes `~/.config/cadcraft/block-libraries.json`.
- **`pdfimport`** (new) and `import {path:"x.pdf"}` (0.20.1: "unsupported file type `pdf`") bring vector PDFs in as editable objects on `PDF_Geometry` (lines and polylines) and `PDF_Text`; a PDF that is only a raster is refused ("the selected PDF page has no editable vector content; scanned drawings need manual tracing"). Text comes back approximate (warning in the result).
- **`properties.set`** takes nested keys `text:{style,justify,oblique,positionX/Y/Z,alignmentX/Y}`, `mtext:{lineSpacing,lineSpacingStyle}`, `dimension:{prefix,suffix,textOverride,textRotation,dimScale,precision,DIM…}` and returns `ignored:[keys no object took]`; `clear:[…]` runs before the values in the same call. New `properties.describe {handles, type?}` (`type` alone returns 0 rows headless: nothing is selected).
- **Arrays:** `arrayrect`, `arraypolar`, `arrayedit` take `keyPoint` (0.20.1 ignores it silently). `trim` defaults `edges` to every object and cuts a polyline at its own crossing; `extend {handle,pick}`. `pline` without a width uses `PLINEWID`. `rectang` area + length works; fillet wins over chamfer. `pagesetup paperUnits:"mm"|"inches"`. `-xref exact:true` (honoured by unload/detach, ignored by `?`). `layerstate.save mask` is honoured (0.20.1 restores everything). `datalinkupdate` gains `errors:[…]`, link paths are relative to the drawing's folder.
- New but only partly shown: `qleader`, `pastetable`, `hatchgenerateboundary`, `extrim`, `-dimstyle save/variables` and `dimstyle.saveas`/`dimstyle.overrides`, `dimoverride.clear`, `layout.newarea`, `menubar`, `toolbar` (headless getters/setters), `-pan {"delta":[10,20]}`. Odd: `wblockpick` runs and prints nothing; `export`/`document.bytes` `warnings` never appeared; `arrayedit replace.keyPoint` could not be exercised; the dynamic-block grip/flip shapes on `blocks.reference.*` are untested (no dynamic block, no way to make one headless).
- Traps: an id starting with `-` must be one shell argument (`--cmd='-pan {"delta":[10,20]}'`); quote `$PWD` inside a `--cmd` string when the path has a space; `list` hides per-vertex polyline widths (read DXF groups 40/41); `-dimstyle annotative:true` shows no flag in `dimstyle.list`.
