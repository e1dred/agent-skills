---
name: wordcraft
description: Use when writing, formatting or converting Word documents (.docx), manuscripts, letters, reports or résumés, when running wordcraft-cli, or when connecting to the WordCraft app (storytold) live on this machine
---

# WordCraft

> **Updates:** if this folder has a `.installed-from` file (written when it was copied from the repo), run `git ls-remote https://gitlab.com/e1dred/agent-skills.git HEAD` once per session. Take the hash on the output line that ends in exactly `HEAD`; if it differs from the file's, tell the user a newer version exists and offer to update it (see "Updating" in https://gitlab.com/e1dred/agent-skills/-/blob/main/INSTALL.md, which can merge local edits); never update without asking. Compare the hashes after trimming whitespace. No file, a clone or symlink, or no network (empty output or an error from `git ls-remote`): skip silently.

**Start of a session:** run `../check-versions.sh` (read-only; app vs CLI versions, ONLYOFFICE flatpak updates; only present in a full clone of the repo, otherwise compare `wordcraft-cli --version` with the app's version in its About box or on its releases page by hand; `--version` on an AppImage can open the app). A CLI older than its app has caused real failures. In a full clone, `../coverage.sh` shows how much of the app this skill names.

Field notes from real tasks, last tested on **WordCraft 0.22.0** (Linux Flatpak, `ai.storyteller.wordcraft`). If `wordcraft-cli --version`
reports something newer, treat anything in this skill as "probably still true" and re-check it before relying on it.

> Not re-checked: on 0.22.0 the changed and new commands, the CLI, the style and résumé builders and the live routes were run on the Flatpak;
> the older command-by-command notes in `reference/` come from earlier versions on the AppImage.

## Updating this skill
Rules for adding findings, fixing claims and logging: `reference/maintenance.md`.

## Official docs (read these first; this guide adds what they lack)

Repo: https://github.com/storytold/wordcraft
- `docs/mcp.md` — **the property reference**: full CharProps / ParaProps tables, Border and color formats,
  tool arguments, file confinement. Raw: https://raw.githubusercontent.com/storytold/wordcraft/main/docs/mcp.md
- `docs/control-protocol.md` — control port, key file, methods (`engine.execute`, `ui.*`, `file.*`).
- Live command list: `engine.commands {"search":…}` / `wordcraft-cli commands --json`; MCP resources
  `wordcraft://commands` and `wordcraft://document`.
Not covered there (as of 2026-10): `styles.create` side effect, `list.define`, bold-off-overrides-style,
recipes. Those live in `reference/`.

Unverified hints from the docs: CharProps has a `link` field (URL or `#bookmark`) — a possible alternative to
`select.text` + `insert.link`; colors also accept `[r,g,b]` or `"Auto"`; `num` 0 removes numbering a style gives.

## Setup

- **CLI from the AppImage:** `wordcraft.appimage --appimage-extract` → copy `squashfs-root/usr/bin/wordcraft-cli`
  somewhere stable (it is self-contained). Check with `wordcraft-cli --version`.
- **Flatpak:** link the repo wrapper once as `wordcraft-cli`: `mkdir -p ~/.local/bin && ln -s <repo>/tools/craft-cli ~/.local/bin/wordcraft-cli`. Each run shares only the folders of files named on its command line, for that run; paths written only inside a script or JSON file are not shared. The Flatpak's own permissions already reach `~/Documents` and `~/Pictures`, and also allow `talk org.freedesktop.Flatpak`, so do not treat it as a tight sandbox. A skill copied alone has no repo `tools/` folder: use `flatpak run --command=wordcraft-cli --filesystem=<folder> ai.storyteller.wordcraft …` instead, one `--filesystem` per folder it needs. Details: `<repo>/tools/README.md`.
- **Live editing needs the control server:** start the app with `--control PORT` (or `WORDCRAFT_CONTROL_PORT`).
  Launching from the desktop menu does NOT enable it — add `--control PORT` to the launcher's `Exec=` line
  (app updates may reset the launcher) for the AppImage; with the Flatpak, start it from a shell with
  `flatpak run ai.storyteller.wordcraft --control PORT` (tested there 2026-12-21: edit, read back, save, screenshot).
  Only one window can own the port; a second instance gets none.
- **Key:** the app writes a key to `<settings>/control-key.<instance>` (e.g. `~/.config/wordcraft/control-key.local-PORT`
  on Linux AppImage builds; the Flatpak writes `~/.var/app/ai.storyteller.wordcraft/config/wordcraft/control-key.<Flatpak
  instance id>`, not the port; this skill's tools find the newest one themselves). Since 0.20.0 every connection must start with `{"method":"auth","params":{"token":KEY}}`;
  anything else gets `authentication required` and the connection is closed (idle connections close after 30 s).
- **The CLI's own bridge (0.22.0, no Launcher needed):** the user turns on File › Options › Agents › **Let AI agents use this
  window** (with Allow Agent Control). `wordcraft-cli mcp` then drives that window when **both** roots are its agent folder
  (default `~/Documents/ArtCraft/Agents/WordCraft`); it reads and writes files only there. Other roots give a headless session.
  Flatpak: `claude mcp add wordcraft -- flatpak run --command=wordcraft-cli ai.storyteller.wordcraft mcp --automation-read-root
  "$HOME/Documents/ArtCraft/Agents/WordCraft" --automation-write-root "$HOME/Documents/ArtCraft/Agents/WordCraft"`.
  A window started with `--control` does not serve this link. `--connect HOST:PORT` is deprecated and ignored. Leave that consent
  switch to the user: never click it from an agent. This skill's own server (next) also works, and is not limited to one folder.
- **MCP, live:** `claude mcp add wordcraft -e WORDCRAFT_PORT=PORT -- python3 -I <skill>/tools/wordcraft_live_mcp.py`
  (Python standard library only; speaks the control protocol, re-reads the key on every connection, does not resend an
  edit whose reply was lost). The CLI's server has the same tools plus `agent_folders`
  and file confinement; this one adds `screenshot`, `click`, `key`, `ui_inspect`.
- **MCP, headless:** `claude mcp add wordcraft-files -- wordcraft-cli mcp --automation-read-root DIR --automation-write-root DIR`
  (0.20.0 requires both roots; the same folder may be both).
- **No MCP tools in the session?** `python3 tools/wcmcp.py` calls the same live tools from the shell:
  `WORDCRAFT_PORT=PORT python3 -I tools/wcmcp.py '[["get_text",{}],["ui_inspect",{}]]'` (set `LIM=` for longer output).
  Tools: list_commands, execute, batch, insert_table, new_document, open_document, save_document, type_text, select_text,
  get_text, inspect_document, render_page, list_documents, parity, screenshot, click, key, ui_inspect (`full:true` for all).

## Where things are

Read the file that matches the task; each lists the sections it holds. Use `grep -n` on `reference/` to find a command id.

| File in `reference/` | Read it for | Sections |
|---|---|---|
| `live-editing.md` | Live editing through the control server and the skill's live MCP server: connecting, typing, selecting, screenshots, what not to do to the user's open document | Live mode, verified |
| `existing-documents.md` | Opening, comparing, templating and reformatting documents that already exist (résumés, review comments, template files) | Opening real résumés; Document comparison; Templates; Reformatting a real document with review comments |
| `mail-merge-citations.md` | Mail merge, citations, bibliography and cross-references | Mail merge; Citations, bibliography, cross-references |
| `sections-headers-tables.md` | Headers and footers per section, section breaks and orientation, designed table layouts, tables in depth, outline view, pictures and shapes | Headers and footers per section; Tables in depth, outline view, building blocks, pictures and shapes; Sections; Table layouts for designed pages |
| `formatting-and-editing.md` | Paragraph, character and style formatting, lists, TOC and index, tracked changes, accessibility checker, ink, content controls | Accessibility checker; Paragraph formatting, lists and editing commands; Next-tier workflows; Styles management, index and TOC, equations, tracked changes in depth; Character effects, paragraph helpers, find, content controls, files and labels; Ink |
| `document-formats.md` | Ready-made document styles and formats built with the builders in ../styles: eight styles, manuscript, screenplay, stage play, policy manual, whole novel | Document styles; Manuscript format for publishers; Screenplay format; Policy manual with a TOC, callouts, matrix and tracked-change log; A whole public-domain novel as a manuscript; A verse play from an ebook HTML |
| `command-reference.md` | Property names and the verified command list, plus the sweep of every remaining command id; look up exact parameters here | 0.22.0 changes; 0.21.0 changes; 0.20.2 changes; Newer commands; Property names; Commands; Sweep of every remaining command id on a blank document; Verified in detail, WordCraft phase 2; Verified in detail, WordCraft phase 2, second pass; Verified in detail, WordCraft phase 2, third pass; Verified in detail, WordCraft table of authorities update; Verified in detail, WordCraft phase 2, fourth pass; Checked, no effect in this version; Verified in detail, WordCraft printing; Verified in detail, WordCraft windows and fonts; Verified in detail, the last four WordCraft ids |
| `command-catalogue.md` | The status of every id in one place (686 ids as of 0.22.0, by family): verified, verified with a limit, documented, skipped or broken, and where the skill records it | — |
| `log.md` | Dated log of what was tested when | Log |

## Choosing live vs headless

- **Live** (user watches): `tools/wordcraft_live_mcp.py` as the MCP server, or `python3 tools/wcmcp.py`. Check `ui_inspect` first: `title`, `dirty`.
  Never replace or close a document with unsaved changes (`file.close` without `save` or `force` refuses; keep it that way).
- **Headless** (build, then show): `wordcraft-cli run --script s.json` → `render` pages → look → fix.
  Safer for big rebuilds; open the result for the user afterwards (launch the app with the file).
- Editing a file that is open in a window: edit the file on disk, then tell the user to close the window
  WITHOUT saving and reopen — saving from the old window would overwrite the change.

## CLI essentials (verified)

> Not re-checked: `batch` and the other converters.

```
wordcraft-cli run --template blank --script s.json            # {"template","commands":[...],"save":["a.docx","a.pdf"]}
wordcraft-cli run --file in.docx --cmd 'id={json}' ... --save out.docx [--print]   # --print shows each result
wordcraft-cli inspect f.docx      # JSON: blocks (style, text, props, runs), sections, properties
wordcraft-cli info f.docx         # pages, words, paragraphs, properties
wordcraft-cli text f.docx [--include-stories]   # 0.22.0+: keeps footnote/endnote marks and text; --include-stories adds headers, footers, comments with [header 2]-style labels
wordcraft-cli render f.docx out.png --page N --scale S
wordcraft-cli convert in.docx out.pdf
wordcraft-cli commands [--json]   # 686 commands (0.22.0); --json gives each command's params string
wordcraft-cli validate f.docx [--json]   # structural check; exit 0 pass, 1 fail/incomplete/unreadable, 2 usage error (0.22.0)
```
Script commands are `{"command": id, "params": {...}}` or a bare id string. Relative paths in the script's
`save` list resolve against the script's folder, but paths inside command params resolve against the working
folder (per docs/mcp.md) — use absolute paths. A failing script command stops the run and nothing is saved.

## Traps (each one cost time)

- **Most unknown keys are silently ignored.** Since 0.21.0 `para.set` and `format.set` refuse an unknown field directly inside
  `props` (``bad parameters: unknown field `spaceAftr` in `props` ``; the run stops, nothing is saved), and `styles.modify`
  refuses them inside `chr`/`para`. Still ignored without an error: keys beside `props` or on other commands, keys nested
  deeper (`props.onPage.x`, a tab item, a border edge), and `format.setDefault`/`para.setDefault` props. Confirm with `inspect`.
  Since 0.22.0 `edit.find` and `edit.replaceAll` refuse an unknown parameter and a wrong type (``unknown parameter `bogus` ``,
  `` `matchCase` must be a boolean``, `` `with` must be a string``) and the run stops, nothing saved; 0.21.0 ignored them.
- **Set As Default (0.21.0) changes the user's other documents.** `format/para/layout/styles.setDefault` and `design.setDefault`
  default to `scope:"new"`, which in the live app writes `Normal.dotx` into WordCraft's settings folder: every new document
  starts from it. Never run it on the user's app unless asked; pass `"scope":"document"` otherwise. `defaults.reset` deletes
  the Normal template (no undo). Headless refuses `new` (`this session has no Normal template …`) and never reads one, so
  scripted builds are not affected by the user's Normal template.
- **The default font is Inter since 0.21.0 (was Aptos).** Set the font explicitly when a document must look as before.
  A DOCX that names no font anywhere (no `rFonts`, no theme fonts) opens in Times New Roman since 0.22.0 (0.21.0 showed Inter).
- **An unknown `--template` name is an error (0.22.0):** `run --template nosuch` exits 2 (``error: invalid value 'nosuch' for '--template <T>': unknown template `nosuch` (blank, sample, letter, resume or report)``) and writes nothing; a script's `"template"` is checked before running (exit 2). 0.21.0 wrote a blank document and exited 0.
- **`styles.create` also applies the new style to the current paragraph.** Reset with `para.style` afterwards.
- **`format.bold {"value":false}` is direct formatting and overrides a style's bold.** For a bold label inside a
  line: `format.bold true` → insert → `format.resetChar` → insert the rest. Never set bold false "to be safe".
- **`text.newParagraph` carries the list over:** the new paragraph keeps the previous one's numbering
  (verified with `inspect`). Set `numbering num 0` on the first paragraph after a list.
- **`insert.header` / `insert.footer` leave the caret in that header/footer** — without `insert.closeHeader`
  the rest of the script's text ends up in the footer, and `inspect` shows an empty body.
- **`references.footnote` leaves the caret in the footnote**, same as headers. `insert.closeHeader` puts the caret
  at the END of the body; after a header/footer added mid-script, place the caret yourself if the next text belongs elsewhere.
- A table inserted inside a column layout takes the caret's column width since 0.22.0 (before, it took the full text width and
  ran past the column). Set widths if you want it wider or narrower.
- **`edit.replaceAll` ignores case by default and does not keep it:** "colour"→"color" also turned "Colour" into
  "color". Use `"matchCase":true` and one call per capitalisation.
- With tracked changes on, `inspect` shows deleted text too ("graygrey"): runs carry `ins`/`del` ids. CLI `text` prints
  only the accepted text ("gray").
- Script failure message names the command index and the bad variant ("unknown variant `exact`, expected one of …"):
  read it, the allowed values are listed. Nothing is saved when a script command fails.
- `inspect` shows a page-number field's cached text ("Page 1 of 1" in a 2-page document); `render` shows the
  real numbers. Check page numbers by rendering, not with `inspect`.
- Different headers per section: SOLVED, see "Headers and footers per section" in `reference/sections-headers-tables.md`. The earlier failures came from the call order. Omit `page` for the caret's section; `page` (0-based) picks the slot a given page shows, e.g. `insert.createFooter {"page":1}` after `layout.differentFirstPage`.
- **A new paragraph inherits the previous paragraph's formatting** (indents, spacing, alignment, line spacing came along: a
  "Spaced" paragraph typed after a hanging-indent one still had the hanging indent). Set every property you care about on each
  paragraph, or call `para.reset` first.
- **AutoCorrect capitalises a one-word paragraph when you press `text.newParagraph`** ("pear" → "Pear"; list items too), while
  multi-word lines were left alone. `tools.autocorrect {"enabled":false}` as the first command keeps your text as typed.
- **`\n` in `text.insert` does not start a paragraph** — "Line A\nLine B" stays one paragraph with a line break.
- `--print` output from `run` shows each command's result; without it failures are easy to miss.
- **Repeated `--save` (0.20.0+):** every `--save` is written in order, after a script's own `save` list. CLIs before 0.20.0
  wrote only the first one, with no error.
- **`file.save {"path":P,"copy":true}` before 0.20.0 was a Save As:** the old CLI ignored `copy`, so the document moved to P
  and later saves went there. 0.20.0 writes a real copy (the document keeps its file); `copy` needs `path` and refuses `password`.
- **`edit.replaceAll` curls typed quotes (0.20.0+)** when AutoFormat's smart quotes are on: `"Example"` → “Example”;
  apostrophes follow the character before them (after a letter ’, after a space ‘). `regex:true`, `special:false`,
  `^034`/`^039` keep them straight.
- **`edit.paste` with a copied table and the caret in a table cell inserts the rows (0.20.0+);** use
  `edit.pasteNestedTable` for a table inside the cell (it keeps its full width and can overflow the cell: set widths).
- **`para.lineSpacing` takes `{"value":N}` (multiple), `{"atLeast":pt}` or `{"exactly":pt}`.** `{"rule":"exact","value":12}`
  is accepted without error and sets 12× line spacing (`rule` is ignored).
- Right tab must sit at the text width: page width − left − right margin (612 − 2×43.2 = 525.6 → use 525).
- **Flatpak and fonts:** a font installed only in `~/.fonts` was not visible to the Flatpak (Times New Roman, Georgia, Courier New,
  Trebuchet MS, Century Gothic on the test machine); fonts in `~/.local/share/fonts` were. `font.missing` lists what gets substituted.
  The builders in `../styles` pick fonts from the host's `fc-list`, so check `font.missing` on their output.

## Verify before reporting

- `info` for page count; `render` each page and look at it (`--scale 1.3`; crop to zoom).
- `pdftotext -layout` on the PDF to check ATS reading order; `pdffonts` for embedded fonts.
- Links: unzip the .docx and check `word/_rels/document.xml.rels` for the targets.

## Recipes

- `recipes/resume_ats.py` — ATS-friendly résumé: Calibri 10.5, 0.6"/0.5" margins, navy Heading 1 with bottom
  rule, job title with right-tab dates, italic employer line, navy bullets, linked email/profile; the invented sample fits 1 page (about 2 with a real career).
  Sample content is fictional; replace the `RESUME` data at the top.
  Usage: `python3 -I recipes/resume_ats.py /abs/out.docx /abs/out.pdf > s.json && wordcraft-cli run --script s.json`.
