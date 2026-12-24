# Version notes

## 0.24.1 (tested 2026-11-15, from 0.24.0)

Catalogue: **1430 ids** (+9, 0 removed, 57 with changed `params` wording). Regression (5 cases + 5 conversions):
identical apart from `created` timestamps, PDF sizes off by 1-2 bytes and `%%Creator` / XMP ids.
New ids, all run: `paraStyle.edit` (rename + sparse attributes in one undo step; 0.24.0 only knows `charStyle.edit`),
`type.dynamicText` (on/off, `wordGap`, `lineGap` on area type, returns `fitScale`), `symbol.sortByName` (case-insensitive),
`select.object.notAlignedToPixelGrid`, `script.engines` / `script.engine.drop` (named `#targetengine` engines, heap limit 64 MiB, at most 8).
Not called (ui:true): `ui.paraStyleOptions`, `ui.paraStyleOptions.resetPanel`, `window.control.options`.
Behaviour:
- `edit.paste`, `pasteInFront`, `pasteInBack` take `artboards: [index, ...]` (**0-based**); 0.24.0 silently ignored the key and pasted once. An index the document lacks is refused.
- `document.open` now imports PSD layers (0.24.0: one flat layer). Hidden layers are left out with a warning unless `hiddenLayers: true` (they arrive hidden). `layers: false` still opens the merged image.
- `document.exportPdf` `longPagesInPoints: true` writes a 20000 pt page as MediaBox 20000 with no UserUnit; the default is unchanged (UserUnit 1.389, MediaBox 14398.848). 0.24.0 rejects the key.
- `document.info` has a `gradientObjects` section. `graph.create` / `graph.setType` refuse wrong-typed params; `axisMin` / `axisMax` accept `null` (calculated). `text.create` gains `fit: block`, `wordGap`, `lineGap`. `script.run` `maxFuel` defaults to 1,000,000,000.
- Trap: a key that an older CLI ignored may now be honored or refused, so re-check old recipes.
Not tested: any `ui.*` id, Energy Beams library, SVG/EPS import hardening, conic gradient sweep, threaded frames, print/package.

## 0.24.0 (tested 2026-11-11, from 0.22.0; 0.23.0 was not tested on its own)

Catalogue: **1421 ids** (+488, 0 removed, 134 changed). Regression (5 scripted cases + 5
conversions, 0.22.0 vs 0.24.0): identical apart from the items under "Behaviour".

**443 of the new ids are desktop UI commands** (`"ui": true` in `commands`): `window.*`, `view.*`,
`ui.*`, `file.openRecent1…30`, `align.*` buttons, `select.recall*`, `type.recentFont*`,
`shortcuts.*`, toolbar items. Headless they refuse with
`` `<id>` is a desktop UI command (`ui: true`); start `vectorcraft --control 7979` and use `vectorcraft-cli mcp --connect` ``.
Run them only against a live app (see `cli.md`, "Live app"). Live round on a hidden display:
98 verified, 67 returned data, 113 ran, 156 refused, 9 skipped. Refusals are mostly empty slots
in a fresh profile (`no such user library`, `no such recent file`, `no such recent font`).

### Desktop UI ids that work live (state read back with `inspect_ui`)
- **View:** `view.grid`, `view.rulers`, `view.outline`, `view.artboards`, `view.boundingBox`,
  `view.snapToPoint`, `view.trimView`, `view.presentation`; `view.setZoom {zoom:200}` → zoom 2.0;
  `view.zoomIn/zoomOut`, `view.goToArtboard`, `view.firstArtboard`; `view.goto1…25` jump to views
  saved with `view.saved.new {name, center:[x,y], zoom}`.
- **Align buttons:** `align.horizontalLeft/Center/Right`, `align.verticalTop/Center/Bottom`,
  `align.horizontalVerticalCenter` move the selection (history "Align"). The 8
  `align.distribute*` buttons refused even with two objects selected: use `object.distribute`.
- **Selections:** `select.save {name}` then `select.recall1…25` → `{count}`.
- **Panels and toolbars:** `window.panel.activate|close|dock|float {panel:"layers"}`,
  `window.panel.collapse`, `window.toolbar.new {name}` / `.rename {name, to}` / `.duplicate`,
  `window.taskBar`, `window.helpBar`, `window.toolbarAdvanced`, workspaces.
- **Type buttons** (type selected): `type.bold`, `type.alignCenter/Right`, `type.justifyLeft`,
  `type.applyBullets {bullet:"dot"}`, `type.applyNumbers {numbers:"arabicPeriod"}`, hyphenate.
  `type.italic` after `type.bold` is refused when the family has no Bold Italic.
- **Shortcuts:** `shortcuts.set {id:"view.zoomIn", shortcut:"Cmd+Shift+9"}` switches the set to
  "Custom"; `shortcuts.reset`; `shortcuts.preset {name:"Classic Defaults"}`.
- `addon.pathtools.cornerTool` / `sharedEdgeTool` select those tools with their options.

### New ids that work headless (each read back)
- **SVG filters:** `svgFilter.define {xml:"<filter id=\"f1\">…</filter>"}` → `{name}`;
  `svgFilter.apply {name}` on the selection wraps it in `<g filter="url(#filter-1)">` with the
  filter in `<defs>`; `svgFilter.list`, `svgFilter.delete {name}`, `svgFilter.import`.
- **Spelling:** `text.spelling.check` → `{words, more}`; `text.spelling.suggest {word}` →
  `{suggestions}`; `addWord`, `removeWord`, `changeWord`, `editDictionary`, `ignoreAll`,
  `dictionary` (the user dictionary lives in the app's config folder: use an isolated HOME for tests).
- **Composite fonts:** `type.compositeFonts.set {fonts:[{name, parts:{roman:{font}, kanji:{font}, …}}]}`,
  `.list`, `.export {path}` (`.vccomposite`), `.import {path}`.
- **Style libraries:** `charStyle.load`, `paraStyle.load`, `textStyle.loadAll` copy styles from
  another document → `{added, existing, skipped}`.
- **Scripts:** `script.run {source}` → `{changed, console, log, fuelUsed, hostCalls, dialogs…}`;
  `script.console`, `script.console.clear`, `script.listInstalled` (Scripts folder), `script.stop`.
- **Preferences:** `prefs.export {}` → `{count, data}` (JSON text); `prefs.import {path}` →
  `{imported}`. Trap: `prefs.export {path}` failed with "No such file or directory" for an existing
  folder; export without `path` and write `data` yourself.
- `engine.apiReference` → Markdown reference of every command that has a parameter schema.
- `object.setPixelAligned {ids}` snaps to the pixel grid: a 1 pt-stroked rect at 100,100 exports
  at `x="100.5" y="100.5"`.
- `document.compare {path: png}` compares the artboard render with a PNG → `{rmse, over, total,
  threshold}` (visual regression check).
- **3D assets:** after `effect.apply {effect:"threeD.revolve"}`, `assets.add3D {ids}` →
  `{assets:[id]}`, `assets.set3DFormat {assets, format:"obj"}`, `assets.export3D` writes
  `.obj` + `.mtl`.
- `actionSet.read {path | data}` parses an `.aia` action set without running it → `{set,
  version, actions:[{name, steps}], unread}` (unread lines are listed, so a broken file is diagnosable).
- `symbol.instance.resetTransform {ids}` undoes scaling of an instance (250×120 → 100×80);
  `symbol.instance.selectPart` needs `symbol.options {type:"dynamic"}` first, and a one-shape
  symbol's art is the root path `[]` (`[0]` is refused).
- `text.setPathHandle {id, anchor, which:"in"|"out", x, y}` reshapes the path under type on a path.
- `artboard.rename {index, name}`, `artboard.switchOrientation` (612×792 → 792×612).
- `edit.newDocumentFromState` makes a new document from a history state.
- `plugin.safeMode`, `plugin.setEnabled {id, enabled}`, `plugin.clearCache`, `effect.deferredStatus`.

### Behaviour and parameter changes
- **CMYK display color changed:** CMYK `{c:0,m:60,y:90,k:0}` renders `#f88538` (0.22.0:
  `#f17921`). Exports of CMYK art to SVG/PNG differ by up to 23 per channel.
- **`.ai` save keeps live type** in the editing data: 0.22.0 warned "type is written as its
  outlines"; 0.24.0 has no warning (file 17.9 → 16.3 KB in the test).
- **Artboards:** `artboard.new {side:"right"|"left"|…, beside: index}`,
  `artboard.duplicate {selectedArtboards, side}`; `edit.copy/cut {selectedArtboards}` and
  `edit.paste {artboardsAt}` move artboards with their art (0.22.0 refused these params).
- `select.font {family, style?, scope:{artboards:[…]}}`.
- `text.setFormat` gained `antiAlias`, `listLevel`, `listAlign`, `numbers`, `bullets`, `kinsokuType`.
- `type.insert` gained `code` / `unicode` (insert a character by code point).
- `effect.setParams {index, threeDType: plane|extrude|revolve|inflate}`.
- `print.setup` settings keep `copiesPerSheet`, `gutter`, `tiling` (0.22.0 dropped them silently).
- `prefs.set {documentUnits}`; `document.exportDxf {dxfPreset: "cnc"}` writes AC1015 (default AC1032).
- New result fields: `document.info.patternObjects`, `assets.list[].format3D`, `plugin.list`
  (`safeMode`, `disabled`, `settings`, `permissions`, `commands`), `clipboard.importText`
  (`columns`, `rows`), and `notChanged:{hidden, locked}` on `edit.colors.*`, `paint.invert`,
  `paint.complement`, `recolor.apply`.
- `document.open` documents `importer`, `params`, `legacyNameEncoding` (Shift-JIS/GBK/Big5 names);
  not exercised.
- Trap: 12 appearance/paint/transparency ids mention `exceptions` in their parameter text, but
  `exceptions` is refused as a parameter on both builds. It describes skipped objects only.
- `text.createInPath` returns the path's bounds, not the new type's.

## 0.21.1 (tested 2026-11-05)

Catalogue: **918 ids** (+7, 0 removed, 67 `params` doc strings changed). Regression (5 scripted
cases + 5 conversions, old vs new CLI): identical output apart from the items under "Behaviour".

### New ids (all run headless; see `command-catalogue.md`)
- `addon.document.batchTraceFolder {folder, destinationFolder, preset?, expand?, format?}` — trace
  every image in a folder; never overwrites (`name-2.svg`); non-images are skipped silently; the
  Default preset traces black-and-white.
- `addon.select.byArtboards {artboards:[i…], relation?: overlap|inside|outside}` → `{count}`.
- `addon.type.textTweaker {id, attribute, from, to, shape?}` — ramps one character attribute
  letter by letter (spaces skipped by default); text stays live.
- `select.globalEditExclude {id}` — drop one object from an active Global Edit; it ends when
  fewer than two remain.
- `select.same.textFillAndStrokeColor {}`.
- `text.glyphAlternates {id, start}` / `text.setGlyphAlternate {id, start, gid|null}` — OpenType
  alternates per character (Glyphs panel). Verified by render: Source Sans 3 g→769 and a→710 give
  single-storey forms. A gid not in the list is refused.

### Behaviour and documented-parameter changes
- **8-digit and 4-digit hex colours are refused** everywhere a colour is taken (`#ff000080` →
  `invalid parameters for \`paint\`: bad color`). Use `#rrggbb` plus an opacity parameter.
- `.ai` export now embeds Illustrator editing data (PieceInfo / AIPrivateData; file grew 5.2 →
  9.0 KB in the regression case).
- `document.json` reports `version: 2` (was 1); object structure unchanged.
- Ruler guides: `edit.cut`/`edit.copy` take selected guides along; `edit.clear {guides:true}`.
- Threaded stories: `text.getRange` and `text.setRangeStyle` take `story: true`; `select.all`
  in threaded text selects the whole story; `text.editRange` takes `clear: [ids]`.
- `object.transformEach {relative}`, `file.saveCopy {precision}`.

## 0.21.0 (tested 2026-11-04)

Catalogue: **911 ids** (0.17.0 had 811; 100 added, 0 removed, 142 `params` doc strings changed).
Full diff in `../version-diff.md` and the raw dumps beside it; added ids listed below.

### New: `addon.*` family (59 ids)
Packaged multi-step commands, first seen in 0.21.0:
- `addon.arrange.*` — grid, groupOverlapping, randomizeOpacity, replace, size, sort, swap
- `addon.cleanup.*` — alignInPlace, breakText, check, combineText, deepUngroup, fix, joinText,
  rejoin, removeBreaks, replaceFonts, resetTextTransform, show, simplify, splitText
- `addon.color.*` — applyNearestSwatch, filter, nearestSwatch, printFixes, select, swatchLegend
- `addon.document.*` — exportAllOpen, saveTimestampedCopy, symbolsFromLayers
- `addon.pathtools.*` — addPoints, close, corner, cornerRemove, cornerSet, crossings,
  divideDashes, equalize, erase, expandDashes, extend, inspect, mergeEdge, movePointsTogether,
  removeKeepShape, setAnchor, shape.convert, shape.create, shape.set, slideAnchor, smooth
- `addon.pen.*` — append, close, closeJoin, nextSegment, removePoint, reshape, segment, togglePoint

### New: core commands (41 ids)
- compound shapes: `object.compoundShape.make | .setMode | .release | .expand`
- gradient presets: `gradient.presets.apply | .delete | .list | .save`
- brush libraries: `brush.addFromLibrary | .libraries | .library | .loadLibrary | .saveLibrary`
- symbols: `symbol.exitEditing`, `symbol.instance.reset`, `symbol.instance.setAppearance`,
  `symbol.unused`
- type: `text.convertListToText`, `text.reshapePath`, `text.startList`, `text.thread.break`
- document: `document.exportPresets.export|import`, `document.switchUnits`
- styles: `charStyle.edit`, `charStyle.unused`, `paraStyle.unused`
- image trace: `imageTrace.presets.delete|save`
- view: `view.capsLock`, `view.snapToGlyph.options`
- misc: `artboard.deleteEmpty`, `path.averageJoin`, `select.same.linkBlockSeries`,
  `shaper.releaseSource`, `variable.saveLibrary`

### Documented-parameter changes (142)
Largest: object 31, path 9, text 9, document 8, symbol 8, appearance 7. These are additions to
existing parameters rather than renames; re-read the `params` string of a command before passing
new options. Full list: `../out/ids-changed.txt`.

## 0.22.0 (tested 2026-11-06)

Catalogue: **933 ids** (+15, 0 removed, 16 `params` doc strings changed). Regression (9 scripted
cases, 36 outputs, old vs new CLI): 29 identical. The 7 differences are the document model's
`"version"` 2 → 3 (appearance, shapes, symbols, text, pathfinder), a creation timestamp that moved
by 1 s, PDF sizes +1 byte, `.ai` +280 bytes (Illustrator PieceInfo) and `.eps` +6 bytes; no geometry,
text or paint change.

### New ids (all run headless; see `command-catalogue.md`)
- `addon.shapes.rectangle|ellipse|polygon|star|spiral|box3d` — the scriptable shape tools: `{x,y,width,height,radius,radii,startAngle,endAngle,arcMode,rotation}` for the box shapes, `{cx,cy,radius,sides|points,radius1,radius2,turns,divergence,innerRadius}` for the round ones → `{id}`. Rectangle, ellipse and polygon stay live shapes (`kind.live.shape`, editable with `addon.shapes.configure`); star, spiral and box3d arrive as paths (10, 13 and 12 anchors for the default settings), with the requested extents (a 200×120 rectangle at 100,100 spans x 100-300, y 100-220).
- `addon.shapes.configure {ids, radius|radii, sides, isStar, spokeRatio, turns, divergence, innerRadius, angleX/Y/Z, parallelX/Y/Z, arcMode, reset}` → `{updated}`: `radius:40` gave `radii:[40,40,40,40]`, `sides:8` took a hexagon to 8 anchors, `reset:true` returned the radii to 0.
- `addon.color.fillToStroke` / `addon.color.strokeToFill {ids?|id?, skipNone?}` (Swap Fill and Stroke): each takes the other's paint, leaving width, stroke and other objects alone.
- `addon.contour.set {offset, corners, miterLimit}`: adds a copy above the selection carrying a **live** `path.offsetPath` effect (`{offset:8.0, joins:"round", miterLimit:4.0}`, nothing baked). It takes **no id parameters** - select the paths first.
- `addon.select.byLinkStatus {status, ids?, add?, zoom?}` → `{count, selected, skipped}`: `"linked"` found the placed PNG (id 2), `"embedded"` nothing.
- `addon.type.releasePath {mode?: both|path|text, keepOriginal?, ids?}` → `{ids, paths, texts}`: type on a path became point type (id kept) plus the path (new id).
- `document.move {from?, to}` → `{index}`: moves a document tab; with documents DocA, DocB, moving index 1 to 0 made index 0 read back as DocB.
- `stroke.weightUp` / `stroke.weightDown {ids?|id?}`: step one stroke weight per call (1 → 2 → 3 pt, then back to 2), a quarter unit below 1 pt.

### Changed ids (run headless)
- `addon.pathtools.cornerSet` gained `every: all|odd|even` (and per-item `items`): `every:"odd"` on a hexagon rounded 3 of its 6 corners (`{corners:3}`, 6 → 9 anchors).
- `document.export` and `document.exportSelection` document `ppi` as raster pixels per inch, winning over `scale` (exportSelection gains it): a 612×792 document exported at 1224×1584 at `ppi:144`; a 201×101 selection at 402×202.
- `library.add` adds a plain solid colour with `color`, and keeps a spot swatch with `color` + `swatch` + `tint`: the entry came back as `{name:"SpotTint", hex:"#00aa00", spot:"SpotGreen", tint:0.5}`. `library.get` colours now carry `spot` and `tint`; `library.use {kind:"fillColor", item:"LibGreen", ids}` painted the selection.
- `object.blend.spine.moveAnchor` gained `with: [index…]`: moving anchor 0 of a blend with `with:[1]` created the spine (`subpaths[0].anchors [[100,60],[400,60]]`, `keyAnchors:[0,1]`).
- `text.tabs.set` requires string `align`/`leader`/`alignOn` and refuses an empty `alignOn` ("`alignOn` cannot be empty"); two stops (decimal/"." at 100, centered leader at 200) read back from `text.tabs.get`.
- `path.joinScrub` joins two open paths near each other, or trims two crossing ones and joins at the crossing. **Select the paths first**: without a selection it answers `{id:null}` and changes nothing; with them it returned `{id:2}` and one 3-anchor path.
- `addon.cleanup.removeBreaks` removes the real U+2028: "Line one<U+2028>line two" became "Line one line two" (`{removed:1}`).
- `variable.loadLibrary {path|xml|dataBase64}` replaced an empty document's variables with the saved library's (`variables:["Title"]`).
- `addon.document.batchTraceFolder` traced a folder of one PNG into `.vectorcraft`, `failed: []`.
- `links.findFiles {folder}` answers at once with the search state (`state:"searching"` on a first call); a headless run ends before the thread finishes, so found files were not observed headless.
- `text.convertListToText` answered `{converted:0}` on plain paragraphs; no headless command makes a list paragraph yet, so its effect on a real list was not observed.
- `attributes.set` wrote `url` and `imageMap`, read back by `attributes.info` (URL also joins `recentUrls`); `path.freehand` accepts pressure/tilt points and smooths them (three points → a 2-anchor path).

### Behaviour notes for CLI/MCP
- The saved document model is `"version":3`; 0.21.1 reads 2.

## 0.25.1 (checked 2026-11-30, from 0.24.1)
`vectorcraft-cli commands` lists **1641 ids** (1430 in 0.24.1): 213 added (86 of them `ui: true`), 2 removed (`window.toolsBesideCanvas`, `ui.imageTracePresetDialog`), 472 changed (parameter text or label). 685 added/changed ids were run: 626 pass, 22 odd, 37 untested, 0 fail. Headless ids on both CLIs by two DeepSeek sessions, the 158 live ids on a private hidden display; spot-checked here (`symbol.new keepArt`, `document.info`, the removed ids). Of the 472 changed ids, about 440 ran identically on old and new (text only).

### New families (exact shapes worked)
- **addon.cutting:** `banner {hem,grommets,spacing,…}`, `bridges {width,count,direction,keepOriginal}`, `nest {roll,width,height,margin,spacing,rotate}`, `weed {margin,box,…}`.
- **addon.packaging:** `roles`, `setRole {role,ids,overprint}`, `setRoleSwatch {role,swatch}` (needs a **global or spot** swatch), `check`, `fold {ids,base,amount}`. They act on the selection: call `select.none` first or you get "No cut lines are in the document".
- **addon.image:** `colorMask`, `applyColorMask`, `removeColorMask`, `removeBackground {background:"edges"|"corners"|"colors",tolerance,softness,ids}`.
- **addon.pathtools:** `boundingCircle`, `boundingRectangle`, `inscribedCircle`, `commonTangents`, `tangentCircle`, `bridge {radius,gap}`, `trim`. **addon.units:** `convert {value,unit}`, `selectionSize` (takes no params).
- **color:** `contrast {color,against}`, `format {color,notation}`, `parse {text}`, `used`. **info.readout**, **appearance.setNewArt**, **brush/pattern/symbol placeArt**, **object.tag.* / tags**, **object.objectsOnPath.***, **artboard.align/distribute/distributeSpacing**, **file.newProfiles**, **file.info.templates/saveTemplate/applyTemplate** (`mode` required, no `data`), **imageTrace.presets.export/import**, **document.preflight/psdInfo**, **paint.freeform.*** (select the object and `paint.editGradient {kind:"freeform"}` first), **path.quickPen/quickPenLength/…**, **plugin.*** (needs a .wasm), **recolor.pickTheme/weigh**, **script.run/grants/revoke/startup.run**, **stroke.arrowheads.***, **threeD.*** and **type.*** (kinsoku sets, dynamic text presets), **variable.*** (define/import/setBinding), **view.proofSetup.***, **webExport.***.
- **Live (ui) ids:** `align.toArtboard|toKeyObject|toSelection`, `learn.*` (tutorials: `learn.list`, `openSample`, `markStep`, `finish`), `help.discover/search`, `shortcuts.list/set/exportText`, `toolbar.addCommand/renameCommand/removeCommand`, `window.arrange.tile {layout:"grid"}`, the Actions panel family (`ui.action.new` starts recording: call `ui.action.stop` first), and about 60 `ui.*` dialog ids (they return `null`; read `inspect_ui.dialogs`).

### Behavior changes (not only text)
- `symbol.new {keepArt}` is accepted; 0.24.1 refuses it (`unknown parameter "keepArt"`).
- `type.dynamicText` now works on point type (0.24.1: `select type on a path or area type`).
- `object.envelope.setMeshPoint` converts a warp envelope to a mesh (0.24.1: `not a mesh envelope`).
- `document.info`: `brushNames` is **empty** on a fresh document (0.24.1 listed 14); brushes are under a new `brushes` key; new keys `imageObjects`, `pathArea`, `fontDetails`, `selectedArtboards`, `unitId`. `document.formats` 29 → 35. `document.pdfSettings` `output.profiles` default `null` (was `"none"`).
- `edit.findNext/findReplace` return `{count,end,index,selected,start}` (0.24.1: `{id}` / `{count}`); `edit.paste*` return `warnings: []`; `livePaint.info` returns full appearance per edge.
- Open question: `object.pattern.replaceArt` and `brush.replaceArt` report success but the old art was still there afterwards (added, not replaced); not reproduced by hand.

### Traps
- Many ids fail on the first missing parameter only. `object.mesh.*` needs `object.mesh.create {rows,cols}` first; `object.blend.setEasing` needs a blend made with `orientation:"path"`; `text.glyphCategories/similarFonts` need a family from `text.fontList` (Arial is not installed headless); `file.recovery.*` needs a Preferences setting.
- Not run: `css.exportFile`, `file.export.png`, `ui.actionSet.load`, `ui.runScript` (native dialogs wedge the channel), `ui.installPlugin` (native chooser), `file.export.svg.browser` (launches a browser). Untested for want of a fixture: plug-ins (.wasm), library files, fonts, a second open document.

## 0.25.2 (checked 2026-12-03, from 0.25.1)
`vectorcraft-cli commands` lists **1641 ids**, the same as 0.25.1: 0 added, 0 removed, **6 changed** (parameter text only: `document.open`, `object.pathfinder.divide`, `livePaint.make`, `livePaint.merge`, `livePaint.gapOptions`, `ui.livePaintGapOptions`). The old-vs-new regression (5 scripted cases, 5 conversions, 30 sampled ids) was identical apart from timestamps, PDF IDs and a one-byte generator string, and the 5 exported PNGs had 0 differing pixels. Eight test tasks produced 187 result lines: 155 pass, 26 odd, 2 fail (stale skill statements, now fixed), 4 untested. A statement-by-statement check of the other reference files found 9 stale statements out of 530 (fixed). The work was done headless on both CLIs, plus live checks on a private hidden display, by four DeepSeek sessions; the boundaries were re-run here.

### Changed behaviour
- **`document.open` `cropTo: "crop"`** now skips the editing data of a PDF-compatible `.ai` or a PDF with editing data and imports the PDF part at the CropBox (`restored: false`, with warnings). See `import-export.md`.
- **Divide limits** (only when open paths are selected) and **Live Paint limits** (always): new refusals, art and undo unchanged, exact trip points in `drawing.md`. 0.25.1 accepted every oversized input it was given, and its gap closing with 131,072 pieces did not finish in 300 s.
- **Shape Builder on dense art** returns empty regions instead of building a huge map; `merge` then says "Shape Builder: no region under the pointer". See `drawing.md`.
- **Export:** very large rasters are scaled down with a warning instead of dropped; dash patterns longer than six lengths are written as filled outlines in `.ai` editing data, with a warning. See `import-export.md`.
- **Live app:** the Gap Options preview error goes to the status bar; `answer_dialog` with `set` and `action` in one call works but reports a false "no hosted dialog is open"; Ctrl+0 fits the artboard; zoom ids keep the view center. See `cli.md`.
- No difference found for thin-stroke miters, gradient-mesh PDF joins, story-text variable bindings or normal dash patterns. Layered TIFF import, wheel zoom and panel docking were not tested (no layered TIFF fixture; the control channel has no wheel or drag).

## 0.25.3 (checked 2026-12-07, from 0.25.2)
**1686 ids**: 45 added, 0 removed, 100 with changed parameter text. The scripted regression differed only in timestamps, version strings and one real change: stars are now saved as live shapes (`live: {shape:"star", points, r1, r2, xf}`).

### Changed behaviour (old vs new)
- **DWG:** `document.exportDxf {"format":"dwg"}` now writes a real DWG. 0.25.2 ignored `format` and **wrote DXF text into the `.dwg` file**: check old output for the `AC10..` magic. `document.export` and `convert` write `.dwg` and `.pct`; `exportDxf` takes `groupBlocks`.
- **WebP** now embeds a color profile by default (larger file); `{"embedIcc":false}` gives the old size.
- `document.export` takes `svg:{"units":"mm"|"px"}`. `file.new` takes `presetCategory` and refuses fractional `artboards`.
- `file.print` takes `maxPages`: a job with more pages returns its count and writes no file.
- New keys: `onLayer` on `shape.*` and `path.create`, `parent` on `text.create`, `fine` on nudge, `style` on `object.vectorHalftone`, `points`/`ratio` on `object.setLiveShape`, `fileAccess:false` on `command.batch`. `recolor.apply` now reports `swatchesNotFound` (0.25.2 silently ignored `swatch`).
- Unknown keys: `text.create`, `shape.*` and `file.print` refuse them; `paint.setFill` and `object.rasterize` ignore them silently.
- `shape.star` takes `cx, cy, radius1, radius2, points, rotation`.

### New ids, headless
- **addon.arrange:** `artboardGuides {offset}`, `groupRows`, `match {source,size,reference}`, `offset {gap,order}` (spaces by visual bounds, then whole points), `markBounds {style,color}`.
- **addon, other:** `cleanup.releaseAll {groups|clipGroups|compoundPaths}` (all omitted does nothing; all false is refused), `color.randomFill {scheme,seed,min,max}`, `color.screenMarks`, `document.floodFillArtboards`, `select.editPointsOnly`, `type.fontSheet {families|filter,columns}`, `type.numbers`.
- **Vinyl cutting:** `cut.machines`, `cut.preview {machine}` (returns geometry), `cut.dryRun` (returns the HPGL transcript), `cut.export {machine,path}` (writes that transcript; nothing is sent to a device).
- **Objects, strokes, files:** `object.newGroup {compound?}`, `object.stepAndRepeat {rows,columns,gap}`, `stroke.widthProfile.move {name,to}` / `.rename {name,to}`, `clipboard.importCad {dataBase64,format}` then `edit.paste` (1 DXF unit = 1 mm), `document.setSaved {saved}`, `view.showMissingLinks {on}` then `links.marked`.
- **Concept to Vector:** `conceptVector.providers` / `generate {styles,detail}` / `results` / `insert` / `cancel`, on one selected image; the only provider is offline Image Trace.
- **Other:** `script.palettes`, `script.palette.event {palette,event,control}`, `proof.packs`. `proof.installPack` refuses (downloads are off); `proof.removePack` of a missing pack refuses. `plugin.panelEvent` needs a panel plug-in (not tested).

### New ids, live
`ui.cutDialog` opens the Cut dialog (cancel with `answer_dialog`); `tool.quickPen.arcLarger` / `arcSmaller` run with the Quick Pen selected; `view.curvatureComb` toggles (nothing to see on straight edges); `window.pluginPanel {id}` and `ui.conceptVector` refuse without a plug-in or an image. `prefs.agents` reads the agent settings. Not run: `ui.conceptVector.generate` / `.cancel`, `ui.cutDryRun`.

## 0.26.0 (checked 2026-12-17, from 0.25.3)
**1719 ids**: 33 added (19 headless, 14 `ui: true`), 0 removed, 255 with changed parameter text (4 wording-only; 115 new/removed/renamed parameters or return fields; 136 behaviour/default text). `ui: true` ids 540 → 554. Parameters added in 0.26.0 are rejected as `unknown parameter` by 0.25.3 — or, for a few ids (`document.export`/`serialize`, `object.setBounds`, `text.setStyle`, `paint.editGradient`, `paint.setGradientGeom`, `object.expand`, `object.rasterize`, `flattener.preview`, `print.setup` nested keys), silently ignored by 0.25.3: do not read rc 0 on 0.25.3 as proof a key existed.

### New ids, headless (19)
- **Smart connector:** `connector.create {start, end, route?: "straight"|"curved"|"elbow", arrow?} → {id}` — an endpoint is `[x, y]` or `{object, port}` (`port` top/right/bottom/left/center); the path follows bound objects (after `object.move` the `connector.get` points moved). `connector.get {id} → {id, route, start, end, points}` — a free-point endpoint comes back as `start: null` (the point is in `points`).
- **Cutting marks:** `cut.marks {system?: "silhouette"|"silhouette-4"|"roland-3"|"roland-4", margin?, artboard?} → {layer, ids, system, origin, width, length, changed}` — creates a "Registration Marks" layer (locked); margin 0.25–100 mm; second identical call `changed:false`.
- **Repeater:** `object.repeater.make {ids:[boundary, shape…], boundary?} → {id}` (`boundary` must be in `ids`; defaults gap = cell/4, `clipped:true`, `content:100`; result stays selected); `object.repeater.info {} → {repeaters:[{id, boundary, shapes, copies, extentW, extentH, spaceX, spaceY, shiftX, shiftY, content, angle, clipped, fixedTileCount, verticalFirst, flip*}]}`; `object.repeater.options {ids?, extentW, extentH, spaceX, spaceY, shiftX, content, angle, …} → {changed}`; `object.repeater.tool {} → {}` (switches the active tool; the canvas click is untested).
- **Path editing:** `path.editSegment {id, subpath?, segment, operation:"delete"|"straighten"} → null` — straighten drops the segment's two handles; **delete on an open path splits the object into two objects**; a closed triangle opens; live rectangles accepted.
- **Type:** `select.typePath {ids, mode?: "set"|"add"|"toggle"} → {count, ids}` — selects the fill/stroke rows of area type or type on a path (`object 2 is not area type or type on a path outside perspective` for point type and rectangles).
- **Gradients:** `gradient.selectMidpoint {index|null} → {index}` — picks the midpoint after a stop, `null` clears it (on a solid fill `{index:null}` returns rc 0).
- **Spelling dictionary:** `text.spelling.exportDictionary {words?} → {data}` (lower-cased, sorted, `\n`-terminated); `text.spelling.importDictionary {path?|data?|dataBase64?, preview?} → {words, added?}` — persisted to `$XDG_CONFIG_HOME/vectorcraft/Custom Dictionary.txt` even headless.
- **PPD:** `print.ppd {path} → {path, nickname, languageLevel, resolution, defaultPageSize, pageSizes:[{name, label, width, height, edges}]}` (`edges` = `[left, top, right, bottom]` mm from ImageableArea).
- **Font design:** `document.importFontOutlines {path, characters}` (or `name` + `dataBase64`) `→ {glyphs, index, warning}` — opens a new drawing, one `U+XXXX` artboard per character, saves settings under `unknown.vectorcraftFontDesign`. `document.setFontSettings {family, sequence?, baseline?, pairs?, sample?, autoSpace?, margin?, features?}` replaces them (omitting `features` clears `glyphMetrics`/`trueTypeBearings`; `pairs` is a string `"AB -34, BA -67"`). `document.fontCoverage {characters, sequence?} → {glyphs, missing, unsupported}` (`glyphs` = all mapped glyphs; `unsupported` = control chars). `document.suggestKerning {sequence?, baseline?, pairs?, sample?, autoSpace?, margin?, features?, gap?} → {pairs, unmapped, atCapacity}`. `document.groupKerning {left, right, adjustment, pairs?, sequence?} → {pairs}` — pure calculation, no save/undo; pass `pairs` to `setFontSettings`. `document.exportFont {format, family?, sequence?, baseline?, pairs?, sample?, autoSpace?, margin?, features?, path?, acknowledgeLoss?}` — ttf/otf/woff/woff2/svg/ufoz/png, writes `{bytes, format, glyphs, path}` (no path → `dataBase64`); `family` required unless saved; over the imported source needs `acknowledgeLoss:true`.

### New ids, live (14, untested headless; run live on 2026-12-17 — see `0.26.0 live ids` below)
`type.createFont` (replaces the Create Font dialog), `ui.collectForExport`, `ui.quickActions.add` / `.remove` / `.move` / `.reset` / `.list`, `ui.threeDMaterials`, `ui.transform.scalePercentage`, `window.focusSelectionProperties`, `window.workspace.export` / `.import` / `.options` / `.setUnits`. Headless refusal text: `` `<id>` is a desktop UI command (`ui: true`): it needs the open VectorCraft window: open VectorCraft, let agents use it (Let AI agents use this window in Preferences › AI Integrations, or with the suite's AI-MCP flag the ArtCraft Launcher's Settings › AI agents switch) and run `vectorcraft-cli mcp` without --headless or automation roots ``.

### Changed ids (old vs new)
- **Document/file (verified):** `document.export`, `document.serialize`, `document.exportSelection`, `document.exportForOffice` take `richBlack` (RGB raster; uses `blackOutput` pref; 0.25.3 accepted silently); `document.open` takes `layerComp`, `svgSizing:"legacy"|"standard"` (unitless SVG at 75% standard: 100×80 → 75×60) and `textAsDefault`; `document.save` takes `useRememberedOptions`, `rememberCompression`; `document.exportEps` takes `editableEps`; `document.psdInfo` returns `layerComps`, `layerCompsError`; `command.batch` takes `requireSavePath`; `edit.paste` reply adds `profileMismatch[].blackPointCompensationSkipped`; `recolor.pickTheme` returns `clipWorkLimited`.
- **Shapes/transform:** `shape.polygon` `edgeLength` (`radius` optional), `shape.star` `edgeLength` (`radius2` defaults to half `radius1`), `shape.circleThroughPoints` `diameter`/`radius`/`angle`, `shape.arc` `easeEnds`; `object.rotate` `pivot:"shape"|"box"`; `object.transform`/`rotate`/`scale`/`reflect`/`shear`/`transformAgain` `guideBox`/`guideLines`; `object.setBounds` `basis:"box"|"page"`, `origin`, `clampPreview`; `object.setLiveShape` `recoverRoundedCorners`; `artboard.move` `matchedArt`.
- **Objects/paths:** `object.stepAndRepeat` `cutLayer`, `cutStroke`, `spacing:"bounds"|"contour"`, `bridges` (return adds `cutIds`); `object.pathfinder.*`, `object.expand`, `object.expandBrush`, `object.compoundShape.expand`, `object.envelope.expand`, `object.path.outlineStroke`, `object.flattenTransparency`, `effect.expandAppearance`, `type.createOutlines`, `object.rasterize`, `addon.cleanup.check`/`show`/`fix`, `addon.cutting.weed`, `shapeBuilder.copyRegion`, `flattener.preview` take `trimInnerStrokeLobes` (some add return `warning`; 0.25.3 `object.pathfinder.*` refused the key); `object.blend.options` `starts`, `object.blend.spine.reshapeSegment` `keepAngles`; `object.vectorHalftone` `screening:"am"|"hybrid"|"scattered"`, `minDot`, `spread`, `seed` (return `dots` still there); `object.mesh.create` return `skipped`/`warning`/`warningDetails` (`index` still there); `object.mesh.setPointColor`/`addLine` `swatch`, `tint`.
- **Paint/appearance/effect:** `paint.setFill` gradient `kind:"contour"` + `contour:{direction, distance}` (needs `showContourGradient` pref via `prefs.set`; 0.25.3: `unknown gradient kind \`contour\``); `paint.editGradient` `contour`, `stop` (0.25.3 accepted and ignored `stop`); `paint.setGradientGeom` `typePath`; `paint.freeform.addPoint`/`setPoint`/`selectPoint`/`deletePoint`/`addLine`/`splitLine` `typePath` (+ `colorMode` on `setPoint`, `item` on `selectPoint`); `appearance.targetContents` `displayed` (+ return `ids`), `appearance.copyFrom` return `ids`; `effect.setParams` `itemFallback`; `pattern.options` `proportional`; `attributes.info` return `symbolPart`; `view.separationsPreview` `colorSinglePlate` (+ return); `guide.list` return `angle`.
- **Text/type:** `text.setStyle` `keepPosition` (0.25.3 ignored it); `text.editRange` `paras`, `ruby`; `text.createInPath` `flip`; `text.setFormat` `mojikumiBeforeRoman`, `mojikumiAfterRoman`; `type.insert` `font`, `style` (+ return `ids`, `warning`); `type.retype` `threshold` (+ return `imagesNotRead`, `imageLettersUnmatched?`; traces text in placed images); `text.glyphCategories` fraction-ligature rule.
- **Print/cut:** `print.setup` `settings.ppd {path, pageSize}`, `postscript`, `dataFormat`; custom width min 72 → 3 pt; `print.preview` `format:"pdf"|"postscript"`, `includeArtboardFill` (return `layout`, `ppd`); `file.print` `dataFormat`, `spoolerCopies`; `cut.preview` `toolAcceleration`, `toolCondition`, `toolDepth`, `registration`, and language values `dmpl`, `cammGx24`, `cammGxPro`; `cut.export` return `waitAtByte?` (only with registration marks in a Silhouette language; not seen in HP-GL/DMPL exports); `cut.machines` machines add `mediaLoad`, `fileExtension`, `speeds`, `acceleration`, `conditions`, `depth`, `setsAcceleration`, `setsCondition`, `setsDepth`.
- **Addons/prefs/live:** `addon.pathtools.trim` `join`; `addon.type.fontSheet` `sizes`; `addon.cleanup.combineText`/`joinText` return `skipped`, `warning`; `type.scaleTextAttributes` return `skipped`, `warning`; `prefs.set`/`prefs.import` return `warnings`; `prefs.agents` `allowAgentControl`, `connectAgents`; `shortcuts.set` Shift modifier; `window.workspace.list` return `current`, `units`, `workspaces`, `custom`; `ui.panelView`/`ui.colorPanel` `popup`, `ui.colorPanel` `hideOptions`, `ui.corners` `recoverRoundedCorners`; `ui.cutDialog` fields `toolCondition`, `toolAcceleration`, `toolDepth`, `connection`, `usbDevice`; `file.saveForWeb` setting names (`view`, `zoom`, `kbps`, `colorSelection`, `path`, `choice`); `ui.widthPointEdit` `choice` replaces `discard`; `ui.perspectivePresetsDialog` `name`; `ui.savePerspectivePreset` drops `__mode`.
- **Behaviour changes (verified):** `brush.freehand {brush:null}` now `` `brush` must be a string ``; `prefs.reset {category:null}` now `` `category` must be a string ``; `paint.complement {ids:null}` now `` ids must be an array of non-negative integer object ids ``; `object.textWrap.options {offset:null}` now `` `offset` must be a number, not null ``; `script.check` rejects explicit `null` with `` `data` must be a string `` (accepts `.js`/`.mjs`); `object.setPixelAligned` keeps a stroke weight below 1 pt; `document.exportPdf` CMYK profile conversion and warnings; `object.align`/`distribute` optical-center alignment; `paint.sampleColor` rewrite; `document.exportForWeb` dither; `tool.options` new dialogs; `file.cancelPlace` also cancels queued pastes; `window.panel.float` Windows note.
- **Help:** `convert` adds `--compress`; readable formats add `.jfif .jfi .jif`; `--safe-mode SUBCOMMAND` and `--allow-plugin-grants` (run/mcp); `mcp` wording: "Let AI agents use this window" in Preferences › AI Integrations, Allow Agent Control on; ArtCraft Launcher › Settings › AI agents only with the suite's AI-MCP flag; closed-app choice wording.

### 0.26.0 live ids (tested 2026-12-17, private display)
Run through `vectorcraft-cli mcp` driving the open window (plain `mcp` with the agents switch on; see `cli.md` 0.26.0 live notes):
- `type.createFont {}` → `null`; opens a non-modal Create Font overlay at the window's top right (not in `ui_inspect` dialogs/floating; Escape and `window.panel.close` do not close it).
- `ui.collectForExport {ids:[2]}` → `{added:1, assets:[3]}`; opens the floating Asset Export panel (`screenshot {window:true, viewport:"assetExport"}`); repeat → `{added:0}` and no new undo step.
- `ui.quickActions.list {}` → `{kind, changed, actions:[{command, label}], more:[{command, label, shown, addable}]}` (a rectangle is kind `path`; nothing selected → `select an object first: …`).
- `ui.quickActions.add {command:"object.rotate"}` → `changed:true`; button labeled `Transform: Rotate…`.
- `ui.quickActions.move {command, by:-1|1}` → `changed:true`, order swapped; past the end → `` `object.rotate` is the last Quick Action already ``.
- `ui.quickActions.remove {command}` → drops the button but reported `changed:false` (odd); again → `the Quick Actions of this selection show no …`.
- `ui.quickActions.reset {kind?}` → `{kind, reset}`.
- `ui.threeDMaterials {}` → `{floating:["threeD"]}`; floating 3D and Materials panel (`screenshot {window:true, viewport:"threeD"}`).
- `ui.transform.scalePercentage {}` → `{dialog:"object.scale"}` (fields `sx`, `sy`, `uniform`, `copy`, `corners`, `objects`, `patterns`, `preview`, `strokes`); `answer_dialog {set:[{field:"sx", value:150}], action:"confirm"}` scaled 160×100 → 240×150; needs a selection (`Nothing selected`).
- `window.focusSelectionProperties {}` → `{field:"rotate"}`; Properties panel with the Rotate field focused.
- `window.workspace.setUnits {stroke?, type?}` → `{workspace, units}`; units: points, picas, inches, millimeters, centimeters, pixels, feetInches, meters, yards, feet (`q` for type only); `null` follows the preference; bad unit → `` `stroke`: unknown unit `q` ``.
- `window.workspace.options {}` → `{dialog:"workspaceOptions"}` (fields `stroke`, `type`; `"preferences"` = follow); OK runs `setUnits`; after switching workspaces the confirm fails `another workspace became current after Workspace Options opened; cancel and open it again`.
- `window.workspace.export {name, path}` → `{path}`; needs a user workspace (``no user workspace `Essentials` `` for a built-in); after `window.workspace.new {name}` wrote a `vectorcraft-workspace` JSON file to `path` (no chooser when `path` is given).
- `window.workspace.import {path}` → `{workspace:"Example Workspace 2"}` (copy renamed when the name is taken).
- `object.repeater.tool {}` then a `pointer_gesture` click (down+up) on the boundary → repeater created (2 shapes, 165 copies); the tool reverts to `selection`.
## 0.27.0 (checked 2026-12-23, from 0.26.0; new native binary and the Linux Flatpak `ai.storyteller.vectorcraft`)

**1740 ids**: 21 added (20 headless, 1 `ui: true`), 0 removed, 109 with changed parameter text;
`ui: true` 554 → 555. The Flatpak CLI (`flatpak run --command=vectorcraft-cli ai.storyteller.vectorcraft …`)
reports 0.27.0 and its `commands` listing equals the native 0.27.0 JSON. `--help`, `convert --help`
and the 34 MCP tools are unchanged (3 tool descriptions edited: `render_preview`/`screenshot`
warnings, `save_file` preview default); `command_run` takes `{id, params}`, as in 0.26.0 (it exists beside
`run_command {command, params}`). Help/catalogue/exit codes of `run`, `convert`, `info`, `--safe-mode`,
`--allow-plugin-grants` are identical old vs new (regression below).

### New ids, headless (20)
- **Path Precision Tools:** `addon.pathtools.centerline {tolerance?, minimumBranchLength?, keepOriginal?, variableWidth?, ids?} → {count, ids}` — filled closed path → unfilled stroked center paths (300×60 rest that became a pill at radius 12; PNG looked at). Refuses a 40×40 rect ("could not decode image: a component is too small to have a centerline") and unfilled/open art ("select closed filled paths"). Works headless with `showCenterlineCommand` still false.
- **Font design:** `document.addGlyphArtboard {character, autoSpace?} → {index}`; `document.addGlyphArtboards {characters|characterSet, autoSpace?} → {indices, unsupported}`; `document.assignFontGlyphs {indices, characters, useArtboardNames?, autoSpace?} → {changed, renamed, uncheckedGlyphs}`; `document.auditFontOutlines {sequence?, baseline?, …} → {issues:[{character,index,message,detail}], weightError, componentError}`; `document.fontCharacterSetCoverage {sequence?} → {sets:[{name, custom, total, mapped, missing}]}` (6 built-ins + custom sets from `setFontSettings {characterSets}`); `document.exportFontCollection {format:"ttc"|"otc", documents?, path?} → {bytes, documents, format, path, styles}`; `document.exportFontSpecimen {…, sizes?, path?}` (US Letter PDF: 29727 B, 1 page, default sizes 72/48/36/24/18/12); `document.exportFont` gains `csv` (spacing proof) and `web` (ZIP with WOFF2, WOFF, CSS, HTML; returns `files`); `document.importFontOutlines` reads WOFF2; `setFontSettings {characterSets}`; `fontCoverage {characterSet}`.
- **SVG Source:** `document.svgSource {} → {uid, revision, identity, source}` and `document.editSvgSource {uid, revision, identity, source, baseSource?}` (or `{recorded}`) → `{changed}` — edits object ids, classes and path data. Verified through headless MCP (`command_run` chain): `id="box" class="c1"` on a rect → `{changed: 1}`, history "Edit SVG Source", export has `id="box" data-vc-explicit-id="true" class="c1"`; stale revision → "The document changed. Refresh SVG Source before editing." `identity` changes per document/run, so it only works inside one session.
- **Repeater:** `object.repeater.sources {id?} → {id, sources:[{id, name, symbol}]}`; `object.repeater.editSources {id?, action:"add"|"replace"|"remove"|"move", symbol?, source?, to?}` (unknown symbol refused "no symbol named `X`"); `object.repeater.geometry.save {id?, name, scope?:"style"|"preset"}` → `{name}`; `.list {scope?}` → `{names}`; `.copy {id?}` → `{format:"vectorcraft.repeater.geometry", geometry}`; `.apply {id?, name?, scope?, data?}` / `.paste {id?, data?}` → `{changed}` (false when same geometry). `make`/`options` take `geometry` (grid default; alongPath, offsetPath, zigZag, waves, concentric, spiral, offsetSpiral, polygonalSpiral, swirlingLines, sunflower, random, dispersed, halton, hammersley, scattered, shapes, template, recursion) plus `pathOptions`, `radialOptions`, `scatterOptions`, `randomize`, `shapeOptions`, `recursionOptions`, `templateId`, `sourceSelection`, `sourceSeed`, `distorted`, `scaling`, `colorizer`, `scaleMin`, `scaleMax`, `rotateByTone`, `toneRotation`; `options` takes `ids` (not `id`). `object.repeater.info` returns those too (`geometry`, `pathOptions` …). `options {geometry:"spiral"}` on a 300×200 boundary with a 30×30 ellipse source gave 140 copies (the count depends on the source size); PNG looked at.
- **Other:** `object.mesh.slidePoint {id, index, x, y, line:"row"|"column", tolerance?}` → `null` (200×120 rect at (100,100), `object.mesh.create {rows:3, cols:3}`, index 5: row (170,160), column (200,175) accepted; endpoint index 0 refused, as is a target too far along the line, e.g. row (580,160); a target off the line is accepted "the point cannot slide on this line within the tolerance and work limit"); `shape.drawTrail {label?, commands:[{command, params}]} → {results:[each {id}]}` (one undo step, opening selection kept, history "Trail A"; a bad trail refuses at parameter preflight "commands must be a nonempty trail of basic shape commands within the copy limit"); `stroke.widthProfile.setStart {id, start:0..1, select?} → {start}` (1.25 wraps to 0.25; PNG looked at); `file.saveToFileAutomatically {}` is `ui: true` (headless: the desktop-UI refusal).

### Changed ids (old 0.26.0 vs new 0.27.0)
- **Selection:** `select?: bool = true` on `shape.arc`, `shape.circleThroughPoints`, `shape.curvatureCircle`, `shape.ellipse`, `shape.flare`, `shape.line`, `shape.polarGrid`, `shape.polygon`, `shape.rectangle`, `shape.rectangularGrid`, `shape.spiral`, `shape.star`, `shape.threePointArc`, `connector.create`, `path.freehand`, `path.blob`; `select?: bool = false` (opt in) on `stroke.widthPoint.set`/`.copy`/`.remove` and `stroke.widthProfile.set`/`.setStart`. Old 0.26.0 refuses `select` as an unknown parameter. Headless `shape.*` already selected the new shape on 0.26.0, and `prefs.set {key:"selectNewlyDrawnObjects", value:false}` did not change that on 0.27.0 — turn selection off with `select:false`. New preferences (187 → 202): `drawingSpacingGuides`, `paintbrushClickDrawsDot`, `radialRepeatCenterHandle`, `rotationAngleTicks`, `saveToFileAutomatically`, `saveToFileInterval` (5), `selectNewlyDrawnObjects`, `selectWidthEditedPaths`, `showCenterlineCommand`, `transformAgainFollowsHistory`, `typePathAngleTicks`, `uiContrast`, `ungroupKeepsClippingMasks`, `warichuPreview`, `wholeInkPercents`. Old refuses a 0.27 `prefs.export` (`unknown preference \`drawingSpacingGuides\``); new imports it.
- **`document.save` preview:** default `preview` is now `true` — a PNG of the first artboard (≤1024 px) is embedded: saved 36687 → 65995 B, `rich.vectorcraft` 42200 → 85656 B; `preview:false` is 36687 B, identical apart from `generator`. Old 0.26.0 reads its own files; a 0.27 file in 0.26.0 was not tested.
- **`object.path.smooth` rewritten:** level 100 on a 10-anchor zigzag: old `{before:10, after:10}` (still jagged), new `{before:10, after:4}` (a smooth curve; PNGs compared and looked at). "more the higher the level … refit can have more anchor points than the path had".
- **`object.ungroup`:** new `includeClipGroups?` (default: opposite of the new `ungroupKeepsClippingMasks` preference, which defaults false → clip groups are taken apart, same as 0.26.0). `includeClipGroups:false` or `prefs.set ungroupKeepsClippingMasks:true` leaves the clip group whole and selected (objects 5→4, selection [4]). Old refuses both.
- **`object.vectorHalftone` CMYK:** `mode:"cmyk"`, `cyanAngle`, `magentaAngle`, `yellowAngle`, `blackAngle`, `cyanVisible`…, each ink's screen turned by its angle; `style:"gridDots"` etc. Mono `{style:"gridDots"}` identical old/new (PNG 6964 B); CMYK PNG produced on new/fp only (old refuses `cyanAngle`).
- **Type:** `type.changeCase {start?, end?}` byte offsets ("Hello World" 0..5 upper → "HELLO World"; bad offset refused); `text.setFormat {composer:"balanced"|"standardBalanced"}` (old: `composer must be "singleLine", "everyLine", "standardSingleLine" or "standardEveryLine"`); `text.discardEmpty` now "discard its creation and later undo steps and clear redo"; `text.fontList`, `text.replaceFont`, `text.glyphCategories` etc. now include font-folder problems in their errors.
- **Select/layers/history:** `select.all {editing?}` (old refuses `editing`), `select.anchorsMany` mode `"replace"` (old: unknown mode), `select.same.graphicStyle` uses the targeted layer or first eligible selected object; `layer.target {preserveSelection?: true}` (keeps selection's objects/points while targeting the layer); `edit.undo`/`edit.redo {transformAgainFollowsHistory?}`; `edit.undoGroup.begin/end` refused inside a preview; `edit.newDocumentFromState` cancels a dialog preview.
- **Objects/files:** `object.repeat.expand`/`release` take `ids` and keep the repeat's own effects/transparency/attributes (`linkedSampledSymbols?`, `warning?` on expand); `object.envelope.expand`/`release` keep effects/attributes; `object.expand` may report `linkedSampledSymbols`; `object.rasterize`/`cropImage`/`flattenTransparency`/`expandAppearance` add `warningDetails`/Rasterize-image notes; `document.open` crop rules for AIPDFPrivateData PDFs (not tested); `livePaint.gapOptions`/`livePaint.info` add `gapsLimited` and stop with an error past the gap-search work limit; `shapeBuilder.*`/`object.vectorHalftone` gap-search and erase budgets; `file.recovery.discard`/`list`/`restore` add `warnings` and `copyOnly`; `file.place`, `prefs.import`, `print.printerSetup`, `css.exportFile`/`file.saveForWeb` (replace-files prompt), `view.drawMode` (ends when another document becomes current), `view.setZoom` (zoom > 0), `window.panel.float`, `window.toolbarAdvanced` (null toggles; other non-booleans refused), `window.pathfinder.compoundShapes` — wording/desktop; run headless, identical where applicable.
- **`document.inspect`/`document.node` schema:** `strokeOptions` gains `profileStart: 0.0`.
- **Font export bytes:** `exportFont` ttf 1004 → 1012 B, woff2 576 → 580 B for the same 3-glyph FitTest from DejaVu Sans; the PNG preview is byte-identical, so only the font table bytes changed.

### Regression (old native 0.26.0 vs new native 0.27.0 vs new Flatpak 0.27.0)
Scripted drawings: shapes (rect w/ radius, ellipse, polygon, star, spiral, line, arc, polarGrid, rectangularGrid), path + freehand + blob + dash, Pathfinder unite and divide, Live Paint, type (default + Source Serif 4 + JetBrains Mono), linear/radial gradients, pattern tile, dropShadow + roughen, layers + symbol + transparency + clipping mask + second artboard, and a 22-format export set. SVG byte-identical on all three targets; PNG pixels identical; decompressed PDF content streams identical on all three (PDF bytes differ only by `"generator":"VectorCraft 0.26.0"` → `0.27.0` in the embedded editing JSON, dates, XMP InstanceID/PDF ID; sizes equal or ±1–2 B). `.ai`/`.eps` differ only in dates/generator/IDs (same sizes); `.webp` shrank 9274 → 6850 B (VP8L 8591 → 6168, ICCP kept, decoded pixels identical); jpg/gif/bmp/tga/tiff/psd/dxf/dwg/emf/wmf/pict/hpgl/svgz byte-identical. Native `.vectorcraft`/`.ait` grow by the new preview block. CLI `run`/`convert`/`info`/`--safe-mode`/`--allow-plugin-grants` exit codes and output identical; `convert --compress` output grows 3498 → 4199 B (preview) and reopens. Fonts on the Flatpak: `text.fontList` 65 families identical to native, six families (DejaVu Sans, Cantarell, Caladea, Liberation Mono, Inter, Source Serif 4) rendered in PNG pixel-identical to native, SVG byte-identical, PDF content stream identical.

> Not re-checked: the 16 changed `ui: true` ids and `file.saveToFileAutomatically` live on a window; `action.batch` with real datasets; `file.recovery.restore` (no crash copy); `type.retype`; `document.open` AIPDFPrivateData crop rules; old 0.26.0 opening a 0.27.0-saved `.vectorcraft` (with preview); `path.freehand dot:true`, `path.blob select`, `stroke.set profileStart` on old; print, package, `.ai`/`.eps` render (bytes only); `document.exportFont` over the source font and `acknowledgeLoss`; AAT/Indic shaping on the Flatpak.
