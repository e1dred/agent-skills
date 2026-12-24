# Log — VectorCraft first full round

## 2026-11-05 — `vectorcraft-cli` 0.21.1

Old-vs-new regression (`~/.local/share/craft-regression/vectorcraft.sh`: shapes, pathfinder,
text, appearance, symbols cases + svg/pdf/ai/eps/dxf conversions) clean on both CLIs; differences
only `document.json` version 1→2, 1e-6 rounding in DXF, `.ai` with Illustrator editing data.
The 7 new ids were run individually; results in `command-catalogue.md`. Not re-run: the other
911 ids beyond the regression cases.

## 2026-11-04 — `vectorcraft-cli` 0.21.0, headless, isolated HOME

Method: one fresh process per id (new document, small object model: two overlapping rectangles,
an ellipse, a closed path, a point text, a second layer; family-specific extras such as a
clip group, a symbol, a gradient paint, a pattern, an envelope). Read-back: `document.inspect`
plus the complete `document.json` before and after, flattened and diffed with volatile fields
(revision, dirty, history, next_id, uid) excluded. Exports were checked by file size and magic
bytes; opens by `document.open` + object count. No window, no `--connect`, no `ui.*`, no
downloads.

Result: **911 ids attempted**, 0 untested. 329 of the 911 ids verified (366 including the 37 format
rows), 53 read-ok, 291 ran (accepted, effect not a readable field), 238 refused with the exact error. Plus 37
extra evidence rows for the format sweep (`document.export` × 19, `document.open` × 18).

### Per-family picture

| family | ids | verified | read-ok | ran | refused |
|---|---|---|---|---|---|
| object | 151 | 86 | 5 | 39 | 21 |
| addon | 59 | 20 | 0 | 18 | 21 |
| select | 53 | 32 | 0 | 15 | 6 |
| document | 35 | 3 | 4 | 23 | 5 |
| path | 34 | 17 | 0 | 9 | 8 |
| text | 33 | 7 | 1 | 12 | 13 |
| edit | 30 | 14 | 0 | 11 | 5 |
| file | 28 | 6 | 4 | 9 | 9 |
| layer | 26 | 14 | 0 | 7 | 5 |
| perspective | 25 | 11 | 2 | 3 | 9 |
| swatch | 23 | 7 | 3 | 7 | 6 |
| symbol | 23 | 9 | 2 | 8 | 4 |
| type | 23 | 16 | 0 | 5 | 2 |
| paint | 22 | 10 | 0 | 5 | 7 |
| view | 19 | 2 | 1 | 14 | 2 |
| brush | 18 | 6 | 4 | 4 | 4 |
| graphicStyle | 18 | 1 | 3 | 5 | 9 |
| transparency | 17 | 8 | 1 | 6 | 2 |
| appearance | 16 | 8 | 0 | 4 | 4 |
| library | 16 | 0 | 2 | 6 | 8 |
| variable | 14 | 2 | 1 | 3 | 8 |
| artboard | 13 | 9 | 0 | 3 | 1 |
| clipboard | 12 | 0 | 1 | 7 | 4 |
| dataset | 12 | 5 | 1 | 1 | 5 |
| links | 11 | 0 | 2 | 5 | 4 |
| charStyle | 10 | 2 | 1 | 2 | 5 |
| shape | 10 | 10 | 0 | 0 | 0 |
| stroke | 10 | 2 | 1 | 1 | 6 |
| paraStyle | 9 | 2 | 1 | 2 | 4 |
| print | 9 | 0 | 1 | 3 | 5 |
| effect | 8 | 3 | 1 | 2 | 2 |
| imageTrace | 8 | 2 | 0 | 2 | 4 |
| livePaint | 8 | 4 | 0 | 2 | 2 |
| plugin | 7 | 0 | 0 | 1 | 6 |
| assets | 6 | 1 | 0 | 2 | 3 |
| color | 6 | 0 | 0 | 4 | 2 |
| flattener | 6 | 0 | 1 | 2 | 3 |
| graph | 6 | 1 | 0 | 5 | 0 |
| guide | 6 | 2 | 0 | 1 | 3 |
| svgInteractivity | 6 | 2 | 1 | 1 | 2 |
| gradient | 5 | 0 | 1 | 2 | 2 |
| help | 5 | 0 | 0 | 5 | 0 |
| pdf | 5 | 0 | 1 | 2 | 2 |
| shaper | 5 | 3 | 0 | 1 | 1 |
| colorTheme | 4 | 0 | 0 | 2 | 2 |
| pattern | 4 | 0 | 0 | 3 | 1 |
| prefs | 4 | 0 | 2 | 1 | 1 |
| recolor | 4 | 0 | 1 | 1 | 2 |
| webExport | 4 | 0 | 1 | 2 | 1 |
| css | 3 | 0 | 0 | 3 | 0 |
| dimension | 3 | 0 | 0 | 0 | 3 |
| importMatches | 3 | 0 | 0 | 3 | 0 |
| attributes | 2 | 0 | 1 | 1 | 0 |
| magicWand | 2 | 0 | 1 | 1 | 0 |
| shapeBuilder | 2 | 1 | 0 | 1 | 0 |
| tool | 2 | 1 | 0 | 1 | 0 |
| action | 1 | 0 | 0 | 0 | 1 |
| command | 1 | 0 | 0 | 1 | 0 |
| eyedropper | 1 | 0 | 0 | 1 | 0 |
| image | 1 | 0 | 0 | 0 | 1 |
| node | 1 | 0 | 0 | 0 | 1 |
| script | 1 | 0 | 0 | 1 | 0 |
| shortcutSet | 1 | 0 | 0 | 0 | 1 |
| slice | 1 | 0 | 1 | 0 | 0 |
| **total** | **911** | **329** | **53** | **291** | **238** |

(Every family; the same table is in `../REPORT.md`.)

### Why the refusals

Three groups, all honest:

1. **Preconditions the harness did not build** (the bulk): clip groups, envelopes, gradient
   meshes, Live Paint groups, repeats, Intertwine groups, Objects-on-Path groups, slices,
   opacity masks, anchor selections, highlighted layer rows. The app reports these as
   "select a clip group", "no anchor points selected", "highlight two or more rows" — the
   command itself is fine and was not disproven.
2. **Environment features**: `file.recovery.*` needs Preferences folders; plugin.* needs
   installed plug-ins; variable libraries need a saved `.vcvars` file; print presets need
   saved presets.
3. **Harness limits**: `document.pdfInfo`/`document.dxfInfo` refused on our own exported
   fixtures even though `document.open` read the same files; `path.close`/`path.join` refused
   because the fixture path was closed; `symbol.update` hit the 32-level nesting guard when an
   instance was selected.

### What to retry in a later round

- Build real preconditions and retest: clip group + `object.clippingMask.editContents`,
  envelope + `object.envelope.*`, mesh + `object.mesh.*`, repeat + `object.repeat.*`,
  intertwine, Objects on Path, slices, text threading (two area texts), anchor selection with
  the Direct Selection tool, `stroke.widthPoint.*` on a variable-width stroke.
- Freeform gradients: `paint.editGradient {kind:"freeform"}` then `paint.freeform.*` — this
  round ran the first but not the follow-up points.
- `graphicStyle.apply/delete/rename` with a real style name (the pass used "Test").
- Print presets and PDF presets: save a preset first, then exercise apply/delete/export/import.

### Version note

0.17.0 → 0.21.0: +100 ids (59 of them `addon.*`), 0 removed, 142 parameter docs changed.
See `newer-commands.md`.
- 2026-11-06: CLI refreshed (0.21.1 → 0.22.0); 15 new ids (addon.shapes tools and configure, fill/stroke swap, contour, select by link status, type on path release, document.move, stroke weight up/down) and 16 changed ids verified headless; regression 29 of 36 outputs identical (document model version 2 → 3, timestamp, +1 byte PDF, +280 byte .ai, +6 byte .eps). Live channel not re-checked.

- 2026-11-11: CLI refreshed (0.23.0 → 0.24.0; skill last tested on 0.22.0); +488 ids (443 desktop-UI only), 134 changed; regression 31/36 identical (CMYK display color, .ai editing data, EPS creator string). Headless ids run by DeepSeek with read-backs, spot-checked; notes in `newer-commands.md`.
- 2026-11-30: CLI refreshed (0.24.1 → 0.25.1); +213 ids (86 live), 2 removed, 472 changed; 685 ids run, 626 pass / 22 odd / 37 untested / 0 fail. Headless by two DeepSeek sessions, live ids on a private hidden display; spot-checked; notes in `newer-commands.md`.
- 2026-12-03: CLI refreshed (0.25.1 → 0.25.2); 0 added, 0 removed, 6 changed (text only), 1641 ids. Regression clean; 187 result lines over 8 tasks (155 pass / 26 odd / 2 fail / 4 untested); new Divide, Live Paint and Shape Builder limits measured old vs new; 9 stale statements fixed. Four DeepSeek sessions, boundaries re-run here; notes in `newer-commands.md`.
- 2026-12-07: CLI refreshed (0.25.2 → 0.25.3); +45 ids, 100 changed, 1686 ids. Headless new and changed ids by two DeepSeek sessions, spot-checked; real DWG writing, WebP color profile and live star shapes confirmed. Live ids and `--connect` checked on a hidden display; the Launcher agents route not testable.
- 2026-12-17: CLI refreshed (0.25.3 → 0.26.0); +33 ids (19 headless, 14 live), 0 removed, 255 changed (115 new params/return fields, 136 behaviour, 4 wording); 1719 ids, 554 `ui: true`. Headless new and changed ids by two DeepSeek sessions, spot-checked: smart connector, registration marks, Repeater, `path.editSegment`, font design (import/export/kerning/PPD), `trimInnerStrokeLobes`, `richBlack`, contour gradients and `guideBox` verified old vs new with PNG read-backs; 0.25.3 silently ignored some unknown keys. Regression clean (SKILL recipe SVG/PDF identical). Live ids and the desktop AI-MCP route not tested.
- 2026-12-23: VectorCraft 0.26.0 → 0.27.0 (native binary and Linux Flatpak `ai.storyteller.vectorcraft`; skill now tested on the Flatpak). 1719 → 1740 ids (21 added: 20 headless, 1 ui; 0 removed; 109 changed; ui 554 → 555). All 21 added and 109 changed ids exercised headless on old native, new native and new Flatpak where possible (89 changed pass, 1 odd, 19 untested incl. 16 live ui ids). Regression (12 scripted drawings, 22 formats): SVG byte-identical, PNG pixels identical, PDF content streams identical across old/new/flatpak; native files grow by the new preview; webp re-encoded (pixels identical). New behaviours: select?:bool on shapes etc., object.path.smooth rewrite, ungroup includeClipGroups/pref, text composer balanced, type.changeCase start/end, repeater geometry commands, font design exports, SVG Source, CMYK halftone angles, save preview on. Flatpak: 34 MCP tools same as native; fonts identical to native. Not re-checked: live ui ids, action.batch datasets, recovery.restore, type.retype.
