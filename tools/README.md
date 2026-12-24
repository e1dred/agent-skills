# Tools for the Craft Flatpaks

`craft-cli` runs their command-line tools; `hidden-display` runs their windows where the user does not see them.

## craft-cli

`tools/craft-cli` runs a Craft app's command-line tool inside its Flatpak (`ai.storyteller.<app>`). It is one small
Python 3 script (standard library only). The name of the link it is run through picks the app: `wordcraft-cli`
runs `wordcraft-cli` inside `ai.storyteller.wordcraft`, `gridcraft-cli` runs `gridcraft-cli` inside
`ai.storyteller.gridcraft`, and so on. A link named `genoffice` runs GenOffice's CLI in
its Flatpak; there the wrapper also sets `GENOFFICE_APP_BIN=/app/bin/genoffice`, because PDF export and rendering crash without it.

## One-time setup

From a clone of this repo, for each app you want (`wordcraft gridcraft deckcraft photocraft cadcraft pdfcraft
filmcraft lightcraft vectorcraft designcraft soundcraft effectcraft`):

```sh
mkdir -p ~/.local/bin
ln -s <repo>/tools/craft-cli ~/.local/bin/<app>-cli
```

For example, `ln -s ~/agent-skills/tools/craft-cli ~/.local/bin/wordcraft-cli`. Keep `~/.local/bin` on `PATH`.
If a real `<app>-cli` from an AppImage already has that name, move it aside first, or put the link in another
folder on `PATH` under that name.

## What a run shares

The Flatpaks can open only a few folders. The wrapper gives each run the folders of the files named on its
command line, for that run only. It adds `--filesystem=<folder>` for each such folder (read and write), changes
the working folder when the command line names a file under it, and then runs:

```sh
flatpak run --command=<app>-cli --filesystem=<folder> ai.storyteller.<app> <your arguments>
```

It never shares the home folder itself, `/`, or hidden folders in home. A file directly in one of those is
shared alone, and it must already exist. So give input and output paths as real paths on the command line.

**Paths written only inside a script or JSON file are not shared.** The wrapper reads only the command line.
In `--cmd 'x={"path": "..."}'` the quoted, absolute path is seen, but a path that appears only inside a file
passed to `--script`, `--commands`, `--root` or any other option is not. Keep those files in the script's own
folder (or below it), which is shared, or run `flatpak run` yourself with one `--filesystem=<folder>` for each folder.
A folder given as an argument, such as PdfCraft's `--root DIR`, is shared too.

`CRAFT_CLI_DEBUG=1 wordcraft-cli run ...` prints the `flatpak run` command instead of running it.

**Pipes.** A CLI that gets its paths over stdin (`<app>-cli mcp`) names no files on the command line. It reaches only the Flatpak's
own folders (table below), so work there, or run `flatpak run` yourself with `--filesystem=<folder>`.

**The skills' own scripts** look for a CLI in this order: their environment variable (`WORDCRAFT_CLI`, `CADCRAFT_CLI`, `PCCLI`, …),
`~/AppImages/<app>-cli`, then `<app>-cli` on `PATH`, which is where the link goes.

## Without this repo's `tools/` folder

A skill copied on its own has no `tools/` folder. Run the Flatpak directly and add one `--filesystem` for
every folder the command must read or write:

```sh
flatpak run --command=wordcraft-cli --filesystem="$PWD" ai.storyteller.wordcraft run --script job.json --print
flatpak run --command=pdfcraft-cli --filesystem="$PWD/out" ai.storyteller.pdfcraft run --script steps.json --root "$PWD/out" --report
```

Some apps already reach common folders without `--filesystem`; these were the permissions on the computer
checked on 2026-12-21 (`flatpak info --show-permissions ai.storyteller.<app>`), and they can differ on another
install:

| App | Folders the Flatpak already reaches |
|---|---|
| cadcraft | Documents, Pictures, shared craft fonts (read only) |
| deckcraft | Documents, shared craft fonts (read only) |
| designcraft | Documents, Pictures, `~/.cups` (read only), shared craft fonts (read only) |
| effectcraft | Documents, Pictures, Videos, shared craft fonts (read only), ArtCraft versions (read only); also `talk org.freedesktop.Flatpak` (checked 2026-12-23) |
| filmcraft | Pictures, Videos, Music, `/media`, `/mnt`, `/run/media`, shared craft fonts (read only) |
| gridcraft | Documents, Downloads, `~/.cups` (read only), shared craft fonts (read only) |
| lightcraft | Pictures, shared craft fonts (read only) |
| pdfcraft | Documents, Downloads, `~/.cups` (read only), shared craft fonts (read only) |
| photocraft | Documents, Pictures, `~/.cups` (read only) |
| soundcraft | Music, `~/.vst3` (read only), `~/.clap` (read only), shared craft fonts (read only) |
| vectorcraft | Pictures, `~/.fonts` (read only), `~/.cups` (read only) |
| wordcraft | Documents, Pictures, `~/.cups` (read only), ArtCraft versions (read only); also `talk org.freedesktop.Flatpak` (checked 2026-12-23) |

"Shared craft fonts" is `~/.local/share/craft-fonts` (`xdg-data/craft-fonts:ro`).

## Flatpak settings and state

Inside the Flatpak, `$XDG_CONFIG_HOME` is `~/.var/app/ai.storyteller.<app>/config` (checked by running `sh`
inside the vectorcraft and wordcraft Flatpaks); app data goes to `~/.var/app/ai.storyteller.<app>/data` and
cache to `~/.var/app/ai.storyteller.<app>/cache`. So a path written `$XDG_CONFIG_HOME/<app>/...` in a skill
is `~/.var/app/ai.storyteller.<app>/config/<app>/...` on the host. The home folder keeps its usual
paths, but the app sees only the folders listed above plus those a run shares.

## hidden-display: app windows the user never sees

`tools/hidden-display` starts Flatpak apps on a private display, for tests and live control while someone is using the computer. It needs
`mutter` (GNOME), `dbus-run-session`, `flatpak` and `systemd --user`. Copy it to `~/.local/bin`; run it without arguments for help.

```sh
hidden-display start
hidden-display run ai.storyteller.wordcraft --control 47822
hidden-display exec python3 -I <repo>/wordcraft/tools/wcmcp.py '[["type_text",{"text":"Hello"}],["screenshot",{}]]'
hidden-display close wordcraft
hidden-display stop
```

- Run CLIs and helper scripts through `hidden-display exec`. Outside it they do not see the app's keys and temporary files, and calls fail with
  `no control token`, `unauthorized` or `No such file or directory`.
- The apps get their own home, `~/.cache/hidden-display/home`. Put test files in its `Documents`, `Pictures`, … folders.
- Never start a second display by hand with the real `XDG_RUNTIME_DIR`: that unmounted `/run/user/UID/doc` once, and no Flatpak
  could start until `systemctl --user restart xdg-document-portal.service`. `hidden-display check` tests for it.
- FilmCraft needs its token inside the Flatpak: `FLATPAK_ARGS=--env=FILMCRAFT_CONTROL_TOKEN=… hidden-display run ai.storyteller.filmcraft --control 9876`.

## Tested and not tested on the Flatpak

**Headless, 2026-12-21,** 12 CLIs, 75 checks, all passed: create a document, convert or export, read back, paths with spaces,
relative paths, JSON parameters holding paths, and Poppins text to PDF for wordcraft, designcraft and deckcraft.

**Open window, 2026-12-21,** all 12 apps on `hidden-display`: start, connect, edit, read back, save. Screenshots worked in 11 of 12
(PdfCraft's is unreliable there). MCP on the open window answered in 11 (PdfCraft has no such route).

**Not re-run on the Flatpaks:** the rest of the skills' notes, which were collected on AppImages of the same versions.
