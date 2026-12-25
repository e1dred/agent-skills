---
name: genoffice-supplement
description: Use when editing .docx or other Office files with GenOffice (Docs editor, genoffice CLI/MCP) and its own bundled skill leaves a Docs op, unit, page-count difference or document-style rebuild unclear; load next to GenOffice's own skill
---

# GenOffice supplement

> **Updates:** if this folder has a `.installed-from` file (written when it was copied from the repo), run `git ls-remote https://gitlab.com/e1dred/agent-skills.git HEAD` once per session. Take the hash on the output line that ends in exactly `HEAD`; if it differs from the file's, tell the user a newer version exists and offer to update it (see "Updating" in https://gitlab.com/e1dred/agent-skills/-/blob/main/INSTALL.md, which can merge local edits); never update without asking. Compare the hashes after trimming whitespace. No file, a clone or symlink, or no network (empty output or an error from `git ls-remote`): skip silently.

**Scope rule (strict):** this skill holds only things GenOffice's own bundled skills do not provide. It never copies or restates
a GenOffice-provided skill (its generated `genoffice` skill, the ~45 recommended app skills). Read those first; this adds
what running the app showed. Tested on GenOffice 0.15.549 (bundled skill 2.83.2, Linux Flatpak), headless, and the live editor on a hidden display. The op sweeps gave the same results on 0.15.549 as on 0.15.259; what did change on 0.15.549 (one Docs XML change and render differences: picture wrap, slides font, effects, one Sheets render page) is listed under 0.15.549 in `reference/docs-ops.md`, `reference/sheets.md` and `reference/slides.md`.

**Flatpak setup (0.15.549):** call the `genoffice` wrapper (`tools/craft-cli` in the repo, linked as `~/.local/bin/genoffice`; see `tools/README.md`). It adds `--filesystem` only for folders of paths named on the command line, plus what the app's permissions already grant (`~/Documents`, `~/Downloads`, `~/.genoffice`, and any `flatpak override --user` folders; see `flatpak info --show-permissions ai.genoffice.GenOffice`); hidden home folders are shared only as the single named file. Paths inside `--ops` JSON or HTML/Markdown links are not shared: `insert_image` then fails with `image not found or not downloadable: <path>`, and Markdown/HTML images that cannot be reached are dropped silently (`convert x.html --to docx` hangs on one that can: `reference/markdown-html-pdf.md`). Output to an unshared path returns `status: ok` with exit 0 but writes nothing — always check the file exists. `capabilities` reports `fonts: {}`, yet `render` uses fonts from `~/.local/share/fonts` (mounted at `/run/host/user-fonts`). The `genoffice mcp` stdio server started through the wrapper reaches only what those permissions grant; a path argument to `mcp` is rejected, so use CLI calls with absolute paths for other folders. To add folders for every run: `flatpak override --user ai.genoffice.GenOffice --filesystem=<folder>`, then restart the app and the MCP server.

When GenOffice's own skills start to cover something written here, remove it from this skill (last checked 2026-12-24 against 2.83.2: the bundled genoffice skill only renamed whiteboard files to .board; the recommended app skills are unchanged, nothing new covered).

GenOffice has seven editors: Docs, Sheets, Slides, Whiteboard, Markdown, HTML and PDF. The Docs (.docx), Sheets (.xlsx) and Slides (.pptx ops and the page-spec build) are covered, plus Whiteboard traps and the conversions that reach the Markdown, HTML and PDF editors. The live editor (`open`, `selection`, writes to an open file) is covered too.

## Where things are

Read the file that matches the task; each lists the sections it holds. Use `grep -n` on `reference/` to find a command id.

| File in `reference/` | Read it for | Sections |
|---|---|---|
| `docs-ops.md` | Docs ops (`docs apply`), and legacy `.doc` conversion (`convert x.doc --to docx` for HTML or RTF text): sweep results, gaps closed, how far the op list was exercised | Docs-op sweep, 2026-10-27, GenOffice 0.12.117; Docs gaps closed; Coverage of the op lists; New in 0.13.18 and later (0.15.549: `.doc` HTML/RTF) |
| `sheets.md` | Spreadsheet ops (`sheet apply`) | Sheets sweep |
| `slides.md` | Presentation ops (`slides apply`), the 0.14.96 ops (SmartArt editing, hidden ops), the 0.14.559 changes, the `style.json` deck build and `slides prompt` | Slides sweep; New and changed in 0.14.96; Staged deck build on 0.14.96; New in 0.14.559 |
| `whiteboard.md` | `.board` boards (older `.whiteboard` read too; `whiteboard read` / `apply`): grouping, deleting, connector colour | Traps |
| `markdown-html-pdf.md` | Converting and creating Markdown, HTML and PDF with the CLI | Markdown, HTML and PDF through the CLI |
| `live-editor.md` | `open`, `selection` and writing to a file that is open in the GenOffice editor | Live editor: `open`, `selection`, writing to a file that is open |
| `document-styles.md` | Rebuilding the eight document styles in GenOffice, compared with WordCraft and ONLYOFFICE; headless vs app page counts | All eight styles x doc, report, resume and cv against WordCraft; Style rebuild: `modern` doc via GenOffice vs WordCraft vs ONLYOFFICE; All eight styles, doc kind, GenOffice vs WordCraft; Page count: headless `render` vs the app window |

## Traps (each one tripped the sweep)
- **0.15.549 Flatpak exports slide text in Arial.** `convert x.pptx --to pdf` and `render` embed Arial where the deck says Calibri or Georgia, though the sandbox finds both and Docs and Sheets exports keep them. The 0.15.549 AppImage and the 0.15.259 builds do not do this. The .pptx itself is unchanged; check a PDF with `pdffonts` before sending it. The app window's own export was not checked.
- **`add_image placement:"inCell"` needs 0.14.1121.** Older versions accept `placement` without an error and ignore it (the picture floats). The in-cell picture is stored as Excel rich data (no drawing part, cell value `#VALUE!` in the XML); `genoffice render` does not draw it and `sheet read` shows the cell as empty, so check it in the XML or in Excel.
- **`replace_blocks` with `<img src="doc:B.I">` only resolves pictures inline in a block's text.** A ref copied from a standalone image block (`docs read --html` shows those as `[Protected content: Image, kept as is]`) parses, drops the picture and its media part, and reports no warning. `setImageProperties` `pictureIndex` out of range is also a silent no-op (`left unchanged`).
- Things defined or created earlier in a batch are NOT visible to later ops of the same batch for: `define_style` type table then `setTableStyle`; `wrap_content_control` then `unwrap_content_control`. Split into two `apply` calls. (define_style paragraph then applyStyle in one batch works.)
- **0.14.835: `setTableStyle` removes the table's own borders and first-row cell fills** (0.14.559 kept them). A style
  that defines none leaves a bare table: put borders in the style, or set the cells again afterwards, and render.
- `define_style` for a new style needs paragraph or run formatting (or basedOn), and basedOn must already exist. A new document has no table styles to base one on, so a new table style takes a run property and a second `apply` before it can be used.
- `setTableCellFormat` fill does not change text colour: a dark header fill keeps black text. Set white text separately with `setMatchedFont` (it reaches table cells); `setFont` on the table block does not.
- Comment ids are small positional strings ("1", "2").
- Watermark opacity: 0.30 renders faint and leaves body text legible at the default size; lower it only for a large `scale`.
- `define_style` accepts fields it does not know (`paragraph.borders`, `run.letterSpacing`) with no error and writes nothing for them; `setParagraphFormat` rejects unknown fields. Read `styles.xml` back.
- `setFont` clears colour with `color:null`, but `bold:null` is refused ("bold must be a boolean"): send `false`.

## Not yet tested
The user's own unsaved table resize surviving a forced write (`reference/live-editor.md`). Tested since (2026-12-24, 0.15.549): typed-but-unsaved edits surviving a forced write and the next-save warning, and the app-window page count vs headless `render`. Earlier: `setFont` null, `insertField` IF (computes) and PAGEREF (cached "1", stays dirty), `--dry-run`, `--best-effort` (status partial), `setImageProperties` on a floating picture (width scales it; `align`
is ignored), `insert_content` formula (renders).

## Updating this skill
Rules for adding findings, fixing claims and logging: `reference/maintenance.md`.
