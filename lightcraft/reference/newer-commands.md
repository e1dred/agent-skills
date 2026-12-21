# Newer commands / versions

## 0.18.1 (2026-11-04)

First commanded round for this skill; no earlier version was available to diff. What exists in 0.18.1:

- 383 command ids (`lightcraft-cli commands`), 122 develop controls (`lightcraft-cli controls`).
- Subcommands: `run`, `mcp`, `render`, `snapshot`, `merge`, `synth-merge`, `denoise-serve`, `commands`,
  `controls`, `calibrate`.
- Families: activity, album(s), app, beforeAfter, catalog, crop, curve, denoise, develop, edit, export, faces,
  filter, focus, folder, geometry, history, journal, keyword, label, lens, library, mask, merge, metadata,
  photo, pointColor, preset(s), print, profile(s), redeye, segment, slideshow, spot, stack, version.
- Evidence for every id: `results.jsonl`; status per id: `skill/reference/command-catalogue.md`; refusals and
  why: `REPORT.md`.
- Not tested: `snapshot` (drives the UI), the control channel (`--connect`, `ui.*`), MCP transport, raw decoding,
  any model download or AI model (none installed).

## 0.19.0 (checked 2026-11-06)

`lightcraft-cli commands` lists **389 ids** (383 in 0.18.1): 6 added, none removed, 13 with changed parameter docs.
A scripted round (one `--demo` process running catalogue/develop/metadata/filter/album/export; a fresh `--library`
import → edit → rating → filter → export; the single-shot `render`) ran on both versions with every command ok.
`develop.get` now reports `"process": 6` (was 2), `library.info` gained `lowDiskSpace`, and the exported JPEGs differ
slightly (mean 0.35–0.45 of 255 per channel, max 23) — the process-version render change, not a break.

- **`app.hotPixelLimit {"percent"}`** sets the share of photosites Remove Hot Pixels may replace (0.001–100 %, default 0.2 %) → `{percent, default}`; 0.2 → 0.5 read back.
- **`prefs.backgroundPrep {}`** → `{app, library|null, settings, own, building}`: what each mode prepares in the background (culling/library: `previews`, `ahead`, `eyeAhead`, `scope all|marked|onScreen`; develop: `ahead`, `scope`). **`prefs.setBackgroundPrep {"library":true,"settings":{"culling":{"scope":"marked"}}}`** → the same shape; with a library open, scope went all → marked and `own` false → true. In `--demo` mode it refuses "no library is open".
- **`preset.saveRecipe {"name","group","recipe":[{id,value}]}`** saves a batch-edit recipe as a user preset → `{id, name}` (id `user.import-recipes-mini-recipe`). The recipe must name plain develop controls (no white balance, geometry or crop); `library.import` takes the same shape as `recipe` and applies it as each photo is imported (an import with exposure 0.4 / contrast 15 read back exactly that).
- **Camera profiles (`.dcp`):** `profiles.camera {}` → `{profiles:[{id,name,cameraModel,file}]}`; `profile.import` now takes `.dcp` files as well as `.cube`; `profile.deleteImported` accepts `dcp:…` ids and `profile.deleteCamera {"id":"dcp:…"}` removes one. Not verified with a real `.dcp` (none on the test machine): `deleteCamera` refused with "no imported camera profile", and a `.cube` import still imported (`lut:imported-t`), then deleted.
- **Denoise:** `denoise.models.select {"id":null}` → `{model:null}` and `denoise.status` still reports `model {id:"builtin", name:"Built-in"}` — **null now means the built-in BM3D denoiser, not off**. `denoise.status` no longer has a `noModel` state; `denoise.toggle` still refuses a JPEG ("applies to raw photos developed from their sensor data").
- **Process version:** `develop.get` reports `"process": 6`, and `develop.updateProcess` answers "already on the current process (version 6)" for a fresh library. Renders change slightly, so compare pixels with a tolerance rather than by hash across versions.
- **Library and previews:** `library.buildPreviews` takes `force`, `from`, `backward`, `background` and `row` (a build started with `{force:true,from:1,row:true}` → `{total:1, running:true, …}`); `library.previewProgress` gained `skipped`, `shared`, `background`; `library.importPreview` returns `scanLimited` and `skipped {unreadable, unsupported}` (a folder scan of test images: scanned 600, duplicates 55, unsupported 138); `library.smartPreviews` builds the previews of all photos in view only when more than one is selected.
- `metadata.downloadPlaceNames` no longer takes `dataset`; place names always download into the settings folder (not run: a 3 MB network download).

## 0.21.0 (checked 2026-11-11, from 0.19.0; 0.20.0 not tested on its own)

Catalogue 389 → 392 ids (+3), 4 parameter docs changed. Two recipes (demo develop + JPEG export, 3-panel panorama) give byte-identical output on both CLIs.
- **Lens Blur brush:** `lensBlur.brushStroke mode=focus points=[[0.3,0.4],[0.5,0.5],[0.7,0.6]] size=0.1` stores a focus stroke (`develop.get` → `lens_blur.focus_strokes`); `mode=blur` stores `blur_strokes`. `lensBlur.brushReset mode=focus` clears one kind, no `mode` clears both.
- `lensBlur.findSubject` needs the SAM 3 model (3.4 GB, `segment.model.download {"acknowledged": true}`); without it the command is refused with that instruction.
- `mask.adjust` values take `lens_blur`, `lens_blur_boost`, `lens_blur_transition` (numbers) and `lens_blur_off`, `lens_blur_outside` (**booleans**; an integer is refused). 0.19.0 silently ignored them.
- `library.importLightroom` / `library.inspectLightroom` accept a Lightroom catalog backup `.zip` (unpacked to a temporary folder; a zip without a `.lrcat` is refused). No real Lightroom catalog was tried.

## 0.22.0 (checked 2026-11-28, from 0.21.1)

407 ids (392): 15 added, none removed, 2 labels renamed. 11 pass, 2 odd, 4 untested.

- **AI Defringe (9 `aiDefringe.*` ids):** needs a defringe model installed in Settings (not tested; no models were installed or downloaded). `status` → `{runtime, model:null, dir, generation, photo:{state:"off"}}`; `toggle` / `make` refuse with "needs a model" / "no defringe model is installed"; `clear` → `{deleted:0,bytes:0}`; `models.inspect path=…` reads a model file's metadata (a 4-byte fake file got invented metadata back, so do not trust it as validation). Untested: `pump`, `retry`, `models.install`, `models.remove`.
- **`photo.moveToBurst {…}`** needs culling scores first ("has no culling scores yet: run Assisted Culling"); after `photo.analyze` it makes a burst `{burst:1, photos:[1,2], pick:1}`; `burst:null` removes it, `index:0` sets the pick. `photo.inspect` has no burst field: prove it by re-running `photo.analyze` (`group:1, byHand:true`).
- **`print.template.folder.create / rename / delete`, `print.template.move`** verified through `print.template.list`; deleting a folder with templates → `{deleted, moved:n}` (moved to User Templates); "user templates" is refused.
- **`segment.settings {runOn:"cpu"|"auto"}`** → `{runOn}`; writes `~/.config/lightcraft/models/sam3-settings.json` (inside the Flatpak, `~/.var/app/ai.storyteller.lightcraft/config/lightcraft/models/sam3-settings.json`; not checked on the Flatpak).
- **Renamed labels:** `geometry.guides` is "Perspective Guides" (was "Guided Upright Guides"), `geometry.upright` "Perspective Correction" (was "Upright"). Same ids and params (`mode=auto|full|guided|off`), result adds `"note"`; the auto correction numbers differ (old near-identity, new a real skew matrix on the same synthetic photo).
- **Library format v14:** 0.22.0 writes v14, which 0.21.x refuses; upgrading a v13 library leaves `catalog.snap.v13-1` beside it.
- Full ids: `aiDefringe.status` `aiDefringe.toggle` `aiDefringe.make` `aiDefringe.clear` `aiDefringe.models.inspect` (ran); `aiDefringe.pump` `aiDefringe.retry` `aiDefringe.models.install` `aiDefringe.models.remove` (untested, need a model); `print.template.folder.create` `print.template.folder.rename` `print.template.folder.delete` `print.template.move` (ran).

## 0.23.0 (checked 2026-12-14, from 0.22.0)

434 ids (407): 27 added, none removed, 24 with changed parameter text. 148 develop controls (122). The interface was
rebuilt on the shared Craft framework.

- **Library format v17, one way:** 0.22.0 refuses an upgraded library (*"written by a newer version of LightCraft
  (catalog.snap is catalog format v17; this version reads catalog format v14 and older)"*) and changes nothing.
  The upgrade leaves `catalog.snap.v14-16`, a copy of the old catalogue.
- **Rendering:** already-edited photos render byte-identical; new photos use process 19. On the same settings only
  Whites, tone curves and brush masks differed.
- **New ids:** `crop.box` `develop.mixerSwapRB` `develop.mixerNeutralPick` `denoise.photo.info` `denoise.photo.model`
  `lens.profiles` `photo.chooseLensProfile` `photo.setGps` `photo.removeGps` `photo.clearGps` `photo.vectorscope`
  `photo.waveform` `map.cacheInfo` `map.clearCache` `map.filterPhotos` `map.location.add` `map.location.photos`
  `map.location.remove` `map.location.update` `map.locations` `map.providers` `map.savedLocations.create`
  `map.savedLocations.delete` `map.savedLocations.list` `map.setEsriKey` `map.tileSource` `map.trackLog`.
- **Now refused or honoured instead of silently ignored:** unknown keys in `prefs.setBackgroundPrep`, a bad
  `regionFrame`, `crop.straighten from`, the `virtualCopy` rule. Old scripts that "worked" may now differ.
- `profile.import` of the same `.cube` returns `existing:true` instead of adding a duplicate.
- `develop.copy` default groups: `lensBlur` dropped, `channelMixer` and `negative` added.
- `merge --max-megapixels`, `run --script -`, `mcp --when-closed/--headless/--command-tools` are new.
- **Not tested:** a lens database, AI models, `photo.convertToDng` reuse, map tiles with a real Esri key.
