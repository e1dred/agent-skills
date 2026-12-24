# WordCraft reference: log

Part of the wordcraft skill. The short front page is `../SKILL.md`; the sections below are unchanged from the single-file guide.

## Log

- 2026-10-24: Paragraph formatting, lists, tabs, sort, clipboard/paste, format painter, undoTo, goto, spike; two traps.
- 2026-10-24: Per-section headers/footers SOLVED; accessibility checker and tagged PDF export.
- 2026-10-24: Citations/bibliography (author string format), cross-references, document compare, templates.
- 2026-10-24: Mail merge (recipients, filter, fields, address block, IF rule, partial finish).
- 2026-10-24: Résumé round-trip fidelity check on two designs (faithful; only custom doc properties lost).
- 2026-10-24: Live mode on a blank document: typing, formatting, screenshot/render, export, failed-select trap.
- 2026-10-24: Initial notes from building and linking an ATS résumé (WordCraft 0.10.0).
- 2026-10-24: Linked the official docs (docs/mcp.md, docs/control-protocol.md); corrected path resolution.
- 2026-10-24: Generalized for sharing; résumé recipe made data-driven with fictional sample content.
- 2026-10-24: Numbered lists; confirmed that new paragraphs inherit list numbering.
- 2026-10-24: Tables (fill, header row shading/repeat, from text), headers/footers, x-of-y page numbers,
  page breaks, columns, links, TOC, footnotes, pictures, find/replace, comments, tracked changes.
- 2026-10-24: Header tab zones, page setup, regex/wildcard find, macros, proofing.
- 2026-10-24: Inline formatting, custom styles, captions, drop cap, shapes/text boxes, cover page, multilevel lists,
  roman page numbers, first-page-different footers, charts, equations, table merge, convert formats.
- 2026-10-25 (4): tracked changes, comments, compare, content controls, watermark, restrict/encrypt with password options, spelling/grammar, table of figures, table formula/sort, convert formats verified headless.
- 2026-10-25 (5): nine headless sections re-run on 0.10.0 and 0.11.0 (identical) and the live-mode steps on the 0.11.0 app; version labels added per section.
- 2026-10-25 (6): styles management, Design tab, index (mark/insert/update), TOC caret behaviour, equation editing (structures, convert, number), tracked changes by author/one at a time/options/combine verified headless on 0.11.0.
- 2026-10-25 (7): table editing/styles/nested tables, outline view, quick parts/autotext/doc properties, SmartArt/WordArt/canvas/icons, picture and shape commands verified headless on 0.11.0.
- 2026-10-25 (8): manuscript format (publisher submission) built and checked in WordCraft and ONLYOFFICE; header-skipping-page-1 order, space-before-at-page-top trap, italic carry-over fix.
- 2026-10-25 (9): screenplay format built and checked in WordCraft and ONLYOFFICE; title-page section with restarted numbering, exact line pitch, indentRight, autocorrect trap.
- 2026-10-25 (10): screenplay extras (scene numbers, bold/underline, centred, dual dialogue, acts, Fountain title page, Fountain/FDX export, (MORE)/(CONT'D) by two-pass pagination) and manuscript extras (verse, block quote, footnotes, page count, query letter, synopsis) built and checked.
- 2026-10-25 (11): stage play format (title page and characters page in their own numbering, centred cues, italic directions) built and checked in WordCraft and ONLYOFFICE; section header with a text prefix before the page field.
- 2026-10-25 (12): character effects, paragraph helpers, find next/previous, clipboard items, header/footer edit/remove, content-control actions, file info/privacy/inspect/versions/export/print, labels and envelopes verified headless on 0.11.0.
- 2026-10-25 (13): ink (strokes, lasso select/recolour/move/delete, erase, ink to shape, pens, replay) verified headless; page index is 0-based.
- 2026-10-25 (14): ink drawn by hand in the live window: 226/154-point strokes, lasso mode must be switched on with draw.lasso {}, convertInk made a rectangle from a hand-drawn box.
- 2026-10-25 (15): reformatting a real document with review comments: style-name collision, header-row shading by caret.up trap, column widths, links in cells, x-of-y footer, landscape appendix with a picture, empty-bullet-before-break fix, comment anchors.
- 2026-10-26 (16): bullets toggle trap; table-row edit in a commented document; built a 2-page explanation memo from a script.
- 2026-10-26 (17): gap round: layout.section, section breaks (nextPage/continuous), per-section orientation.
- 2026-10-26 (18): table layouts for designed pages (banner, sidebar, colour blocks, hairlines, nested bars, row-wide cellMargins, 6 pt minimum column, fixed autofit) from the 18 résumé redesigns.
- 2026-10-26 (19): continuous vertical lines: insideV table style for timelines, border bridging across spaceBefore, hanging-indent alignment (traditional-b fixed).
- 2026-10-26 (20): résumé designs now built for A4 as well as Letter (page width/height as variables, full-page row = page height - 14 pt) and without photos (initials monogram in colour blocks).
- 2026-10-26 (21): sweep of the remaining 231 command ids on a blank document with inspect/render comparison (208 ran, 23 refused with a reason); smoke test, effects not read back.
- 2026-10-27 (22): showing long text in the live window: pandoc docx + `open_document` + `render_page`.
- 2026-10-27 (23): policy manual (styles, callouts, TOC at a placeholder, 5-column matrix, tracked-change change log, markup PDF); review.trackChanges takes `value`, not `on`.
- 2026-10-27 (24): a 239-page novel manuscript built and opened in WordCraft, ONLYOFFICE and GenOffice (same pagination); GenOffice headless page count differs.
- 2026-10-27 (25): a verse play built as a stage play; builder now keeps verse lines (`| ` prefix) and handles epilogue.
- 2026-10-28 (26): CLI refreshed; 42 documents (8 styles x doc/report/resume/cv, APA and MLA paper, columns, RTL and CJK text, manuscript, screenplay, query, synopsis, stage play), the 18 résumé designs and a mail merge built with the old and new CLI: identical XML in every part, identical `inspect`/`text`, 90 rendered pages pixel-identical. Five new commands verified; live window re-checked (typing, style, bold, `inspect_document`, `render_page`, `file.closeDocument`); `screenshot` refused (window minimized).
- 2026-10-31 (27): CLI refreshed (0.12.0 → 0.13.2); the same 42 documents as on 2026-10-28 (8 styles x doc/report/resume/cv, APA and MLA paper, columns, RTL, manuscript, screenplay, stage play, query, synopsis) built with the old and new CLI: every document part and the rendered first page identical. The command list is unchanged (648); three parameter descriptions changed (`table.properties` now acts on the selected rows, columns and cells; `file.properties` custom values can link to a bookmark; `mailings.labels fromRecipients` continues across sheets) and were not run.
- 2026-11-01 (28): CLI refreshed to 0.14.0 (installed by rename: the old binary was busy); corrected a real document with 20 exact-case replacements, replaced its figure (`select.objects` + `picture.change` keeps size and alt) and added a second landscape figure (`insert.picture` width capped at the portrait text width; fixed with `picture.size`).
- 2026-11-01 (29): full re-run, old (0.13.2) vs new (0.14.0) CLI: 43 documents from `styles/build_wordcraft.py` (8 styles x doc, report, résumé, CV; APA and MLA papers; manuscript, screenplay, query, synopsis, stage play; a doc with columns, figure, merged table, footnotes and header; Arabic and Japanese samples; a functional A4 résumé), each saved as `.docx` and `.pdf`: all identical. Live channel not re-checked (the app was not running).
- 2026-11-02 (30): CLI refreshed (0.14.0 → 0.15.0); full re-run old vs new: 43 documents from `styles/build_wordcraft.py` (every `.docx` and the PDF text identical); PDF pixels differ only where a column separator is now drawn and where paragraph left borders moved 1.4 pt further from the text (checked by eye on seven documents). New `proof.packs` listed (empty, network off); install/remove not run.
- 2026-11-03: phase 2 on 0.15.0: 192 smoke-tested ids verified (runs by a second agent, evidence reviewed and sampled), 39 left with reasons; see command-reference.md.
- 2026-11-03: last research pass (engine source): one command found to do nothing in this version, recorded as checked.
- 2026-11-03: printing verified with a raw CUPS test queue (Virtual_PDF).
- 2026-11-03: view.newWindow verified (user screenshots), font.loadSystem checked; 4 left (split, editor, borderPainter, researcher).
- 2026-11-03: review.editor and table.borderPainter verified, view.split and references.researcher checked (source); smoke-tested list complete and removed.
- 2026-11-03: proof.installPack/removePack verified live with the Vietnamese pack (user turned downloading on); README note removed.
- 2026-11-03: live screenshot failures explained (Wayland: no frames for hidden windows; stale "minimized" after restore, fixed by restarting).
- 2026-11-03 (late): 0.15.1: CLI refreshed (old kept as wordcraft-cli.0.15.0); commands +review.language.preferred, proof.packs gains languages; 39 style documents identical old vs new; caret.pageUp/Down now work in Draft/Web/Outline. Runs by a second agent, spot-checked.
- 2026-11-06: CLI refreshed (0.15.2 → 0.16.0); full re-run old vs new: 43 style documents (docx + pdf), 130 outputs; 43 log files differ only in the output path, one PDF page differs by a word wrapping a line earlier; new `select.member` verified headless. Live channel not re-checked.

- 2026-11-11: CLI refreshed (0.17.0 → 0.18.0; skill was last tested on 0.16.0); 43 style documents identical old vs new apart from log paths; 15 new ids (Paragraph Tools, deleteSentenceBack, strictReport, view.*) run with read-backs (DeepSeek, spot-checked).
- 2026-11-12 (CLI 0.18.1): `run --file in.docx --save a.docx --save a.pdf` wrote only the first `--save` (no error); use one `--save` then `convert a.docx a.pdf`. pandoc Markdown → docx → `run --save` gave a clean 6-page report (headings, pipe tables, lists, links) that rendered correctly.
- 2026-11-25: CLI refreshed (0.18.1 → 0.19.1); 43 style documents, 130 outputs old vs new: all cases pass on both; new `fontTable.xml` part, `bCs`/`iCs` flags and a few anti-aliased edge pixels differ. 3 new ids (`layout.fitOnePage`, `view.markdownSource`, `view.markdownSourceText`) and 34 changed ids run headless with read-backs (DeepSeek, behaviour changes re-run and confirmed); see Newer commands.
- 2026-12-04: CLI refreshed (0.19.1 → 0.20.0); 43 style documents old vs new: all pass on both, 42 of 43 PDFs pixel-identical (a picture in a two-column section is now capped at the column width), every docx part gains an `xmlns:w16du` declaration. 5 new ids and 13 changed ids run headless with read-backs (DeepSeek, spot re-runs by Claude); `validate`, repeated `--save`, `file.save copy`, `printPdf compress` checked. The CLI's live bridge (`mcp --connect`) is refused and the control channel now needs a per-connection `auth`: added `tools/wordcraft_live_mcp.py` (stdlib MCP server, 39 live checks on a private display) and rewrote `tools/wcmcp.py` on it. 13 stale claims fixed (bridge, `--save`, `text` with tracked changes, header `page`, counts).
- 2026-12-04 (later): CLI refreshed (0.20.0 → 0.20.1, a Windows-only window fix); `commands --json` and `--help` identical, 43 style documents old vs new byte-identical (docx and PDF). Live MCP server checked against the 0.20.1 app (`list_documents`, `font.missing`, `format.state`, `font.list`). `mcp --connect` still refused.
- 2026-12-07: 0.20.2 checked against 0.20.1 (680 ids: +`view.textSmoothing`, 7 changed); 43 style documents byte-identical; own live server works on the 0.20.2 app; the upstream Launcher route not testable.
- 2026-12-09: 0.21.0 checked against 0.20.2 (685 ids: +5 Set As Default, 9 changed); 43 style documents differ only in the default font (Inter); headless never reads a Normal template; own live server works on the 0.21.0 app (private display). Word 6.0/95 `.doc` import not tested (no fixture).
- 2026-12-23: 0.22.0 checked on the Linux Flatpak, against 0.21.0 (686 ids: +`object.saveEmbedded`, 18 changed). 59 documents (styles, résumé designs, mail merge): same text on 0.21.0, 0.22.0 native and Flatpak; Flatpak renders pixel-identical to native 0.22.0 with the same fonts; differences from 0.21.0 are dash word counts, one keep-with-next break and picture edges. CLI compared case by case (new parser and exit codes). Live: control channel, both own tools, and the built-in `mcp` route to the open window (private display). Runs by three DeepSeek windows, samples re-run by Claude. Corrected an old claim: `insert.closeHeader` leaves the caret at the end of the body.
