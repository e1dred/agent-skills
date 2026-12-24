# EffectCraft reference: the live app, the bridge and MCP

Part of the effectcraft skill. The short front page is `../SKILL.md`. Tested on the 0.27.0 Flatpak on a private hidden display.

**Never open a window on the user's screen without being asked.** Use a hidden display (the `hidden-display` tool in the agent-skills repo) to test live routes.

## Two routes, and which one works here

- **Plain `mcp` (the open window) — needs the ArtCraft Launcher.** `effectcraft-cli mcp` uses the
  open EffectCraft window only while the **ArtCraft Launcher › Settings › AI agents** switch
  ("Let AI agents use Craft apps") is on; the app watches that Launcher switch ("couldn't watch
  the ArtCraft Launcher's agents switch, so agents stay off"). **Without the ArtCraft
  Launcher installed** plain `mcp` always ran a headless session** even with the EffectCraft window
  open: `initialize` and `tools/list` answer (37 tools), but window tools fail with
  `this tool needs the open EffectCraft window, and this session has none: open EffectCraft and turn
  on the ArtCraft Launcher's Settings › AI agents switch, or start
  `effectcraft-cli mcp --when-closed launch`` and `open_project` reports
  `renderer.why: "headless: renders on the CPU unless started with --gpu"`. The app's own
  Edit › Preferences menu and `app.settings` pages (`prefs.pages`: general, startup, project,
  composition, previews, appearance, grids, labels, type, import, export, audio, disk, memory,
  video, 3d, scripting, roto, face, library) have **no AI Agents page** in this state.
- **`--control PORT` + `mcp --bridge PORT` — works on the Flatpak and is the tested live route.**
  Start `flatpak run ai.storyteller.effectcraft --control 47930` (choose a port in 47900-47999).
  The app writes its token to the settings folder and logs
  `control token file: …/config/effectcraft/control/47930.token` (65 bytes: 64 hex + newline,
  mode 600; `47930.pid` beside it) and `control server listening on 127.0.0.1:47930`; under
  `--control` no `agent-connection.json` is published.
  Then `flatpak run --command=effectcraft-cli ai.storyteller.effectcraft mcp --bridge 47930`
  (both `47930` and `127.0.0.1:47930` work). The CLI finds the token itself from
  `config/effectcraft/control/<port>.token` (same Flatpak settings folder); env vars
  `EFFECTCRAFT_CONTROL_TOKEN` (64 hex) and `EFFECTCRAFT_CONTROL_DIR` exist in the binary but were
  not exercised. The CLI prints on stderr and works:
  `` `mcp --bridge` is deprecated and will be removed: plain `mcp` finds the open EffectCraft
  window by itself while the ArtCraft Launcher's Settings > AI agents switch lets agents use
  EffectCraft ``.
  **37 tools** via `--bridge`, the same names as headless: `list_commands`, `describe_command`,
  `execute_command`, `run_script`, `get_project`, `get_comp`, `get_layer`, `get_property`,
  `set_property`, `add_keyframe`, `add_effect`, `list_effects`, `list_fonts`, `get_state`,
  `render_frame`, `open_project`, `save_project`, `undo`, `redo`, `history`, `script_ui`,
  `screenshot`, `ui_inspect`, `ui_elements`, `ui_click`, `ui_drag`, `ui_key`, `ui_type`, `ui_set`,
  `control`, `batch`, `command_list`, `command_run`, `render_preview`, `command_batch`,
  `doc_inspect`, `agent_folders`.

## Working client line

```
claude mcp add --scope user effectcraft -- flatpak run --command=effectcraft-cli ai.storyteller.effectcraft mcp --bridge 47930
```
(requires EffectCraft started with `--control 47930`). The plain-window line
`claude mcp add --scope user effectcraft -- flatpak run --command=effectcraft-cli ai.storyteller.effectcraft mcp`
is the same pattern but live use depends on the ArtCraft Launcher switch (not verified here).

## Folder limits and the Flatpak sandbox

- Under `--control` the window session is **unrestricted for agents**: `agent_folders` answers
  `{"note":"This channel was opened with --control: its file commands open and save wherever the
  user can.","read_folder":null,"unrestricted":true,"write_folder":null}`. The Flatpak's own
  permissions still apply (`xdg-documents`, `xdg-pictures`, `xdg-videos`): `save_project` to
  `~/Documents/…` appeared on the host (93,205 bytes) and reopens; saving to the hidden-home root
  returned success (`{"dirty":false,"path":…}`) but **no file appeared on the host** — a sandboxed
  app sees its own shadow, so check the file exists.
- Headless sessions default to no file access unless `--automation-read-root` / `--automation-write-root`
  are given (help text; the same roots confine EffectCraft's other headless routes). `--headless`
  and `--when-closed launch|headless|error` exist; with no window they never engaged the window.
- Stage files where the EffectCraft Flatpak can see them (Documents/Pictures/Videos); in
  `hidden-display` that is the private home's folders (the `flatpak run` argument accepts extra
  `--filesystem=` but `FLATPAK_ARGS` cannot contain spaces).

## A verified live session (through `mcp --bridge 47930`)

`open_project {new:true}` → `execute_command comp.new` → `file.import {paths:[…/Documents/ecprobe/still.png], addToComp:true}`
→ `layer.newText` "Example Corp" → `layer.newShape` star → `effect.apply ec.color.brightnesscontrast`
→ `prop.set still.png effects/#1/brightness 20` → `get_property` read back `value: 20.0` →
`prop.addKey` twice on Title opacity → `render_frame {max_side:400}` returned a PNG (looked at:
title, star, still with raised brightness) → `screenshot {max_side:900}` returned the **window**
PNG 900×489 (looked at: full EffectCraft UI, Project/Effect Controls, Composition viewer,
Timeline) → `save_project …/Documents/ecprobe/live-probe.ecproj` → `open_project` on that file read
back the comp (3 layers: Star, Title, still.png) and the footage item.
`ui_inspect` and `ui_elements` (112 elements, `panel.*` ids) work; `ui_click/ui_drag/ui_key/ui_type/ui_set`
were not used. `get_project`/`render_frame` after reopening work; a freshly opened project has no
undo history (`undo`: `command edit.undo is not available right now: nothing to undo`).
`control {method:"ui.menu.list"}` returns the full menu tree (~125 KB).

## Traps

- `screenshot`/window capture failed with `no frame was presented (window hidden or display
  asleep)` after the private X display had been idle for a while; after restarting the display and
  app it worked. `ffmpeg -f x11grab` of the display root was black in that state (ImageMagick
  `import` may lack X11 support). Restart `hidden-display` when the window capture says this.
- `--bridge` is deprecated; `agent_folders` has no folders under `--control` (unrestricted).
- No ArtCraft Launcher switch or in-app AI Agents page was reachable here, so `--when-closed`
  choices with agents ON and the open-window session were not verified for 0.27.0.
- Not tested: `--control` with `--automation-read-root/write-root`, `--gpu`, MCP resources,
  `run_script` via bridge, any consent/preferences click (an injected click on a consent switch was
  deliberately not attempted).

## Window-only commands

The **ui-only** ids in `command-catalogue.md` (app.*, window.*, several view.*, playback toggles, track dialogs,
`layer.openSource`, `comp.flowchart`, …) return `{"frontend": "<id>"}` headless and need the running app.
