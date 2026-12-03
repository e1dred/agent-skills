# PdfCraft reference: newer commands

Part of the pdfcraft skill. The short front page is `../SKILL.md`; the sections below are unchanged from the single-file guide.

## 0.18.1 (first look, 2026-11-04)

First version covered by this skill. `pdfcraft-cli tools` lists **184 tools**; there is no changelog in the
repository root, so this file starts here. Commands verified so far are named in the other reference files;
anything there marked "not run here" has not been checked in this round.

## 0.18.2 (checked 2026-11-04)

`pdfcraft-cli tools` lists **189 tools** (184 before). New: `bookmark_copy`, `bookmark_export`, `bookmark_import`
(verified, see `editing-signing-tools.md`), `model_add`, `model_render` (3D annotations; not run, no .u3d/.prc model).
`doc_optimize`: mono JBIG2 now packs up to 16 images into one shared symbol dictionary (description change only).
Twelve earlier recipes (rotate, extract, combine, split, find, comment, bookmark, form fill, metadata, watermark,
page numbers, reduce) gave identical output on 0.18.1 and 0.18.2 (info, text, render checksums).

## 0.19.0 (checked 2026-11-06)

`pdfcraft-cli tools` lists **195 tools** (189 in 0.18.2): 6 added, none removed, 7 with changed schemas or descriptions.
A scripted round (create a 3-page PDF, add text, save, reopen, rotate, comment, extract, combine, split, optimise,
save, then `info`, `text`, `render`, `check`) gave identical renders, text and qpdf-normalised structure on both
versions; only the random annotation `/NM` and trailer `/ID` differ, and `comment_list` rows now carry
`opacity`, `fill_opacity`, `text_opacity` and `border_shape`.

New tools:
- `ocr_words {"doc":1,"engine":"tesseract","retain_review":true}` → per page `{words:[{text,box,confidence,band,engine,suspect}], mean_confidence, already_on_page}`, plus `review` (a number). On an image-only page bearing one word: `Beta`, confidence 96.8, band `high`, box `[145.4,149.8,46.8,17.3]`.
- `ocr_review_apply {"doc":1,"review":1,"corrections":[{"page":1,"word":1,"text":"Betta"}]}` → `{applied:1,review:1}`; `text_extract` then returned `Betta` (it said `Beta` before). The `review` number comes from `ocr_words retain_review`; without it the tool refuses with "missing argument review".
- `ocr_dictionary {"path":"ocr-dictionary-en.txt","add":["Beta","Gamma"]}` → `{count:2, path, words:["beta","gamma"]}`; read back with the same path and no `add`/`remove`. The file name must match `ocr-dictionary-<language>.txt` or it is refused.
- `comments_copy {"doc":1,"comments":[[1,1]]}` → `{comments:1, xfdf:"<?xml …<annots><text page=\"0\" rect=\"50,722,70,742\" …"}`; `comments_paste {"doc":1,"page":2,"xfdf":…}` put the copy on page 2 (`comment_list` went from 1 comment to 2, one per page).
- `page_enhance_scan {"doc":1}` (ran) → `{images:1, pages_cleaned:[1], not_scanned:[], skipped:[], undo:"Enhance scanned file"}`; the pages are rewritten in place, no render comparison was made.

Changed tools:
- `ocr_recognize` / `ocr_recognize_files` take `engine` (auto|ocrs|tesseract), `strategy`, `force_ocr`, `auto_rotate`, `binarize`, `denoise`, `deskew`, `region`, `output_mode`, `out` and `skip_text_files`. With `engine:"tesseract"` an image-only page gets its text as invisible text (`pages[0].text` "Beta", `words:1`), and `ocr_recognize_files` wrote a searchable copy into the folder (`recognized:1`, `text` then returned "Beta").
- `comment_add` and `comment_edit` take `fill_opacity`, `text_opacity`, `border_shape` (`oval`/`circle` for text boxes) and (add only) `ortho`; `comment_edit` addresses a comment by `page` + `index`, not a `comment` pair. A text box created at fill 0.3 / text 0.5 / oval read back 0.8 / 0.2 / circle after the edit.
- `redact_mark` accepts `pattern:"iban"` (new value beside phone, email, credit-card, ssn, date). On a page with `IBAN DE89370400440532013000`, `text_find "DE89"` found 1 match before and 0 after `redact_apply`.
- `fill_sign_add` takes `border`, `border_color` and `border_shape` for typed text (accepted; `comment_list` does not report the border back, only the FreeText rect).

Worth knowing when driving OCR from a shell:
- The default `engine` is `auto`, which picks **ocrs**, whose model files are absent from a hand-extracted CLI: it **errors** on an image-only page ("the text recognition models are not installed"; corrected 2026-12-02, same on 0.23.1). Pass `engine:"tesseract"` (a system tesseract on PATH) and set `PDFCRAFT_MODELS` only if you really have the ocrs models.
- `ocr_status` now reports one entry per engine with `available` and the reason, plus its search dirs — read it before trusting a recognition result.

## 0.21.0 (checked 2026-11-11, from 0.19.0; 0.20.0 not tested on its own)

`pdfcraft-cli tools` lists **208 tools** (195 in 0.19.0): 13 added, none removed, 48 descriptions or schemas changed. `--help` is unchanged, so diff `tools`, not `--help`. Two recipes (page edit, split) give the same page counts and renders on both CLIs.

### New tools (run with `run --script … --root DIR`, each read back)
- **`text_replace {"doc","find","replace", case_sensitive?, whole_words?}`** — Find and Replace inside the paragraph, keeping its fonts and rewrapping: "Beta sentence" → "Delta sentence" (`{replaced:1}`; `pdfcraft-cli text` confirms).
- `text_prepare {"doc","page"}` makes text inside Form XObjects editable (`{prepared_groups, refused_groups, repaired_fonts}`); `text_paragraphs` went from 0 to 1 paragraph.
- **Print production:** `doc_convert_colours {"doc","to":"gray"|"rgb"|"cmyk", preserve_black?}` (red → gray 76,76,76; no ICC profile, not a separation); `doc_fix_hairlines {"doc", narrower_than?, width?}` (two 0.1 pt strokes widened); `doc_printer_marks {"doc","trim","registration","color_bars","page_info","label","date"}` widens the page 36 pt a side (612×792 → 684×864); `doc_remove_marks {"kind":"printer_marks"}` removes the marks but the page stays enlarged.
- `object_copy {"doc","page","all":true}` / `object_paste {"doc","page"}` copy page objects, also into another open document (`{copied:2}`, `{pasted:2}`).
- `attachment_edit {"doc","name"|"key","description"}`; `comment_popup {"doc","page","index","open":true, rect?}`.
- Form scripts: `form_focus {"doc","field","event":"enter"|"exit"}` runs On Focus/On Blur (or XFA enter/exit) scripts; `js_event {"doc","field","event":"mouse_enter"|"mouse_exit"|"mouse_down"|"mouse_up"|"on_focus"|"on_blur"}` runs that widget action. Both returned `{changed:true}` and the field value the script set.
- `accessibility_layout_table_to_blocks {"doc","object","generation"}` turns a layout-only Table tag into Div/P tags (ids from `accessibility_tags`).
- `printer_papers {"printer":"default"}` lists a printer's paper sizes (empty with no printer driver).

### Changed tools that matter
- Colors: `page_add_text` and `content_update` take `gray` (level) or `cmyk` ([c,m,y,k]) instead of `color`; `content_list` reports them.
- `doc_optimize` gained `discard_external_refs`, `discard_form_actions`, `discard_search_index`, `target_bytes`.
- `doc_print` gained `area`, `cols`, `rows`, `creep` (booklets); `doc_batch` gained `dry_run`.
- `doc_combine` / `doc_create_multiple` accept Office files through an installed LibreOffice.
- `redact_mark` gained `regex` and `validate` (`luhn`, `mod97`, `iban`); `redact_apply` returns `save_as` (`…_Redacted`) and also removes metadata that repeats the removed text.
- `text_extract {format:"html"}`; `text_find {stop_at_limit}`.
- Forms: `form_fields` lists `on_widgets` for radio groups; `form_fill` takes `{"widget": n}`; `form_set_image {field_id}`; `form_set_props` rotation now turns the content inside the same rectangle (it used to swap the rectangle).
- Links: `link_add` / `link_edit {zoom: fit_page|fit_width|…|percentage}`; `link_list` returns `zoom` and `resolved_url`.
- `doc_info` returns `layer_order`, `portfolio`, `unreadable_objects`; `doc_open` accepts `#page=12`-style suffixes.
- `doc_export_office` now draws table borders only where the page draws them.
- `sign_document {run_form_scripts}`, `stamp_custom` text line with `{name}`, `{date}`, `{time}`, `object_move {all}`, `model_render {orbit}`, `js_run {answers, field_id}`, `image_edit {action:"ungroup"}`.

## 0.22.0 (checked 2026-11-23, from 0.21.1)
`pdfcraft-cli tools` lists **216 tools** (208 in 0.21.1): 8 added, none removed, 5 changed. `--help` is unchanged. Every new tool and every change was run on test PDFs with read-backs, on both CLIs where the tool exists. No PdfCraft tool can make a page template, a page-open action or a JavaScript link, so those test files were hand-built (small Python writer + qpdf). Runs by a DeepSeek session; template listing and spawning re-checked here.

### New tools
- **`doc_rename {"doc","name"}`** renames the file on disk and keeps it open (extension added if left out). Refuses unsaved documents, a taken name and invalid names (`CON`, `a:b`).
- **Page templates:** `page_templates {"doc"}` → `{templates:[{name, hidden}]}`; `page_template_spawn {"doc","name", at?, rename?}` inserts a copy (after the last page by default; 1 → 2 pages), and with `rename` (default true) its fields become `P<n>.<template>.<field>`, while `rename:false` shares the template's fields and values; `page_template_set_hidden {"doc","name","hidden"}`: false appends the template page, true turns it back into a template (3 → 4 → 3 pages).
- **Document JavaScript:** `js_page {"doc","page"}` runs the page's open actions (returns `alerts`, `console`, `requests`, `errors`, `clock_ms`); `js_advance {"doc","ms"}` moves the script clock and fires due `app.setTimeOut` timers; `link_run_javascript {"doc","page","index", answers?}` runs a link's script, with `answers` replying to `app.response` in order.
- **`print_color_profiles {}`** → `{count, profiles:[{name, path, color_space}]}`. It found none on this machine (only display profiles are installed), so only the shape is verified.

### Changed tools
- **`doc_print`** takes `color_management: printer|app`, `color_profile`, `rendering_intent` (`perceptual|relative|saturation|absolute`) and `black_point_compensation`. Tested only as print-to-file: with `app` and an sRGB profile the pages become RGB images (no extractable text). The profile path must be inside `--root`; a bare profile name is not looked up.
- **`doc_audit_redactions`** also flags a white box over dark text (new kind `hidden-under-white`), thick strokes painted in the page content and opaque black highlights (0.21.1 found 1 of the 3 test cases, 0.22.0 all 3). Ink and freehand-highlight comments over text are still not flagged.
- **`doc_import_data`** returns `import_repairs` listing values the form refused; a file whose every value is refused now fails ("the form refused every value…"), where 0.21.1 reported success with 0 fields filled. Unknown field names are skipped silently.
- **`text_edit`** takes `paragraph_spacing` (points between paragraphs of the new text; old CLI rejects it). Trap: lines added to a paragraph do not push the following paragraphs down, so longer text can overlap them.
- `page_set_box`: the description now says margins are in the page's own units (not points on a `/UserUnit` page); output was identical on both CLIs, so it's a documentation fix.

## 0.23.0 (checked 2026-11-30, from 0.22.0)
`pdfcraft-cli tools` lists **217 tools** (216 in 0.22.0): 1 added, none removed, 6 changed. Run by a DeepSeek session (Ollama route) with old-vs-new comparisons; `bookmark_suggest` re-run here.

### New tool
- **`bookmark_suggest {"doc"}`** proposes an outline without changing the document. On a plain PDF it reads the page layout (`source:"layout"`: headings found by font size, H1 → H2 nesting, captions such as "Figure 3" left out); after `accessibility_autotag_apply` it uses the tags (`source:"structure"`). Returns `bookmarks` (nested, with `page` and `view`), `pages_read`, `truncated`. Apply it with `bookmark_import {"replace":true}` (`unmapped:[]` in the test).

### Changed tools
- **`doc_open`** and **`form_fill`** return `warnings` for form scripts that fail: a document script with a syntax error warns on open, and a form whose validate/calculate scripts throw warns on fill (the old CLI reported nothing). Field scripts and `js_enabled(false)` did not warn; the "scripts turned off" wording could not be reproduced.
- **`doc_print`** takes `marks` as a **list** (`["trim","registration"]`; a single string is refused) from `all|trim|bleed|registration|color_bars|page_info` and `marks_weight`; the old CLI refuses (`unknown argument "marks"`). Looked at a rendered page: trim marks, registration targets, colour bar and page info line are drawn.
- **`accessibility_autotag_apply`** now marks repeated running headers and footers as artefacts and returns `running_count` and `running_text` (37 tags with 3 headers removed, old: 40 tags). The old CLI already tagged H1/H2. Heuristic: a first body line that repeats across pages with only a page number changed can be marked as a Header (false positive seen with a CSS fixed footer).
- `accessibility_set_alt` and `accessibility_mark_tag_artifact`: same results on both CLIs; only the rejection wording changed. Trap: `accessibility_figures`/`set_alt` use the object number as `figure`, not a 1-based index.
- Regression on both CLIs: `info`, `text`, `render` (byte-identical PNG), `edit`, `combine`, `extract`, `split`, `check`, `audit`, `batch` all identical.


## 0.23.1 (checked 2026-12-01, from 0.23.0)
`pdfcraft-cli tools` is unchanged: **217 tools, no tool added, removed or changed** (the JSON, including every schema and description, is identical to 0.23.0). The release (viewing, Windows installer, editing, preferences) shows up in the live app, not in the CLI. A DeepSeek session ran all 217 tools plus every CLI form documented here on both CLIs (515 checks, no difference after removing random ids, timestamps, certificate serials and 1–3 byte size jitter: 49 saved PDFs equal in qpdf structure, text and rendered pixels); I re-checked the render size, `ocr_status` and the Bengali image by hand.
- **Same on both:** signature and initials added with `fill_sign_add` on pages rotated 90/180/270 stay upright in displayed coordinates and keep their 2.5:1 proportion (80×32 and 60×24 pt); text edits to original paragraphs persist through save and reopen; axial and radial shading patterns render identically at 72 and 150 dpi. The fixes for rotated signatures and clicked-away edits are in the GUI path, which the CLI does not reach.
- **`page_add_text` takes only the standard fonts** (helvetica, times, courier) and refuses Bengali (U+09AA). Document and loaded fonts work through `text_edit` with `font_resource` (`text_font_import` first). A loaded static Noto Sans Bengali embeds as `PCFull0` and the text round-trips exactly, but **the glyph run is drawn unshaped** (i-matra after প, visible viramas, no conjuncts; poppler draws the same file the same way) in 0.23.0 and 0.23.1. The release says Bengali keeps joined forms "with a suitable font": not reproduced headless, and the live Add Text could not use the system Noto Sans Bengali (variable font).
- The installed Noto Sans Bengali is a **variable** TTF and is refused ("select a static instance"); make one with fontTools `instancer` and copy it inside `--root` (`text_font_files` cannot scan outside it).
- Page size trap fixed in the notes: A4 at 50 dpi renders **414×585**, not 414×586 (585×414 after a 90° rotation).
- `ocr_status` on this machine lists tesseract 5.5.5 (from Homebrew) as available and only the ocrs models as missing: pass `engine:"tesseract"`.
- `pdfa_convert` on a document with unembedded Helvetica declares PDF/A-2b but returns `compliant:false` (same on both): read `issues`.
- Live app: 22 new UI commands, `drag` removed, `--control` now takes a port, `screenshot` timeouts: see `live-app.md`, "0.23.1 changes".

## 0.23.2 (checked 2026-12-02, from 0.23.1)
`pdfcraft-cli tools` and `--help` are unchanged (217 tools, identical JSON). A DeepSeek session ran all 217 tools on both CLIs (532 checks); the only behavior change is in `page_add_text`. I re-checked it and the command ids by hand.
- **`page_add_text` takes Greek and Cyrillic** (`Καλημέρα κόσμε`, `Привет, мир`) and embeds the bundled **Inter** as a Type 3 font; `text` reads them back exactly. 0.23.1 refused them ("the standard fonts can't draw \"Κ\" (U+039A); only Western European characters can be added as text for now"). Bengali is still refused.
- `command_list` has 237 ids (was 234): `optimize.audit`, `view.full_screen_with_menu_bar`, `view.rulers`.
- Form-field focus, stamp placement and Czech Type 0 glyph fixes are GUI-path fixes: headless stamp rects and form values were identical on both CLIs, and a hand-built unembedded Czech Type 0 font rendered the same on both.
- Live app: 3 new UI ids, `key` modifiers as an object: see `live-app.md`, "0.23.2 changes".
- Corrected the same day (already true on 0.23.1): `ocr_status` and `text_word_count` shapes, OCR `auto` erroring, `bookmark_from_text_styles` levels, `doc_set_info` lower-case keys, `text_script` letters, `doc_print marks` list.
