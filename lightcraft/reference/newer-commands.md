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

## 0.24.0 (checked 2026-12-24, from 0.23.0; Flatpak vs AppImage)

487 ids (434): 53 added, none removed, 486 of the 487 parameter texts
gain the optional `interaction?` note (`app.export` has none); 82 have other changes (listed below). 159 develop controls (148): +11 `negative.*` (13 → 24:
`separation`, `highlightHue/Amount/Reach`, `shadowHue/Amount/Reach`, `midHue/Amount`, `highlightRolloff`,
`shadowRolloff`; set and read back). `lightcraft-cli --help` is unchanged except `ui.settle` now says "waits for
renders and the background checks of the library's files"; no subcommand added.

- **Library format v30, one way:** opening a v17 library with 0.24.0 rewrites it to v30 and leaves
  `catalog.snap.v17-57`; 0.23.0 then refuses it *"catalog.snap is catalog format v30; this version reads catalog
  format v17 and older"*. Copy the library before the first 0.24.0 open.
- **Process 28 (0.23.0: 19) and rendering:** `develop.updateProcess` refuses with *"already on the current process
  (version 28)"*. On the same settings old vs new (mean diff of 255 on a 1600×1200 JPEG at 400 px): exposure +0.4
  13.4, highlights −30 5.6, shadows +25 0.1, grading 3.9, mixer 0.16; contrast, whites, tone curves, vignette,
  grain, sharpen, clarity, vibrance, B&W, crop, radial mask and spot heal identical (0). Demo develop+export
  byte-identical; a JPEG library export with exposure+highlights+shadows+vignette+grain+sharpen+crop+masks+spot
  differed mean 8.2; single `render` with exposure+highlights+shadows mean 3.1. HDR merge rendered identical
  (bytes 3,005,258 → 3,005,246); panorama 2836×963 both, bytes 6,335,146 → 6,557,042, render mean 0.11. Compare
  new-photo renders with a tolerance and do not assert exact pixel counts across versions.
- **New ids (53):** `album.duplicate` `album.moveEarlier` `album.moveLater` `album.orderPhotos` `album.setPhotoOrder`;
  `crop.applySuggestion` `crop.aspects` `crop.builtinAspect.hide` `crop.customAspect.delete` `crop.customAspect.move`
  `crop.customAspect.save` `crop.suggest` `crop.toFilmFrame`; `develop.autoFix` `develop.infrared` `develop.negative`
  `develop.negativePick` `develop.negativeRoll` `develop.wbSample`; `folder.metadataPump` `folder.readMetadata`
  `folder.saveMetadata`; `geometry.constrainCrop` `geometry.upright.auto` `geometry.upright.full` `geometry.upright.level`
  `geometry.upright.off` `geometry.upright.vertical`; `library.dateHistogram` `library.findMissingOnOtherDrives`
  `library.lastFailedTrashCommit` `library.retryTrashRestores`; `map.folder.add` `map.folder.photos` `map.folder.remove`
  `map.folder.update` `map.locations.confirm` `map.search`; `metadata.applyLocations` `metadata.fillLocations`
  `metadata.pumpLocations`; `photo.fujiRecipe` `photo.labHistogram` `photo.trashFiles`; `preset.createGroup`
  `preset.deleteGroup` `preset.favoriteGroup` `preset.renameGroup`; `profile.deleteGroup` `profile.moveImported`
  `profile.renameGroup` `profile.renameImported`; `spot.findFilmDefects`.
- **Film negatives (new):** `develop.negative {photos?, on?, advanced?, preset?, tone?, look?, wb?, balance?, measure?,
  border?, clearBase?, clearGray?}` converts a film negative and returns the conversion; `develop.negativePick {x,y,
  target?}` picks the film base or a grey point and switches Advanced on; `develop.negativeRoll {photos?,balance?}`
  measures several frames as one roll (`{measured, skipped, measurement, balance}`; verified photos 3 and 2 measured
  together). `develop.infrared {enabled}` needs a real RAW whose colour is fitted from its embedded preview — a
  synthetic DNG was refused (*"Infrared camera look requires a RAW photo whose colour is fitted from its embedded
  preview"*), so it is untested with real camera raws.
- **Crop (new):** `crop.aspects` lists the menu (`{aspects:[{name, aspect, builtin, hidden}]}`);
  `crop.customAspect.save {name,aspect}` / `.move {name,to}` / `.delete {name}` (CLI sessions keep saved ratios
  only while they run); `crop.builtinAspect.hide {aspect,hidden?}` (verified hidden true then false);
  `crop.suggest {aspect?,maxTrim?}` → suggestions + `applyCommand`; `crop.applySuggestion` takes `rect` and
  `suggestionFor` from `crop.suggest` **in the same session** (a suggestion from another process is refused *"the
  session, photo, edit or face regions changed"*, so it is untested across runs); `crop.toFilmFrame` finds the
  exposed frame (declined on our synthetic film scans: *"no frame found …"*). `crop.set` accepts `suggestionFor`.
- **Geometry (new):** `geometry.upright.auto|level|vertical|full|off` apply one perspective correction to the active
  photo → `{mode, transform, note}`; verified `level` on a JPEG (`develop.geometry.upright: "level"` and
  `upright_transform` read back) and `off` returned `transform: null`; `geometry.constrainCrop {enabled?}` toggles
  and reads back `{enabled}`.
- **Mask / spot changes:** `mask.add` `sky` uses SAM 3 when installed else legacy sky detection (`legacySky: true`),
  `subject`/`background` use SAM 3 else the legacy estimate (`legacySubject: true`) — both verified without a model;
  `mask.sampleColor` takes `x2,y2` for a rectangle, up to 64 samples, returns `{samples, added, leftOut, full}`;
  mask edits return `activeMask, appliedMasks, maxMasks`; `photo.inspect` has `appliedMasks`/`maxMasks`;
  `spot.add` returns `index` and `sourceResolved` (false when saved without a fixed offset; fill omits it).
  `spot.findFilmDefects {sensitivity?,add?,pxPerMm?,area?}` found and added 40 spots on a synthetic dust TIFF
  (`develop.spots` 40).
- **Photo changes:** `photo.setMeta`/`copyMetadata`/`pasteMetadata` carry `filmStock`/`filmCamera`/`filmLens`
  (`meta.film_stock` etc., plus `fuji_recipe_known`); `photo.fujiRecipe {id?}` → `{present:false}` on a non-Fuji JPEG;
  `photo.labHistogram {id?,size?,space?}` returns `{space, white, total, l, a, b}` counts (no `c`); `photo.allMetadata` → `{catalog, exif, xmp, note?}`;
  `photo.readMetadataFromFile` now reads embedded XMP packets from more formats (no longer sidecar only); `photo.vectorscope`
  and `photo.waveform` take `area`, `at`, `cells?`, `space`; `photo.editExternal` returns `copies[]`, `notMade?`, `notSaved?`
  (verified: one `im1-Edit.tif` stacked on the original); `photo.convertToDng` skips photos sharing a DNG or using the
  Infrared look and returns `warnings?`; `photo.relink` follows the new file's kind/WB/lens profile; `photo.setRegion`
  rect is `{x0,y0,x1,y1}`.
- **Library changes:** `library.filter` adds `kind`, `jpegOnly`, `merged`, `filmStock`/`filmCamera`/`filmLens`,
  `missing`, and `text` searches `keyword:` names with synonyms (verified synonym `seaside` matched `Beach2` count 1;
  `{kind:"image"}` 8, `{jpegOnly:true}` 3); `library.sort` adds `flag` and `custom`, `group` takes
  `auto|none|day|month|year`; `library.groups {by?: auto|day|month|year}`; `library.import` gains `destination`,
  `organize` templates, `rename`/`event`, `missingDate: file|unknown|zero`; `library.autoImport` gains `organize`,
  `missingDate`, `album`; `library.importPreview` returns `scanLimited`, `skipped`, per-candidate `restoreRefused`;
  `library.buildPreviews` gains `size|edge`, `force`, `from`, `backward`, `background`, `row`, `queue`;
  `library.previewProgress` adds `held`, `deferred`; `library.recheckPreviewOnly` returns
  `{checked, updated, cleared, deferred?}`; `library.emptyRecentlyDeleted {files?,noTrash?,retryOf?}`;
  `library.importLightroom`/`inspectLightroom` take `fileTypes` (`inspectLightroom` also `typesOnly`);
  `library.preferences` adds `cameraDetail` and import fields; `library.dateHistogram {by?}` counts dates in the view;
  `library.findMissingOnOtherDrives`/`lastFailedTrashCommit`/`retryTrashRestores` verified only on a library with
  nothing missing (empty results). `library.import` result adds `skipped {unreadable, unsupported}`.
- **Album changes:** `album.createSmart` rules add `jpegOnly`, `filmStock`/`filmCamera`/`filmLens`, `missing`;
  `album.setRules` keeps saved `album`, `libraryFolder`, `missing`, `jpegOnly` unless given; `album.reorder` mixes
  folders and albums; a collapsed stack brings all its photos in `album.addPhotos`/`album.create`/`album.toggleTarget`;
  `album.toggleTarget` returns `{added, album, count, name, skipped, toggled}` (verified).
- **Folder changes:** `folder.scanChanges {mode?: full|fast}` (`fast` returns `sidecars` unchecked) and `metadata`
  rows; `folder.synchronize {mode?, readMetadata?}` (`readMetadata` requires `mode: full`; verified refusal and a full
  scan reading 1 sidecar). `folder.readMetadata`/`saveMetadata {path,background?}` + `folder.metadataPump {budgetMs?}`
  verified on our folder: save wrote 8 sidecars; read with no sidecars listed all 8 in `failed` ("no XMP sidecar or
  embedded XMP").
- **Map / metadata locations (new):** `map.folder.add/update/photos/remove` and `map.locations.confirm` verified
  (folders in `map.locations`); `map.search` refuses until the GeoNames place names are downloaded (no network here);
  `metadata.fillLocations {ids?,dataset?}` returned `{started:false,total:0}` without that dataset, `pumpLocations`
  `{active:false}`, `applyLocations` refused with no filling running.
- **Presets/profiles:** `preset.createGroup`/`favoriteGroup`/`renameGroup`/`deleteGroup` verified on an empty user
  group; `preset.import` result adds `lookProfiles`, `lookProfilesSkipped`, `skipped`, `effectDividers`; `preset.apply`
  and `preset.update` can return `keptOwnProfile`; `profile.import` accepts XMP look profiles (`crs:PresetType="Look"`,
  `colorTable` row); `profiles.list` adds `colorTable`/`tableError`/`curveAssumed`/`cameraModel`/`note`; `profile.renameImported`
  `{id,name}`, `profile.moveImported {id,group}`, `profile.renameGroup {group,name}`, `profile.deleteGroup {group}` all
  verified with a 2³ `.cube` LUT.
- **App / export:** `app.export` adds `filmCameraAsExif` and `watermark.photoTags` (a top-level `photoTags` is refused); `app.memoryBudget` missing `mb` reports
  only; `app.gpu wait:true` waits up to 15 s and `reason` reads "disabled by the GPU rendering preference (app.gpu)";
  `app.hotPixelLimit` unchanged. `activity.cancel` may return `warnings?`; `catalog.query` without `sort` uses the
  current `library.sort`.
- **Refused / skipped on synthetic data:** `develop.infrared` and `crop.toFilmFrame` (no real fitted RAW / no clear
  film frame), `crop.applySuggestion` across processes, `map.search` and location filling (dataset not downloaded),
  `photo.trashFiles` (Flatpak Trash move failed with cross-device link on this machine; test on a real folder before
  relying on it). Not re-tested on 0.24.0: live app / UI ids / MCP, AI models, raw decoding, print, slideshow.
