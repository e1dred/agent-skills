# agent-skills

[Agent Skills](https://agentskills.io) that help AI agents such as Claude Code drive desktop apps well.
Each one holds working notes collected from real tasks: how to connect for live editing, exact command and
parameter formats, traps that cost time, how to verify results, and ready-to-run recipes. Only things
confirmed on the latest tested app version go in; each skill names that one version, not a history.

> **Note for AI assistants:** to install a skill from this repo, read [`INSTALL.md`](INSTALL.md) first.

Unofficial: not affiliated with any of the app projects.

**Craft apps** (the [storytold](https://github.com/storytold) editors):

| Skill | App | Last tested on | Commands documented (measured) | Everyday tasks covered (checklist) |
|---|---|---|---|---|
| [`wordcraft/`](wordcraft/) | [WordCraft](https://github.com/storytold/wordcraft) word processor: live and headless editing, tables, lists, headers/footers per section, mail merge, citations, templates, comparison, accessibility | 0.22.0, Linux Flatpak | 686 of 686 | 25 of 25 (100%) |
| [`gridcraft/`](gridcraft/) | [GridCraft](https://github.com/storytold/gridcraft) spreadsheet: headless CLI, live control channel, formulas, pivots, formatting, charts, .xlsx build/check/export | 0.20.0, Linux AppImage | 391 of 391 | 26 of 26 (100%) |
| [`deckcraft/`](deckcraft/) | [DeckCraft](https://github.com/storytold/deckcraft) presentations: headless CLI, live control channel, SmartArt, animations, layouts, .deckcraft/.pptx/PDF export | 0.20.0, Linux AppImage | 331 of 331 | 30 of 30 (100%) |
| [`photocraft/`](photocraft/) | [PhotoCraft](https://github.com/storytold/photocraft) image editor: headless CLI, live bridge, adjustments, retouching, layers, masks, selections, batch | 0.24.6, Linux AppImage | 1040 of 1040 | 34 of 34 (100%) |
| [`cadcraft/`](cadcraft/) | [CadCraft](https://github.com/storytold/cadcraft) 2D drafting (AutoCAD-style, DXF/DWG): headless CLI, layers and linetypes, dimensions, hatch, blocks and attributes, layouts and PDF plotting, editing, tables, drawing schematics from primitives, live MCP bridge, checking a drawing's connections from the DXF | 0.22.1, Linux AppImage; also tested on AutoCAD-made drawings and in the live window | 495 of 495 | 33 of 33 (100%) |
| [`pdfcraft/`](pdfcraft/) | [PdfCraft](https://github.com/storytold/pdfcraft) PDF editor: headless CLI and scripted tools, pages (insert, rotate, delete, extract, split, combine, labels, boxes, transitions), text, comments and bookmarks, forms, protection, redaction, compare, links, measurement, Bates, metadata, PDF/A, checks, digital signing, accessibility tags, content and text editing; live control (235 UI commands) on a hidden display | 0.23.2, Linux AppImage; headless and live | 217 of 217 (tools, not command ids) | 30 of 30 (100%) |
| [`filmcraft/`](filmcraft/) | [FilmCraft](https://github.com/storytold/filmcraft) video editor: projects, importing media, sequences, cutting and trimming, titles and graphics, transitions, effects and keyframes, the audio mixer, captions and SRT, markers, MP4/GIF export, the export queue, interchange exports, frame stills, probing, multicam, source monitor, preferences and shortcuts; live control over the MCP bridge on a hidden display | 0.21.1, Linux AppImage; headless and live | 748 of 748 | 30 of 30 (100%) |
| [`lightcraft/`](lightcraft/) | [LightCraft](https://github.com/storytold/lightcraft) photo library and raw developer: headless CLI, library and import, develop sliders, curves, masks, crop and geometry, spot removal and red eye, keywords, ratings, labels, albums, smart albums, stacks and versions, presets, HDR and panorama merges, export (JPEG, PNG, TIFF, WebP, PSD, JPEG XL, AVIF), contact sheets, print layouts to PDF, slideshows; AI models (denoise, faces, object masks) not installed here | 0.23.0, Linux AppImage; headless, and the open app on a hidden display | 434 of 434 | 36 of 36 (100%) |
| [`vectorcraft/`](vectorcraft/) | [VectorCraft](https://github.com/storytold/vectorcraft) vector illustration: headless CLI and MCP, shapes and paths, Pathfinder, Shape Builder, Shaper, Live Paint, brushes, type (point/area/path/threaded) with character and paragraph styles, fills/strokes/swatches/gradients/patterns, appearance stack and live effects, transparency and opacity masks, graphic styles, layers and artboards, symbols, variables and datasets, transform/align, import and export in 24 writable formats (SVG, PDF, AI, EPS, DXF, EMF/WMF, PSD, raster) plus SVGZ/PNG/JPG/GIF/WebP/TIFF/BMP/TGA, templates and print | 0.27.0, Linux Flatpak; headless and live | 1740 of 1740 | 34 of 34 (100%) |
| [`designcraft/`](designcraft/) | [DesignCraft](https://github.com/storytold/designcraft) page layout (InDesign-like): headless CLI and scripts, live control channel and MCP, parent pages and page numbers, threaded text, paragraph/character/table/cell styles, tables and forms, CMYK/spot swatches, data merge, TOC/index/books, PDF/X-4/X-1a/PDF/A-2b with bleed and marks plus PDF/X validation, IDML round trip, EPUB, PPTX, HTML | 0.23.0, Linux AppImage | 612 of 612 | 15 of 15 (100%) |
| [`soundcraft/`](soundcraft/) | [SoundCraft](https://github.com/storytold/soundcraft) multitrack audio and MIDI (Pro Tools-style DAW): headless CLI and scripts, live control channel and MCP, import, editing and crossfades, mixing with buses, sends and built-in plugins, automation, markers, tempo, MIDI notes, bounce and stems with LUFS read-back, MIDI/MusicXML/score export, file conversion | 0.21.0, Linux AppImage | 485 of 485 | 18 of 18 (100%) |
| [`effectcraft/`](effectcraft/) | [EffectCraft](https://github.com/storytold/effectcraft) motion graphics and compositing (After Effects-style): headless CLI and scripts, MCP, compositions, layers, masks, shapes, text, keyframes and expressions, 308 effects, 3D cameras, tracking and roto, Essential Graphics, JSX scripting, rendering to video and image sequences | 0.27.0, Linux Flatpak; headless and live | 770 of 770 | 55 of 55 (100%) |

**Craft apps as Flatpaks:** the same versions also come as Flatpaks (`ai.storyteller.<app>`). The basics of each CLI (create, export, read back) were checked on them on 2026-12-21, and all apps were driven in an open window; the rest of the notes were tested on the AppImages, except where a row says Flatpak (WordCraft 0.22.0 was tested on the Flatpak). [`tools/`](tools/README.md) has a small wrapper that gives a Flatpak's CLI its usual name and access to the files you name.

**ONLYOFFICE and GenOffice** (not Craft apps):

| Skill | App | Last tested on | Commands documented (measured) | Everyday tasks covered (checklist) |
|---|---|---|---|---|
| [`onlyoffice/`](onlyoffice/) | [ONLYOFFICE Desktop Editors](https://www.onlyoffice.com/desktop.aspx) through its AI-tools MCP server: documents, spreadsheets, slides (incl. designed decks), PDFs, forms, live editing | 10.0.0, Linux flatpak | 93 of 93 | 34 of 34 (100%) |
| [`genoffice-supplement/`](genoffice-supplement/) | [GenOffice](https://github.com/genspark-ai/genoffice) (`genoffice` CLI and MCP). **Supplementary only:** what GenOffice's own skills do not cover (none of them are copied here): the Docs, Sheets and Slides ops, their traps and units, and the document styles rebuilt in GenOffice | 0.14.1121, Linux AppImage; headless (live editor last checked on 0.12.117) | 148 of 167 ops from `genoffice guide` named (all 167 run and checked except `moveSection`; the full op list is left to GenOffice's own guide; `slides apply` also accepts 37 ops the guide does not list) | 47 of 50 (94%) across Docs, Sheets and Slides plus convert, merge and render (the other three use ops named only in GenOffice's guide) |

Where part of a section was not re-run on the version a skill names, a `> Not re-checked:` line says what, so treat those parts as tested on an earlier version only. What changed and when: [CHANGELOG.md](CHANGELOG.md).

*Commands documented* (`./coverage.sh`) is how many of the app's command ids the skill names (ONLYOFFICE: MCP tools; GenOffice: documented ops; CadCraft ids count only where written as commands, since many are plain words). For the Craft apps the ids were also run and their effect checked, apart from a few skipped on purpose and named in the skill; commands found to do nothing in the tested version are recorded as such in the skill ([`smoke-tested/`](smoke-tested/) explains how). *Everyday tasks covered* (`./everyday.sh`) counts the ordinary tasks in [`everyday/`](everyday/) whose commands all exist and are named in the skill; the lists cover the basics only. For ONLYOFFICE the unit is its MCP tools; each document type also has a macro tool that reaches the whole Document Builder API (in 10.0: about 1,370 methods for documents, 1,430 for spreadsheets, 490 for presentations and 600 for PDF), of which the skill documents only a small part (about 5% of the method names).

More skills are added as the apps get used.

## Install with your AI assistant

You don't need to keep a clone. Ask your assistant (Claude Code, OpenCode, Codex or similar) something like:

> Install the `wordcraft` skill from https://gitlab.com/e1dred/agent-skills into your skills directory.

It knows where it keeps skills; [`INSTALL.md`](INSTALL.md) covers what is specific to this repo (which folders are skills, setup beyond the files, how to fetch). Skills are instructions your assistant will follow, so skim a skill before trusting it, as with any code you install.

## History

`wordcraft/` and `onlyoffice/` were first published as separate repos (`e1dred/wordcraft-skill`,
`e1dred/onlyoffice-skill`) and were merged here with their history.

## Credits

The PhotoCraft, GridCraft and DeckCraft skills used [artcraft-skills](https://github.com/midasmatterhorn/artcraft-skills) (MIT, written against macOS)
as background reading about what the app can do; nothing was copied, and everything in this repo was run and checked on
Linux. Thanks to its author.

## Document styles

[`styles/`](styles/) has eight looks (traditional, elegant, clean, professional, academic, modern, stylish, creative), each as a document, an ATS-friendly résumé, a European-style CV and (academic) an APA/MLA paper, on US Letter or A4, with tables, headers/footers, columns and optional photo,
built identically in WordCraft and ONLYOFFICE from one spec, with font fallbacks that match what is installed. See the [gallery](styles/README.md).

### How versions were compared

When an app updated, the previous CLI was kept (`<app>-cli.<version>`) and the skills' own example scripts were run on both CLIs; the outputs (command results, `info`, sheet and
text contents, `.pptx` info, rendered pixels) were normalized for timestamps and paths and diffed. A skill's version label moves to the new version only after this re-run;
whatever could not be re-run is listed in a `> Not re-checked:` line. Live control channels need the app running and were re-tested only where the skill says so.

## Keeping up with app updates

AppImages update themselves, but a separately installed `<app>-cli` does not, and a CLI older than its app has caused
real failures (live-bridge timeouts). Craft Flatpaks update as one package, CLI included. Run `./check-versions.sh` at the start
of a session: it lists app vs CLI versions for AppImages in `$AIMG` and for installed Craft Flatpaks, flags mismatches, reports
pending Flatpak updates (ONLYOFFICE too), and says when neither an AppImage nor the Flatpak is installed. It only reads; for an
AppImage CLI, refresh it by re-extracting it from the AppImage.
After updating a CLI, run `./coverage.sh` and refresh the *Commands documented* column.

## Contributing

Corrections and new verified notes are welcome. Please only add what you have confirmed on a named app
version, and keep personal data out of examples.

## License

MIT — see `LICENSE`.
