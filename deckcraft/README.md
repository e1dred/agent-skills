# deckcraft skill

Working notes for driving [DeckCraft](https://github.com/storytold/deckcraft) from an AI agent. The version it was last tested on is at the top of `SKILL.md`.

Live editing: start the app with `--control 47824`, then register
`claude mcp add deckcraft -- deckcraft-cli mcp --connect 127.0.0.1:47824`. On the Flatpak, start it with
`flatpak run ai.storyteller.deckcraft --control 47824` (not tested on the Flatpak). Headless use needs only `deckcraft-cli`
(extract it from the AppImage, or on the Flatpak link the wrapper as in Setup in `SKILL.md`). `deckcraft-cli app --port 47824 …` works whenever the port is open.
