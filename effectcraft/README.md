# EffectCraft agent skill

An [Agent Skill](https://agentskills.io) that helps AI agents composite and animate in
[EffectCraft](https://github.com/storytold/effectcraft): media import, compositions, layers, text, shapes, masks,
keyframes, expressions, 3D cameras and tracking, the 308 effects, Essential Graphics, JSX scripting and render/export.
It holds working notes from real headless testing — exact commands and parameters, traps, verification steps and
recipes — and says which commands are proved and which are not.

The version it was last tested on is at the top of `SKILL.md`. Unofficial: not affiliated with the EffectCraft
project.

## Contents

| Path | What it is |
|---|---|
| `SKILL.md` | The skill's front page: setup, the project model, CLI essentials, verified traps, verification, and a table of the reference files |
| `reference/` | The detailed sections: CLI, project/media/time, layers and masks, properties and animation, effect commands, all 308 effects, rendering and templates, camera/tracking/roto/paint, scripting, the live app and MCP, views and settings, the 770-id command catalog, version changes, and the log |

## Install (Claude Code)

This skill is part of [agent-skills](https://gitlab.com/e1dred/agent-skills). AI assistants installing it for a
user should follow [INSTALL.md](https://gitlab.com/e1dred/agent-skills/-/blob/main/INSTALL.md) (copy the folder, no
symlink). For people who keep a clone:

```sh
git clone https://gitlab.com/e1dred/agent-skills.git ~/agent-skills
~/agent-skills/install.sh effectcraft
```

## How the agent uses EffectCraft

**Headless** — the CLI runs engine commands against a project; a script keeps one session:

```sh
effectcraft-cli --version
effectcraft-cli --project p.ecproj info
effectcraft-cli --project p.ecproj run --commands steps.json --save
effectcraft-cli --project p.ecproj render-frame --time 1 --max-side 320 --out frame.png
effectcraft-cli --project p.ecproj render --out out.mp4 --format h264 --start 0 --end 1 --resolution quarter
effectcraft-cli script hello.jsx p.ecproj
```

**Live** — open the app with a control port, then use the MCP server (the CLI reads the app's token file itself):

```sh
effectcraft --control 47844
effectcraft-cli mcp --bridge 47844
```

On the Flatpak link the wrapper as in Setup in `SKILL.md`, or run
`flatpak run --command=effectcraft-cli --filesystem=<folder> ai.storyteller.effectcraft …` directly: each run gets
only the folders of the files named on its command line.

## What the skill covers

- Projects (.ecproj), footage import, proxies, interchange (Lottie, AEP, XML/FCPXML/OTIO), compositions and markers
- Layers, transform and timing, masks and vertices, shapes and paths, layer styles, text and text animators
- Properties, keyframes, animation presets and expressions
- The effect system and all 308 effects with a status per effect (visible, subtle, no-change with the reason, param-only)
- Render queue, output modules, built-in templates, Essential Graphics, media browser, library
- Camera, lights, materials, motion tracking, Warp Stabilizer, Roto Brush, object matte, face, content-aware fill, Puppet, paint, Liquify
- JSX scripting, ScriptUI, `engine.batch`, journal/replay; the bridge and MCP routes; views, guides, shortcuts, preferences

## Limits worth knowing

- Every CLI call is a new process: selection, clipboards, undo history and "last applied" pointers do not survive
  between calls; chain dependent steps in one `run --commands`.
- Effect parameters are never passed to `effect.apply`; set them afterwards with `prop.set` on `effects/#n/<param>`.
  Layer references inside effect parameters must be numeric layer ids, and enum values are raw zero-based numbers.
- Headless has no settings store: user template saving, script/plug-in installation and browser storage are refused,
  and `help.enableLogging` writes a fixed `/tmp/Logs/EffectCraft Log.txt`.
- Evidence is per id: `reference/command-catalogue.md` marks 11 commands as not proved and gives every command's status
  (of the 15 ids left unproved before 0.27.0, four were proved on 0.27.0, five still have no readable result and six could
  not be set up headless). Much per-command evidence was collected before 0.27.0 on earlier native binaries; the 0.27.0
  Flatpak checks ran the added and changed ids, re-checked the unproved ids, compared the effect list and rendered a 7-project
  regression on the old native, new native and Flatpak.

## Contributing

Corrections and new verified notes are welcome. Add only what was confirmed on a named EffectCraft version.

## License

MIT — see `LICENSE`.
