# Live app: the open LightCraft window

Verified 2026-12-14 on **LightCraft 0.23.0** (Linux AppImage, `LIGHTCRAFT_GPU=0`), private headless
Xwayland display, isolated HOME, scratch library (24 demo photos). Nothing ran on the user's display.

## Start and connect

```sh
# to keep the window off the user's screen, use a private display: mutter --headless with its own
# XDG_RUNTIME_DIR and a bus that activates no services, GDK_BACKEND=x11, WAYLAND_DISPLAY unset
# (LIGHTCRAFT_GPU=0 was set for this test)
lightcraft.appimage --control 47900 --library DIR  
lightcraft-cli run --connect 127.0.0.1:47900 engine.commands
```

- The app logs `control server listening on 127.0.0.1:PORT`. `--control` also sets
  `ui.inspect.agents.launchFlags: true`.
- `--connect` drives the open window over JSON lines: every engine command, every menu action and the
  `ui.*` methods. The reply shape is the same `{"command","ok","result"|"error","ms"}` as `run`.
- `engine.commands` returns the window's own list: **681 ids** in 0.23.0 (434 are headless engine ids;
  **247 are UI-only**). Each entry has `id`, `label`, `menu`, `shortcut`, `params`, `enabled` and
  `disabled_reason`.

## UI-only ids and UI methods (all verified)

`view.photoGrid`, `view.detail`, `view.map`, `view.people`, `view.histogram`, `view.vectorscope`,
`view.waveform`, `panel.keywords`, `panel.edit`, `section.light`, `map.state`, `app.settings`,
`dialog.export`, `app.quit` … (247 ids). `ui.inspect` reports the window state (active photo, selection,
`canvasRect`, `imageRect`, `agents`, `memory`, `perf`, docking `ui`); `ui.widgets` lists every on-screen
automation id with its rect (196 on the library view). Verified method set:

| Method | What it does |
|---|---|
| `ui.inspect` | window/session state; includes `agents{allowed,launchFlags,mcpFlag,port}` |
| `ui.widgets` | `[{id, rect:[x,y,w,h]}]` for widgets on screen (`slider:light.exposure`, `panel:right_panel`, `settings:page`, …) |
| `ui.screenshot {path?, maxEdge?}` | PNG of the window (1920×1043 here); looked at — the whole new Craft UI |
| `ui.set {view, sidebar, …}` | set view/dock state; returns the new UI state |
| `ui.key {key, cmd?, shift?, alt?}` / `ui.clickWidget {id}` / `ui.click {x,y}` | input |
| `ui.scroll {dx,dy}` / `ui.hoverWidget {id}` / `ui.drag {from,to}` | input |
| `ui.revealWidget {id}` | Keyword List rows only (`keywordRow:` / `keywordRowToggle:` / `keywordCheck:` / `keywordShow:`); other ids are refused |
| `ui.settle {timeoutMs}` | waits for renders; `ok:false` with `{settled:false}` means it timed out, not a failure |

## MCP: what `lightcraft-cli mcp` does (verified)

| Situation | Result |
|---|---|
| Window open, plain `mcp` | **headless**: initialize says `Backend: headless`, stderr `serving MCP on stdio (headless)`; 16 tools, no UI tools; empty in-process library (`photos:0`) unless FILES/--demo/--library are given |
| Window open, `mcp --connect 127.0.0.1:PORT` | **remote**: `Backend: remote 127.0.0.1:PORT`; 27 tools incl. `ui_inspect`, `ui_screenshot`, `screenshot`, `set_ui`, `list_widgets`, `reveal_widget`, `click`, `press_key`, `type_text`, `clipboard`, `pointer_gesture`; `library.info` is the window's library |
| Window closed, plain `mcp` | headless (subject to `whenAppClosed`, see below) |
| Any `--when-closed launch\|headless\|error` without the AI-MCP flag | refused: *"--when-closed decides what happens while LightCraft is closed; this session works without a window (--headless, FILES, --demo, --library, --connect, no AI-MCP flag or no settings folder)"* |

## Settings › AI Agents in 0.23.0 (Linux AppImage, no ArtCraft Launcher)

Settings has an **AI Agents** tab. On this build it shows only this text and **no controls**:

> "AI apps reach the open LightCraft window once ArtCraft Launcher > Settings > AI agents is available on
> this computer. Until then they work with LightCraft without a window."

- The app reads `<settings folder>/agent-settings.json` at startup (`WARN lightcraft_engine::agent_settings`
  quotes the path if it is malformed). Keys in the binary: `allowAgentControl`, `controlPort`, `writeRoot`,
  `whenAppClosed` (`launch|headless|ask`).
- Writing `{"allowAgentControl":true,"whenAppClosed":"headless"}` did **not** change
  `ui.inspect.agents.allowed` (stayed `false`) and the app published no `agent-control.token` or
  `agent-connection.json`. The window route is gated by the Launcher, so `--when-closed` is unusable here.
- `agent-settings.json` alone is therefore not a way to enable agents in this build.

## Traps

- **Take the screenshot and look at it**: `ui.screenshot` writes the window; the Welcome dialog covers the
  first run until dismissed (Skip/Next), and a view command can take a couple of seconds to settle.
- **`ui.settle` can answer `ok:false` while everything is fine** (`{settled:false}` on a slow CPU render).
- **Map view fetches tiles from the internet** (OpenStreetMap) and caches them (`map.cacheInfo`); it is
  not an offline view unless an offline tile source is chosen.
- **Multi-photo export to a file path** writes the files by base name into the process working directory;
  give `dir=` for several photos.
