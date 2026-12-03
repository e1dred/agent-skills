# SoundCraft live app

Part of the soundcraft skill (front page `../SKILL.md`). Checked on SoundCraft 0.18.0, 2026-11-06, on a private
headless display (the user's own window was not touched).

## Starting and calling it
- `soundcraft.appimage [--demo] [--no-audio] --control PORT` (`0` picks a free port and prints `SOUNDCRAFT_CONTROL_PORT=…`).
  `--no-audio` skips the audio device; playback still runs (see below).
- `soundcraft-cli app --port PORT METHOD_OR_ID '{json}'` prints the reply. Dotted engine ids (`track.color`) are
  shorthand for `engine.execute`; `session.inspect`, `ui.*`, `app.quit` are methods.
- Wire format: TCP 127.0.0.1, one JSON object per line: `{"id":1,"method":"engine.execute","params":{"command":"track.new","params":{…}}}`
  → `{"id":1,"ok":true,"result":…}` or `{"ok":false,"error":"…"}`. No token.
- If the user has the app open, ask which port, work in a new blank session, and never `file.close` / `app.quit`
  their window.

## ui.* methods (0.18.0)
| method | params | checked |
|---|---|---|
| `ui.screenshot` | `{path}` | → `{path,width,height}`; 1920×1043 PNG of the edit window |
| `ui.inspect` | `{}` | `window`, `dialog`, `playing`, `position`, `edit_layout.rows` = `[track id, [x0,y0,x1,y1]]` per row and the timeline rect (use them to aim clicks) |
| `ui.set` | any UI state field | `{"window":"Mix"}` switched to the Mix window (screenshot) |
| `ui.menu.list` | `{}` | 512 entries `{command, path}` (e.g. `File > New...`) |
| `ui.menu.invoke` | `{path}` or `{id}` | `"Track > New..."` → `{dialog:"new_tracks", invoked:"track.new"}` (opens the dialog) |
| `ui.key` | `{key, cmd?, shift?, alt?, ctrl?}` | `Escape` closed the New Tracks dialog (`dialog` → null) |
| `ui.click` | `{x, y, button?, count?, cmd?, shift?, alt?, ctrl?}` | a click on the Hats row of the track list selected track 9 (`session.inspect` selection.tracks) |
| `ui.drag` `ui.move` `ui.text` | `{x,y,to_x,to_y,steps?}`, `{x,y}`, `{text}` | accepted (`{}`), no read-back |
| `ui.scroll` `ui.zoom` | — | in the repo docs but **unknown in 0.18.0** ("unknown command") |
An empty `{}` gives a clear error for `ui.menu.invoke` ("menu item `` is not implemented yet") and `ui.key` ("unknown key").

## What needed the window
- `transport.play` in the live app: `ui.inspect` → `playing:true`, `position` 443072 → 515555 after 1.5 s even with
  `--no-audio`; `transport.stop` → `playing:false` and back at 443072 (the start point).
- `track.color {tracks:["Kick"], color:[0,255,0]}`: Kick turned green in the track list and on its Mix strip.
  `"#00ff00"` is refused ("`color` must be [r,g,b] or a palette index").
- `mix.phase_invert` and `mix.solo_safe` reply `{value:true}` but show nothing on the Mix strips and nothing in
  `session.inspect {detail:"full"}` (track keys: automation, automation_mode, clips, format, height, hidden, id,
  inactive, input, inserts, kind, mute, name, output, pan, playlist, playlists, record_arm, sends, solo, surround,
  view, volume_db). Still unverified.

## Hidden display (keeps windows and file choosers off the user's screen)
**Two rules, both required (tested 2026-12-02, mutter 51.1):** give the private session its **own `XDG_RUNTIME_DIR`**,
and start its bus with a config that **activates no services**. Sharing the real runtime dir (`/run/user/$UID`) caused
two real failures: a document portal started on the private bus took over `/run/user/$UID/doc` and removed it on exit,
so every Flatpak on the desktop stopped launching (`bwrap: Can't find source path /run/user/$UID/doc/by-app/…`; fix:
`systemctl --user restart xdg-document-portal.service`), and a native file chooser fell back to `zenity`, which found
the user's own `wayland-0` and opened **on the user's screen**. A private bus address alone does not prevent either.

```sh
D="<private dir>"; mkdir -p "$D/run" "$D/home"; chmod 700 "$D/run"
cat > "$D/bus.conf" <<'CONF'
<!DOCTYPE busconfig PUBLIC "-//freedesktop//DTD D-Bus Bus Configuration 1.0//EN"
 "http://www.freedesktop.org/standards/dbus/1.0/busconfig.dtd">
<busconfig><type>session</type><keep_umask/><listen>unix:abstract=private-display</listen><auth>EXTERNAL</auth>
<policy context="default"><allow send_destination="*" eavesdrop="true"/><allow eavesdrop="true"/><allow own="*"/></policy>
</busconfig>
CONF
setsid -f -- sh -c "echo \$\$ > '$D/mutter.pid'; exec env -u DISPLAY -u WAYLAND_DISPLAY XDG_RUNTIME_DIR='$D/run' HOME='$D/home' \
  dbus-run-session --config-file='$D/bus.conf' -- mutter --headless --wayland --wayland-display=wayland-private \
  --virtual-monitor 1920x1080 > '$D/mutter.log' 2>&1 </dev/null"
sleep 5
N=$(sed -n 's/.*Using public X11 display \(:[0-9]*\).*/\1/p' "$D/mutter.log")      # e.g. :2
AUTH=$(ls -t "$D"/run/.mutter-Xwaylandauth.* | head -1)                            # inside $D/run, not /run/user
MUT=$(ps -eo pid,ppid,comm | awk -v p="$(cat "$D/mutter.pid")" '$2==p && $3=="mutter"{print $1}')
BUS=$(tr '\0' '\n' < /proc/$MUT/environ | sed -n 's/^DBUS_SESSION_BUS_ADDRESS=//p')
env -u WAYLAND_DISPLAY DISPLAY="$N" GDK_BACKEND=x11 XAUTHORITY="$AUTH" DBUS_SESSION_BUS_ADDRESS="$BUS" \
  XDG_RUNTIME_DIR="$D/run" HOME="$D/home" XDG_CONFIG_HOME="$D/home/.config" XDG_DATA_HOME="$D/home/.local/share" \
  XDG_CACHE_HOME="$D/home/.cache" SOUNDCRAFT_NO_PREFS=1 soundcraft.appimage --no-audio --control 47843 > "$D/app.log" 2>&1 </dev/null &
```

- Check: `ls "$D/run"` holds `wayland-private` and the Xwayland auth file and **no `wayland-0`**; the process tree
  under the private `dbus-daemon` is only mutter, Xwayland, mutter-x11-frames and the app (no `xdg-*portal*`, `gvfsd`,
  `fusermount3`, Tracker).
- Keep `WAYLAND_DISPLAY` unset for the app: the app then draws on the private X display (screenshots work), and a
  Wayland fallback can only look inside `$D/run`, where there is no `wayland-0`.
- Stop: quit through the control channel, then `kill` mutter (`$MUT`), the `setsid` shell and the private `dbus-daemon`
  by exact PID; never `pkill -f`, `systemctl` or `fusermount` on the user's services.
- After every run: `mount | grep ' /run/user/'$(id -u)'/doc '` must still show `fuse.portal`, `/tmp/.X11-unix` must be
  back to the sockets that were there before, and `$D/run` must be empty.
- Even so, do not send commands that open a native file chooser unless the run needs it.
Quit with `app.quit` (live app: it exits).

