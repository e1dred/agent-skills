# Log

## 2026-11-04 — LightCraft 0.18.1, first headless round

- Environment: `lightcraft-cli` 0.18.1 AppImage, Linux; isolated HOME under the work folder; headless only
  (`run --demo`, `run --library`, `render`, `merge`, `synth-merge`).
- Tested all 376 ids of `ids.txt` plus the 7 ids `commands` has that ids.txt lacks (beforeAfter.*, pointColor.*).
  Result: 158 verified (same field read before/after), 11 read-ok, 168 ran (accepted, no read-back field),
  35 refused, 4 skipped (model/dataset downloads forbidden). Per-id evidence in `results.jsonl`.
- All 122 develop controls set through `develop.set` and read back from `develop.controls`
  (`develop-controls.tsv`).
- Exports verified by file: jpeg/png/tiff/webp/psd/jxl/avif at 800 px; contact sheet PDF (90 KB); print PDF
  (2.6 MB); slideshow PDF (385 KB), JPEG sequence, AV1 MP4 (1.4 MB) with `wait:true`.
- Merges verified with `synth-merge` inputs: panorama → `view-4-Pano.dng` (7.8 MB), HDR →
  `bracket-0-HDR.dng` (3.0 MB); HDR batch merged one set; HDR panorama needs more bracket positions.
- Renders (480×360) used as pixel proof: exposure +1 changed 172,800 px, vignette −50 changed 103,946 px.
- Weak rows after self-review: 11 downgraded (`downgraded.txt`).
- Not tested: UI/control channel, MCP transport, raw files, AI models, Apple Photos export (macOS only).
- 2026-11-06: 0.19.0 checked headless against 0.18.1 (389 ids, +6 control/prefs/recipe/profile ids); demo + library + render round ok on both, renders differ slightly with process 6; new ids and the built-in-denoise change recorded in `newer-commands.md` and `command-catalogue.md`.

- 2026-11-28 (0.21.1 -> 0.22.0): 407 ids (+15: AI Defringe, burst, print template folders, `segment.settings`), 2 labels renamed; 11 pass, 2 odd, 4 untested (needs a defringe model). Details in `newer-commands.md`.

- 2026-12-14 (0.22.0 -> 0.23.0): headless old-vs-new on all 27 added and 24 changed ids, library upgrade, render and
  merge comparison; first live-app test on a hidden display. Sample re-checked by hand. Details in `newer-commands.md`
  and `live-app.md`.

- 2026-12-24 (0.23.0 -> 0.24.0): headless old-vs-new on our synthetic library (53 new ids, 11 new controls,
  main changed ids), v17 library upgrade to v30, per-control and recipe render comparison old vs new, HDR/panorama
  bytes and pixels. Details in `newer-commands.md`; commands 434 -> 487, controls 148 -> 159.
