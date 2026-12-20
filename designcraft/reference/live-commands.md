# DesignCraft live-only commands (0.23.0) — 219 ids

Commands that exist only in the open DesignCraft 0.23.0 window: the app's control channel lists them (831 commands, each with `"ui": true|false`; the 612 with `ui: false` are the headless CLI catalogue), and none of them is one of the 612 engine command ids. Status: **verified** = a state read back that changed or a visible panel/dialog; **ran** = it only answered; **odd** = the exact error or oddity; **untested** = not sent. Evidence is from the 0.23.0 live run on a private hidden display (2026-12-20).

Run one in the open window: `designcraft-cli app --port PORT ID '{json}'` (or `designcraft-cli script FILE --connect PORT`), after starting the app with `designcraft --control PORT`. Never run one that opens a native file chooser or system dialog without a path. How to drive the window: `live-app.md`.

Totals: 86 verified, 87 ran, 23 odd, 23 untested over 219 ids (app 88, window 58, view 47, help 8, others 18: color 6, fit 5, links 2, ui 2, edit 1, effects 1, objectStyle 1).

## app (88)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `app.agentSettings` | ran | {controlPort?, readRoot?, writeRoot?, whenAppClosed?: launch\|headless\|error} — the agent settings of Preferences › AI Agents; without par… | result: {"allowed": false, "connectAgents": false, "mcpFlag": false, "settings": {"allowAgentControl": true, "controlPort": 0, "readRoot": "", "whenAppClosed":  |
| `app.alternateLayoutOptions` | verified | {} — the Alternate Layout Options dialog for the layout of the page in view | reply: null \| ui.inspect dialog=cmd:layout.alternate.options fields=5 \| cancel: null |
| `app.alternatingFillsDialog` | odd | {} — Table Options › Alternating Fills of the table at the selection: for rows and for columns, the first run's count, colour and tint, t… | error: invalid parameters for `table.get`: place the insertion point in a table |
| `app.bulletsNumberingDialog` | verified | {} — bullets or numbers of the selected paragraphs (type.para) | reply: null \| ui.inspect dialog=paragraphLocal fields=4 \| cancel: null |
| `app.cellOptionsDialog` | odd | {} — Cell Options › Strokes and Fills of the target cells: edge proxy, stroke weight, type, colour, tint, gap colour, gap tint, and cell … | error: invalid parameters for `table.getCellStroke`: place the insertion point in a table |
| `app.characterPanel` | verified | {} — the Character panel | result: {"closed": [], "floating": [], "layout": {"floating": [], "root": {"Split": {"axis": "X", "first": {"Tabs": {"active": 0, "panels": ["canvas"]}}, "secon |
| `app.characterStylesPanel` | verified | {} — the Character Styles panel | result: {"closed": [], "floating": ["characterStyles", "paragraphStyles"], "layout": {"floating": [{"active": 0, "id": 0, "panels": ["characterStyles", "paragra |
| `app.colorGroupOptionsDialog` | odd | {name} — rename a colour group (swatch.renameColorGroup) | error: no color group `NoGroup` |
| `app.colorSettings` | verified | {} — the working spaces, intent and black-point compensation | reply: null \| ui.inspect dialog=colorSettings fields=5 \| cancel: null |
| `app.contactSheetDialog` | verified | {} — place the images loaded in the place cursor on new pages | reply: null \| ui.inspect dialog=contactSheet fields=4 \| cancel: null |
| `app.convertTableToTextDialog` | odd | {} — Convert Table to Text dialog (column and row separators) | error: place the insertion point in a table to convert it to text |
| `app.convertTextToTableDialog` | odd | {} — Convert Text to Table dialog (column and row separators, number of columns, table style) | error: select the text to convert to a table |
| `app.deleteAllGuides` | ran | {} — the spread in view | result: {"deleted": 0} |
| `app.deletePage` | odd | {} — deletes the page in view | returned null and the next inspect still showed pageCount 2 (needs a frame to take effect) |
| `app.diagonalLinesDialog` | odd | {} — Cell Options › Diagonal Lines of the target cells: the line type, its weight, type, color, tint, gap color and gap tint, and Draw (t… | error: invalid parameters for `table.getCellDiagonal`: place the insertion point in a table |
| `app.duplicateSpread` | ran | {} — duplicates the spread in view (pages and items) | result: {"page": 1} |
| `app.exportBatch` | verified | {layouts?: [names]} — the Export Layouts and Versions dialog (several formats and layouts at once, presets) | reply: null \| ui.inspect dialog=exportBatch fields=7 \| cancel: null |
| `app.exportBookPdf` | odd | {path?} — choose a destination, export the open Book, and show any failure in an alert | error: command `book.exportPdf` is not available right now: no book open |
| `app.exportEpub` | ran | {path?} — reflowable EPUB 3 (with the first page as its cover); without a path, EPUB Export Options (Split Document) and then the save di… | result: {"bytes": 41435, "path": "/scratch/... Work/craft-update-2026-12-20/D/live-out/out.epub", "warnings": []} |
| `app.exportFixedEpub` | ran | {path?} — pre-paginated EPUB 3 | result: {"bytes": 80042, "path": "/scratch/... Work/craft-update-2026-12-20/D/live-out/out-fixed.epub", "warnings": []} |
| `app.exportHtml` | ran | {path?} — one self-contained web page | result: {"bytes": 2789, "path": "/scratch/... Work/craft-update-2026-12-20/D/live-out/out.html", "warnings": []} |
| `app.exportIdml` | ran | {path?} — InDesign Markup (IDML) package | result: {"bytes": 19838, "path": "/scratch/... Work/craft-update-2026-12-20/D/live-out/out.idml"} |
| `app.exportImages` | ran | {path?, format?: png\|jpeg, …file.exportPng / file.exportJpeg options} — the Export Images dialog (pages or spreads as image files); with … | result: {"files": [{"bytes": 101344, "height": 3300, "page": 1, "pages": [1], "path": "/scratch/... Work/craft-update-2026-12-20/D/live-out/imgs-1", "width": 25 |
| `app.exportInteractivePdf` | ran | {path?, fullScreen?, advanceSeconds?} — single pages fitted, bookmarks panel open, buttons, forms, transitions | result: {"bytes": 2054488, "pages": 2, "path": "/scratch/... Work/craft-update-2026-12-20/D/live-out/out-int.pdf", "warnings": []} |
| `app.exportPdf` | ran | {path?, …file.exportPdf options} — asks for a path when none is given | result: {"bytes": 2054080, "pages": 2, "path": "/scratch/... Work/craft-update-2026-12-20/D/live-out/out.pdf", "warnings": []} |
| `app.exportPng` | untested | {} | not sent: opens a native save dialog (no path parameter) |
| `app.exportPptx` | ran | {path?, embedFonts?} — every page as a slide of editable shapes, pictures and text; fonts are embedded only when embedFonts is true (Powe… | result: {"bytes": 8970, "path": "/scratch/... Work/craft-update-2026-12-20/D/live-out/out.pptx", "warnings": ["fonts are not embedded; the slides need Source Se |
| `app.exportText` | ran | {path?} — the story being edited, as Text Only (.txt) or Rich Text Format (.rtf) | result: {"bytes": 11, "path": "/scratch/... Work/craft-update-2026-12-20/D/live-out/out.txt", "warnings": []} |
| `app.exportXml` | ran | {path?} — the tagged content | result: {"bytes": 71, "path": "/scratch/... Work/craft-update-2026-12-20/D/live-out/out.xml", "warnings": []} |
| `app.findChange` | verified | {} | reply: null \| ui.inspect dialog=findChange fields=5 \| cancel: null |
| `app.findFontDialog` | verified | {} — fonts used (missing ones flagged) and replacing them | reply: null \| dialog findFont fields=6 |
| `app.fittingOptions` | odd | {} — the dialog for object.fittingOptions | error: select a frame with a placed graphic |
| `app.flattener` | odd | {preset: ""\|high\|medium\|low} — PDF export rasterises spreads with transparency at 300 / 150 / 72 ppi | {"preset":"medium"} returns "medium" then {} returns "" (preset does not read back) |
| `app.footnoteOptionsDialog` | verified | {} — numbering, formatting and layout of footnotes | reply: null \| ui.inspect dialog=footnoteOptions fields=26 \| cancel: null |
| `app.formattingAffectsText` | verified | {on?: bool} — with text frames selected, colours go to their text (on) or the frames (off); toggles without `on` | result: {"on": true} \| result: {"on": false} |
| `app.glyphsPanel` | verified | {} — the Glyphs panel | result: {"closed": [], "floating": ["characterStyles", "paragraphStyles", "tabs"], "layout": {"floating": [{"column": {"groups": [{"active": 1, "height": null,  |
| `app.graphicCell` | untested | {path?} — pick an image for the target table cell | not sent: picks an image file for a table cell (file picker) |
| `app.grepStylesDialog` | verified | {} — GREP styles of the selected paragraphs (type.para) | reply: null \| ui.inspect dialog=paragraphLocal fields=4 \| cancel: null |
| `app.hyphenationDialog` | verified | {} — Hyphenation Settings of the selected paragraphs (type.para): limits, zone, Better Spacing ↔ Fewer Hyphens, Preview | reply: null \| ui.inspect dialog=hyphenation fields=1 \| cancel: null |
| `app.insertCurrentPageNumber` | ran | {} — the Current Page Number marker at the insertion point | result: {"pos": 19} |
| `app.insertEmSpace` | ran | {} — an em space at the insertion point | result: {"pos": 10} |
| `app.insertEnSpace` | ran | {} — an en space at the insertion point | result: {"pos": 13} |
| `app.insertIndentToHere` | ran | {} — an Indent to Here character in the selected text | result: {"pos": 16} |
| `app.insertTableDialog` | odd | {} — Insert Table dialog (body/header/footer rows, columns, table style) | error: place the insertion point in a text frame to create a table |
| `app.insertXrefDialog` | odd | {} — New Cross-Reference dialog (paragraph or text anchor, format) | error: place the insertion point in text to insert a cross-reference |
| `app.justificationDialog` | verified | {} — word and letter spacing, glyph scaling and composer of the selected paragraphs (type.para) | reply: null \| ui.inspect dialog=justification fields=1 \| cancel: null |
| `app.keepOptionsDialog` | verified | {} — Keep with Next, Keep with Previous and Keep Lines Together of the selected paragraphs (type.para) | reply: null \| ui.inspect dialog=paragraphLocal fields=4 \| cancel: null |
| `app.keyboardShortcuts` | verified | {command?, params?} — view and change the shortcut of any command, and the shortcut sets; with command, the dialog opens on it | reply: null \| ui.inspect dialog=keyboardShortcuts fields=0 \| cancel: null |
| `app.language` | verified | {lang?: ""\|de\|fr\|es\|ja\|zh\|ar\|pt-br\|it\|uk\|ru\|cs\|pl\|ka\|hu\|sv\|tr} — menus and panel names (the macOS menu bar follows at once; tr is availab… | fr reply: "fr" \| back reply: "" |
| `app.layerOptions` | odd | {} — show or hide the layers of the selected placed PDF | error: invalid parameters for `object.pdfLayers`: no selection |
| `app.layerOptionsDialog` | verified | {id?} (default: the active layer) — name, colour, show, lock, print, guides, text wrap (layer.set) | reply: null \| ui.inspect dialog=layerSettings fields=9 \| cancel: null |
| `app.loadCharacterStyles` | untested | {} — the same for its character styles | not sent: file chooser |
| `app.loadParagraphStyles` | untested | {} — pick a document (.designcraft or .idml) and choose which of its paragraph styles to load (style.load) | not sent: file chooser |
| `app.loadSwatches` | ran | {path?} — pick a swatch exchange (.ase) file | reply: { "added": 0, "replaced": 0 } |
| `app.loadTextStyles` | untested | {} — the same for its paragraph and character styles | not sent: file chooser |
| `app.menus` | verified | {} — show or hide menu items | reply: null \| ui.inspect dialog=menus fields=1 \| cancel: null |
| `app.nestedStylesDialog` | verified | {} — drop cap, nested styles and nested line styles of the selected paragraphs (type.para) | reply: null \| ui.inspect dialog=paragraphLocal fields=4 \| cancel: null |
| `app.newDocumentDialog` | verified | {} | reply: null \| ui.inspect dialog=newDocument fields=31 \| cancel: null |
| `app.objectStylesPanel` | verified | {} — the Object Styles panel | result: {"closed": [], "floating": ["characterStyles", "paragraphStyles"], "layout": {"floating": [{"column": {"groups": [{"active": 0, "height": null, "minimiz |
| `app.openDialog` | verified | {path?} — without a path, choose the file in a dialog | reply: { "documentFonts": 0, "index": 2, "linkChecks": 0, "warnings": [] } \| inspect [{'dirty': True, 'title': 'live-save-v2.designcraft'}, {'dirty': False, 't |
| `app.openPackageFolder` | untested | {} — in a browser: choose a package folder (a document with its Document Fonts folder, as File › Package writes it) and open its document… | not sent: opens the system browser/folder picker |
| `app.openRecent` | ran | {index} — file.openRecent, with an alert when the file can't be opened | reply: { "documentFonts": 0, "index": 1, "linkChecks": 0, "warnings": [] } \| inspect None [{'dirty': True, 'title': 'live-save-v2.designcraft'}, {'dirty': Fals |
| `app.packageDialog` | ran | {dir?} — the Package dialog (what the package carries, printing instructions), then the folder to create; with dir, packages into it at o… | result: {"dir": "/scratch/... Work/craft-update-2026-12-20/D/live-out/pkg", "files": ["/scratch/... Work/craft-update-2026-12-20/D/live-out/pkg/live-save-v2.des |
| `app.palette` | odd | {} — search styles and commands | returned null and opened an in-window Quick Apply overlay (NOT in ui.inspect dialog; stayed open until Escape); not in ui.inspect |
| `app.paragraphBordersDialog` | verified | {tab?: border\|shading} — border and shading of the selected paragraphs (type.para) | reply: null \| ui.inspect dialog=paragraphLocal fields=4 \| cancel: null |
| `app.paragraphPanel` | verified | {} — the Paragraph panel | result: {"closed": [], "floating": ["characterStyles", "paragraphStyles"], "layout": {"floating": [{"column": {"groups": [{"active": 0, "height": null, "minimiz |
| `app.paragraphRulesDialog` | verified | {rule?: ruleAbove\|ruleBelow} — Rule Above / Rule Below of the selected paragraphs (type.para) | reply: null \| ui.inspect dialog=paragraphRules fields=2 \| cancel: null |
| `app.paragraphStylesPanel` | verified | {} — the Paragraph Styles panel | result: {"closed": [], "floating": ["characterStyles", "paragraphStyles"], "layout": {"floating": [{"column": {"groups": [{"active": 1, "height": null, "minimiz |
| `app.parentOptions` | verified | {} — the Parent Options dialog for the parent selected in the Pages panel (or shown), else the first | reply: null \| ui.inspect dialog=parentOptions fields=14 \| cancel: null |
| `app.pdfPage` | odd | {} — choose which page or artboard the selected placed PDF shows | error: invalid parameters for `object.pdfPageInfo`: no selection |
| `app.placeAndLink` | ran | {} — a linked copy of the selected frame's story, beside it | reply: { "id": 19, "story": 20 } |
| `app.placeDialog` | ran | {path?, paths?: [path] (several, loaded into the place cursor in order)} — without either, choose the files in a dialog | result: {"asset": 41, "height": 792, "loaded": true, "name": "01-render.png", "width": 612} |
| `app.placeWithOptions` | untested | {path?} — Word/RTF style mapping before placing; a multi-page PDF opens the page dialog and returns null rather than placing anything | not sent: without path opens a file chooser |
| `app.preferences` | verified | {} | preferences dialog id 'preferences' opened with 83 fields; screenshot 11; sections General..Appearance of Black; AI Agents section reached by clicking list item |
| `app.printBooklet` | untested | {path?, type?, spaceBetween?, paper?, orientation?, print?, printer?, copies?, collate?, duplex?, scaling?, grayscale?, driverOptions?, d… | not sent: printer/print path |
| `app.qrCode` | verified | {} — the QR Code dialog (object.qrCode does the work) | reply: null \| ui.inspect dialog=qrCode fields=3 \| cancel: null |
| `app.quit` | untested | {} — close the window; each document with unsaved changes asks first | not sent: quits the app - run only at the end of the session |
| `app.rubyDialog` | verified | {} — the reading set over the selected text | reply: null \| ui.inspect dialog=ruby fields=3 \| cancel: null |
| `app.save` | verified | {} | see save-02: refuses with onDiskChanged when file changed on disk; after file.revert + edit, file.save {} wrote 7784 bytes (dirty:false) |
| `app.saveCopyDialog` | ran | {path?} — choose where to write a copy (the document stays as it is) | result: {"bytes": 9224, "path": "/scratch/... Work/craft-update-2026-12-20/D/live-out/copy.designcraft", "warnings": []} |
| `app.saveDialog` | ran | {path?} — without a path, choose where in a dialog | reply: null |
| `app.saveSwatches` | ran | {path?} — write the colour swatches as .ase | result: {"bytes": 420, "path": "/scratch/... Work/craft-update-2026-12-20/D/live-out/swatches.ase"} |
| `app.spanColumnsDialog` | verified | {} — span or split columns of the selected paragraphs (type.para) | reply: null \| ui.inspect dialog=paragraphLocal fields=4 \| cancel: null |
| `app.storyEditor` | ran | {story?} | returned null twice; no visible story editor in screenshot 17 (the Quick Apply overlay covered the window) |
| `app.swatchOptionsDialog` | verified | {name} — name, colour type, mode and values, tint (swatch.options) | reply: null \| ui.inspect dialog=swatchOptions fields=4 \| cancel: null |
| `app.tablePanel` | verified | {} | result: {"closed": [], "floating": ["characterStyles", "paragraphStyles"], "layout": {"floating": [{"column": {"groups": [{"active": 1, "height": null, "minimiz |
| `app.tabsPanel` | ran | {} — show or hide the Tabs panel (it opens above the selected text frame) | result: null (ok) |
| `app.userDictionary` | verified | {} — hyphenation exceptions (hyphenation.* commands) | reply: null \| ui.inspect dialog=userDictionary fields=1 \| cancel: null |

## window (58)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `window.appearance` | ran | {} → {suite, app (null when DesignCraft follows the suite), applies: suite\|app, shown: {theme, name, mode, contrast, motion}, notices, co… | result: {"app": null, "applies": "suite", "conflict": false, "favorites": [], "notices": [], "shown": {"contrast": "standard", "mode": "dark", "motion": "full", |
| `window.appearanceApplyMine` | odd | {} — sends the theme change another Craft app's choice blocked again | error: window.appearanceApplyMine: no theme change of yours was blocked by another Craft app: nothing to apply |
| `window.appearanceMode` | ran | {mode: light\|dark\|system\|next, scope?: suite\|app (default as window.theme)} — next: the other of light and dark from the mode shown | result: null (ok) |
| `window.brightness` | ran | {brightness: dark\|mediumDark\|mediumLight\|light\|highContrast, scope?: suite\|app (default as window.theme)} — the earlier interface levels:… | result: null (ok) |
| `window.close` | untested | {} — request that the desktop window close | not sent: would close the window |
| `window.collapseToIcons` | ran | {} — the panel dock shrinks to its column of icons | result: null (ok) |
| `window.contrast` | ran | {contrast: standard\|high\|system\|toggle, scope?: suite\|app (default: app while DesignCraft sets its own contrast, else suite)} — for every… | result: null (ok) |
| `window.controlBar` | verified | {} | result: true \| result: false |
| `window.controlBarDock` | verified | {dock?: top\|bottom (default: toggle)} → where the Control panel is docked ("top" or "bottom") | result: "bottom" \| result: "top" |
| `window.controlBarFocus` | ran | {} — shows the Control panel if hidden, and any panels hidden with Hide Panels, and moves keyboard focus into it; an error with no docume… | result: null (ok) |
| `window.controlBarMode` | verified | {mode?: character\|paragraph (default: toggle)} → the text Control panel's mode ("character" or "paragraph") | result: "paragraph" \| result: "character" |
| `window.deleteWorkspace` | odd | {name} | error: no saved workspace `NoSuchWorkspace` (normal call: result: null (ok)) |
| `window.dockPanel` | verified | {panel} — back to its place in the dock (window.panel.dock) | result: {"closed": [], "floating": [], "layout": {"floating": [], "root": {"Split": {"axis": "X", "first": {"Tabs": {"active": 0, "panels": ["canvas"]}}, "secon |
| `window.drag` | untested | {} — begin a native window drag while the primary mouse button is held | not sent: native window drag (needs mouse held) |
| `window.floatPanel` | verified | {panel, x?, y?, width?, height?} — the panel in its own floating window (window.panel.float) | result: {"closed": [], "floating": ["links"], "layout": {"floating": [{"column": {"groups": [{"active": 0, "height": null, "minimized": false, "panels": ["links |
| `window.hideMenuItem` | ran | {item: "Menu/Label", hidden?: bool} | result: null (ok) |
| `window.hidePanels` | verified | {} — every panel, the Tools panel included | result: 1 \| result: 0 |
| `window.hidePanelsExceptTools` | verified | {} | result: 2 \| result: 0 |
| `window.importShortcuts` | untested | {path \| text} — a set saved by InDesign's Show Set (.txt), imported as a new shortcut set, which becomes active: matched commands, panels… | not sent: needs an InDesign Show Set .txt |
| `window.maximize` | odd | {on?: bool} — toggle maximization when omitted | error: custom window controls are not available in this host |
| `window.minimize` | untested | {} — minimize the desktop window | not sent: would unmap the window; no window manager on the private display to restore |
| `window.motion` | ran | {motion: full\|reduced\|system, scope?: suite\|app (default: app while DesignCraft sets its own motion, else suite)} — for every Craft app o… | result: null (ok) |
| `window.newWindow` | verified | {on?: bool} — another view of the active document in its own window | on: true \| DesignCraft X windows=2 \| off: false \| windows=2 (a real second X window, 960x720) |
| `window.newWorkspace` | ran | {name, panelLocations?: bool (default true: the bars and panels), menuCustomization?: bool (default true: the menu items hidden with Edit… | result: null (ok) |
| `window.nextDocument` | ran | {} | result: 0 |
| `window.panel` | verified | {panel: properties\|pages\|layers\|swatches\|paragraphStyles\|characterStyles\|stroke\|character\|paragraph\|textWrap\|links\|table\|preflight} | result: {"closed": [], "floating": [], "layout": {"floating": [], "root": {"Split": {"axis": "X", "first": {"Tabs": {"active": 0, "panels": ["canvas"]}}, "secon |
| `window.panel.activate` | verified | {panel} — show and select a panel in its current group | result: {"closed": [], "floating": [], "layout": {"floating": [], "root": {"Split": {"axis": "X", "first": {"Tabs": {"active": 0, "panels": ["canvas"]}}, "secon |
| `window.panel.close` | verified | {panel} — hide a panel | result: {"closed": ["preflight"], "floating": [], "layout": {"floating": [], "root": {"Split": {"axis": "X", "first": {"Tabs": {"active": 0, "panels": ["canvas" |
| `window.panel.closeGroup` | verified | {panel} — hide the panel and the panels tabbed with it | result: {"closed": ["layers"], "floating": [], "layout": {"floating": [], "root": {"Split": {"axis": "X", "first": {"Tabs": {"active": 0, "panels": ["canvas"]}} |
| `window.panel.closeOthers` | verified | {panel} — hide the panels tabbed with it | result: {"closed": ["properties", "pages"], "floating": [], "layout": {"floating": [], "root": {"Split": {"axis": "X", "first": {"Tabs": {"active": 0, "panels": |
| `window.panel.dock` | verified | {panel, anchor?, zone?, before?, group?, column?, side?: Start\|End} — dock a floating panel: beside anchor, in a new column at side, or b… | result: {"closed": [], "floating": [], "layout": {"floating": [], "root": {"Split": {"axis": "X", "first": {"Tabs": {"active": 0, "panels": ["canvas"]}}, "secon |
| `window.panel.float` | verified | {panel, x?, y?, width?, height?, group?, column?} — detach a panel (or its group, or its dock column) into a floating window | result: {"closed": [], "floating": ["links"], "layout": {"floating": [{"column": {"groups": [{"active": 0, "height": null, "minimized": false, "panels": ["links |
| `window.panel.iconic` | verified | {panel, iconic?} — collapse the panel's dock column to icons (toggles without iconic) | result: {"closed": [], "floating": [], "layout": {"floating": [], "root": {"Split": {"axis": "X", "first": {"Tabs": {"active": 0, "panels": ["canvas"]}}, "secon |
| `window.panel.layout` | odd | {action} — serialized docking action, including floating geometry, divider sizes and accordion state | error: missing field `action` |
| `window.panel.minimize` | verified | {panel, minimized?} — minimize the panel's group to its tab strip (toggles without minimized) | result: {"closed": [], "floating": [], "layout": {"floating": [], "root": {"Split": {"axis": "X", "first": {"Tabs": {"active": 0, "panels": ["canvas"]}}, "secon |
| `window.panel.move` | verified | {panel, anchor, zone?: tab\|center\|left\|right\|top\|bottom\|above\|below, before?: panel\|null, group?, placement?} — group, split or reorder a… | move: {"closed":[],"floating":[],"layout":{"floating":[],"root":{"Split":{"axis":"X","first":{"Tabs":{"active":0,"panels":["canvas"]}},"second":{"Dock":{"co \|  |
| `window.panel.window` | odd | {panel, native?} — not available: a floating panel has its own window on the desktop and stays in the page on the web | error: Move Panel to New Window is not available: a floating panel has its own window on the desktop and stays in the page on the web |
| `window.previousDocument` | ran | {} | result: 0 |
| `window.quickApplyTypes` | verified | {types?: [paragraphStyles\|characterStyles\|objectStyles\|tableStyles\|cellStyles\|commands]} or {type, on?} — the kinds of item Quick Apply l… | result: {"types": ["paragraphStyles", "characterStyles", "objectStyles", "tableStyles", "cellStyles", "commands"]} \| result: {"types": ["paragraphStyles", "cha |
| `window.resetShortcuts` | ran | {} — every command of the active shortcut set back to its default shortcut | result: null (ok) |
| `window.resetWorkspace` | ran | {} — back to the current workspace as saved (or its defaults) | result: null (ok) |
| `window.resize` | untested | {edge: north\|south\|east\|west\|northEast\|southEast\|northWest\|southWest} — begin a native edge drag | not sent: native edge drag |
| `window.richBlack` | verified | {on: bool} — show 100% black as rich black on screen (off: accurately) | result: {"on": false} \| result: {"on": true} |
| `window.setShortcut` | verified | {id, params?, shortcut: "Cmd+Alt+J" \| "" (none) \| null (default), steal?} — id is a command; a panel is id "window.panel" with params {pa… | result: {"conflicts": ["layout.overrideParentItems"], "shortcut": "Cmd+Alt+Shift+L"} \| result: {"conflicts": [], "shortcut": null} |
| `window.shortcutSets` | verified | {select?: name} — the shortcut sets (Default is built in; Edit › Keyboard Shortcuts makes the others); select makes one active → {active,… | result: {"active": "Custom", "builtIn": ["Default"], "sets": ["Default", "Custom"]} \| result: {"active": "Default", "builtIn": ["Default"], "sets": ["Default", |
| `window.specialCharactersView` | ran | {view: "list" \| "grid"} — the Special Characters panel as a list with each character's name, or as a grid | result: null (ok) |
| `window.split` | verified | {on?: bool} — two views of the document side by side, each with its own zoom and scroll | result: true \| result: false |
| `window.taskBar` | verified | {} | result: false \| result: true |
| `window.taskBarPin` | ran | {on?: bool, at?: [x, y] (points from the canvas's top-left)} — the Contextual Task Bar stays where it is (or at `at`) instead of followin… | result: [200.0, 200.0] |
| `window.taskBarReset` | ran | {} — the Contextual Task Bar follows the selection again, under it | result: null (ok) |
| `window.theme` | ran | {theme: id\|null, slot?: light\|dark\|both (default: both for a theme with both variants, else its own, and the mode switches to that varian… | result: null (ok) |
| `window.toolsDoubleColumn` | verified | {on?: bool (default: toggle)} → whether the Tools panel has two columns | result: true \| result: false |
| `window.uiScale` | ran | {scale: 0.5–3 (1 = 100%)} — the size of the whole interface | result: {"scale": 1.0} |
| `window.workspace` | ran | {name: Advanced\|Book\|Digital Publishing\|Essentials\|Essentials Classic\|Interactive for PDF\|Printing and Proofing\|Typography or a saved wor… | result: null (ok) |
| `window.workspace.delete` | ran | {name} — delete a saved workspace (window.deleteWorkspace) | result: null (ok) |
| `window.workspace.lock` | odd | {locked?} — not available in DesignCraft | error: Lock Workspace is not available in DesignCraft |
| `window.workspace.new` | ran | {name} — save the current workspace (window.newWorkspace) | result: null (ok) |
| `window.workspace.reset` | ran | {} — back to the current workspace as saved (window.resetWorkspace) | result: null (ok) |

## view (47)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `view.actualSize` | ran | {} | result: null (ok) |
| `view.baselineGrid` | verified | {} | result: true \| result: false |
| `view.documentGrid` | verified | {} | result: true \| result: false |
| `view.entirePasteboard` | ran | {} | result: null (ok) |
| `view.fastDisplay` | ran | {} — placed graphics as grey boxes, no effects | result: null (ok) |
| `view.firstPage` | ran | {} — scroll to the document's first page (zoom kept) | result: null (ok) |
| `view.fitPage` | ran | {} | result: null (ok) |
| `view.fitSelection` | ran | {} | result: null (ok) |
| `view.fitSpread` | ran | {} | result: null (ok) |
| `view.flattenerPreview` | ran | {on?: bool, highlight?: none\|transparent\|affected\|rasterized, preset?: high\|medium\|low} — what the canvas highlights from the transparenc… | result: {"highlight": "affected", "on": true, "ppi": 150.0, "preset": "medium"} |
| `view.frameEdges` | verified | {} | result: false \| result: true |
| `view.goBack` | ran | {} — show the page viewed before this one in the window | result: null (ok) |
| `view.goForward` | ran | {} — show the page viewed after this one (after Go Back) | result: null (ok) |
| `view.goToPage` | ran | {page: number (position) \| "name" (section page name, or "+n" for a position)} | result: null (ok) |
| `view.guides` | verified | {} | result: false \| result: true |
| `view.hiddenCharacters` | verified | {} | result: true \| result: false |
| `view.highQualityDisplay` | ran | {} — full-resolution images | result: null (ok) |
| `view.lastPage` | ran | {} — scroll to the document's last page | result: null (ok) |
| `view.linkBadge` | verified | {} | result: false \| result: true |
| `view.lockGuides` | verified | {on?: bool} — ruler guides can't be dragged; toggles without `on` | result: true \| result: false |
| `view.nextPage` | ran | {} — scroll to the page after the one in view | result: null (ok) |
| `view.nextSpread` | ran | {} — centre the spread after the one in view | result: null (ok) |
| `view.overprintPreview` | verified | {} — show how overprinting inks mix | result: true \| result: false |
| `view.previousPage` | ran | {} — scroll to the page before the one in view | result: null (ok) |
| `view.previousSpread` | ran | {} — centre the spread before the one in view | result: null (ok) |
| `view.proofColors` | verified | {on?: bool} — simulate the proof target on screen | result: true \| result: false |
| `view.proofSetup` | ran | {target?: workingCmyk\|srgb\|legacyMacRgb\|monitorRgb\|protanopia\|deuteranopia\|cmyk:<profile>, intent?, simulatePaper?: bool\|"toggle"} | result: {"on": true, "simulatePaper": false, "target": "srgb"} |
| `view.rotateSpread` | verified | {angle: 90 (clockwise) \| -90 \| 180 \| 0 (clear)} — turn the view in quarter turns | result: 90 \| result: 0 |
| `view.rulers` | verified | {} | result: false \| result: true |
| `view.screenMode` | ran | {mode: normal\|preview\|bleed\|slug\|presentation} | result: null (ok) |
| `view.separations` | verified | {on?: bool, plate?: all\|cyan\|magenta\|yellow\|black\|spot ink name\|null (null: all inks, and off unless an ink limit stays), inkLimit?: perc… | result: {"dpi": 72.0, "inkLimit": null, "inks": [{"name": "Cyan", "spot": false}, {"name": "Magenta", "spot": false}, {"name": "Yellow", "spot": false}, {"name" |
| `view.smartGuides` | verified | {} | result: false \| result: true |
| `view.snapPreferences` | ran | {alignEdges?, alignCenters?, smartDimensions?, smartSpacing?: bool, zone?: px} — what smart guides snap to and how close; returns the cur… | result: {"alignCenters": true, "alignEdges": true, "smartDimensions": true, "smartSpacing": true, "zone": 6.0} |
| `view.snapToDocumentGrid` | verified | {} | result: true \| result: false |
| `view.snapToGuides` | verified | {} | result: false \| result: true |
| `view.storyEditorDepthRuler` | verified | {} — the Story Editor's vertical ruler of how deep the text reaches in its frames | result: false \| result: true |
| `view.storyEditorParagraphMarks` | verified | {} — a ¶ after each paragraph that a paragraph break ends, in the Story Editor | result: true \| result: false |
| `view.storyEditorStyleColumn` | verified | {on?: bool, width?: 40–400 (points)} — the Story Editor's column of paragraph style names; toggles without either → {on, width} | result: {"on": false, "width": 130.0} \| result: {"on": true, "width": 130.0} |
| `view.tagMarkers` | verified | {on?: bool} — brackets around inline-tagged text | result: true \| result: false |
| `view.taggedFrames` | verified | {} — XML-tagged frames outlined in their tag colour | result: true \| result: false |
| `view.textThreads` | verified | {} | result: true \| result: false |
| `view.togglePresentation` | ran | {} — enters Presentation, or returns to the mode it was entered from; Esc also leaves it | result: null (ok) |
| `view.togglePreview` | ran | {} | result: null (ok) |
| `view.typicalDisplay` | ran | {} — low-resolution image proxies | result: null (ok) |
| `view.zoom` | ran | {zoom: 1.0 = 100%} | result: null (ok) |
| `view.zoomIn` | ran | {at?: [x, y] window pixels, kept in place when over the canvas} | result: null (ok) |
| `view.zoomOut` | ran | {at?: [x, y] window pixels, kept in place when over the canvas} | result: null (ok) |

## help (8)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `help.about` | verified | {open?: true, tab?: "about"\|"contributors"\|"models"} — the About window: splash with community links, contributor and model credits (open… | showed the About DesignCraft panel in-window (screenshot 18; closed by clicking Close at 876,645); not in ui.inspect |
| `help.app` | untested | {app} — opens https://getartcraft.com/apps/{app} (e.g. photocraft) | not sent: opens a browser URL |
| `help.appPage` | untested | {} — opens https://getartcraft.com/apps/designcraft | not sent: opens a browser URL |
| `help.checkForUpdates` | untested | {} — checks for newer releases and offers to update | not sent: checks for and offers updates |
| `help.discord` | untested | {} — opens https://discord.gg/artcraft in the browser | not sent: opens a browser URL |
| `help.github` | untested | {} — opens https://github.com/storytold/designcraft | not sent: opens a browser URL |
| `help.issues` | untested | {} — opens the GitHub issue tracker | not sent: opens a browser URL |
| `help.website` | untested | {} — opens https://getartcraft.com | not sent: opens a browser URL |

## others (18)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `color.applyColor` | ran | {} — the colour applied last ([Black] at first) to the fill or stroke in front of the proxy | result: {"changed": 1} |
| `color.applyGradient` | ran | {} — the gradient applied last (else the document's first, else white to black) to the fill or stroke in front of the proxy | result: {"kind": "linear", "stops": [{"color": "#ffffff", "location": 0.0, "midpoint": 50.0, "opacity": 100.0}, {"color": "#000000", "location": 100.0, "midpoin |
| `color.applyNone` | ran | {} — [None] for the fill or stroke in front of the proxy, of the objects or the text (Formatting Affects Text) | result: {"changed": 1} |
| `color.defaultFillStroke` | ran | {} — the selection gets no fill and a black stroke (object.defaultFillStroke); text colour edits (Formatting Affects Text) get a black fi… | result: {"changed": 1} |
| `color.swapFillStroke` | ran | {} — each selected object's fill and stroke colours (and tints) trade places (object.swapFillStroke), or the text's with Formatting Affec… | result: {"changed": 1} |
| `color.toggleFillStroke` | ran | {} → {strokeFront} — which of fill and stroke the proxy has in front | result: {"strokeFront": true} |
| `edit.dynamicSpelling` | odd | {on?: bool} — underline misspelled words on the canvas | {} -> true, {on:true} -> false, {on:false} -> true: the return value is not the new state (final ui.inspect true) |
| `effects.dialog` | verified | {page?: transparency\|dropShadow\|innerShadow\|outerGlow\|innerGlow\|bevel\|satin\|feather\|directionalFeather\|gradientFeather} — the Effects dia… | reply: null \| ui.inspect dialog=effects fields=12 \| cancel: null |
| `fit.centerContent` | ran | {} — object.fit {mode: centerContent} | result: null (ok) |
| `fit.contentProportionally` | ran | {} — object.fit {mode: fitProportionally} | result: null (ok) |
| `fit.contentToFrame` | ran | {} — object.fit {mode: fitContentToFrame} | result: null (ok) |
| `fit.fillFrameProportionally` | ran | {} — object.fit {mode: fillProportionally} | result: null (ok) |
| `fit.frameToContent` | ran | {} — object.fit {mode: fitFrameToContent} | result: null (ok) |
| `links.editOriginal` | untested | {asset?: id (default: the selected placed image's)} → {path}: the system's opener is asked to open the linked file in its default applica… | not sent: opens the file in the system application |
| `links.reveal` | untested | {asset?: id (default: the selected placed image's)} → {path}: the file manager is asked to show the linked file selected (on Linux, its f… | not sent: opens the file manager |
| `objectStyle.dialog` | verified | {name?: style} — Object Style Options for the style `name`, or (without it) New Object Style from the selected object | reply: null \| ui.inspect dialog=objectStyle fields=50 \| cancel: null |
| `ui.dock` | odd | {action} \| {operation: open\|close\|activate\|float\|moveFloating\|move\|setStackOpen\|resizeStack\|resizeSplit, …} — craft-ui's shared ui.dock s… | error: data did not match any variant of untagged enum UiDock |
| `ui.dock.reset` | ran | {} — window.workspace.reset | result: null (ok) |
