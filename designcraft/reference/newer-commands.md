# Changes between versions

> **Versions:** baseline DesignCraft 0.17.2 (2026-11-05): 547 command ids, all run once headless
> (see `command-catalogue.md`). When a newer CLI is installed, diff `designcraft-cli commands` ids and
> params docs against this baseline, run the new ids, and add a section here per version.

## 0.18.0 changes (verified headless 2026-11-06)
Catalogue: 547 → 555 ids, added 8, removed 0, parameters changed 6. Regression: no harness existed for this app, so a 12-step script (new document, two paragraph styles, two text frames, style applies, thread, `document.inspect`, `story.get`, `file.exportPdf`, save and render both pages) was run with the 0.17.2 and 0.18.0 CLIs: results, `document.json` and both rendered page PNGs are byte-identical.

- **`file.exportPresets {}`** → `{presets:[{name, job, builtIn}], versions:[…]}`: four built-in presets (Print + Screen, Press PDF per Layout, Images per Layout, All Layouts in One PDF) and five versions.
- **`file.saveExportPreset {"name","job"}` / `file.deleteExportPreset {"name"}`**: kept with the preferences, not the document; `file.exportPresets` went 4 → 5 names with MiniTest, then back to 4 after the delete.
- **`file.exportBatch {"job"|"preset","dir","dryRun"?,"date"?,"fileName"?}`** → `{files, warnings}`: exports every layout and version (pdf/png/jpeg), one folder per version, `{document}`, `{layout}`, `{version}`, `{date}` in the name. Run on a 6-page document: `Png/Mini-Layout 1 - 1.png` … one file per page with its bytes and page list in `files`.
- **`layout.alternate.delete {"layout"}`, `layout.alternate.duplicate {"layout","name"?}` → `{layout, firstPage, pages}`, `layout.alternate.options {"layout","name"?,"width"?,"height"?}` → `{layout}`**: page count 6 → 4 on delete, 4 → 6 on duplicate (firstPage 5), and the duplicated layout's page bounds went 800 → 820 with `width:820`.
- **`layout.parents.duplicate {"parent"} `** → `{id, prefix}`: a copy with the next free prefix (A gave `{id:20, prefix:"B"}`, and `document.inspect` listed B-Parent with 0 items).
- **`layout.createAlternate`** takes `from` (source layout name or index) and `fromName`; both created 900×700 and 800×600 page sets from "Layout 1".
- **`layout.parents.new`** takes `prefix` (1–4 characters, no `-`) and `basedOn`; `layout.parents.options` takes `prefix` and `basedOn`. `parents.new {"prefix":"C","basedOn":"A"}` gave C-Parent based on A-Parent, and `parents.options {"parent":"C","prefix":"D","name":"Renamed Parent"}` renamed it to D-Renamed Parent.
- **Hyperlinks can point at a text anchor:** `hyperlink.create {"anchor":"Target"}` and `hyperlink.edit {"id","anchor":"Other"}` wrote `dest:{kind:"anchor", value:150994945}` and then `150994946` in `hyperlink.list`. IDML import and export keep hyperlinks too.
- **`file.print`** takes `layouts` (their pages instead of `pages`) and `separateJobs`: with `dryRun` a 6-page document printed as 2 pages for `layouts:["Layout 1"]`, and two layouts gave `jobs:["Mini - Layout 1","Mini - Web"]` with `separateJobs:true`, one job without it.
- Other: an item a parent overrode and deleted is gone from the pages that use it; a text frame anchored in a copied frame keeps its text; a frame holding pasted-in content draws its own edge; IDML `TextTopInset` cell insets survive import; Esperanto added as a text language.

## 0.20.0 (checked 2026-11-11, from 0.18.0; 0.19.0 not tested on its own)
555 ids, none added or removed. Two recipes (4-page document with a parent page, swatch specimen) give same-size PDFs and identical `validate-pdf` reports on both CLIs.
- `layout.pages.applyParent` now returns `{applied:n}` and `layout.pages.delete` returns `{deleted:n}` (both returned null before; the page effect is the same).

## 0.21.1 (checked 2026-11-23, from 0.20.1)
555 → 568 ids: 13 added, none removed, 27 with changed parameter docs. Every new id and every changed parameter was run headless on both CLIs where it exists, with read-backs (saved `document.json`, `links.list`, `type.selectionAttrs`, `pdfimages`, rendered pages). Runs by a DeepSeek session; the contact sheet and the text-wrap note re-checked here.

New ids:
- **Place cursor:** `place.load` now takes `files:[{path|base64, name?, embed?}]` (up to 1000), `append` and `embed`. Then `place.grid {rect:[x0,y0,x1,y1], columns?, rows?, gutter?, spread?}` → `{ids}` (row order), `place.contactSheet {columns?:3, rows?:4, gutter?:6, margin?:36}` → `{images, pages}` (adds pages after the document; 6 images at 2×2 gave 2 new pages with 4 and 2), `place.cycle {dir:1|-1}`, `place.skip {}`, `place.cancel {}` (a later `place.drop` says "nothing loaded in the place cursor").
- **`edit.pasteImage {base64, name?, spread?, at?:[x,y]}`** → `{id, asset}`: an embedded image at its pixel size (72 ppi).
- **`layer.duplicate {id}`** → `{id}`: "<name> copy" above the original, with its settings and objects.
- **`links.unembed {asset, dir?}`** → `{path}`: reuses the original file when its bytes still match, otherwise writes the image into `dir`. `links.progress {}` → `{checking, remaining, notice?}`.
- **`table.getCellDiagonal {story?, table?, rows?, cols?}`** → `{lines, weight, color, tint, type, gapColor, gapTint, inFront}`; set it with the new `diagonal` object on `table.setCell`. **`table.goToRow {row, section?, story?, table?}`** → `{story, table, range, page, spread, rowBounds}`.
- **`type.justifyAll {}`** sets `align` to fullyJustified; `type.align {align:null}` now clears it.
- **`file.recovery.progress {}`** → `{written, busy, errors}`, for `file.recovery.save {background:true}` (→ `{queued}`). In a one-shot CLI run the background write never finishes (a 0-byte `.tmp` stays); without `background` it saves at once (`{saved:1}`).

Changed parameters:
- **Embedding:** `file.place`, `table.placeGraphic` take `embed`; `links.embed` copies the file in and keeps the link for unembedding; `links.list` rows carry `storage: linked|embedded|checking`. `file.saveACopy` takes `embedLinks`. `file.saveACopy`, `file.serialize`, `file.package` and `file.exportIdml` return `warnings`.
- **Object styles:** `style.object.create`/`edit` take `fill`, `stroke`, `corners`, `paragraphStyle`, `applyNextStyle`, `textFrame` (`edit` also `rename`, and returns `restyled`); `apply` and `clearOverrides` cover them too, including the frame story's paragraph style.
- **Text:** `type.para` adds word/letter spacing triplets (min > desired is an error), glyph scaling, `lastLineIndent`, `autoLeading`, `singleWordJustify`, `sameParaStyleSpacing`. `object.textFrameOptions` adds `columnsKind:"flexibleWidth"`, range checks, and defaults `ids` to the selected text. `object.textWrap` adds `contour:"alphaChannel"`, `insideEdges`, `threshold` (0–254); pass `mode:"contour"` as well, because an object keeps its own mode when only contour fields are given. `object.stroke` rejects out-of-range values (`miterLimit` 1–500).
- **Pages and guides:** `layout.pages.insert` without `parent` now uses the parent of the page it follows (0.20.1 used the last parent). `guide.deleteAll`/`selectAll` skip locked guides and guides on locked, hidden or `lockGuides` layers; `layer.set` takes `lockGuides`.
- **Other:** `data.placeholder.add` with an image field at a text insertion point now works (merges an inline image; in a table cell it returns `{cell:true, marker}`). `data.merge` no longer takes `spread`. `ink.separations` lowers `dpi` to stay under 4 megapixels per plate and says so in a warning. `table.get` takes `cells:false`. `perf` takes `--frames`, `--chars`, `--images` (0.20.1 silently ignores them).
- Traps: the black swatch is `[Black]` (`"Black"` → "no swatch"); `selection.set` wants numeric ids (`ids:[7]`): a string id is accepted but later commands say "nothing selected"; an error anywhere in a `run` with `--save` saves nothing.

## 0.22.0 (checked 2026-11-28, from 0.21.1)

570 engine commands (568): 2 added, 8 with changed parameters. All 10 ran headless (9 pass, 1 odd).

- **`file.idmlLosses {}`** (new) → `{editorialNotes, endnotes}`: what an IDML save would drop. After `note.new` + `endnote.insert` it reads 1/1 (0/0 on a plain document). Any `.idml` save (`file.save`, `saveAs`, `saveACopy`) now **refuses** while there is loss ("saving as IDML would lose content: … pass allowLoss to save anyway"); `allowLoss:true` writes it (12,869 bytes in the test; the note is gone, the endnote story keeps the text as plain). Save results gained `"warnings":[]`.
- **`links.relinkFiles`** (new) relinks embedded/missing links from a list of files by name → `{relinked, unused:[…], ambiguous:[…], notFound:[…], failed:[{name,error}]}` (two same-named files → `ambiguous`; garbage base64 → `failed`; `asset:7` takes the graphic from the first file). Links created from base64 have no disk path (`links.list` storage `embedded`).
- **`file.new binding:"leftToRight"|"rightToLeft"`** (verified by spreads: LTR page 1 is the right side, RTL the left; anything else is refused); saved `file.presets` entries carry `binding` (built-ins do not).
- **`object.fit ref`** (reference point 0–8; 0 keeps top-left, 8 bottom-right; default top-left) verified on text frames.
- Odd: `object.stroke` with nothing selected returns `{newObject:{stroke:"[Black]",strokeWeight:6}}` but a frame created afterwards still has weight 1 and no stroke; on a selection it works. `prefs.set saveFormat/rtlFeatures` is accepted but does not persist across CLI processes, and there is no `prefs.get`.
