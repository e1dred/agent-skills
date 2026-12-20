# DesignCraft command catalogue (0.23.0) — 612 ids

Generated from `designcraft-cli commands` and the headless rounds (0.18.0 first, 2026-11-06). Brought up to 0.23.0 on 2026-12-20 from the 0.23.0 round's results: rows of unchanged ids are byte-for-byte from the earlier rounds; the 13 ids added in 0.21.1 moved from the section at the end into their group tables; the two ids added in 0.22.0, `file.idmlLosses` and `links.relinkFiles`, were added; the 42 ids added in 0.23.0 were added; and the 89 ids whose params doc changed in 0.23.0 take the 0.23.0 params doc with status and evidence from this round's results. Status per id: **verified** = the same field read before/after (document.inspect, type.selectionAttrs, transform.info or the family read-back named in the evidence); **read-ok** = a list/get/export returned real data; **ran** = accepted, no readable field changed (UI-only, view, effects not exposed by inspect); **refused** = the exact error is quoted. The params column is the first part of the command's own parameter doc (run `designcraft-cli commands` for the full text).

Totals: 450 verified, 159 read-ok, 3 ran, 0 refused, counting all 612 ids (the 568 of the 0.21.1 catalogue, including the 13 added in 0.21.1 now in their groups, plus `file.idmlLosses` and `links.relinkFiles` from 0.22.0 and the 42 added in 0.23.0). Status of the ids added in 0.23.0 and 0.22.0 and of the 89 changed ids comes from the 0.23.0 headless results; `verified` and `read-ok` rows of changed ids keep the status their read-back kind gives.

## file (49)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `file.new` | verified | {preset?: "Letter"\|"A4"\|… or a saved preset (file.savePreset), intent?: print\|web\|mobile, units?: points\|picas\|inches\|inchesDecimal\|milli… | units fulongs: refused: invalid parameters for `file.new`: units must be a ruler unit (points, picas, inches, inchesDecimal, millimeters, centimeters, ciceros, agates, pixels, q, ha), not "furlongs" |
| `file.newSample` | verified | {} — a multi-page magazine sample | inspect.characterStyles[1]: "<absent>" -> "Emphasis" |
| `file.presets` | read-ok | {} → the built-in presets [{name, intent, width, height, units}] (width and height in pt; units is the ruler unit), then the saved ones (… | file.presets {} -> 29 built-ins: the same 20 plus 9 Japanese sizes inserted after B5 (Bunko, Shinsho, Shiroku, Kiku, AB, Japanese Postcard, Japanese Double Postcard, B6 (JIS), Japanese Business Card); |
| `file.savePreset` | verified | {name, …the settings as file.new} — sizes in points, `units` sets ruler units; kept with the preferences; `file.new {preset: name}` uses … | identical |
| `file.deletePreset` | verified | {name} — a saved document preset | [20].name: "Mine" -> "<absent>" |
| `file.open` | read-ok | {path} — a DesignCraft or IDML file (recognised by its content, so the extension may be missing), or an InDesign .indd/.indt (recognised … | {"documentFonts": 0, "index": 2, "warnings": []} |
| `file.openBytes` | verified | {name, base64} — DesignCraft JSON, an IDML package or an InDesign .indd/.indt → {index, warnings} | title: "Untitled-2" -> "copy" |
| `file.openPackage` | verified | {files: [{path, base64}]} — a package folder handed over as files (the web build can't look beside a file): opens its document (DesignCra… | {"document":"src.designcraft","documentFonts":0,"index":1,"linkChecks":1,"warnings":[]}; with Document Fonts/LiberationSans-Regular.ttf added documentFonts:1; IDML-only files -> {"document":"src.idml" |
| `file.openRecent` | read-ok | {index} — reopen entry `index` of File › Open Recent (as file.open); a file that is gone is an error and stays listed | {"documentFonts": 0, "index": 2, "warnings": []} |
| `file.recentFiles` | read-ok | {} → [{path, name, exists}] File › Open Recent, most recent first | [{"exists": true, "name": "base.designcraft", "path": "/scratch/out/base.designcraft"}] |
| `file.clearRecent` | verified | {} — empty File › Open Recent | [0].name: "recent1.designcraft" -> "<absent>" |
| `file.save` | read-ok | {path?, allowLoss?} — a `.idml` path is written as IDML (images embedded; refused when IDML can't keep some of the document, see file.idm… | file.save {} refused: "...cannot save <path>: onDiskChanged: <path>: the file contents no longer match the recorded disk version. Reopen or Revert to load the disk version, or use Save As with a diffe |
| `file.saveAs` | read-ok | {path, allowLoss?} — a `.idml` path is written as IDML (images embedded; refused when IDML can't keep some of the document, see file.idml… | clean own path: {bytes:4406, path, warnings:[]}; after clobber own path refused: cannot save <path>: onDiskChanged: <path>: the file contents no longer match the recorded disk version. Reopen or Rever |
| `file.saveACopy` | read-ok | {path, embedLinks?: copy every linked file in (fails when one is missing or changed), allowLoss?} — writes the document without changing … | clean: {bytes:4087, ...}; after clobber: refused: cannot save <path>: onDiskChanged: ...the file contents no longer match the recorded disk version...; the original file was not changed |
| `file.idmlLosses` | verified | {} → {editorialNotes, endnotes, hyphenationExceptions}: what saving the document as IDML would lose (editorial notes and hyphenation exce… | before {editorialNotes:0, endnotes:0, hyphenationExceptions:0}; after exception {..., hyphenationExceptions:1}; file.save to .idml refused: "saving as IDML would lose content: IDML does not keep 0 edi |
| `file.revert` | verified | {} — back to the last saved version (not undoable) | inspect.spreads[0].items[0].bounds[0]: 60.0 -> "<absent>" |
| `file.recovery.list` | verified | {dir?} → [{uid, path, title, saved}] unsaved documents left by a crash (default: the session's recovery folder) | [0].title: "<absent>" -> "Untitled-2" |
| `file.recovery.save` | read-ok | {dir?, background?} — write the unsaved documents that changed since their last checkpoint to the recovery folder (the app does this on a… | {saved:1}, {saved:0}, {saved:1} - second call counts 0 when checkpoint current; after a change saves again |
| `file.recovery.progress` | ran | {} → {written, busy, errors} | after file.recovery.save {background:true}: stays {busy:true, written:0} in a one-shot run |
| `file.recovery.open` | verified | {dir?} — reopen documents left in the recovery folder (unsaved) | pageCount: 1 -> 3 |
| `file.serialize` | read-ok | {} → {base64, bytes} the .designcraft file | {"base64": "UEsDBAoAAAAAAAAAIQAnYSB5HwAAAB8AAAAIAAAAbWltZXR5cGVhcHBsaWNhdGlvbi92bmQuZGVzaWduY3JhZnQremlwUEsDBBQAAAAIAAAAIQDg/YjOQQAAAEUAAAAJAAAAbWV0YS5qc29uq1ZKyy/KTSxRslJKSS3OTM9LLkpMK1HSUUpPzUstSizJ |
| `file.close` | verified | {index?} | pageCount: 3 -> 1 |
| `file.activate` | verified | {index} | pageCount: 3 -> 1 |
| `file.place` | verified | {path?\|base64?, name?, embed? (keep the file's bytes in the document; default: a graphic placed from a path links to its file, base64 byt… | txt and xlsx identical to OLD; ods: {overset:false,pagesAdded:0,story:8,warnings:[]}; table.get rows 3, cols 2, cells Name,Qty,Widget,3,Gadget,7 |
| `file.info` | verified | {documentTitle?, author?, description?, keywords?: ["a", "b"] \| "a; b", copyrightNotice?, copyrightInfoUrl?}: each field given replaces t… | author: "" -> "Sam Invented" |
| `file.info.get` | verified | {} → the file info, without changing the document | author: "" -> "Sam Invented" |
| `file.exportIdml` | read-ok | {path?, embedImages?: true} — writes an IDML package to `path`, or returns {base64} without a path; `warnings` names each image written a… | own path after clobber: refused: cannot save <path>: onDiskChanged: ...the file contents no longer match the recorded disk version...; with exception: {bytes:10011, path, warnings:["1 hyphenation exce |
| `file.openIdml` | verified | {path \| base64, name?} — opens an IDML package, or an InDesign document or template (.indd, .indt: converted to IDML first; its conversio… | pageCount: 1 -> 3 |
| `file.exportPdf` | read-ok | {path?, pages?: "1-3,5" \| [1,3] (1-based positions: "1" is the first page, which ui.render and app.export take as page 0; default all), f… | compression accepted: color class ... work; compression.color.compression `jpeg2000` can't be written: use auto, zip or jpeg; output accepted, destination sRGB IEC61966-2.1 with conversion destination |
| `file.exportEpub` | read-ok | {path?, title?, author?, language?: "en", identifier?: str (dc:identifier; a stable urn:uuid by default), coverImage?: path (a PNG or JPE… | sample.epub 826536B; zip with mimetype application/epub+zip, 8 entries |
| `file.exportFixedEpub` | read-ok | {path?, title?, author?, language?} — pre-paginated EPUB → {path, bytes} (no path: {base64, bytes}) | fixed.epub 2372447B, 4 pages; 12 zip entries (page1.xhtml...) |
| `file.printBooklet` | read-ok | {path?, type?: saddleStitch\|twoUpConsecutive, spaceBetween? (pt), paper?: preset name (layout.pageSize presets) or [w, h] (pt), orientati… | plain: {bytes:2044231,path,sheets:2,warnings:[]}; paper: 400x300 sheets; dryRun: {printer:null,copies:1,sheets:2,bytes:2044231,command:["lp","-n","1","-t","Untitled-2","-o","collate=true","-o","sides= |
| `file.exportHtml` | read-ok | {path?, title?, language?} — one self-contained page (styles inline, images embedded), stories and graphics in reading order → {path, byt… | sample.html 1108370B; starts '<!DOCTYPE html> <html lang="en">' |
| `file.exportPptx` | read-ok | {path?, pages?: "1-3,5" \| [1,3] (1-based positions; default all), lineBreaks?: keep\|reflow (keep: DesignCraft's lines, spacing and leadin… | default: {bytes:6970, warnings:["fonts are not embedded; the slides need Source Serif 4 installed to look the same"]} no font file; embedFonts:true: {bytes:119174, warnings:[]} embeds font1.fntdata |
| `file.exportPng` | read-ok | {path?: "page.png" (several images become page-1.png, page-2.png, …; a spread, page-2-3.png), pages?: "1-3,5" \| [1,3] (1-based positions;… | {"files":[{path,page,pages,bytes,width,height}],"pages":N,"warnings":[]}; refusals: ppi 50 -> "ppi must be a number from 72 to 1200, not 50"; colorSpace cmyk -> "PNG has no CMYK: export a JPEG for a C |
| `file.exportJpeg` | read-ok | {path?: "page.jpg" (several images become page-1.jpg, page-2.jpg, …; a spread, page-2-3.jpg), pages?: "1-3,5" \| [1,3] (1-based positions;… | {"files":[...],"pages":N,"warnings":[]}; refusals: quality 101 -> "quality must be a whole number from 1 to 100, not 101"; unknown param -> "unknown parameter `range`; the command takes: path, pages,  |
| `file.exportText` | read-ok | {path?, format?: "txt"\|"rtf"\|"tagged" (Tagged Text; default from the path, else txt), story?, frame?} — the story being edited or of the … | sample.txt 29B 'Export me. Second paragraph.'; rtf 199B; tagged 113B (needs a text frame selected) |
| `file.exportXml` | read-ok | {path?} — the tagged content in reading order → {path, bytes} (no path: {text}) | tagged.xml 116B '<ProbeStory>Tagged paragraph.</ProbeStory>' after xml.tag on the frame; xml.tagText alone left <Root/> empty |
| `file.importXml` | read-ok | {path \| text} — each element's content goes into the next text frame with that tag (child elements of mapped tags become paragraphs in th… | {"placed": 0, "unmatched": 1} |
| `file.package` | read-ok | {dir: folder to create, idml?: true, pdf?: false\|true\|{…options of file.exportPdf}, instructions?: text} — the document (its placed files… | identical structure, identical report text, warnings:[]; same files written |
| `file.printers` | read-ok | {} → {printers: [names], default} | {"default": null, "printers": ["Virtual_PDF"]} |
| `file.print` | verified | {printer?, copies?: 1, collate?: true, duplex?: "default"\|"off"\|"longEdge"\|"shortEdge", scaling?: "shrinkToFit"\|"exact", grayscale?: fals… | dryRun adds submissions:[]; copies 2 collate false duplex shortEdge scaling exact -> lp -n 2 -o collate=false -o sides=two-sided-short-edge -o fit-to-page=false -o print-scaling=none, pages 2 (odd of  |
| `file.exportPresets` | read-ok | {} → {presets: [{name, job, builtIn}], versions: [the ready-made versions]} | presets (4 built-ins) + versions (5) listed |
| `file.saveExportPreset` | verified | {name, job} — kept with the preferences; a saved preset of that name is replaced, built-in names are refused | presets 4 -> 5 names incl. MiniTest; deleted -> 4 |
| `file.deleteExportPreset` | verified | {name} — a saved export preset | presets 5 -> 4 (MiniTest gone) |
| `file.exportBatch` | verified | {job?: {layouts?: [layout names] (default all), combine?: bool (PDF: all the layouts in one file), fileName?: "{document} - {layout}" (also {version}, {date}), versions: [{name, format: p… | files[] written: Png/Mini-Layout 1 - 1.png 6468B, ... - 2.png |
| `file.printerMedia` | read-ok | {printer} → {sizes: [{key, label}], default} | {"default":null,"sizes":[]} for Virtual_PDF (no PPD installed) and for an unknown name; {} -> "invalid parameters for `file.printerMedia`: choose a printer" |
| `file.printerOptions` | read-ok | {printer: name} → {printer, options: [{key, label, group, default, choices: [{value, label}]}]} (CUPS PPD job options; empty on other pla… | {"options":[],"printer":"Virtual_PDF"}; unknown printer also {"options":[],"printer":"NoSuchPrinter"}; {} -> "invalid parameters for `file.printerOptions`: `printer` must be a non-empty printer name" |
| `file.flattenerPreview` | read-ok | {flatten?: high\|medium\|low\|ppi (as file.exportPdf; default medium), page?: 1-based page position (default: every spread)} — what Export P… | {"ppi":150.0,"spreads":[{"spread":0,"whole":false,"regions":[{"x":58.0,"y":78.0,"width":144.0,"height":124.0},...],"transparent":[9,10],"affected":[9,10]},...]}; {"flatten":"bogus"} -> "invalid parame |

## snippet (2)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `snippet.export` | read-ok | {path?} — the selected items (with their stories, styles and images) as a .designcraft snippet; no path: {base64} | {"base64": "UEsDBAoAAAAAAAAAIQAnYSB5HwAAAB8AAAAIAAAAbWltZXR5cGVhcHBsaWNhdGlvbi92bmQuZGVzaWduY3JhZnQremlwUEsDBBQAAAAIAAAAIQDg/YjOQQAAAEUAAAAJAAAAbWV0YS5qc29uq1ZKyy/KTSxRslJKSS3OTM9LLkpMK1HSUUpPzUstSizJ |
| `snippet.place` | verified | {path \| base64, spread?, x?, y?} — items keep their positions unless x/y given (top-left) | inspect.spreads[0].items[1].bounds[0]: "<absent>" -> 100.0 |

## place (8)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `place.styles` | read-ok | {path \| base64, name} → {paragraph: [name], character: [name], conflicts: [name]} — the styles a Word/RTF file brings (for styleMap / sty… | paragraph styles: ['Normal', 'Body Text', 'First Paragraph', 'heading 1', 'heading 2'] character: [] |
| `place.load` | verified | {path \| base64, name?} — load a graphic into the place cursor (then click/drag with the placeGun tool) | accepted, loads the place cursor only; document.inspect shows no field (tried: document.inspect, file.serialize); 0.21.1: `files` + `append`, then `place.grid` placed img1..img3 in order |
| `place.drop` | verified | {spread?, x, y, rect?: [x0,y0,x1,y1], frame?: id} | inspect.spreads[0].items[0].asset: "<absent>" -> 11 |
| `place.grid` | verified | {spread?, rect: [x0,y0,x1,y1], columns?: 1, rows?: 1, gutter?: 6, columnGutter?, rowGutter?} — place queued images in row order | {ids:[11,12,13,14], remaining:0}; bounds confirm column gap 40 pt and row gap 20 pt |
| `place.contactSheet` | verified | {columns?: 3, rows?: 4, gutter?: 6, columnGutter?, rowGutter?, margin?: 36} — place all loaded images on new pages | {images:4, pages:1}; frames [36,36,291,391],[321,36,576,391],[36,401,291,756],[321,401,576,756] |
| `place.skip` | verified | {} | remaining 3 → 2, then img2 placed |
| `place.cycle` | verified | {dir:1\|-1} | after cycle 1, place.drop placed img2 |
| `place.cancel` | verified | {} | later place.drop: "nothing loaded in the place cursor" |

## document (6)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `document.epubSplit` | read-ok | {split?: "off"\|"exportTags"\|{style: name}} — EPUB Export Options › Split Document, stored with the document: one content file (off, the d… | {"split": "off"} |
| `document.history.states` | read-ok | {} | {"current":1,"states":[{"current":true,"future":false,"index":0,"kind":"new","label":"New"},{"current":true,"future":false,"index":1,"kind":"action","label":"Create Frame"},...]} |
| `document.preferences` | read-ok | {horizontalUnits?, verticalUnits?: points\|picas\|inches\|millimeters\|…, keyboardIncrement? (pt), kerningIncrement? (1/1000 em: Alt+Left/Rig… | {"advancedType": {"subscriptPosition": 33.3, "subscriptSize": 58.3, "superscriptPosition": 33.3, "superscriptSize": 58.3}, "baselineGrid": {"color": [140, 205, 230], "increment": 12.0, "relativeTo": " |
| `document.inspect` | read-ok | {} → pages, spreads, items, stories (with overset), styles, swatches, selection | {"activeLayer": 1, "canUndo": false, "characterStyles": ["[None]"], "dirty": false, "layers": [{"color": [43, 155, 255], "id": 1, "locked": false, "name": "Layer 1", "printable": true, "showGuides": t |
| `document.list` | read-ok | {} | [{"active": false, "dirty": false, "index": 0, "title": "Untitled-1"}, {"active": true, "dirty": false, "index": 1, "title": "Probe"}] |
| `document.history` | verified | {} | undo[0]: "<absent>" -> "Create Frame" |

## edit (23)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `edit.undo` | verified | {} | opacity 1.0 -> 0.3 (edit) -> 1.0 (undo) |
| `edit.redo` | verified | {} | inspect.spreads[0].items[0].bounds[0]: 60.0 -> 80.0 |
| `edit.selectAll` | verified | {} — all items on the active spreads, or all text in the story | selection.items[0]: 9 -> 8 |
| `edit.deselectAll` | verified | {} | attrs.characterStyle: "[None]" -> "<absent>" |
| `edit.clear` | verified | {ids?} — delete selected items (or the selected text, points or ruler guides) | inspect.stories[0].length: 76 -> 0 |
| `edit.copy` | read-ok | {} → {text} when text is selected (with formatting, footnotes, markers) | {"text": "Alpha beta gamma. Delta epsilon zeta.\nEta theta iota kappa. Lambda mu nu xi."} |
| `edit.cut` | verified | {} | inspect.stories[0].length: 76 -> 0 |
| `edit.pasteWithoutFormatting` | verified | {text?} — plain text at the insertion point, in the format there | inspect.stories[0].length: 76 -> 152 |
| `edit.paste` | verified | {inPlace?: bool, spread?: index (0), text?: the system clipboard's text (left out when the caller takes objects from it; formatted when i… | identical results in all three cases |
| `edit.pasteInto` | verified | {id?} — the copied objects become the content of the selected frame (or `id`), clipped by it | inspect.spreads[0].items[0].children[0].bounds[0]: "<absent>" -> 60.0 |
| `edit.pasteInPlace` | verified | {spread?: index (0)} | inspect.spreads[0].items[1].bounds[0]: "<absent>" -> 60.0 |
| `edit.duplicate` | verified | {} | inspect.spreads[0].items[1].bounds[0]: "<absent>" -> 72.0 |
| `edit.preview` | verified | {label, command, params?} — run `command` on the document as it was before the preview began, replacing the last preview; the first call … | spreads[0].items[0].opacity: 1.0 -> 0.4 |
| `edit.commitPreview` | verified | {} — the open preview becomes one undo step | spreads[0].items[0].opacity: 1.0 -> 0.4 |
| `edit.cancelPreview` | verified | {} — the document goes back to how it was before the preview | spreads[0].items[0].opacity: 0.4 -> 1.0 |
| `edit.history.go` | verified | {index: integer} | returns {"index":1}; out of range -> "invalid parameters for `edit.history.go`: history state is out of range"; states list flags future states |
| `edit.history.delete` | verified | {index: integer from 1 (the state to delete; it and every later state go; the starting state 0 can't be deleted)} | returns {"index":1}; refusal -> "invalid parameters for `edit.history.delete`: the first history state stays"; out of range -> "...: history state is out of range" |
| `edit.history.clear` | verified | {} | {"cleared": true}; history back to single state 0 |
| `edit.history.newDocument` | verified | {index?: integer (default: the current state)} | {"documentIndex":2}; creates another open document at the given state |
| `edit.pasteImage` | verified | {base64: an image file (PNG/JPEG/GIF/WebP/TIFF/BMP) or a PDF or EPS as base64, name?: its name in the Links panel ending in an image exte… | PNG same; PDF: {asset:9,id:10} image frame [100,137.5,400,362.5], links sample.pdf embedded [400,300]; EPS: {asset:11,id:12} frame [350,100,450,200], links sample.eps embedded [200,200] |
| `edit.pasteSvg` | verified | {svg: markup (what Illustrator, VectorCraft or Figma put on the clipboard), spread?, at?: [x, y] (spread coords of the art's centre; defa… | inspect.spreads[0].items[1].bounds[0]: "<absent>" -> 268.5 |
| `edit.stepAndRepeat` | verified | {count?: 1..1000, dx?, dy?, rows?, columns?, ids?} — copies of the selection (or ids) offset by (dx, dy); a selected ruler guide is copie… | objects: {created:2, ids:[8,9]} same; guide selected: {created:2, guides:[{index:2,page:0,spread:{index:0,kind:"doc"}},{index:3,...}]}; guide.list: vertical guide 100 copied to 130 and 160 (dx only, d |
| `edit.transparencyBlendSpace` | verified | {space: cmyk\|rgb} — the colour space transparency is composited in for output | settings.blendSpace: "cmyk" -> "rgb" |

## selection (3)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `selection.set` | verified | {ids: [id], add?: bool, content?: bool, anchors?: [[id, subpath, index]] (Direct Selection: the selected anchor points; their paths are s… | null; document.inspect selection: {content:false, items:[7], wrapAnchors:[[7,0,1]]} |
| `selection.toggle` | verified | {id} | inspect.selection.items[1]: 12 -> "<absent>" |
| `selection.key` | verified | {id} — make a selected item the key object for Align; the current key object drops the key | inspect.selection.key: "<absent>" -> 11 |

## endnote (5)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `endnote.insert` | verified | {text?} — a reference at the insertion point; the first one makes the endnote frame on a new last page → {story, id, frame} | readback[0].id: "<absent>" -> 1 |
| `endnote.edit` | verified | {story, id, text} | readback[0].text: "An endnote." -> "Changed endnote." |
| `endnote.delete` | verified | {story, id} — removes the reference and its text | readback[0].id: 1 -> "<absent>" |
| `endnote.list` | verified | {} → [{story, id, number, text}] in numbering order | [0].number: "<absent>" -> 1 |
| `endnote.options` | read-ok | {style?: arabic\|upperRoman\|lowerRoman\|upperLetters\|lowerLetters\|kanji, startAt?, prefix?, suffix?, heading?, headingStyle?, paraStyle?, s… | {"heading": "Endnotes", "headingStyle": "[Basic Paragraph]", "paraStyle": "[Basic Paragraph]", "prefix": "", "separator": "\t", "startAt": 1, "style": "arabic", "suffix": ""} |

## note (9)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `note.new` | verified | {text, author?} — at the insertion point → {story, id} | readback[0].at: "<absent>" -> 76 |
| `note.convertFromText` | verified | {author?} → {story, id}. The selected text moves into a new note anchored where it was. | readback[0].at: "<absent>" -> 0 |
| `note.edit` | verified | {story, id, text?, author?} | readback[0].text: "A note." -> "Changed note." |
| `note.delete` | verified | {story, id} | readback[0].at: 76 -> "<absent>" |
| `note.convertToText` | verified | {story, id} — the note's text replaces its anchor | readback[0].at: 76 -> "<absent>" |
| `note.split` | verified | {story, id, at} → {story, id}. The note's text from byte `at` on moves into a new note anchored right after it. | readback[0].text: "A note." -> "A not" |
| `note.list` | verified | {} → [{story, id, at, author, text}] in story order | [0].at: "<absent>" -> 16 |
| `note.previous` | verified | {} → {story, id, pos}. The caret moves after the anchor of the story's previous note. | inspect.selection.text.anchor: 71 -> 63 |
| `note.next` | verified | {} → {story, id, pos}. The caret moves after the anchor of the story's next note. | inspect.selection.text.anchor: 0 -> 79 |

## frame (2)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `frame.create` | verified | {spread?: index \| {kind: doc\|parent, index} (a parent spread: index into `parents` of document.inspect), rect: [x0,y0,x1,y1] (spread coor… | same object styles and options (plus columnRule key); document styles defaultTextFrame/defaultGraphicFrame equal |
| `frame.grid` | verified | {rect, cols, rows, gutter? (pt, 12), shape?, content?, spread?} — a grid of frames filling `rect` (frame tools: arrow keys while dragging) | inspect.spreads[0].items[0].bounds[0]: "<absent>" -> 40.0 |

## line (1)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `line.create` | verified | {spread?, a: [x,y], b: [x,y]} | inspect.spreads[0].items[1].bounds[0]: "<absent>" -> 100.0 |

## transform (10)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `transform.move` | verified | {dx, dy, copy?: bool, ids?, toSpread?, content?: bool (move the placed graphic or pasted-in items inside each frame; the frame stays. Def… | inspect.spreads[0].items[0].bounds[0]: 60.0 -> 85.0 |
| `transform.resize` | verified | {from: rect, to: rect, content?: bool (scale content), distribute?: bool (Live Distribute: objects keep their size, their centres spread … | {resized:1}; bounds [100.718,62.679,259.282,177.321] -> [100.718,12.679,345.885,177.321], i.e. widened along the object's own axis; rotation stays 30 |
| `transform.rotate` | verified | {angle (degrees, CCW), ref?: 0..8 (reference point of the selection bounds, default 4: centre; with one object or group, 4 is the object'… | after 20 deg: same; after rotate 90 ref 4: [103.6184,304.6331,229.0644,421.2260] (turned around the pentagon's own centre) |
| `transform.scale` | verified | {sx, sy, ids?} (about the selection centre) | inspect.spreads[0].items[0].bounds[0]: 60.0 -> 52.0 |
| `transform.again` | verified | {individually?: bool, sequence?: bool, ids?} — repeat the last transform (or the whole sequence applied to this selection), on the select… | inspect.spreads[0].items[0].bounds[0]: 80.0 -> 100.0 |
| `transform.clear` | verified | {ids?} — remove rotation, shear and scaling (the object keeps its centre) | spreads[0].items[0].xf[0]: 0.9396926207859084 -> 1.0 |
| `transform.shear` | verified | {angle (degrees), axis?: horizontal\|vertical (default horizontal: points slide sideways), ref?: 0..8 (reference point of the selection bo… | plain: same; axis vertical on 30-deg object: bounds [98.038,87.952,221.962,152.048]; origin [100,100]: bounds [100,100,234.559,140] (point stays, top edge slides right); own:true: bounds [91.734,76.31 |
| `transform.flip` | verified | {axis: horizontal\|vertical, ref?: 0..8 (reference point of the selection bounds, default 4: centre; with one object or group, 4 is the ob… | before same; after flip [104.6331,303.618,221.2260,429.064] (flipped around own centre) |
| `transform.set` | verified | {x?, y? (measured from the rulers' zero point, view.zeroPoint), width?, height?, scaleX? (%), scaleY? (%), rotation? (°), shear? (°), ref… | inspect.spreads[0].items[0].bounds[0]: 60.0 -> 100.0 |
| `transform.info` | read-ok | {ids?} → {scaleX, scaleY (%), rotation, shear (°), content?: the same for a placed graphic} of the first target | {"rotation": -0.0, "scaleX": 100.0, "scaleY": 100.0, "shear": 0.0} |

## object (63)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `object.matchAttributes` | verified | {from: id, ids?, target?: fill\|stroke} — copy fill, stroke, corners, opacity, effects, wrap; with text selected, no ids or id and no obje… | text selected: from object with fill+stroke Probe Red -> null, type.selectionAttrs fill "Probe Red"; target:"stroke" -> stroke "Probe Red" |
| `object.arrange` | verified | {to: front\|forward\|backward\|back, ids?} | inspect.spreads[0].items[0].bounds[0]: 60.0 -> 260.0 |
| `object.bringToFront` | verified | {} | inspect.spreads[0].items[0].bounds[0]: 60.0 -> 260.0 |
| `object.bringForward` | verified | {} | inspect.spreads[0].items[0].bounds[0]: 60.0 -> 260.0 |
| `object.sendBackward` | verified | {} | inspect.spreads[0].items[0].bounds[0]: 60.0 -> 260.0 |
| `object.sendToBack` | verified | {} | inspect.spreads[0].items[0].bounds[0]: 60.0 -> 260.0 |
| `object.group` | verified | {ids?} | inspect.spreads[0].items[0].bounds[2]: 220.0 -> 420.0 |
| `object.ungroup` | verified | {ids?} | inspect.spreads[0].items[0].bounds[2]: 420.0 -> 220.0 |
| `object.lock` | verified | {ids?} | inspect.spreads[0].items[0].locked: false -> true |
| `object.unlockAll` | verified | {} | spreads[0].items[0].locked: true -> false |
| `object.hide` | verified | {ids?} | inspect.spreads[0].items[0].hidden: false -> true |
| `object.showAll` | verified | {} | spreads[0].items[0].hidden: true -> false |
| `object.setFlags` | verified | {ids: [id], hidden?: bool, locked?: bool} — Layers panel eye/lock per object | spreads[0].items[0].hidden: false -> true |
| `object.fill` | verified | {swatch? (a swatch's name, e.g. [Paper]), tint?: 0..1, ids?} — at least one; a tint alone keeps each object's own swatch (the Swatches pa… | inspect.spreads[0].items[0].fill: "[None]" -> "[Paper]" |
| `object.swapFillStroke` | verified | {ids?} — each object's fill and stroke colours (and tints) trade places; locked objects stay as they are. With nothing selected: those of… | spreads[0].items[0].fill.swatch: "C=100 M=0 Y=0 K=0" -> "C=0 M=100 Y=0 K=0" |
| `object.defaultFillStroke` | verified | {ids?} — no fill and a black stroke; locked objects stay as they are. With nothing selected: for new shapes | inspect.spreads[0].items[0].stroke.swatch: "[None]" -> "[Black]" |
| `object.stroke` | verified | {swatch?, tint?: 0–1, weight?: 0–1000 pt, align?: center\|inside\|outside, type?: {kind: solid\|dashed\|dotted\|thickThin\|thinThick\|thinThin\|t… | invalid refused: "type: a dash `pattern` needs 1 to 64 lengths, each 0 or 0.1 to 10000 pt, not all 0" for [0,0]/[]/[-1,2]/[20000,3]; "type: stripes need 1 to 64 `bands`: [[start, width], …] inside 0–1 |
| `object.opacity` | verified | {opacity: 0..1, blend?: normal\|multiply\|…, ids?} | spreads[0].items[0].opacity: 1.0 -> 0.5 |
| `object.dropShadow` | verified | {on?: bool, distance?, angle?, globalLight?: bool, opacity?, size?, spread? (%), color? (swatch), mode?: blend mode (multiply…), ids?} | spreads[0].items[0].effects.dropShadow.on: false -> true |
| `object.innerShadow` | verified | {on?: bool, distance?, angle?, globalLight?: bool, opacity?, size?, choke? (%), color?, mode?: blend mode, ids?} | spreads[0].items[0].effects.innerShadow.angle: "<absent>" -> 120.0 |
| `object.outerGlow` | verified | {on?: bool, opacity?, size?, spread? (%), color?, mode?: blend mode (screen…), ids?} | spreads[0].items[0].effects.outerGlow.color: "<absent>" -> "[Paper]" |
| `object.exportOptions` | read-ok | {ids?, artifact?: bool (tagged PDF decoration), rasterize?: bool (EPUB/HTML image), align?: left\|center\|right\|"", pageBreakBefore?: bool,… | {"objects": 1} |
| `object.innerGlow` | verified | {on?: bool, opacity?, size?, choke? (%), center?: bool (glow from the centre), color?, ids?} | spreads[0].items[0].effects.innerGlow.center: "<absent>" -> false |
| `object.bevel` | verified | {on?: bool, size?, depth? (%), angle?, globalLight?: bool, highlight?, highlightOpacity?, shadow?, shadowOpacity?, ids?} | spreads[0].items[0].effects.bevel.angle: "<absent>" -> 120.0 |
| `object.satin` | verified | {on?: bool, opacity?, angle?, distance?, size?, invert?: bool, color?, ids?} | spreads[0].items[0].effects.satin.angle: "<absent>" -> 120.0 |
| `object.directionalFeather` | verified | {on?: bool, widths?: [top, left, bottom, right] \| number, ids?} | spreads[0].items[0].effects.directionalFeather.on: "<absent>" -> true |
| `object.effects` | verified | {effects?: {dropShadow?: {on?, color?, opacity?, angle?, globalLight?, distance?, size?, spread?}, innerShadow?, outerGlow?, innerGlow? {… | spreads[0].items[0].effects.dropShadow.distance: 7.0 -> 9.0 |
| `object.feather` | verified | {width (0 = off), ids?} | spreads[0].items[0].effects.feather: 0.0 -> 6.0 |
| `object.content` | verified | {type: graphic\|text\|unassigned, ids?} | attrs.characterStyle: "<absent>" -> "[None]" |
| `object.textFrameOptions` | verified | {columns?, gutter?, inset?: number\|[t,l,b,r] (null keeps that side), verticalJustification?: top\|center\|bottom\|justify, paragraphSpacingL… | spreads[0].items[0].content.options.columns: 1 -> 2 |
| `object.cornerOptions` | verified | {shape: none\|rounded\|inverseRounded\|inset\|bevel\|fancy, size, corners?: [{shape, size} \| null] (4 entries in path order: top-left, top-rig… | spreads[0].items[0].corners.corners[0].shape: "none" -> "rounded" |
| `object.textWrap` | verified | {mode?: none\|boundingBox\|contour\|jumpObject\|jumpToNextColumn (boundingBox when absent, unless side, contour, contourPath, insideEdges or … | {"changed":1,"warnings":[]} for boundingBox and detectEdges; photoshopPath on PNG: {"changed":1,"warnings":["The image has no saved paths. Text wraps around the frame."]}; contourPath:"Outline" same w |
| `object.fit` | verified | {mode: fillProportionally (preserves aspect ratio, covers frame, clips overflow)\|fitProportionally (preserves aspect ratio, shows whole i… | before same; after [452.359,100,500,112.432] (kept right edge, follows align right) |
| `object.fittingOptions` | verified | {autoFit?: bool, fitting?: none\|fillProportionally\|fitProportionally\|fitContentToFrame\|centerContent, align?: 0..8 (reference point, 4 = … | spreads[0].items[0].content.autoFit: "none" -> "fillProportionally" |
| `object.clearFittingOptions` | verified | {ids?} — the frames' fitting options back to the defaults: no auto-fit, no crop amounts, the centre reference point; the content stays wh… | spreads[0].items[0].content.autoFit: "fillProportionally" -> "none" |
| `object.rename` | verified | {id \| ids?, name} | inspect.spreads[0].items[0].name: "" -> "ProbeObject" |
| `object.align` | verified | {edge: left\|hcenter\|right\|top\|vcenter\|bottom, to?: selection\|keyObject\|margins\|page\|spread (default: keyObject while a key object is set)… | inspect.spreads[0].items[0].bounds[0]: 60.0 -> 0.0 |
| `object.distribute` | verified | {axis: horizontal\|vertical, by?: centers\|spacing, edge?: top\|vcenter\|bottom\|left\|hcenter\|right (Distribute Objects: that line of each obj… | spacing 20: [50..100],[120..160],[180..260]; centers: middle [127.5..167.5]; edge left to page: [0,100,50,140],[440,200,500,240]; edge top to page: [0,0..],[440,360,500,400]; vcenter to margins: [0,36 |
| `object.clippingPath` | verified | {type?: alpha\|edges (default alpha), threshold?: 0–255 (alpha: opaque above; edges: darker than 255 − threshold counts; default 25), tole… | inspect.spreads[0].items[0].bounds[0]: 60.0 -> 35.0 |
| `object.clippingPathOptions` | read-ok | {type?: none, invert?: bool, includeInsideEdges?: bool, ids?} — without type, invert or includeInsideEdges, reports each selected graphic… | {"items": [{"id": 11, "type": "none"}]} |
| `object.primaryTextFrame` | read-ok | {on?: bool (default: toggle), ids?} — the selected text frame's story becomes the primary story (Smart Text Reflow adds and removes pages… | {"primary": true, "story": 12} |
| `object.attributes` | verified | {overprintFill?, overprintStroke?, overprintGap?, nonprinting?: bool, ids?} — Attributes panel | spreads[0].items[0].fill.overprint: false -> true |
| `object.globalLight` | verified | {angle} — the light angle shared by shadows that use Global Light | settings.globalLight: 120.0 -> 35.0 |
| `object.label` | verified | {label, ids?} — free text scripts and agents can find objects by | spreads[0].items[0].label: "<absent>" -> "Tag A" |
| `object.altText` | verified | {text, ids?} — alternative text for tagged PDF and EPUB | spreads[0].items[0].altText: "<absent>" -> "Alt text" |
| `object.transparencyGroup` | verified | {isolate?: bool, knockout?: bool, ids?} — Effects panel: Isolate Blending, Knockout Group | spreads[0].items[0].isolate: "<absent>" -> true |
| `object.findByLabel` | read-ok | {label} → ids of objects whose label is `label` | {"ids": [11]} |
| `object.setLayer` | verified | {layer, ids?} — a group member moves its whole top-level group | spreads[0].items[0].layer: 1 -> 10 |
| `object.reorder` | verified | {ids?, above?: id \| below?: id \| index?: n (0 = top of the layer), layer?, extract?: bool} — moves the objects (siblings on one spread) i… | without extract: unchanged; extract: group now holds only item 8 [100,80,200,150] and item 7 is a top-level rectangle [50,50,150,120] at index 0 (above the group) |
| `object.textWrapPath` | verified | {id, content?: bool (prefer the placed graphic's wrap; default the frame's, or the graphic's when only it wraps), path?: [{anchors: [{p, … | get -> {custom, mode, subpaths:[{closed, anchors:[{p,in,out}]}]} spread coords; set -> {}; refusals: "no such item i9999", "invalid parameters for `object.textWrapPath`: the outline needs a subpath" |
| `object.makeCompoundPath` | verified | {ids?} — one path from the selected paths (the backmost object's look); paths inside others become holes → {id} | inspect.spreads[0].items[0].bounds[2]: 180.0 -> 340.0 |
| `object.releaseCompoundPath` | read-ok | {ids?} — each subpath becomes its own object → {ids} | {"ids": [11]} |
| `object.pathfinder` | verified | {op: add\|subtract\|intersect\|exclude\|minusBack, ids?} — combine the selected shapes into one, which keeps the frontmost object's look and … | inspect.spreads[0].items[0].bounds[2]: 220.0 -> 420.0 |
| `object.gradientFeather` | verified | {on?: true, radial?, angle?, start?: opacity 0–100 (100), end?: (0), from?: [x,y], to?: [x,y] (spread coords: the Gradient Feather tool's… | spreads[0].items[0].effects.gradientFeather.angle: "<absent>" -> 0.0 |
| `object.caption` | verified | {text?: template (default "{name}"; variables {name} {path} {altText} {label} {ppi} {dimensions} {format}), position?: below\|above\|left\|r… | attrs.characterStyle: "<absent>" -> "[None]" |
| `object.pdfLayers` | read-ok | {id?} → [{name, visible, default}] — the layers of the selected placed PDF | placed layered PDF, returned [{"default": true, "name": "Red Box", "overridden": false, "visible": true}] |
| `object.pdfPageInfo` | read-ok | {id?} → {id, page (1-based), pages, crop, artboards (the file is an .ai)} — the page shown by the placed PDF | {"artboards":false,"crop":"crop","id":8,"page":1,"pages":3}; refuses extra param page: "unknown parameter `page`; the command takes: id"; non-PDF -> "invalid parameters for `object.pdfPageInfo`: not a |
| `object.pdfPage` | verified | {ids?, page: n (1-based), crop?: crop\|art\|trim\|bleed\|media\|contentVisible\|contentAll (default: keep the current one)} — show another page… | {"ids":[8],"page":2,"crop":"crop"}; refusals: page 0 -> "invalid parameters for `object.pdfPage`: `page` must be a whole number from 1"; page 4 -> "the PDF has 3 page(s)"; crop bogus -> "unknown pdfCr |
| `object.layerOptions` | verified | {ids?, hidden: [layer name], useDefaults?: bool} — hide layers; useDefaults:false makes [] explicitly all on; legacy [] restores file def… | spreads[0].items[0].pdfHiddenLayers[0]: "<absent>" -> "Red Box" |
| `object.qrCode` | verified | {type?: url\|text\|sms\|email\|vcard (default url), content (url/text), number?, message?, to?, subject?, body?, name?, phone?, email?, org?,… | inspect.spreads[0].items[0].children[0].bounds[0]: "<absent>" -> 88.27586206896552 |
| `object.convertShape` | verified | {to: rectangle\|roundedRectangle\|beveledRectangle\|inverseRoundedRectangle\|ellipse\|triangle\|polygon\|line\|orthogonalLine\|openPath\|closedPath… | inspect.spreads[0].items[0].kind: "<rectangle>" -> "<ellipse>" |
| `object.gradient` | verified | {kind?: linear\|radial, stops?: [{location: 0–100, color: "#rrggbb"\|{c,m,y,k}(0..100)\|[r,g,b](0..255)\|{model: rgb\|cmyk\|gray, …}(0..1) \| sw… | inspect.spreads[0].items[0].fill: "[None]" -> "Gradient" |
| `object.color` | verified | {color: "#rrggbb"\|{c,m,y,k}(0..100)\|[r,g,b](0..255)\|{model: rgb\|cmyk\|gray, r,g,b\|c,m,y,k\|k}(0..1), target?: fill\|stroke, text?: bool, ids… | inspect.spreads[0].items[0].fill: "[None]" -> "R=51 G=102 B=153" |

## path (15)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `path.create` | verified | {spread?, anchors: [{p:[x,y], in?:[x,y], out?:[x,y]}], closed?: bool} | inspect.spreads[0].items[1].bounds[0]: "<absent>" -> 100.0 |
| `path.appendAnchor` | verified | {id, anchor: {p, in?, out?} (spread coords), subpath?: index (default the last), at?: end\|start (default end)} — after the subpath's last… | inspect.spreads[0].items[0].bounds[2]: 200.0 -> 300.0 |
| `path.setAnchor` | verified | {id, subpath?: index (default the last), anchor: index\|"first"\|"last", p?, in?, out? (spread coords)} — moves an anchor or its direction … | inspect.spreads[0].items[0].bounds[0]: 100.0 -> 110.0 |
| `path.reverse` | read-ok | {ids?, subpath?: index (only that subpath of the first target)} — the anchors run the other way (the end point becomes the start) | {"reversed": 1} |
| `path.close` | verified | {id, subpath?: index (default every subpath)} | spreads[0].items[0].path.subpaths[0].closed: false -> true |
| `path.moveAnchors` | verified | {id, anchors: [[subpath, index]], dx, dy, handle?: in\|out, wrap?: bool, content?: bool} \| {points: [[id, subpath, index, dx?, dy?]], dx?,… | null; wrap outline anchor moved to [220,90]; surrounding anchors unchanged |
| `path.addAnchor` | read-ok | {id, at: [x,y] (spread coords; the nearest point on the path), tolerance?: pt (default 4), wrap?: bool (on the object's text wrap outline… | {"anchor":1,"subpath":0}; outline anchors 100,100 / 150,100 / 200,100 / ... |
| `path.deleteAnchor` | verified | {id, subpath, anchor, wrap?: bool (a point of the object's text wrap outline instead), content?: bool (with wrap: prefer the placed graph… | returns {"deleted":false} (looks like an object-removed flag) but outline loses an anchor each call; after last anchor: object.textWrapPath: invalid parameters for `object.textWrapPath`: the object ha |
| `path.convertAnchor` | read-ok | {id, subpath, anchor, to?: [x,y] (spread coords: drag out symmetric handles to there), corner?: bool} — without `to`, a smooth point beco… | {"kind": "smooth"} |
| `path.erase` | read-ok | {id, points: [[x,y], …] (spread coords: the Erase tool's drag), tolerance?: pt (default 4)} — removes the stretch of path the drag ran along | {"subpaths": 2} |
| `path.smooth` | read-ok | {id, points: [[x,y], …] (spread coords), tolerance?: pt (default 4)} — re-fits the stretch the drag ran along with fewer, smoother anchors | {"subpaths": 1} |
| `path.join` | verified | {ids?} — one open path: closes it; two open paths: joins them where their ends are nearest (coincident ends become one point) into the fi… | inspect.spreads[0].items[0].bounds[2]: 180.0 -> 340.0 |
| `path.deletePoints` | verified | {points?: [[id, subpath, index]], wrap?: bool (points of the objects' text wrap outlines), content?: bool (with wrap: prefer the placed g… | {"deleted":1,"removed":[]}; outline went from 3 to 2 anchors |
| `path.convertPoints` | read-ok | {kind: plain\|corner\|smooth\|symmetrical, ids?} — the Direct Selection tool's selected points, or every point of the selected paths: plain … | {"converted": 4} |
| `path.split` | verified | {id, at: [x,y] (spread coords; the nearest point on the path)} — Scissors: an open path becomes two, a closed one opens there → {ids} | inspect.spreads[0].items[0].bounds[2]: 250.0 -> 200.0 |

## tool (3)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `tool.polygonSettings` | read-ok | {sides?: 3–100, starInset?: 0–100 (%)} → the settings new polygons use | {"sides": 6, "starInset": 0.0} |
| `tool.select` | read-ok | {tool: selection\|directSelection\|type\|rectangleFrame\|…} | {"tool": "selection"} |
| `tool.list` | read-ok | {} | [[{"icon": "tool-selection", "id": "selection", "label": "Selection Tool", "shortcut": "V"}], [{"icon": "tool-direct", "id": "directSelection", "label": "Direct Selection Tool", "shortcut": "A"}], [{" |

## gap (1)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `gap.move` | verified | {at: [x, y] (spread), delta?: pt \| dx? \| dy?: a drag (the part along the gap's axis counts), spread?} — Gap tool: the gap at `at` between… | inspect.spreads[0].items[0].bounds[2]: 220.0 -> 230.0 |

## article (6)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `article.list` | read-ok | {} → [{name, items, export}] | [{"export": true, "items": [], "name": "ProbeArticle"}] |
| `article.new` | verified | {name?, ids? (default: the selection)} → {name} | readback[0].export: "<absent>" -> true |
| `article.add` | verified | {name, ids? (default: the selection)} — appended in order | readback[0].items[0]: "<absent>" -> 11 |
| `article.remove` | verified | {name, ids} | readback[0].items[0]: 11 -> "<absent>" |
| `article.options` | verified | {name, to?: new name, export?: bool, order?: [ids] (reorder)} | [0].name: "Article1" -> "Story Main" |
| `article.delete` | verified | {name} | readback[0].export: true -> "<absent>" |

## type (45)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `type.createOutlines` | verified | {ids?} — text frames become compound paths of their glyphs (one per line and text colour, grouped when several, so Ungroup separates the … | attrs.characterStyle: "[None]" -> "<absent>" |
| `type.onPath` | verified | {id: path, text?, start?: distance along the path, flip?, align?: baseline\|ascender\|descender\|center} → {story} — the text cursor goes in… | attrs.characterStyle: "<absent>" -> "[None]" |
| `type.pathOptions` | read-ok | {id?, start?, end?: distance along the path or null (the path's end), flip?, align?: baseline\|ascender\|descender\|center, delete?: true (D… | {"align": "baseline", "end": null, "flip": false, "start": 10.0} |
| `type.pickUpFormat` | read-ok | {frame, point} — the Eyedropper with text selected: the character and paragraph formatting (styles and overrides) of the text under the p… | {"paragraphStyle": "[Basic Paragraph]", "style": "[None]"} |
| `type.fillWithPlaceholder` | verified | {frame?, story?} | inspect.stories[0].length: 76 -> 565 |
| `type.char` | verified | {attrs: {fontFamily?, fontStyle?, size?, leading?: {kind:auto}\|{kind:points,value}, tracking?, kerning?, hScale?, vScale?, baselineShift?… | strokeWeight 5 -> null, chars.strokeWeight 5.0 (same); 900 -> error "invalid parameters for `type.char`: strokeWeight 900: 0 to 800 pt"; -1 -> error "... strokeWeight -1: 0 to 800 pt" |
| `type.kernPair` | verified | {kerning: {kind: metrics\|optical\|none}\|{kind: manual, value: 1/1000 em}\|null} — at a caret in text, the pair at the caret (the character … | attrs.chars.kerning.kind: "metrics" -> "manual" |
| `type.para` | verified | {mirrorAlign?: bool (with a direction in attrs that differs from a paragraph's own and no align, the paragraph's alignment mirrors too: l… | call returned null with mirrorAlign:true; para.align became "right", para.direction "leftToRight" |
| `type.align` | verified | {align: left\|center\|right\|leftJustified\|…} | attrs.para.align: "left" -> "center" |
| `type.alignLeft` | verified | {} | para.align: "left" -> "center" |
| `type.alignCenter` | verified | {} | attrs.para.align: "left" -> "center" |
| `type.alignRight` | verified | {} | attrs.para.align: "left" -> "right" |
| `type.justify` | verified | {} | attrs.para.align: "left" -> "leftJustified" |
| `type.justifyAll` | verified | {} | align left → fullyJustified |
| `type.bold` | verified | {on?: bool} — the family's bold style, keeping italic (style linking); toggles when `on` is left out | attrs.chars.fontStyle: "Regular" -> "Bold" |
| `type.italic` | verified | {on?: bool} — the family's italic style, keeping the weight (style linking); toggles when `on` is left out | attrs.chars.fontStyle: "Regular" -> "Italic" |
| `type.swapFillStroke` | verified | {} — swap each selected character's resolved fill/stroke and tints; at a caret, swap the next typing's colors | attrs.chars.fill: "[Black]" -> "[None]" |
| `type.underline` | verified | {} | attrs.chars.underline: false -> true |
| `type.allCaps` | verified | {} | attrs.chars.capitalization: "normal" -> "allCaps" |
| `type.tateChuYoko` | verified | {on?: bool} — set the selected text horizontally within one em of a vertical line (toggles by default) | attrs.chars.tateChuYoko: false -> true |
| `type.ruby` | verified | {text?, type?: group\|perCharacter, alignment?: left\|center\|right\|fullJustify\|jis\|equalAki\|oneAki, position?: aboveRight\|belowLeft, xOffse… | null; chars.rubyAdjustLeading true (was false), ownChars {"ruby":"ruby","rubyAdjustLeading":true,"rubyFontSize":6.0,...} |
| `type.kenten` | verified | {on?: bool, kind?: sesameDot\|whiteSesameDot\|fisheye\|blackCircle\|smallBlackCircle\|bullseye\|blackTriangle\|whiteTriangle\|whiteCircle\|smallWh… | attrs.chars.kenten: false -> true |
| `type.shatai` | verified | {magnification?: % (0 = off), angle?: degrees, adjustRotation?: bool, adjustTsume?: bool} — slant the selected characters by compressing … | attrs.chars.shataiMagnification: 0.0 -> 50.0 |
| `type.autoTateChuYoko` | verified | {digits?: 0..10 (0 = off), includeRoman?: bool} — in vertical text, set runs of up to `digits` half-width digits (and roman letters) acro… | attrs.para.autoTcy: 0 -> 2 |
| `type.gridSettings` | verified | {alignment?: none\|romanBaseline\|emTop\|emCenter\|emBottom\|icfTop\|icfBottom, firstLineOnly?: bool, gyoudori?: 0..100 (0 = auto), paragraphGy… | attrs.para.gridAlign: "none" -> "allLines" |
| `type.rotateRoman` | verified | {on?: bool} — half-width characters stand upright in vertical text, for the selected paragraphs (toggles by default) | attrs.para.rotateRoman: false -> true |
| `type.romanWordBreak` | verified | {on?: bool} — roman words in the selected paragraphs may break between any two letters, without a hyphen (toggles by default) | attrs.para.romanWordBreak: false -> true |
| `type.warichu` | verified | {on?: bool, lines?: int, size?: number, lineSpacing?: number, align?: auto\|left\|center\|right\|justify, charsBeforeBreak?: int, charsAfterB… | attrs.chars.warichu: false -> true |
| `type.storyDirection` | verified | {vertical: bool} — the stories of the text selection or the selected frames: vertical lines run top to bottom and follow each other right… | inspect.stories[0].lines: 2 -> 4 |
| `type.kernStep` | verified | {steps?: n (default 1; negative tightens), amount?: 1/1000 em (in place of steps × the document's kerningIncrement)} — with a caret, the … | attrs.chars.tracking: 0.0 -> 20.0 |
| `type.sizeUp` | verified | {} | attrs.chars.size: 12.0 -> 14.0 |
| `type.sizeDown` | verified | {} | attrs.chars.size: 12.0 -> 10.0 |
| `type.leadingStep` | verified | {amount?: points (default 2; negative tightens)} — the leading of the selected text, in points; starting from the resolved value (size × … | {"leading":19.4} then {"leading":21.4} then {"leading":18.4}; from Auto it starts at size x Auto Leading percentage + amount; no selection -> "command `type.leadingStep` is not available right now: se |
| `type.changeCase` | verified | {case: upper\|lower\|title\|sentence} — the selected text, or the stories of selected frames (formatting kept) | inspect.stories[0].preview: "Alpha beta gamma. Delta epsilon zeta.\nEta theta iota kappa. Lambda mu nu xi." -> "ALPHA BETA GAMMA. DELTA EPSILON ZETA.\nETA THETA IOTA KAPPA. LAMBDA MU NU XI." |
| `type.openType` | read-ok | {feature?: dlig\|frac\|ordn\|swsh\|titl\|calt\|zero\|ssNN\|any tag, on?: bool (default: toggle), figures?: tabularLining\|proportionalOldstyle\|pro… | {"features": [], "figures": "default"} |
| `type.selectionAttrs` | read-ok | {mixed?: bool} → resolved character/paragraph attributes at the text selection; `ownChars`: what the text has of its own over its paragra… | rightToLeftText:true; storyOptions {"direction":"leftToRight","opticalMargin":false,"opticalMarginSize":12.0,"vertical":false}; chars adds rubyAdjustLeading:false; para adds keepWithPrevious:false, wo |
| `type.openTypeFeatures` | read-ok | {} → the OpenType features and stylistic sets the selected text's fonts offer, each with its applied and available state (none, some or a… | {"features": [{"applied": "none", "available": "all", "tag": "aalt"}, {"applied": "none", "available": "all", "tag": "c2sc"}, {"applied": "none", "available": "all", "tag": "case"}, {"applied": "none" |
| `type.feature` | verified | {features: {tag: true\|false, …}} — turns OpenType features on or off across the selected text, keeping each run's other features | charOverrides: 0 -> 1 |
| `type.tabs.get` | read-ok | {style?} → {tabs, leftIndent, firstLineIndent, rightIndent, width, frame?, column?: [x0,y0,x1,y1] (frame inner space)} — the first select… | {"column": [36.0, 36.0, 320.0, 240.0], "firstLineIndent": 0.0, "frame": 11, "leftIndent": 0.0, "rightIndent": 0.0, "tabs": [], "width": 284.0} |
| `type.tabs.add` | verified | {position (pt from the column's left edge), align?: left\|center\|right\|char, leader? (≤ 8 characters), alignOn? (one character), style?} →… | attrs.para.tabs[0].align: "<absent>" -> "left" |
| `type.tabs.move` | verified | {index, position, style?} → {index, tabs} | attrs.para.tabs[0].position: 120.0 -> 150.0 |
| `type.tabs.change` | verified | {index, align?: left\|center\|right\|char, leader?, alignOn?, style?} → {index, tabs} | attrs.para.tabs[0].align: "left" -> "center" |
| `type.tabs.remove` | verified | {index, style?} → {tabs} | attrs.para.tabs[0].align: "left" -> "<absent>" |
| `type.tabs.clear` | verified | {style?} → {tabs} | tabs[0].align: "left" -> "<absent>" |
| `type.tabs.repeat` | verified | {index, width?, style?} → {index, tabs} — repeats the distance from the previous stop (or the left indent) to this one up to the column w… | attrs.para.tabs[1].align: "<absent>" -> "left" |

## flex (5)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `flex.add` | verified | {ids?} — the selected objects (top level, one spread) in a new Flex Layout container where they are; aligned objects get that direction, … | inspect.spreads[0].items[0].children[0].bounds[0]: "<absent>" -> 60.0 |
| `flex.convert` | read-ok | {ids?} — a group (its objects) or a rectangle frame (with what is pasted into it) becomes a Flex Layout container → {id} | {"id": 11} |
| `flex.remove` | read-ok | {ids?} — the container goes; its objects stay where they are, grouped when there are several (a container with its own fill or stroke sta… | {"ids": [11]} |
| `flex.set` | verified | {ids?, direction?: row\|rowReverse\|column\|columnReverse, wrap?: bool, justify?: flexStart\|center\|flexEnd\|spaceBetween\|spaceAround\|spaceEve… | spreads[0].items[0].content.items[1].xf[4]: 0.0 -> -228.0 |
| `flex.reorder` | read-ok | {id (an object in a container), to?: index \| by?: ±n} — its place in the container's order → {index} | {"index": 1} |

## book (15)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `book.new` | verified | {path} — an empty book file (.dcbook) | readback.path: "/scratch/ou -> "/scratch/ou |
| `book.open` | read-ok | {path} → {documents} | {"documents": 0} |
| `book.openDocument` | read-ok | {index} — open the chapter at this zero-based Book index, resolving its path relative to the Book file | {"index":1, "documentFonts":0, "linkChecks":0, "warnings":[]}; bad index -> "invalid parameters for `book.openDocument`: no document 9" |
| `book.close` | verified | {} | readback.command: "<absent>" -> "book.list" |
| `book.add` | verified | {path, at?: index} | readback.documents[1].firstPage: "<absent>" -> 4 |
| `book.move` | verified | {from, to} — zero-based indices; to is the final index after removal (0..document count). Saves only the manifest; then Update Numbering … | {"moved":true,"numberingNeedsUpdate":true}; bad index -> "invalid parameters for `book.move`: source and destination must be existing document indices" |
| `book.remove` | verified | {index} | readback.documents[0].firstPage: 1 -> "<absent>" |
| `book.styleSource` | verified | {index} | styleSource: 0 -> 1 |
| `book.list` | read-ok | {} → {path, styleSource, numberingNeedsUpdate, documents: [{path (as the book stores it), file (resolved against the book's folder; the s… | adds numberingNeedsUpdate:false; each document adds file (resolved path), path kept |
| `book.paginate` | read-ok | {allowOutside?: bool} — each document starts numbering where the previous one ended, and takes its chapter number (automatic: one more th… | {chapters:["1","2"], outsideFolder:[], pages:4}; with outside chapter: refused "a chapter outside the book's folder may be rewritten: <path>; pass {\"allowOutside\": true} to update it"; allowOutside: |
| `book.syncStyles` | read-ok | {allowOutside?: bool} — paragraph and character styles and swatches of the style source go into every document (by name) (chapters outsid… | {synced:1, outsideFolder:[]}; with outside chapter {} refused: a chapter outside the book's folder may be rewritten: <path>; pass {"allowOutside": true} to update it; allowOutside:true -> {outsideFold |
| `book.outsideFolder` | read-ok | {command?: "book.paginate"\|"book.syncStyles"\|"book.refreshToc"} — the chapters outside the book's own folder that update may rewrite, lin… | {"chapters":[absolute path of outside chapter]}; default command book.paginate |
| `book.refreshToc` | verified | {allowOutside?: bool} — close all Book documents first; stabilize one configured Entire Book TOC and Book numbering in at most four passe… | {"entries":3,"fresh":true,"passes":2,"pendingSave":false,"story":9,"tocs":[{entries:3,story:9}],"history":[{pass,labelsAgree,stateUnchanged,tocPages}...]}; refusals: no TOC -> "configure and save an E |
| `book.tocFreshness` | read-ok | {check?: bool} → {configured, fresh, reason?}; read-only validation of saved Book TOC sources, numbering and content. configured is false… | {"configured":false,"fresh":true} or {"configured":true,"fresh":false,"reason":"invalid parameters for `book.refreshToc`: Book document ... is open. ..."} or {"configured":true,"fresh":true} |
| `book.exportPdf` | read-ok | {path?, pages?: "1-3,5" or [n] (counted through the book, in book order), …the options of file.exportPdf (bleed, marks, spreads, flatten,… | {bytes, pages:4, path, warnings:[]}; pages:"2-3" -> pages 2; bleed+marks+compressImages -> pages 4; after book.move (numberingNeedsUpdate true): refused "The Book's page numbering is out of date: the  |

## button (3)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `button.set` | read-ok | {ids?, action: page\|firstPage\|lastPage\|nextPage\|previousPage\|url\|none, page?, url?} — the selected objects act on release in interactive PDF | {"buttons": 1} |
| `button.clear` | read-ok | {ids?} | {"buttons": 1} |
| `button.list` | verified | {} → [{id, name, action}] | [0].name: "<absent>" -> "" |

## form (3)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `form.set` | read-ok | {ids?, kind: textField\|checkBox\|comboBox\|listBox\|signature, name?, value?, options?: [string], multiline?, required?, fontSize?} — intera… | {"fields": 1} |
| `form.clear` | verified | {ids?} — no longer a form field | [0].name: "Field1" -> "<absent>" |
| `form.list` | verified | {} → [{id, kind, name, value, options}] | [0].name: "<absent>" -> "Field1" |

## color (5)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `color.settings` | read-ok | {rgb?: working RGB profile, cmyk?: working CMYK profile, intent?: perceptual\|relative\|saturation\|absolute, bpc?: bool} → {rgb, cmyk, inte… | {"bpc": true, "cmyk": "Coated FOGRA39 (fitted, craft-cms)", "intent": "relative", "profiles": [{"builtin": true, "kind": "rgb", "name": "sRGB IEC61966-2.1"}, {"builtin": true, "kind": "rgb", "name": " |
| `color.loadProfile` | verified | {path} — an ICC profile (.icc/.icm) to use as a working space or proof target | profiles[7].name: "<absent>" -> "Rec. 709" |
| `color.convert` | read-ok | {color: {model: rgb, r, g, b} \| {model: cmyk, c, m, y, k} \| {model: gray, k}, to: rgb\|cmyk\|gray\|lab} — through the working spaces | {"c": 0.8424807786941528, "k": 0.012222002260386944, "m": 0.5661570429801941, "model": "cmyk", "y": 0.2000114470720291} |
| `color.extractTheme` | read-ok | {id?: selected image frame} → {from, colors: [up to five RGB hex colours]} — samples the source raster, ignoring transparent pixels; at m… | {"colors": ["#3e3e80", "#3ebd80", "#9e3e80", "#bebd80", "#de3e80"], "from": 11} |
| `color.sample` | verified | {at: [x,y] (spread coords), spread?, target?: fill\|stroke, ids?, matchFrom?: id} → {color: "#rrggbb", swatch, from: image id} — the Eyedr… | at [100,100] with red rect on top: {"color":"#ff0000","from":7,"swatch":"R=255 G=0 B=0"}; at blue on non-printing layer: {"color":"#0000ff","from":7,"swatch":"R=0 G=0 B=255"} |

## swatch (13)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `swatch.addColorTheme` | verified | {colors: [one to five RGB hex colours], name?: group name} → {name, swatches} — adds the previewed palette as one undoable swatch group | inspect.swatches[10]: "<absent>" -> "Color Theme 1" |
| `swatch.create` | verified | {name?, color: "#rrggbb"\|{c,m,y,k}(0..100)\|[r,g,b](0..255)\|{model: rgb\|cmyk\|gray, …}(0..1), spot?: bool} \| {name? ("New Gradient Swatch")… | inspect.swatches[10]: "<absent>" -> "ProbeSwatch" |
| `swatch.new` | verified | {swatch?: name, target?: fill\|stroke} → {name} — the Swatches panel's New Swatch: `swatch` (default: the selection's fill or stroke) as a… | inspect.swatches[10]: "<absent>" -> "[Paper] copy" |
| `swatch.load` | read-ok | {path?\|base64?, replace?: bool} — colour swatches from a swatch exchange (.ase) file; a name the file repeats gets a number ("Red 2") and… | {"added": 0, "replaced": 0} |
| `swatch.save` | read-ok | {path?, names?: [swatch names] (default: all colour swatches)} → {base64} or writes `path` (.ase) | {"base64": "QVNFRgABAAAAAAAGAAEAAAA8ABIAQwA9ADEAMAAwACAATQA9ADAAIABZAD0AMAAgAEsAPQAwAABDTVlLP4AAAAAAAAAAAAAAAAAAAAACAAEAAAA8ABIAQwA9ADAAIABNAD0AMQAwADAAIABZAD0AMAAgAEsAPQAwAABDTVlLAAAAAD+AAAAAAAAAAAAA |
| `swatch.addToSwatches` | read-ok | {swatch?: name (default: the selection's fill), target?: fill\|stroke, name?: new name} — makes an unnamed colour a swatch | {"name": "R=51 G=102 B=153"} |
| `swatch.options` | verified | {name, to?: new name, nameWithValue?: bool, color?: "#rrggbb"\|{c,m,y,k}(0..100)\|[r,g,b]\|{gray}(0..100), spot?: bool, tint?: 0–1 (tint swa… | swatches[10].name: "Brand" -> "Brand Blue" |
| `swatch.addUnnamed` | read-ok | {} — every unnamed colour used becomes a swatch | {"added": 0} |
| `swatch.delete` | verified | {name} | inspect.swatches[10]: "ProbeSwatch" -> "<absent>" |
| `swatch.newColorGroup` | verified | {name?, swatches?: [names]} — a Swatches panel folder (the swatches move into it) → {name} | colorGroups[0].name: "<absent>" -> "G" |
| `swatch.moveToGroup` | verified | {swatches: [names], group: name \| null (top level)} | colorGroups[0].swatches[0]: "Brand" -> "<absent>" |
| `swatch.ungroupColorGroup` | verified | {name} — its swatches go back to the top level | colorGroups[0].name: "G" -> "<absent>" |
| `swatch.renameColorGroup` | verified | {name, to} | colorGroups[0].name: "G" -> "H" |

## changes (6)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `changes.track` | verified | {on?: bool (default: toggle)} | settings.trackChanges: false -> true |
| `changes.list` | read-ok | {} → [{story, start, end, kind: inserted\|deleted, text}] | [{"end": 5, "kind": "deleted", "start": 0, "story": 12, "text": "Alpha"}, {"end": 13, "kind": "inserted", "start": 5, "story": 12, "text": "Changed "}] |
| `changes.accept` | verified | {story, start} — the change at that position | readback[0].end: 5 -> 8 |
| `changes.reject` | verified | {story, start} — the change at that position | readback[0].end: 5 -> 13 |
| `changes.acceptAll` | verified | {story?} — deleted text goes, added text stays | readback[0].end: 5 -> "<absent>" |
| `changes.rejectAll` | verified | {story?} — added text goes, deleted text comes back | readback[0].end: 5 -> "<absent>" |

## condition (5)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `condition.list` | verified | {} → [{name, color, visible}] | [0].name: "<absent>" -> "C1" |
| `condition.new` | verified | {name, color?: [r, g, b], visible?} → {name} | readback[0].color[0]: "<absent>" -> 79 |
| `condition.options` | verified | {name, to?: new name, color?: [r, g, b], visible?: bool} | readback[0].visible: true -> false |
| `condition.delete` | verified | {name} — the text it was applied to stays (shown) | readback[0].color[0]: 79 -> "<absent>" |
| `condition.apply` | verified | {name, on?: bool (default true), only?: bool (remove the others)} — to the selected text; `name: null` with `only` removes all | attrs.charOverrides: 0 -> 1 |

## library (8)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `library.new` | verified | {path?} — an empty Object Library (saved to `path` when given) | library.list before: error `no library open`; after: [] (library open, 0 items) |
| `library.open` | read-ok | {path \| json} → {items} | {"items": 0} |
| `library.list` | read-ok | {} → [{index, name, description}] | [{"description": "", "index": 0, "name": "rectangle"}] |
| `library.json` | read-ok | {} → the library as JSON text (to save where there's no file system) | {"json": "{\"items\":[{\"name\":\"rectangle\",\"description\":\"\",\"snippet\":\"UEsDBAoAAAAAAAAAIQAnYSB5HwAAAB8AAAAIAAAAbWltZXR5cGVhcHBsaWNhdGlvbi92bmQuZGVzaWduY3JhZnQremlwUEsDBBQAAAAIAAAAIQDg/YjOQQA |
| `library.add` | verified | {name?, description?} — the selection → {index} | [0].name: "<absent>" -> "Item1" |
| `library.place` | verified | {index, spread?, x?, y?} — at its original position unless x/y (top-left) are given | inspect.spreads[0].items[1].bounds[0]: "<absent>" -> 60.0 |
| `library.remove` | verified | {index} | [0].name: "Item1" -> "<absent>" |
| `library.close` | verified | {} | library.list before: [] (open); after: error `no library open` |

## conveyor (4)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `conveyor.collect` | read-ok | {ids? (default: the selection)} — each object onto the Content Collector conveyor → {count} | {"count": 2} |
| `conveyor.place` | verified | {index? (0), spread?, x?, y?, keep?: bool (stay on the conveyor)} — the Content Placer: the collected object at x/y (top-left) | inspect.spreads[0].items[1].bounds[0]: "<absent>" -> 60.0 |
| `conveyor.list` | verified | {} → [name] | [0]: "<absent>" -> "rectangle" |
| `conveyor.clear` | verified | {} | [0]: "rectangle" -> "<absent>" |

## list (4)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `list.bullets` | verified | {on?: bool (default: off when every selected paragraph has bullets, else on)} — the Bulleted List button: paragraphs with no indents get … | attrs.para.firstLineIndent: 0.0 -> -18.0 |
| `list.numbers` | verified | {on?: bool (default: off when every selected paragraph is numbered, else on)} — the Numbered List button, as list.bullets | attrs.para.firstLineIndent: 0.0 -> -18.0 |
| `list.define` | read-ok | {name, continueAcrossStories?: true, rename?} — paragraphs join it with type.para {listType: numbers, listName} | {"lists": [{"continueAcrossStories": true, "name": "ProbeList2"}]} |
| `list.delete` | verified | {name} | settings.lists[0].name: "L1" -> "<absent>" |

## story (9)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `story.placeAndLink` | verified | {story (parent), rect, spread?} — a new frame whose story copies the parent and stays linked → {id, story} | inspect.spreads[0].items[1].bounds[0]: "<absent>" -> 400.0 |
| `story.links` | verified | {} → [{story, parent, outOfDate}] | [0].outOfDate: "<absent>" -> false |
| `story.updateLink` | read-ok | {story? (default: every out-of-date linked story)} — the child takes the parent's current content (its own edits are replaced) | {"updated": 0} |
| `story.unlink` | verified | {story} | [0].outOfDate: false -> "<absent>" |
| `story.setDirection` | verified | {story?, frame?: a text frame of the story (default: the stories of the selection), direction: leftToRight\|rightToLeft} — column progress… | story 8 and story 10 both rightToLeft; explicit {story,f1,direction:leftToRight} still works on one story |
| `story.options` | verified | {story?, frame?: a text frame of the story (default: the stories of the text selection or the selected frames), opticalMargin?: bool — Op… | attrs.storyOptions.opticalMargin: false -> true |
| `story.setText` | verified | {story, text} — replace a story's whole text | inspect.stories[0].length: 76 -> 20 |
| `story.replaceRange` | verified | {story, start, end, text} — replace a byte range keeping surrounding formatting | inspect.stories[0].length: 76 -> 78 |
| `story.get` | read-ok | {story? \| frame?} → text, frames, paragraphs, vertical, lines, overset (the UTF-8 byte offset into `text` where it stops fitting its fram… | {"direction": "leftToRight", "frames": [11], "id": 12, "length": 76, "lines": 2, "overset": null, "oversetChars": null, "paragraphs": 2, "text": "Alpha beta gamma. Delta epsilon zeta.\nEta theta iota  |

## math (2)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `math.insert` | verified | {latex, size?: points (12), x?, y?, spread?} or {id, latex, size?} — at the text insertion point (inline), else as a frame; with `id`: ed… | inspect.stories[0].length: 76 -> 79 |
| `math.svg` | read-ok | {latex, size?} → {svg, width, height} — typeset without placing | {"height": 25.896, "svg": "<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"10.12pt\" height=\"25.90pt\" viewBox=\"0 0 10.124 25.896\"><rect x=\"1.200\" y=\"12.588\" width=\"7.724\" height=\"0.720\"/ |

## media (2)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `media.options` | verified | {ids?, playOnPageLoad?, loop?, controls?, poster?: {path \| base64+name} \| null (placeholder)} — for placed video and sound | loop: false -> true |
| `media.get` | read-ok | {id?} → {kind, name, playOnPageLoad, loop, controls, poster} | {"controls": true, "kind": "audio", "loop": false, "name": "test.wav", "playOnPageLoad": false, "poster": null} |

## liquid (2)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `liquid.pageRule` | read-ok | {rule: off\|scale\|reCenter\|guideBased\|objectBased\|controlledByParent (the parent page's rule), pages?: [1-based] (default: all)} | {"pages": 3} |
| `liquid.object` | read-ok | {ids?, resizeWidth?, resizeHeight?, pinTop?, pinBottom?, pinLeft?, pinRight?} — for object-based pages | {"objects": 2} |

## guide (10)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `guide.liquid` | verified | {spread?, page, index, on?: bool (default true)} | spreads[0].pages[0].guides[0].liquid: "<absent>" -> true |
| `guide.add` | verified | {orientation: horizontal\|vertical, position (spread coordinate, at most 1000000 pt either way), spread?, page? (index in the spread; defa… | inspect.selection.guides[0].index: 0 -> 1 |
| `guide.move` | verified | {spread?, page, index, position (at most 1000000 pt either way)} | readback[0].position: 300.0 -> 120.0 |
| `guide.moveBy` | read-ok | {dx?, dy?, guides?: [{spread?, page, index}] (default: the selected guides)} — vertical guides move by dx, horizontal ones by dy, as one … | {"moved": 1} |
| `guide.delete` | verified | {spread?, page, index}, or {} for the selected guides; an address without page or index is an error | inspect.selection.guides[0].index: 0 -> "<absent>" |
| `guide.deleteAll` | verified | {spread?} | inspect.selection.guides[0].index: 0 -> "<absent>" |
| `guide.list` | read-ok | {spread?} → [{page, index, orientation, position, spread, selected}] | [{"index": 0, "orientation": "horizontal", "page": 0, "position": 300.0, "selected": true, "spread": false}] |
| `guide.select` | read-ok | {spread?, page, index, guides?: [{spread?, page, index}] (several, in place of page and index), add?: bool (keep the guides already selec… | {"selected": 1} |
| `guide.selectAll` | read-ok | {spread?} — every guide on the spread that is not locked or on a locked or hidden layer → {selected: n} | {"selected": 1} |
| `guide.deselect` | verified | {} | inspect.selection.guides[0].index: 0 -> "<absent>" |

## layout (36)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `layout.createAlternate` | verified | {name, width, height, from?: source layout name\|index (default: the first), fromName?: names the source layout, rule?: page rule for the copies (default: keep each page's)} → {layout, fi… | inspect bounds: 396x612 only -> + [0,0,900,700] (from/fromName) |
| `layout.pages.insert` | verified | {count?: 1 (1 to 9999), after?: 0-based page index (default: the last page; past it: at the end), before?: 0-based page index (instead of… | inspect.spreads[2].index: "<absent>" -> 2 |
| `layout.rotateSpreadView` | read-ok | {spread?: index (0), angle: 90 (clockwise) \| -90 \| 180 \| 0 (clear)} — turn one spread on screen (output is unaffected) | {"rotation": 90} |
| `layout.pages.delete` | verified | {pages: [index]} | inspect.spreads[1].pages[1].bounds[0]: 612.0 -> "<absent>" |
| `layout.pages.move` | verified | {from, to} or {pages: [0-based page indices], before?: 0..=pageCount, after?: 0-based page index, to?: final start index} | null; [A,A,N,N,N,N] -> [A,N,A,N,N,N] (page at position 0 moved after position 2, its A-Parent travelled with it); {pages:[1,2],before:0} -> [A,N,N,N,N,A]; old {from:0,to:5} still works identically |
| `layout.pages.duplicateSpread` | verified | {spread, atEnd?: bool (Duplicate Spread at End of Document; the Pages panel's New Page button takes a dropped page there), to?: page inde… | {"page":6} and pageCount 6->8 for spreads [0,1] atEnd; {"page":2} and 9->11 for spreads [1,2]; old {"spread":0} still returns {"page":1} (+1 page) in both |
| `layout.pages.applyParent` | verified | {pages: [0-based page indices] \| 1-based range string ("1-5, 8", "8-", "all"), parent: id\|"A-Parent"\|"A"\|null (null or "[None]" clears)} … | {"applied":3} for "1-3"; {"applied":6} for "all"; {"applied":2} for "5-"; {"applied":6} for "all" with parent null (cleared all 6); "8" -> error "page 8 does not exist"; list form same as OLD |
| `layout.parents.new` | verified | {prefix?: 1–4 characters without `-` (default: the next free letter), name?: "Parent", basedOn?: id\|"A-Parent"\|"A"\|null, pages?: 1–10, pr… | {"id":10,"prefix":"B"} with saved pages [(300.0,500.0)]; {"id":14,"prefix":"C"} with 3 pages (841.89, 595.28)=A4 landscape; old prefix/name form unchanged |
| `layout.parents.delete` | verified | {id: parent spread id} — unapply the parent and keep local overrides as ordinary items | inspect.parents[1].basedOn: null -> "<absent>" |
| `layout.parents.edit` | ran | {on?: bool, parent?: id\|"A-Parent"\|"A"} — show parent spreads on the canvas; `parent` shows that parent (and implies on). Turning on with… | no change |
| `layout.parents.options` | verified | {parent: id\|"B-Parent"\|"B", prefix?: 1–4 characters without `-`, name?, basedOn?: id\|"A-Parent"\|"A"\|null (= [None]), pages?: 1–10, preset… | {"basedOn":null,"name":"Two","parent":"B-Two","prefix":"B"}; saved pages [(320.0,480.0)]; second call saved [(612.0,792.0),(612.0,792.0)] = Letter portrait x2 (was A4 landscape x3) |
| `layout.marginsAndColumns` | verified | {pages?: [index] (default all), margins?: number\|{top,bottom,inside,outside}, columns?, gutter?, adjustLayout?: bool (unlocked objects an… | frame 7 (locked) stayed [20.0,20.0,100.0,100.0]; frame 9 same [200.0,200.0,277.78,277.78] |
| `layout.moveColumnGuide` | verified | {spread?, parent? (a parent's prefix, label or index: its spread instead of `spread`), page (index in the spread), gutter (0 = between th… | inspect.spreads[0].pages[0].columnRects[0][2]: 300.0 -> 100.0 |
| `layout.documentSetup` | verified | {width?, height?, pages?: count, startPage?: n, facingPages?, binding?: leftToRight\|rightToLeft, intent?: print\|web\|mobile, margins?: n \|… | frame 7 (locked) stayed [20.0,20.0,100.0,100.0]; frame 9 same [250.0,250.0,355.56,355.56] |
| `layout.pages.toSpread` | verified | {page (1-based), spread (0-based)} — the page joins that spread (up to 10 pages; the spread stops shuffling) | inspect.spreads[0].pages[0].bounds[0]: 0.0 -> 612.0 |
| `layout.spreadShuffle` | verified | {spread (0-based), allow: bool} — off keeps the spread's pages together when pages are added or removed | spreads[0].allowShuffle: true -> false |
| `layout.pageSize` | verified | {pages: [1-based page numbers], width?, height?, preset?: "A4"\|"Letter"\|…, anchor?: 0–8 (reference point that stays put, row-major from t… | inspect.spreads[0].pages[0].bounds[2]: 612.0 -> 500.0 |
| `layout.parentPageSize` | verified | {parent: spread id, page: 0-based parent page index, width?, height?, anchor?: 0–8} — resize only this parent page, keeping document page… | parents[0].pages[0].width: 612.0 -> 700.0 |
| `layout.selectParentPage` | verified | {parent: spread id\|null, page?: 0-based parent page index} — select a parent page with the Page tool; null clears the selection | selection.parentPage[0]: "<absent>" -> 4 |
| `layout.pageOptions` | verified | {pages: [1-based], showParentOverlay?: bool} — Page tool options (Show Parent Page Overlay: the parent page's size drawn over the page) | spreads[0].pages[0].showParentOverlay: "<absent>" -> true |
| `layout.selectPage` | verified | {page: 1-based \| null, ids?: [item ids] (objects selected with it: the Page tool on an object-based page)} — the page the Page tool selec… | inspect.selection.page: "<absent>" -> 0 |
| `layout.section` | verified | {page (1-based; starts a section there), startNumber?: n (1–99999)\|null (continue), style?: arabic\|upperRoman\|lowerRoman\|upperLetters\|low… | inspect.spreads[0].pages[0].name: "1" -> "i" |
| `layout.chapterNumbering` | read-ok | {style?: arabic\|upperRoman\|lowerRoman\|upperLetters\|lowerLetters\|arabicLeadingZero\|arabicThreeDigits\|arabicFourDigits, start?: n (Start Ch… | {"book": null, "chapterNumber": 1, "label": "1", "source": "userDefined", "style": "arabic"} |
| `layout.numberingOptions` | verified | {page, …the settings as layout.section, chapter?: {…the settings as layout.chapterNumbering}} — the section and the document's chapter nu… | inspect.spreads[0].pages[0].name: "1" -> "i" |
| `layout.overrideParentItems` | verified | {page (0-based), ids?: parent items (default: all that show on the page)} → {ids} the page's editable copies | identical: {"ids":[13]} for page 0, {"ids":[15]} for page 1, same inspect |
| `layout.removeOverrides` | read-ok | {page (0-based)} — deletes the page's overridden copies; the parent items show again | {"removed": 0} |
| `layout.detachAll` | read-ok | {page (0-based)} — the page's overridden copies become ordinary items | {"detached": 0} |
| `layout.createGuides` | read-ok | {rows?: 0..1000, columns?: 0..1000, rowGutter?: 12, columnGutter?: 12, fitTo?: margins\|page, removeExisting?: false, spread?, page? (inde… | {"guides": 4} |
| `layout.alternate.delete` | verified | {layout: name\|index} — delete the layout's pages and their objects; the last layout cannot be deleted | inspect.pageCount: 6 -> 4; {layout, pages:2} |
| `layout.alternate.duplicate` | verified | {layout: name\|index, name?: (default "<layout> copy")} → {layout, firstPage, pages} — the layout's pages and objects copied at the same size | inspect.pageCount: 4 -> 6; {layout:"Web 2", firstPage:5, pages:2} |
| `layout.alternate.options` | verified | {layout: name\|index, name?, width?, height?} → {layout} — rename the layout, or resize its pages (objects follow the liquid rules) | page bounds width: 800.0 -> 820.0 |
| `layout.parents.duplicate` | verified | {parent: id\|"A-Parent"\|"A"} — a copy with the next free prefix, its pages and items → {id, prefix} | inspect.parents: A-Parent -> + B-Parent {id:20, prefix:"B"} |
| `layout.adjust` | verified | {width?: pt, height?: pt, autoAdjustMargins?: bool, margins?: n \| {top, bottom, inside, outside}, bleed?: n \| [top, bottom, inside, outsi… | returns document setup {width:800.0,height:1200.0,margins:{...},bleed:[10.0,...],pages:2,...}; refusals: "width: page size out of range (0 < size ≤ 216 in)"; "minFontSize must not exceed maxFontSize"; |
| `layout.pages.splitSpread` | verified | {spread?: 0-based, page?: 1-based page (its spread, instead of `spread`)} → {spreads} — every page of the spread becomes a spread of its … | {"spreads":4}; refusals: "invalid parameters for `layout.pages.splitSpread`: no spread 99"; "missing spread or page" |
| `layout.pages.moveToDocument` | verified | {pages: [0-based page indices] \| 1-based range string ("1-3, 5", "all"), document: index of the open document they go to (not this one), … | {"document":2,"page":1,"pages":2}; errors: "invalid parameters for `layout.pages.moveToDocument`: `document` names this document: use layout.pages.move"; "no page 9 (the document has 3 pages, indices  |
| `layout.pages.copyFromDocument` | verified | {document: index of the open document they come from (not this one), pages: [0-based page indices of that document] \| 1-based range strin… | {"page":0,"pages":1}; error: "invalid parameters for `layout.pages.copyFromDocument`: `document` names this document: use layout.pages.move" |

## xml (10)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `xml.tags` | read-ok | {} → {root, tags: [{name, color}], styleMap: [[style, tag]], dtd: bool} | {"dtd": false, "root": "Root", "styleMap": [], "tags": [{"color": [230, 120, 40], "name": "ProbeTag"}]} |
| `xml.newTag` | verified | {name, color?: [r, g, b]} | readback.tags[1].color[0]: "<absent>" -> 60 |
| `xml.deleteTag` | verified | {name} — tagged objects are untagged | readback.tags[0].color[0]: 230 -> "<absent>" |
| `xml.tagText` | verified | {tag \| null (untag)} — the selected text becomes an inline element | readback.tags[0].color[0]: "<absent>" -> 230 |
| `xml.tag` | verified | {tag (made if new), ids? (default: the selection)} — `tag: null` untags | readback.tags[0].color[0]: "<absent>" -> 230 |
| `xml.mapStyle` | verified | {style: paragraph style, tag \| null} — that style's paragraphs export as `<tag>` elements and import back with it | readback.styleMap[0][0]: "<absent>" -> "ProbePara" |
| `xml.structure` | read-ok | {} → {root, elements: [{tag, id, kind, text?}]} in reading order | {"elements": [], "root": "Root"} |
| `xml.loadDtd` | verified | {path \| text} — keep the DTD for validation and add a tag for each declared element; the root takes the first element's name unless alrea… | readback.dtd: false -> true |
| `xml.deleteDtd` | verified | {} | readback.dtd: true -> false |
| `xml.validate` | read-ok | {} — check the structure (as exported) against the loaded DTD → {valid, problems: [{path, message}]} | {"problems": [], "valid": true} |

## strokeStyle (3)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `strokeStyle.list` | verified | {} → [{name, kind}] | [0].name: "<absent>" -> "Dash1" |
| `strokeStyle.new` | verified | {name, type: stripes\|dash\|dot, bands?: [[start, width] (fractions of the weight)] (stripes: 1 to 64 bands, width above 0, ending inside 0… | valid: {name:"ProbeStyle"}; same refusals worded "stripes need 1 to 64 `bands`: …" / "a dash `pattern` needs 1 to 64 lengths…" |
| `strokeStyle.delete` | verified | {name} — strokes using it become solid | readback[0].kind.kind: "dashed" -> "<absent>" |

## script (1)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `script.run` | read-ok | {text} — command script lines (`command.id {json}`, JSON lines or a JSON array; `$N.path` refers to earlier results) → {results, steps} | {"results": [{"activeLayer": 1, "canUndo": false, "characterStyles": ["[None]"], "dirty": false, "layers": [{"color": [43, 155, 255], "id": 1, "locked": false, "name": "Layer 1", "printable": true, "s |

## states (5)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `states.create` | read-ok | {ids? (default: the selection; one group's objects or several objects become states)} → {id, states} | {"id": 13, "states": ["State 1", "State 2"]} |
| `states.list` | read-ok | {id?} → {states, active} | {"active": 0, "states": ["State 1", "State 2"]} |
| `states.show` | verified | {id?, index? \| name?} | readback.active: 0 -> 1 |
| `states.rename` | verified | {id?, index, name} | readback.states[0]: "State 1" -> "State Two" |
| `states.release` | verified | {id?} — back to a plain group (every state shows) | readback.states[0]: "State 1" -> "<absent>" |

## page (2)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `page.transition` | read-ok | {pages?: [1-based] \| spread? \| all?: bool, kind: blinds\|box\|comb\|cover\|dissolve\|fade\|push\|split\|uncover\|wipe\|zoomIn\|zoomOut\|none, duratio… | {"spreads": 2} |
| `page.transitions` | verified | {} → [{spread, kind, duration, horizontal}] | [0].duration: "<absent>" -> 1.0 |

## select (8)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `select.firstAbove` | verified | {} — the frontmost object on the spread (layers included) | inspect.selection.items[0]: 11 -> 12 |
| `select.nextAbove` | verified | {} | inspect.selection.items[0]: 11 -> 12 |
| `select.nextBelow` | verified | {} | inspect.selection.items[1]: 12 -> "<absent>" |
| `select.lastBelow` | verified | {} — the backmost object on the spread | inspect.selection.items[1]: 12 -> "<absent>" |
| `select.container` | verified | {} — the group or frame holding the selection | selection.items[0]: 8 -> 10 |
| `select.content` | verified | {} — the graphic in a frame, or the first object in a group | selection.items[0]: 10 -> 8 |
| `select.nextInGroup` | verified | {} | selection.items[0]: 8 -> 9 |
| `select.previousInGroup` | verified | {} | selection.items[0]: 9 -> 8 |

## links (10)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `links.progress` | read-ok | {} → {checking, remaining, notice?} | {checking:false, remaining:0} |
| `links.copyTo` | verified | {dir, assets?: [asset ids] (default: all)} — write the placed files to `dir` and relink to the copies → {copied, files: [path]} | {copied:1, files:[".../copied_new/img1.png"], warnings:[]}; same relink |
| `links.list` | read-ok | {} → [{asset, name, path, storage: linked\|embedded (where a save keeps the bytes), status: ok\|modified\|missing\|embedded\|checking (a linke… | a.png adds "pdfPage":null and uses [{"id":7,"page":"1","pageIndex":0,"ppi":270.0}]; x4.new.pdf adds "pdfPage":1; after relink to b.png same shape (pixels [320,320], ppi 144.0) |
| `links.relink` | read-ok | {asset \| story, path} — use another file for every placement of the graphic (keeps the selected PDF page; error if missing). A relink to … | identical result {"name":"b.png"}, identical error text, list updated the same (plus new links.list fields) |
| `links.relinkFolder` | read-ok | {dir?: folder to look in (default: each link's own folder), extension?: e.g. "tif" (Relink File Extension), assets?: [ids], missingOnly?:… | {"failed":[{"error":"invalid parameters for `links`: PATH/linkdir2/b.png: unsupported or corrupt image","name":"b.png"}],"notFound":["x4.new.pdf"],"relinked":0}; b.png link left as before |
| `links.relinkFiles` | read-ok | {files: [{name, base64, path?: the file's path within a chosen folder}], asset?: id} — relink from files handed over by name (the web bui… | identical outputs and state; links.list differs only by pdfPage/pageIndex |
| `links.update` | read-ok | {asset? \| story?} — reload modified links from their files (all when neither); a linked text file is imported again into its story with t… | {"updated": 0} |
| `links.embed` | verified | {asset \| story} — keep only the copy in the document (a text file: unlink the story) | readback[0].path: "/scratch/te -> null |
| `links.unembed` | verified | {asset, dir?} → {path} | reuses the original if bytes match; writes into dir if it changed |
| `links.goTo` | read-ok | {asset \| story} — selects the frames showing the graphic or the linked text | {"ids": [11]} |

## text (17)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `text.placeCaret` | verified | {frame, point: [x,y] (spread coords)} — converts empty frames to text frames | inspect.selection.text.anchor: 76 -> 6 |
| `text.release` | ran | {frame, point, moved: bool, copy?: bool} — ends a press in text: a drag that started in the selected text moves (copy: duplicates) it to … | accepted (returned null); text and selection unchanged - a press-drag needs UI input. Tried: document.json diff, inspect.selection |
| `text.extendTo` | verified | {frame, point, unit?: word\|line\|paragraph\|story} — moves the selection's focus to the point; with `unit`, after a text.selectAt, the sele… | inspect.selection.text.focus: 76 -> 19 |
| `text.selectWord` | verified | {frame, point} — the word (or run of spaces) under the point | inspect.selection.text.anchor: 76 -> 5 |
| `text.selectAt` | verified | {frame, point, unit: word\|line\|paragraph\|story} — what a double, triple, quadruple or quintuple click selects: the word (or run of spaces… | inspect.selection.text.anchor: 76 -> 5 |
| `text.selectSentence` | verified | {frame, point} — the sentence under the point | inspect.selection.text.anchor: 76 -> 0 |
| `text.selectParagraph` | verified | {frame, point} — the paragraph under the point, without its paragraph return | inspect.selection.text.anchor: 76 -> 0 |
| `text.selectStory` | verified | {frame, point} — all the text of the story under the point, threaded frames included | inspect.selection.text.anchor: 76 -> 0 |
| `text.select` | verified | {story, anchor, focus} (UTF-8 byte offsets into the story text, as find.find reports them: á or — counts 2 or 3) | inspect.selection.text.anchor: 76 -> 0 |
| `text.insert` | verified | {text, raw?: bool (no typographer's quotes)} — replaces the selected text | inspect.stories[0].length: 76 -> 89 |
| `text.deleteSurrounding` | verified | {before?: int, after?: int, bytes?: bool, commit?: string} — removes the text around the selection (an input method's delete-surrounding)… | inspect.stories[0].length: 76 -> 75 |
| `text.delete` | verified | {forward?: bool, word?: bool} | inspect.stories[0].length: 76 -> 75 |
| `text.move` | read-ok | {dir: left\|right\|up\|down\|lineStart\|lineEnd\|storyStart\|storyEnd, extend?, word?} | {"pos": 76} |
| `text.exitToFrame` | verified | {} | inspect.selection.items[0]: "<absent>" -> 11 |
| `text.thread` | verified | {from?, to?, rect?: [x0,y0,x1,y1] (spread coords), spread?, autoflow?: bool} — threads frame `to` right after frame `from` (between `from… | inspect.spreads[0].items[1].story: 14 -> 16 |
| `text.unthread` | verified | {frame?, side?: after\|before} — breaks the thread after (or before) `frame` (default: the selected text frame). The frames from the break… | inspect.spreads[0].items[1].story: 12 -> 15 |
| `text.removeFromThread` | verified | {frame?} — takes `frame` (default: the selected text frame) out of its thread: the frames before and after it join up and keep the text, … | inspect.spreads[0].items[0].story: 12 -> 15 |

## style (34)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `style.breakLink` | verified | {kind: paragraph\|character} — the selected text keeps its look as local formatting, with [No Paragraph Style] / [None] | attrs.paragraphStyle: "[Basic Paragraph]" -> "[No Paragraph Style]" |
| `style.compositeFont.list` | verified | {} → composite font definitions | [0].entries[0].name: "<absent>" -> "" |
| `style.compositeFont.set` | verified | {name, entries: [{name?, characters?, family, style?, relativeSize?, horizontalScale?, verticalScale?, baselineShift?, scaleOption?}]} — … | [0].entries[0].name: "<absent>" -> "" |
| `style.exportTag` | read-ok | {style, character?: bool, tag?: p\|h1…h6\|blockquote\|pre\|li\|… (span\|em\|strong\|code\|sup\|sub… for characters; "" = automatic), class?, split?… | {"class": "", "tag": "p"} |
| `style.paragraph.apply` | verified | {name, clearOverrides?: bool} | attrs.paragraphStyle: "[Basic Paragraph]" -> "ProbePara" |
| `style.character.apply` | verified | {name, clearOverrides?: bool} — with a text selection or frames, applies the style; with only a caret, no edit is made: the style is kept… | plain apply: same (size 30.0, overrides 1); clearOverrides:true -> null, size 24.0 (style value), characterStyleOverrides 0, charOverrides 0, ownChars {size:24.0} |
| `style.paragraph.redefine` | verified | {name?} — incorporate the first selected paragraph/character's local formatting into its paragraph style; retain character styles; one un… | styles.paragraph[1].chars.size: "<absent>" -> 24.0 |
| `style.character.redefine` | verified | {name?} — incorporate the first selected character's local formatting into its character style without capturing paragraph attributes; on… | stories.9.chars[0].over.size: 20.0 -> "<absent>" |
| `style.paragraph.create` | verified | {name, basedOn?, nextStyle?, para?: {paragraph attributes, as type.para names them: align, leftIndent, firstLineIndent, spaceBefore, spac… | {"name":"POne"}; duplicate Cmd+Alt+1 -> error "Cmd+Alt+1 is already the shortcut of paragraph style `POne`"; Ctrl+K -> error "shortcut `Ctrl+K` edits text, so it can't apply a style"; Ctrl+Alt+Shift+9 |
| `style.paragraph.edit` | verified | {name, rename?, basedOn?, nextStyle?: style \| null ([Same style]), resetToBase?: bool (Reset To Base: the style sets nothing of its own; … | null; after "" the map held only {"PFour":"Ctrl+Alt+Shift+9"} (POne cleared); after re-adding POne map {"PFive":"F9","PFour":"Ctrl+Alt+Shift+9","POne":"Ctrl+Alt+1"} |
| `style.paragraph.delete` | verified | {name, replaceWith?} | inspect.paragraphStyles[2]: "ProbePara" -> "<absent>" |
| `style.character.create` | verified | {name, basedOn?: style \| "[None]", chars?: {character attributes, as type.char names them: fontFamily, fontStyle, size, leading, tracking… | {"name":"COne"}; style.list shortcuts.character {"COne":"Ctrl+Alt+2"} |
| `style.character.edit` | verified | {name, rename?, basedOn?: style \| "[None]" \| null, chars?: {character attribute (as type.char names them: fontFamily, fontStyle, size, …)… | null; style.list shortcuts.character {"COne":"Ctrl+Alt+4"} (was Ctrl+Alt+2) |
| `style.character.delete` | verified | {name, replaceWith?} | inspect.characterStyles[1]: "ProbeChar" -> "<absent>" |
| `style.list` | read-ok | {} → {paragraph, character, object, cell, table: style names; shortcuts: {paragraph, character: {style name: chord}}} | same five name arrays plus "shortcuts":{"character":{"COne":"Ctrl+Alt+2"},"paragraph":{"POne":"Ctrl+Alt+1"}} |
| `style.object.apply` | verified | {name, ids?} — sets the style's fill, stroke, effects and text frame options on the items | spreads[0].items[0].fill.swatch: "[None]" -> "C=100 M=0 Y=0 K=0" |
| `style.object.create` | verified | {name, fromSelection?: true (fill, stroke, effects and text frame options of the first selected item), fill?, paragraphStyle?, effects?: … | readback.object[4]: "<absent>" -> "ProbeObjNew" |
| `style.object.edit` | read-ok | {name, effects?: {…} \| null (the style no longer sets effects), dropShadow?, feather?, innerShadow?, outerGlow?, innerGlow?, bevel?, sati… | {"name": "ProbeObj", "updated": 0} |
| `style.object.delete` | verified | {name, replaceWith?: an object style (default [None]: items keep their look and have no style; otherwise they take the style's settings)}… | {"name":"Box","replacedWith":"Box Copy","restyled":1}; {"name":"Box Copy","replacedWith":"[None]","restyled":1}; refusals: "invalid parameters for `style.object.delete`: built-in styles can't be delet |
| `style.object.duplicate` | verified | {name, to?: the copy's name (default "<name> copy", made unique; not a [built-in] name)} — [None] can't be duplicated → {name} | {"name":"Box Copy"}; default to -> {"name":"LockBox copy"}; refusals: "invalid parameters for `style.object.duplicate`: `[None]` can't be duplicated"; "no object style `NoSuchStyle`" |
| `style.object.clearOverrides` | verified | {ids?} — each item takes its object style's fill, stroke, effects and text frame options again → {changed} | inspect.spreads[0].items[0].stroke.swatch: "[None]" -> "[Black]" |
| `style.group` | verified | {kind: paragraph\|character, names: [style names], group: "Heads" \| "Heads/Display" \| "" (out of any group)} — styles are named Group/Name… | paragraphStyles[2]: "Custom1" -> "Heads/Custom1" |
| `style.load` | read-ok | {path \| base64, name?: the file's name (`.idml` reads IDML), paragraph?: [name], character?: [name], conflicts?: redefine\|useExisting\|aut… | returned same plus shortcutsDropped:["paragraph style `SrcExtra`: shortcut `Cmd+Alt+5` is already the shortcut of paragraph style `Own`; its shortcut was not loaded"]; SrcSame not replaced (differs on |
| `style.load.list` | read-ok | {path \| base64, name?} → {paragraph: [{name, conflict}], character: [{name, conflict}]} — the styles `style.load` would bring; `conflict`… | same on plain docs (byte-identical JSON); with shortcuts in NEW SrcSame conflict false (same apart from shortcut) |
| `style.cell.create` | verified | {name, fromSelection?: bool (the target cell's look), fill?, tint?, insets?: n\|[t,l,b,r], vj?: top\|center\|bottom\|justify, firstBaseline?:… | readback.cell[1]: "<absent>" -> "ProbeCellNew" |
| `style.cell.apply` | read-ok | {name, story?, table?, rows?: [a,b] \| row?, cols?: [a,b] \| col?} — the target cells (the whole table when the cursor is in it) | {"cells": 1} |
| `style.cell.edit` | verified | {name, rename?: new name (every use follows), basedOn?: a cell style that doesn't descend from this one, fill?, tint?, insets?: n\|[t,l,b,… | {"name":"CellB"}; table.get cell0.style "CellB" (was CellA), insets [6,6,6,6] (were [4,4,4,4]); [None] -> error "[None] can't be edited; duplicate it to make a style of your own"; basedOn itself -> "b |
| `style.cell.duplicate` | verified | {name, to?: name of the copy (default "<name> copy"; made unique)} → {name} | {"name":"B1 copy"}; missing -> "invalid parameters for `style.cell.duplicate`: no cell style `NoSuchCell`" |
| `style.cell.delete` | verified | {name, replaceWith?: cell style (default [None], which keeps the cells' look)} — its cells, the table styles naming it and the styles bas… | returns null (no object); refusals: "invalid parameters for `style.cell.delete`: built-in styles can't be deleted"; "no cell style `NoSuchCell`" |
| `style.table.create` | verified | {name, basedOn?: table style name, header?, body?, footer?, leftColumn?, rightColumn?: cell style names, border?: {weight?, color?, tint?… | readback.table[1]: "<absent>" -> "ProbeTableNew" |
| `style.table.apply` | verified | {name, story?, table?, rows?: [a,b] \| row?, cols?: [a,b] \| col?} | stories.9.tables.10.cells[0].fill: "[None]" -> "C=0 M=100 Y=0 K=0" |
| `style.table.edit` | verified | {name, rename?: new name (every use follows), basedOn?: a table style that doesn't descend from this one, header?, body?, footer?, leftCo… | {"name":"TabB"}; table.get table.style "TabB" (was TabA), options.spaceBefore 10.0 (was 4.0); [None] -> error "no table style `[None]`" |
| `style.table.duplicate` | verified | {name, to?: name of the copy (default "<name> copy"; made unique)} → {name} | {"name":"TS2"}; default -> {"name":"TProbe copy"}; missing -> "invalid parameters for `style.table.duplicate`: no table style `NoSuchTable`" |
| `style.table.delete` | verified | {name, replaceWith?: table style (default [Basic Table], which keeps the tables' look)} — its tables and the styles based on it take the … | returns null; refusals: "invalid parameters for `style.table.delete`: built-in styles can't be deleted"; "no table style `TS2`" (already deleted) |

## ink (3)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `ink.list` | read-ok | {} → {allToProcess, inks: [{name, process: bool (printed as process), alias?}]} — the spot inks | {"allToProcess": false, "inks": []} |
| `ink.options` | verified | {allToProcess?: bool, ink?: spot swatch, toProcess?: bool, alias?: spot swatch \| null} — output: spots to process, ink aliases | inks.allToProcess: "<absent>" -> false |
| `ink.separations` | read-ok | {page?: 1-based page position (default 1; its spread is separated), dpi?: 9–300 (default 72; lowered to fit 4 megapixels and 8192 pixels … | same dpi/width/height; warnings ["separated at 118.0 dpi, not the 300.0 dpi asked for: at that resolution the spread would be more than 4 megapixels per plate or 8192 pixels a side"]; dpi 72 identical |

## table (43)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `table.insert` | verified | {rows?: body rows (4, at most 500), cols? \| columns? (4, at most 200), headerRows? (0), footerRows? (0, each at most 100), tableStyle?: n… | {"story":8,"table":9}; table.get options.direction "rightToLeft" for rightToLeft, "leftToRight" for leftToRight and for the call without direction |
| `table.convertFromText` | verified | {columnSeparator?: tab\|comma\|paragraph\|text (tab), rowSeparator?: paragraph\|tab\|comma\|text (paragraph), columns?: number of columns when … | readback.anchor: "<absent>" -> 38 |
| `table.convertToText` | verified | {columnSeparator?: tab\|comma\|paragraph\|text (tab), rowSeparator?: paragraph\|tab\|comma\|text (paragraph), story?, table?, rows?: [a, b] \| r… | readback.anchor: 77 -> "<absent>" |
| `table.insertRow` | verified | {where?: above\|below, count? (1), story?, table?, rows?: [a, b] \| row?, cols?: [a, b] \| col? (the target cells; default: the selection)} | readback.cells[12].col: "<absent>" -> 0 |
| `table.insertRowAbove` | verified | {count?, story?, table?, rows?: [a, b] \| row?, cols?: [a, b] \| col? (the target cells; default: the selection)} | readback.cells[12].col: "<absent>" -> 0 |
| `table.insertRowBelow` | verified | {count?, story?, table?, rows?: [a, b] \| row?, cols?: [a, b] \| col? (the target cells; default: the selection)} | readback.cells[12].col: "<absent>" -> 0 |
| `table.insertColumn` | verified | {where?: left\|right, count? (1), width?, story?, table?, rows?: [a, b] \| row?, cols?: [a, b] \| col? (the target cells; default: the selec… | readback.cells[10].col: 1 -> 2 |
| `table.insertColumnLeft` | verified | {count?, width?, story?, table?, rows?: [a, b] \| row?, cols?: [a, b] \| col? (the target cells; default: the selection)} | readback.cells[10].col: 1 -> 2 |
| `table.insertColumnRight` | verified | {count?, width?, story?, table?, rows?: [a, b] \| row?, cols?: [a, b] \| col? (the target cells; default: the selection)} | readback.cells[10].col: 1 -> 2 |
| `table.deleteRow` | verified | {story?, table?, rows?: [a, b] \| row?, cols?: [a, b] \| col? (the target cells; default: the selection)} — the rows of the target cells | readback.cells[10].col: 1 -> "<absent>" |
| `table.deleteColumn` | verified | {story?, table?, rows?: [a, b] \| row?, cols?: [a, b] \| col? (the target cells; default: the selection)} — the columns of the target cells | readback.cells[10].col: 1 -> "<absent>" |
| `table.delete` | verified | {story?, table?, rows?: [a, b] \| row?, cols?: [a, b] \| col? (the target cells; default: the selection)} | readback.anchor: 77 -> "<absent>" |
| `table.merge` | verified | {story?, table?, rows?: [a, b] \| row?, cols?: [a, b] \| col? (the target cells; default: the selection)} — merge the target cell range | readback.cells[0].colSpan: 1 -> 2 |
| `table.dropCells` | verified | {frame, from: [x, y], to: [x, y]} — selected whole rows (or columns) dragged from `from` move to the row (column) at `to`; otherwise a te… | readback.anchor: 77 -> "<absent>" |
| `table.placeGraphic` | read-ok | {path? \| base64?, name?: with base64, fit?: proportional\|fill (default proportional), story?, table?, rows?: [a, b] \| row?, cols?: [a, b]… | {"asset": 14, "col": 0, "row": 0} |
| `table.textCell` | verified | {story?, table?, rows?: [a, b] \| row?, cols?: [a, b] \| col? (the target cells; default: the selection)} — drop the target cells' graphics | assets.11.name: "red.png" -> "<absent>" |
| `table.moveRow` | verified | {from?, to, story?, table?, rows?: [a, b] \| row?, cols?: [a, b] \| col? (the target cells; default: the selection)} (0-based; from default… | stories.9.tables.10.cells[0].text.text: "A1" -> "A2" |
| `table.moveColumn` | verified | {from?, to, story?, table?, rows?: [a, b] \| row?, cols?: [a, b] \| col? (the target cells; default: the selection)} (0-based; from default… | stories.9.tables.10.cells[0].text.text: "A1" -> "B1" |
| `table.sortRows` | read-ok | {column?: 0-based (default: the target cell's), descending?: bool, story?, table?, rows?: [a, b] \| row?, cols?: [a, b] \| col? (the target… | {"sorted": 4} |
| `table.unmerge` | verified | {story?, table?, rows?: [a, b] \| row?, cols?: [a, b] \| col? (the target cells; default: the selection)} | readback.cells[0].colSpan: 2 -> 1 |
| `table.splitHorizontally` | verified | {story?, table?, rows?: [a, b] \| row?, cols?: [a, b] \| col? (the target cells; default: the selection)} — each target cell becomes two, o… | readback.cells[10].col: 1 -> 2 |
| `table.splitVertically` | verified | {story?, table?, rows?: [a, b] \| row?, cols?: [a, b] \| col? (the target cells; default: the selection)} — each target cell becomes two, s… | readback.cells[0].colSpan: 1 -> 2 |
| `table.setCell` | verified | {fill?: swatch, tint?: 0..1, insets?: n \| [t,l,b,r], vj? \| verticalJustification?: top\|center\|bottom\|justify, firstBaseline?: ascent\|capH… | readback.cells[0].fill: "[None]" -> "[Paper]" |
| `table.getCellStroke` | read-ok | {story?, table?, rows?, cols?, edges?} → {weight, color, tint, type, gapColor, gapTint, fill, fillTint, edges: count} of the chosen edges… | {"color": "[Black]", "edges": 4, "fill": "[None]", "fillTint": 1.0, "gapColor": "[None]", "gapTint": 1.0, "tint": 1.0, "type": {"kind": "solid"}, "weight": 1.0} |
| `table.getCellDiagonal` | verified | {story?, table?, rows?, cols?} → {lines, weight, color, tint, type, gapColor, gapTint, inFront} | reads back table.setCell diagonal; render shows crossed lines |
| `table.setRowHeight` | verified | {height, mode?: atLeast\|exactly, story?, table?, rows?: [a, b] \| row?, cols?: [a, b] \| col? (the target cells; default: the selection)} | readback.rows[0].height: 3.0 -> 24.0 |
| `table.setColumnWidth` | verified | {width, story?, table?, rows?: [a, b] \| row?, cols?: [a, b] \| col? (the target cells; default: the selection)} | readback.columns[0].width: 94.66666666666667 -> 70.0 |
| `table.resizeBorder` | verified | {story?, table?, frame?, axis: column\|row, index, delta? \| size?, keepTableSize?: bool} — moves the border after column/row `index` by `d… | readback.columns[0].width: 94.66666666666667 -> 104.66666666666667 |
| `table.distributeColumns` | verified | {story?, table?, rows?: [a, b] \| row?, cols?: [a, b] \| col? (the target cells; default: the selection)} | stories.9.tables.10.columns[0].width: 60.0 -> 112.0 |
| `table.distributeRows` | verified | {story?, table?, rows?: [a,b] \| row?, cols?: [a,b] \| col?} — equal fixed heights preserving the selected rows' composed total height; may… | readback.rows[0].height: 3.0 -> 20.451999999999998 |
| `table.options` | verified | {direction?: leftToRight\|rightToLeft, border?: {weight?, color?, tint?, type?, gapColor?, gapTint?}, spaceBefore?, spaceAfter?, headerRow… | readback.options.direction: "leftToRight" -> "rightToLeft" |
| `table.convertRowsToHeader` | verified | {story?, table?, rows?: [a, b] \| row?, cols?: [a, b] \| col? (the target cells; default: the selection)} — the target rows, at the top of … | readback.headerRows: 0 -> 1 |
| `table.convertRowsToBody` | verified | {story?, table?, rows?: [a, b] \| row?, cols?: [a, b] \| col? (the target cells; default: the selection)} — the target header rows next to … | readback.footerRows: 1 -> 0 |
| `table.convertRowsToFooter` | verified | {story?, table?, rows?: [a, b] \| row?, cols?: [a, b] \| col? (the target cells; default: the selection)} — the target rows, at the bottom … | readback.footerRows: 0 -> 1 |
| `table.select` | verified | {story?, table?, frame?, rows?: [a,b] \| row?, cols?: [a,b] \| col?, what?: cell\|row\|column\|table} | {"range":{"c0":0,"c1":0,"r0":1,"r1":1},"story":8,"table":9}; inspect selection.cells = same range and text.cell {row:1,col:0}; story/table form identical both |
| `table.selectTable` | verified | {story?, table?, rows?: [a, b] \| row?, cols?: [a, b] \| col? (the target cells; default: the selection)} | inspect.selection.cells.range.c0: "<absent>" -> 0 |
| `table.selectRow` | verified | {story?, table?, rows?: [a, b] \| row?, cols?: [a, b] \| col? (the target cells; default: the selection)} | inspect.selection.cells.range.c0: "<absent>" -> 0 |
| `table.selectColumn` | verified | {story?, table?, rows?: [a, b] \| row?, cols?: [a, b] \| col? (the target cells; default: the selection)} | inspect.selection.cells.range.c0: "<absent>" -> 0 |
| `table.goToRow` | verified | {row, section?, story?, table?} → {story, table, range, page, spread, rowBounds} | page 1, rowBounds [60, 80.45, 500, 100.9] |
| `table.nextCell` | verified | {} | readback.range.c0: 0 -> 1 |
| `table.prevCell` | verified | {} | selection.text.cell.col: 1 -> 0 |
| `table.toggleSelection` | read-ok | {} — Esc in a table, as InDesign: the insertion point or text in a cell selects that cell; selected cells select the text of the first one | {"cells": true} |
| `table.get` | read-ok | {story?, table?, rows?: [a,b] \| row?, cols?: [a,b] \| col?} → rows, columns, cells (text, spans, fill), options | {"anchor": 77, "cells": [{"col": 0, "colSpan": 1, "fill": "[None]", "firstBaseline": "ascent", "firstBaselineMin": 0.0, "insets": [4.0, 4.0, 4.0, 4.0], "rotation": 0.0, "row": 0, "rowSpan": 1, "style" |

## layer (10)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `layer.move` | verified | {id, to: index (0 = top/frontmost)} | layers[0].name: "Top" -> "Layer 1" |
| `layer.selectItems` | verified | {id} | inspect.selection.items[0]: 12 -> 11 |
| `layer.new` | verified | {name?} | inspect.activeLayer: 1 -> 13 |
| `layer.duplicate` | verified | {id} → {id} | "<name> copy" above, settings and objects copied |
| `layer.set` | verified | {id, name?, color?: [r,g,b] \| layer colour name ("Light Blue", "Red", …), visible?, locked?, printable?, showGuides?, suppressWrapWhenHid… | inspect.layers[0].name: "Layer 1" -> "Layer One" |
| `layer.delete` | verified | {id} | inspect.activeLayer: 12 -> 1 |
| `layer.merge` | verified | {ids: [layer ids], into?: layer id (default: the first)} — their objects move to `into`, the other layers are deleted | inspect.activeLayer: 12 -> 1 |
| `layer.deleteUnused` | read-ok | {} — layers without objects (one layer always stays) | {"deleted": 0} |
| `layer.others` | verified | {id, hide?: bool, lock?: bool, show?: true (Show All Layers), unlock?: true (Unlock All Layers)} — Hide Others / Lock Others act on every… | layers[0].visible: true -> false |
| `layer.activate` | verified | {id} | activeLayer: 8 -> 1 |

## prefs (1)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `prefs.set` | read-ok | {showHiddenCharacters?, typographersQuotes?, polygonSides?, starInset?, scaleStrokes?, dimensionsIncludeStroke?, transformationsAreTotals… | {"absolutePageNumbers": false, "autocorrect": false, "autocorrectList": [["teh", "the"], ["adn", "and"], ["taht", "that"], ["recieve", "receive"], ["seperate", "separate"], ["occured", "occurred"], [" |

## app (1)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `app.links` | read-ok | {} → {discord, website, appPage, github, issues} (ArtCraft Discord, website, DesignCraft page and repository) | {"appPage": "https://getartcraft.com/apps/designcraft", "discord": "https://discord.gg/artcraft", "github": "https://github.com/storytold/designcraft", "issues": "https://github.com/storytold/designcr |

## find (5)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `find.objects` | verified | {fill?, stroke?: swatch, strokeWeight?, opacity? (0–1), kind?: text\|graphic\|shape\|line\|group, layer?, label?, select?: bool (default true… | ids[0]: "<absent>" -> 8 |
| `find.changeObjects` | verified | {…the criteria of find.objects, change: {fill?, stroke?, strokeWeight?, opacity?}} → {changed} | spreads[0].items[0].fill.swatch: "[Black]" -> "C=0 M=100 Y=0 K=0" |
| `find.find` | read-ok | {find (text metacharacters ^p paragraph return, ^n forced line break, ^t tab, ^^ literal caret…; GREP escapes \r, \n, \t, ~ codes), grep?… | grep alpha -> [alpha@6]; grep beta -> [beta@17]; explicit caseSensitive:false -> both; (?i) -> both; ^p same; footnote alpha -> [{"cell":{"col":0,"row":1,"table":18446744073709551615},"end":14,"start" |
| `find.change` | verified | {find (text metacharacters ^p paragraph return, ^n forced line break, ^t tab, ^^ literal caret…; GREP escapes \r, \n, \t, ~ codes), chang… | grep beta -> {"count":1} ("Alpha alpha BETA X" 18 bytes); non-grep and (?i) same; footnote alpha->omega {"count":1}, footnote.list text "Footnote omega here" |
| `find.next` | verified | {find (text metacharacters ^p paragraph return, ^n forced line break, ^t tab, ^^ literal caret…; GREP escapes \r, \n, \t, ~ codes), grep?… | identical (anchor 21 after beta at 17..21, ^p anchor 22); type.selectionAttrs differs only by NEW fields |

## variables (6)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `variables.list` | read-ok | {} → [{index, name, type, …, value (page 1)}] | [{"index": 0, "name": "Chapter Number", "type": "chapterNumber", "value": "1"}, {"format": "MM/dd/yy", "index": 1, "name": "Creation Date", "type": "creationDate", "value": "11/05/26"}, {"extension":  |
| `variables.define` | verified | {name, type: custom\|lastPageNumber\|chapterNumber\|fileName\|creationDate\|modificationDate\|outputDate\|runningHeader, text? (a string; a numb… | readback[7].index: "<absent>" -> 7 |
| `variables.delete` | verified | {name} — instances become plain text of their current value | readback[7].index: 7 -> "<absent>" |
| `variables.insert` | verified | {name} — at the text insertion point | inspect.stories[0].length: 76 -> 3 |
| `variables.convertToText` | verified | {} — the variable instances in the selected text become plain text of the value each shows on its page; the variables stay defined | inspect.stories[0].length: 20 -> 22 |
| `variables.convertAllToText` | verified | {name} — every instance of the variable in the document becomes plain text of the value it shows on its page (Text Variables › Convert to… | stories.9.chars[0].len: 4 -> 15 |

## toc (7)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `toc.generate` | read-ok | {style?: saved TOC style to start from (the other params override its settings; `entries`/`styles` may then be left out), entries: [{styl… | basic call same; style:"TocStyleA" -> {"entries":3,"story":24} (style supplies title/entries); scope entireBook with no book -> error "invalid parameters for `toc`: Entire Book requires an open Book c |
| `toc.update` | read-ok | {allowOutside?: bool (Entire Book: may rewrite chapters outside the book's folder, see book.outsideFolder)} — regenerate the table of con… | with 2 TOCs: {"entries":4,"story":20,"tocs":[{"entries":4,"story":20},{"entries":4,"story":22}]}; both stories now 5 paragraphs with "Introduction\t1"; with selection in TOC 20: {"entries":4,"story":2 |
| `toc.entries` | read-ok | {entries \| styles, scope?: "currentDocument"\|"entireBook"} → [{level, text, page, document?}] without changing the document | no scope -> same 3 entries; scope:"currentDocument" -> same 3 entries (no document key); scope:"entireBook" no book -> error "invalid parameters for `toc`: Entire Book requires an open Book containing |
| `toc.sourceStyles` | read-ok | {scope?: "currentDocument"\|"entireBook"} → {styles, bookAvailable, bookError?} the paragraph styles a table of contents can list: those o… | currentDocument list; entireBook refusal: "invalid parameters for `toc`: Entire Book requires an open Book containing the active document"; scope bogus -> "invalid scope: unknown variant `bogus`, expe |
| `toc.style.save` | verified | {name: 1-256 characters (replaces a saved style of that name), entries \| styles, title?: "Contents", titleStyle?, pageNumbers?: true, sco… | {"name":"MyTOC","styles":1} (styles = number of saved TOC styles, not entries); refusals: "invalid parameters for `toc.style.save`: a TOC style name is a non-empty string"; "give `entries` or `styles` |
| `toc.style.delete` | verified | {name} — delete a saved TOC style; tables of contents made from it keep their settings and no longer name a style → {name, styles: count} | {"name":"MyTOC","styles":0}; missing -> "invalid parameters for `toc.style.delete`: no TOC style `NoSuch`" |
| `toc.styles` | read-ok | {} → [{name, title, titleStyle?, entries, pageNumbers, createBookmarks?, scope?, idmlIncludeBookDocuments?}] the saved TOC styles | [] or [{name, title, titleStyle?, entries:[{style, level, pageNumber, entryStyle?, ...}], pageNumbers, createBookmarks?, scope?, idmlIncludeBookDocuments?}] |

## footnote (6)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `footnote.insert` | verified | {text?} — a footnote reference at the insertion point; the caret moves into the new footnote's text | readback[0].anchor: "<absent>" -> 76 |
| `footnote.options` | read-ok | {style?: arabic\|upperRoman\|lowerRoman\|upperLetters\|lowerLetters\|symbols\|kanji, startAt?, restart?: never\|page\|spread\|section, prefix?, su… | stored and returned customMarks {after:"repeat",marks:[{charStyle:"[None]",text:"*"},{charStyle:"[None]",text:"†"}]}; null removes the key; {"marks":[]} -> {after:"double",marks:[]}; missing charStyle |
| `footnote.list` | read-ok | {story?} → [{story, id, index, anchor, text, page, bounds}] in story order. page is the 0-based absolute page the footnote is laid out on… | adds "page":0 and "bounds":[20.0,281.58,380.0,300.0] for 1 note; with 2 notes bounds [20.0,267.18,380.0,285.6] and [20.0,285.6,380.0,300.0], both page 0; values moved when the footnote text changed |
| `footnote.setText` | verified | {story, id, text} — replaces the footnote's text | readback[0].text: "A footnote." -> "Changed footnote." |
| `footnote.delete` | verified | {story, id} — deletes the reference (and so the footnote) | readback[0].anchor: 76 -> "<absent>" |
| `footnote.goToReference` | read-ok | {} — from footnote text, puts the caret after the footnote's reference | {"pos": 79, "story": 12} |

## xref (5)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `xref.insert` | verified | {anchor? \| paragraph?: text to find (first paragraph containing it) \| story?: with para? \| para?: 0-based paragraph of `story`, format?: … | inspect.stories[0].length: 82 -> 85 |
| `xref.list` | verified | {} → [{story, pos, target, format, text}] | [0].format: "<absent>" -> "Full Paragraph & Page Number" |
| `xref.formats` | read-ok | {} → [{name, definition}] | [{"definition": "\"<fullPara />\" on page <pageNum />", "name": "Full Paragraph & Page Number"}, {"definition": "\"<fullPara />\"", "name": "Full Paragraph"}, {"definition": "\"<paraText />\" on page  |
| `xref.defineFormat` | verified | {name, definition} — building blocks: <fullPara />, <paraText />, <paraNum />, <pageNum />, <txtAnchrName />, <chapNum />, <fileName />, … | [11].name: "<absent>" -> "MyFormat" |
| `xref.setFormat` | verified | {story, index, format} | inspect.stories[0].lines: 3 -> 2 |

## anchor (2)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `anchor.create` | verified | {name} — a text anchor at the insertion point; the name is the document's, so it must not be one another anchor already has | inspect.stories[0].length: 76 -> 79 |
| `anchor.list` | verified | {} → [{id, name, story, pos, page}] | [0].name: "<absent>" -> "A1" |

## index (4)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `index.addReference` | verified | {topic?: "Level 1 > Level 2" (default: the selected text), topics?: [level 1..4] (takes precedence over topic when supplied as an array),… | sort string split into keys: index.list sort ["Alpha","First"] and ["Alpha","Third"]; generated "Index\nA\nZulu\nFirst 1\nThird 1\nZ\nZulu\nSecond 1" |
| `index.list` | read-ok | {} → [{story, pos, topics, sort, range, page}] | each row adds "sort":[] or "sort":["Alpha","First"] / ["Alpha","Third"] |
| `index.generate` | verified | {title?: "Index", sectionHeadings?: true, runIn?: false, page?: 1-based page for a new frame, rect?: [x0,y0,x1,y1]} — replaces the existi… | inspect.paragraphStyles[2]: "<absent>" -> "Index Title" |
| `index.update` | read-ok | {} — regenerate the existing index | {"entries": 1, "story": 14} |

## anchored (8)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `anchored.linkCaption` | verified | {image: item id, caption?: item id\|null} — explicitly link or unlink a graphic and a text-frame caption in the same text scope | {"caption":11,"image":9}; unlink -> {"caption":null,"image":9}; refusals: "invalid parameters for `anchored.linkCaption`: source is not a graphic"; "image not found" |
| `anchored.contentTransform` | verified | {story?, index? (default: selected anchored object), dx?, dy?, scale?} — move or scale graphic content while keeping its anchored frame u… | returns {"id":9}; content transform changed while anchored frame size unchanged; {} with none of dx/dy/scale -> "invalid parameters for `anchored.contentTransform`: provide dx, dy, or scale" |
| `anchored.insert` | verified | {ids, story?, pos? (default: the text insertion point), position?: inline\|aboveLine\|custom, yOffset?, align?: left\|center\|right, spaceBef… | readback[0].index: "<absent>" -> 0 |
| `anchored.options` | verified | {story?, index? (default: the selected anchored object, else the one at the insertion point), position?: inline\|aboveLine\|custom, yOffset… | after anchored.select {story:8,index:0} document.inspect selection {"anchored":{"index":0,"story":8}}; anchored.options {"yOffset":12} -> {"position":{"kind":"inline","y_offset":12.0}}; anchored.list  |
| `anchored.release` | verified | {story?, index? (default: the selected anchored object, else the one at the insertion point)} — puts the object back on the page where it… | after anchored.select: anchored.release {} -> {"id":11}; anchored.list [] (released) |
| `anchored.select` | verified | {story, index} — selects the anchored object as an object (the Selection tool clicking it); Delete removes it from the text, anchored.res… | selection.anchored set to {story, index} (items empty); refusal: "invalid parameters for `anchored`: no such anchored object" |
| `anchored.resize` | verified | {story?, index? (default: the selected anchored object), from: rect, to: rect (the object's bounds before and after, in its own space: [x… | {"size":[200,150]}; bad index -> "invalid parameters for `anchored`: no such anchored object" |
| `anchored.list` | read-ok | {story?} → [{story, index, pos, position, size}] | [{"index": 0, "pos": 0, "position": {"kind": "inline", "y_offset": 0.0}, "size": [190.0, 160.0], "story": 12}] |

## view (3)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `view.lockColumnGuides` | read-ok | {on?: bool (default: toggle)} → {locked} — locked column guides can't be dragged; saved with the document (IDML ColumnGuideLocked), on in… | {"locked": false} |
| `view.zeroPoint` | read-ok | {at?: [x, y] (points right of and below the ruler origin — document.preferences rulerOrigin: spread\|page\|spine; kept on the pasteboard), … | {"locked": false, "zeroPoint": [0.0, 0.0]} |
| `view.lockZeroPoint` | read-ok | {on?: bool (default: toggle)} → {locked} — a locked zero point can't be dragged, moved or reset | {"locked": true} |

## font (4)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `font.loadDocumentFonts` | verified | {files: [{path, base64}], index?} — the font files (.ttf, .otf, .ttc, .otc) of a folder handed over become the own fonts of document `ind… | {"documentFonts":1,"warnings":[]} for plain file and for root+Document Fonts pair (Document Fonts one wins, count 1); nonexistent on 0.22.0; bad font only -> error "no usable fonts in the folder, so t |
| `font.list` | read-ok | {} → [{family, style, characters, inStylesOnly (true when only paragraph, character or composite styles no text uses name it; characters … | after style only: [Example Sans inStylesOnly true, characters 0, missing true, resolvedFamily Source Sans 3]; after type.char: Example Sans (inStylesOnly true, characters 0) + Example Serif (inStylesO |
| `font.replace` | verified | {family, style?, toFamily, toStyle?, redefineStyles?: true} — replaces the font in text and (by default) in paragraph and character styles | [0].family: "Inter" -> "Source Sans 3" |
| `font.reload` | read-ok | {} — scans the font folders again and reads again the installed font files changed or removed since they were read, then recomposes the o… | {"cataloged": 315, "changed": []} |

## spelling (8)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `spelling.check` | read-ok | {story?, suggestions?: true} → [{story, start, end, word, suggestions, kind, message, language, tag}]: `language` is the proofing languag… | each row adds "kind":"spelling","message":"Possible spelling mistake","language":"en","tag":"en-US"; suggestions changed e.g. Thsi ["This","Thai","Th","THC","Thu","Thad"], tset ["stet","test","set","t |
| `spelling.at` | read-ok | {story, at} → {language, tag, checked, issue}: the language of the word at byte offset `at` (else of the character at `at`, else before i… | issue with suggestions or null; after ignoreWord recieve -> issue null; refusals: "no such story s9999"; "at must be on a UTF-8 character boundary inside the story"; "at must be a byte offset" |
| `spelling.status` | read-ok | {} → {languages: [{language, tag, checked}]} for the languages the document's text uses; text in an unchecked language has no marks, whic… | {"languages":[{"checked":true,"language":"English: USA","tag":"en-US"}]} |
| `spelling.ignoreWord` | verified | {word} — ignore the word everywhere until the app closes (not saved in the document) | null; after it spelling.at at the word returns issue null; empty word -> "invalid parameters for `spelling.ignoreWord`: missing word" |
| `spelling.setWords` | verified | {words: [word]} — replace the document's user dictionary | [0]: "<absent>" -> "alpha" |
| `spelling.words` | verified | {} → [word] | [0]: "<absent>" -> "designcrafttest" |
| `spelling.addWord` | verified | {word} | [0]: "<absent>" -> "designcrafttest" |
| `spelling.change` | verified | {story, start, end, to, word?} — `word`: the text expected at start..end; refused when it differs | plain change same; word XXXX (differs from tset) -> error "invalid parameters for `spelling.change`: the text changed: the word is no longer at that range"; word "tset" -> null and text became "This i |

## hyphenation (3)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `hyphenation.addException` | verified | {word: "ex~am~ple" (breaks only at ~) or a word with no ~ (never hyphenated)} | [0]: "<absent>" -> "ex~am~ple" |
| `hyphenation.removeException` | verified | {word} (with or without ~) | [0]: "ex~am~ple" -> "<absent>" |
| `hyphenation.list` | verified | {} → [word] | [0]: "<absent>" -> "ex~am~ple" |

## data (10)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `data.source.select` | verified | {path \| bytes\|base64, name, delimiter?: comma\|tab\|semicolon, sheet?} → {fields, records, warnings} | readback[0].kind: "<absent>" -> "text" |
| `data.source.update` | read-ok | {} → re-read the linked file | {"fields": [{"kind": "text", "name": "name"}, {"kind": "text", "name": "city"}], "records": 2, "warnings": []} |
| `data.source.remove` | verified | {} → drop the source; placeholders stay | [0].name: "Name" -> "<absent>" |
| `data.fields` | verified | {csv? \| rows? \| path? \| bytes? \| base64?, name?, delimiter?, sheet?} → [{name, kind, uses}]; no params reads the linked source and does n… | [0].name: "<absent>" -> "Name" |
| `data.placeholder.add` | verified | {field, role?: text\|image\|qr\|hyperlink, story?, at?, end?, item?} → {id} | readback[0].uses: 0 -> 1 |
| `data.placeholder.remove` | verified | {id} | readback[0].uses: 1 -> 0 |
| `data.options` | read-ok | {records?, one?, range?, perPage?, arrange?, insets?, columnSpacing?, rowSpacing?, fitting?, center?, linkImages?, limit?} | {"arrange": "rows", "center": false, "columnSpacing": 0.0, "fitting": "fitProportionally", "insets": [36.0, 36.0, 36.0, 36.0], "linkImages": true, "one": 1, "perPage": "single", "range": "", "records" |
| `data.preview` | read-ok | {record?: n} → fill the template with that record (session only) | {"record": 1} |
| `data.preview.stop` | verified | {} → restore the unfilled template | preview changed 464 px (bbox [110, 75, 180, 84]); after stop 0 px differ from the template |
| `data.merge` | verified | {csv? \| rows? \| path? \| bytes? \| base64?, name?, delimiter?, sheet?, records?, one?, range?, perPage?, arrange?, insets?, columnSpacing?,… | attrs.characterStyle: "[None]" -> "<absent>" |

## hyperlink (5)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `hyperlink.create` | verified | {url? \| email? \| page? (1-based) \| anchor? (a text anchor's id or name; the link follows it as the text reflows), name?, ids?} — from the selected text, or the selected frames | readback[0].dest: "<absent>" -> {kind:"anchor", value:150994945} |
| `hyperlink.delete` | verified | {id} | readback[0].dest.kind: "url" -> "<absent>" |
| `hyperlink.list` | verified | {} | [0].name: "<absent>" -> "Link1" |
| `hyperlink.edit` | verified | {id, name?, url? \| email? \| page? (1-based) \| anchor?} | dest.value: 150994945 -> 150994946 |
| `hyperlink.goToSource` | verified | {id} — selects the hyperlink's text or frame | selection.text.frame: "<absent>" -> 8 |

## bookmark (4)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `bookmark.rename` | verified | {index, name} | [0].name: "B1" -> "B2" |
| `bookmark.add` | verified | {name?, page? (1-based; default: current selection's page or 1)} | [0].name: "<absent>" -> "B1" |
| `bookmark.delete` | verified | {index} | [0].name: "B1" -> "<absent>" |
| `bookmark.list` | verified | {} | [0].name: "<absent>" -> "B1" |

## preflight (1)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `preflight.run` | read-ok | {minPpi?: 150, inkLimit?: percent (total ink; each spread is separated at 72 dpi as ink.separations does)} → issues [{severity, kind, mes… | {} same {"errors":0,"issues":[],"warnings":0}; 300 -> {"errors":0,"issues":[{"kind":"inkLimit","message":"Total ink 400% is over the 300% limit: 180 × 180 pt at 20, 20 pt on the spread","page":0,"seve |
