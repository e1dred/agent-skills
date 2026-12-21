---
name: photocraft
description: Use when editing, converting or batch-processing images, layers, selections or photos (crop, resize, brightness and color, background removal, export to JPEG, PNG, WebP or PSD), when restoring, enlarging or colorizing old photos, when running photocraft-cli, or when connecting to the PhotoCraft app (storytold) on this machine
---

# PhotoCraft

> **Updates:** if this folder has a `.installed-from` file (written when it was copied from the repo), run `git ls-remote https://gitlab.com/e1dred/agent-skills.git HEAD` once per session. Take the hash on the output line that ends in exactly `HEAD`; if it differs from the file's, tell the user a newer version exists and offer to update it (see "Updating" in https://gitlab.com/e1dred/agent-skills/-/blob/main/INSTALL.md, which can merge local edits); never update without asking. Compare the hashes after trimming whitespace. No file, a clone or symlink, or no network (empty output or an error from `git ls-remote`): skip silently.

**Start of a session:** run `../check-versions.sh` (read-only; app vs CLI versions, ONLYOFFICE flatpak updates; only present in a full clone of the repo, otherwise compare `photocraft-cli --version` with the app's version in its About box or on its releases page by hand; `--version` on an AppImage can open the app). A CLI older than its app has caused real failures. In a full clone, `../coverage.sh` shows how much of the app this skill names.

Field notes from real tasks, last tested on **photocraft-cli 0.24.6** (headless sweep) (Linux AppImage). PhotoCraft is an early-alpha,
Photoshop-style editor in Rust: layers, masks, adjustment layers, layer styles, type, vector shapes, PSD read/write.
Everything the UI does is an *engine command*, and the CLI, the MCP server and the app's control channel all run
the same commands. If `photocraft-cli --version` is newer, re-check anything in this skill before relying on it.

## Updating this skill
Rules for adding findings, fixing claims and logging: `reference/maintenance.md`.

## Background reading (not copied)

The ArtCraft skill set (https://github.com/midasmatterhorn/artcraft-skills, MIT, written against macOS) has a long
feature catalog for PhotoCraft; use it to learn *what exists*, and trust this file for *what was run here*.
Official docs: `docs/control-protocol.md`, `docs/mcp.md` in https://github.com/storytold/photocraft.

## Setup


- **CLI:** extract it from the AppImage (`photocraft.appimage --appimage-extract`, copy `usr/bin/photocraft-cli`
  somewhere stable); it is self-contained and needs no window. Subcommands: `convert`, `info`, `run`, `batch`,
  `droplet`, `commands`, `mcp`, `serve`. An unknown flag is a usage error.
- **Flatpak:** link the repo wrapper once as `photocraft-cli`: `mkdir -p ~/.local/bin && ln -s <repo>/tools/craft-cli ~/.local/bin/photocraft-cli`. Each run shares only the folders of files named on its command line, for that run; paths written only inside a script or JSON file are not shared. A skill copied alone has no repo `tools/` folder: use `flatpak run --command=photocraft-cli --filesystem=<folder> ai.storyteller.photocraft …` instead, one `--filesystem` per folder it needs. Details: `<repo>/tools/README.md`.
- **MCP, headless:** `claude mcp add photocraft -- photocraft-cli mcp --automation-read-root DIR --automation-write-root DIR`
  (file access is confined to those folders).
- **MCP, live (watch edits in the window):** start the app with `--control PORT --control-token-file FILE
  --automation-read-root DIR --automation-write-root DIR` (on the Flatpak, `flatpak run ai.storyteller.photocraft --control PORT --control-token-file FILE --automation-read-root DIR --automation-write-root DIR`; tested there 2026-12-21: edit, read back, save), then register
  `photocraft-cli mcp --bridge 127.0.0.1:PORT --control-token-file FILE`. Bridge-only tools: `ui_*`, `control_call`.
  (Live mode verified: see `reference/live-mode.md`.)
- Without MCP tools in the session, everything in this skill works from a shell with `photocraft-cli`.

## Where things are

Read the file that matches the task; each lists the sections it holds. Use `grep -n` on `reference/` to find a command id.

| File in `reference/` | Read it for | Sections |
|---|---|---|
| `live-mode.md` | The running app: background removal on a portrait, and on a photo of two people in light clothes on a light wall (hand-traced outline, holes, thin straps and cords); live session, pointer and tool use, marquees, lasso, crop, pen, type, clone stamp | Live mode and removing a background; Live session and wider toolbox; Live UI tools; More live tools; Two people, light clothes on a light wall: measured outline method |
| `everyday-edits.md` | Everyday headless edits, 0.16.0 notes, retouching, compositing and selections, layer and image commands with full ids, export | Everyday photo edits; Version 0.16.0 notes; Newer commands and options; Retouching, compositing and selections; Layer management, edit and file/export commands; Image commands, selections, tools, actions, timeline and type styles; Everyday layer and edit commands, full ids; Layer arrangement, shape combining, rasterize, channels, warps, masks, data sets |
| `workflows-and-tools.md` | Workflows by feature: paths and channels, brushes, filters, layer styles, adjustment layers, type, smart objects, slices, presets, photomerge and HDR | Next-tier workflows; Paths and channels; Brushes and paint tools; Filter families, layer comps, history and smart filters; Filter Gallery, every layer style, all adjustment layers; Type, transforms, swatches, smart objects, vector masks, video, view and preferences; Slices, preset libraries, count tool, clone source, path editing; Smart-object leftovers, video layers and preferences; Photomerge, HDR merge, auto-align and auto-blend on real phone photos; New in 0.19.0: path to selection, SVG smart objects; New in 0.20.1: arrow lines, adjustment-layer opacity, action sets; 0.21.0 changes: frames, OpenType stylistic sets, named adjustment layers; 0.23.1 changes; 0.24.2 changes: 27 new ids, changed defaults, silent-ignore traps; 0.24.3 changes: symmetry modes, channel Selected Areas polarity, layer comp export; 0.24.6 changes: Vibrance method, stricter parameters, shape attributes, RAW save |
| `photo-restoration-and-colorization.md` | Use when a photo must be restored or enlarged, graded to match a reference, colorized (with or without a color version), grey hair or skin comes out wrong, or a hero image needs non-destructive retouching (Smart Objects, masked group, frequency separation) | Which recipe; A. Non-destructive retouch; B. Restore to match a reference; C. Colorize from a color reference; D. Colorize by hand |
| `command-sweeps.md` | How every command id was smoke-tested and verified, in batches; look here to see exactly what one id does | Round: every remaining command id swept on a scratch document; The last 28 command ids; Verified in detail, PhotoCraft phase 2 batch; Verified in detail, PhotoCraft phase 2 batch 3; Verified in detail, PhotoCraft background jobs; Verified in detail, PhotoCraft linked smart objects; Verified in detail, PhotoCraft plug-ins and .grd import; Verified in detail, PhotoCraft migratePresets; Verified in detail, PhotoCraft printing; Verified in detail, PhotoCraft artboard guides |
| `painting-a-portrait.md` | The portrait painted from code: passes, tools and lessons | Painting a portrait from code |
| `command-catalogue.md` | The status of every id in one place (a snapshot of the 993 ids in 0.21.0, by family; later ids are in the version sections of `workflows-and-tools.md`): verified, verified with a limit, documented, skipped or broken, and where the skill records it | — |
| `log.md` | Dated log of what was tested when | Log |

## CLI essentials (verified)

```
photocraft-cli run --new '{"width":800,"height":500,"background":"#ffffff"}' \
    --cmd <id> --params '<json>' --cmd <id2> --params '<json2>' --out file.png|jpg|webp|psd|pcraft
photocraft-cli run in.pcraft --cmd … --out out.pcraft       # open, edit, save
photocraft-cli info file [--compact]                         # JSON: size, mode, depth, layers[] with id/name/kind/opacity/bounds
photocraft-cli convert in out [--quality 1-100] [--format ext]
photocraft-cli run in.jpg --cmd image.crop --params '{"x":100,"y":50,"width":800,"height":600}' --out new.jpg --quality 85   # crop to a JPEG in one step (checked 2026-10-27: 800x600, same bytes as crop to PNG + convert --quality 85; the source is untouched)
photocraft-cli batch --actions act.json --in DIR --out DIR2 --format jpg --quality 85
photocraft-cli commands --json --filter <text>               # find ids; each has a "params" signature string
```
- Each `--params` applies to the `--cmd` before it; `run` prints every command's JSON result (new layer ids,
  bounds) — read them. `file.new` params: `width`, `height`, `mode`, `depth`, `background` (`white|black|transparent|#rrggbb`).
- **Keep layers by saving `.pcraft`.** `--out x.png|jpg` flattens and prints `warning: N layer(s) flattened`;
  `.psd` keeps layers (checked: names and kinds survive) but warns "resolution (DPI) not supported".
- `.pcraft` is the native layered format; reopen it with `run file.pcraft`, edit layers by **id** from `info`.
- `batch`: an actions file is a JSON list of `[id, params]` steps (`[["image.imageSize",{"width":300}],
  ["filter.blur.gaussianBlur",{"radius":2}]]`); output name = input name with the new extension; the summary line says
  `N succeeded, M failed`. An `--out` folder equal to `--in` is refused (`--in-place` overrides).
- `convert --quality` for JPEG/WebP prints `warning: lossy compression`.

## Commands that worked (exact parameter formats)


- Fill: `layer.newFillLayer.gradient {"from":"#1F3864","to":"#2E75B6","angle":90,"style":"linear"}` (with angle 90
  the `to` color ended at the TOP), `layer.newFillLayer.solidColor {"color":"#rrggbb"}`.
- Shapes: `shape.create {"kind":"rect|roundedRect|ellipse|polygon|star|line","rect":[x,y,w,h],"radii":24,"fill":"#F2F2F2"}`
  → `{layer,bounds,…}`; `shape.edit`, `shape.info`, `shape.rasterize`.
- Type: `type.create {"x":90,"y":160,"text":"…","font":"Arial","size":36,"color":"#1F3864"}` (x,y = baseline anchor in
  px; paragraph text with `"box":[x,y,w,h]`); returns the layer id and bounds.
- Layer style: `layer.layerStyle.dropShadow {"color":"#000000","opacity":60,"distance":8,"size":12}` applies to the
  active layer (the one just created) or `{"layer":id,…}`. Other styles exist as `layer.layerStyle.*`.
- Same script, new picture since 0.24.6: a Vibrance adjustment layer (add `"useLegacy":true` for the old render) and
  `layer.exportAs` on a clipping group (now the whole group). See "0.24.6 changes" in `reference/workflows-and-tools.md`.
- Adjustment layers: `layer.newAdjustmentLayer.hueSaturation {"hue":0,"saturation":10,"lightness":0}`,
  `…brightnessContrast {"brightness","contrast"}`; ids for the other 14 via `commands --filter newAdjustmentLayer`.
  Destructive versions: `image.adjustments.levels|desaturate|brightnessContrast`.
- Layer props: `layer.setProps {"layer":4,"opacity":0.6,"name":"Sun","blend":"Multiply","visible":true}`
  (opacity is 0–1 here; drop-shadow opacity is 0–100). Select: `layer.select {"name":"Sun"}`; delete:
  `layer.delete {"layer":id}`; reorder: `layer.moveTo {"layer":id|name|{"name":str}|{"background":true},"target":id,"position":"above|below|into"}` (a name shared by two layers moves the first in document order; an unknown name is refused).
- Image: `image.imageSize {"width":400}` (keeps aspect: 800×500 → 400×250), `image.canvasSize`,
  `image.crop {"x","y","width","height"}`, `filter.blur.gaussianBlur {"radius":2}`, `filter.sharpen.sharpen {}`.
- Selection: `select.lasso`, `select.refineEdge`, `select.subject`, `select.object`, `select.focusArea`, `select.quick`,
  `edit.fill {"contents":"black|white|color","layer":id,"target":"pixels|mask"}` all ran live: see the background-removal
  section for which ones worked. `select.rect {"x","y","width","height","feather"}` ran on 0.24.4 (feathered edge alpha matches `select.modify.feather`; `ellipse` and `mode` still unrun).

## Traps

- **Flattening is silent except for one warning line:** exporting to PNG/JPG/WebP drops layers. Always also save a
  `.pcraft` if the user may edit again.
- **Library and preference commands write the user's own libraries** (`brush.presets.*`, `swatches.*`, `*.presets.*`,
  `prefs.set`): to test them, run headless with `HOME`, `XDG_CONFIG_HOME` and `XDG_DATA_HOME` pointed at a scratch folder.
  A headless `run` keeps these changes only for that run, so read back with the `*.list` command in the same run.
- **Settings that look saved are not:** `actions.setPlayback` and `history.options` read back correctly inside one
  `run` but are gone in the next process (a fresh run answered `accelerated` again). Set them in the same run as the
  work that depends on them.
- A command that takes `"layer"` uses the numeric id from the earlier `run` output or `info`, and ids are not
  reused after deletes: re-read `info` before targeting a layer in a long chain.
- Automation is fail-closed: commands that read or write arbitrary paths (`file.open`, `file.saveAs`, …) are refused
  over MCP/control; use `doc_open`/`doc_save` MCP tools or the CLI `--out`.
- 1040 commands exist (0.24.6); do not guess ids: `commands --json --filter <word>` and read the `params` string
  (ranges and defaults are in it, e.g. `"radius":0.1..1000=1`).

## Verify before reporting

`photocraft-cli info out.pcraft --compact` (layer list, kinds, bounds) and look at a rendered PNG: the first
gradient test would have looked fine in `info` but had its colors the wrong way round.

## Recipes

- Card with shadow and caption (800×500): gradient fill → `shape.create` rounded rect → `layer.layerStyle.dropShadow`
  → `type.create` → `hueSaturation` adjustment → `--out card.png` (rendered correctly).
- Batch thumbnails: `batch` with `image.imageSize {"width":300}` over a folder, `--format jpg --quality 85`.
