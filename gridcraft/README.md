# gridcraft skill

Working notes for driving [GridCraft](https://github.com/storytold/gridcraft) from an AI agent. The version it was last tested on is at the top of `SKILL.md`.

Live editing: start the app with `--control 47823` (e.g. in its `.desktop` launcher; on the Flatpak, run
`flatpak run ai.storyteller.gridcraft --control 47823`, not tested on the Flatpak), then register
`claude mcp add gridcraft -- gridcraft-cli mcp --connect 47823`. Headless use needs only `gridcraft-cli`
(extract it from the AppImage, or on the Flatpak link the wrapper as in Setup in `SKILL.md`). Without the app running the MCP server reports "failed to connect";
`gridcraft-cli send 47823 …` works as soon as the port is open.
