# PdfCraft reference: the live app (control channel)

Part of the pdfcraft skill. The short front page is `../SKILL.md`. Verified 2026-11-04 on **PdfCraft 0.18.2** and re-checked 2026-12-01 on **0.23.1** and 2026-12-02 on **0.23.2** (see the change sections at the end), with the
app running on a private headless display (see "Running the app where the user cannot see it").

## Connecting

- Start: `pdfcraft --control PORT --control-token-file FILE [file.pdf]` (PORT 0 = a free port; the app writes a random token
  to FILE, mode 600, and logs its path; keep it in a private folder) and listens on 127.0.0.1. Drive it with
  `pdfcraft-cli ui --control PORT --control-token-file FILE <method> key=value …`. (0.18.2 took `--control FILE`; the app binary of 0.23.1 only knows PORT.)
- Methods (the list comes back in the error for an unknown method): `state`, `inspect`, `click`, `focus`, `resize`,
  `move`, `drag` (removed in 0.23.1), `type`, `key`, `command`, `commands`, `set`, `open`, `screenshot`, `quit`.
  - `state`: JSON of the window: `active` document (page, fit, layout, zoom, selection, find), `documents`, `dialog`,
    `notice`, `theme`, panels, `quick_tool`, `pending_opens`, `window`. `inspect [query=TEXT]`: widgets with ids, roles,
    labels and rects (176 on the start screen).
  - `command id=<ui id>` runs one of the **238 UI command ids** on 0.23.2 (235 in 0.23.1, 213 in 0.18.2) listed by `commands` (id, label, menu, shortcut, enabled).
    These are not the 189 engine tools; headless, the same registry is `command_list`/`command_run`.
  - `open path=/abs/file.pdf` opens a file **without a file chooser** — use it instead of `file.open`.
  - `set key=theme value=light|dark|system` (lowercase). `key key=F 'modifiers={"ctrl":true}'` (an object on 0.23.2; `modifiers=ctrl` is refused; egui key names; `Ctrl+F` is
    refused as a key name). `click id=<widget id>` or `x= y=` — a `label=` must match exactly; get ids from
    `inspect query=Find`. `drag from=[x,y] to=[x,y]` (points), `resize width= height=` (320–8192), `type text=` needs a
    focused field. `screenshot --out x.png`.
- **Check `state.active` first.** With no active document (`active: null`, e.g. after tabs were closed) every
  command answers success and changes nothing; an earlier sweep lost 170 results this way. Re-open with `open path=`.
- **Never send the chooser commands in an unattended run:** they open the desktop's native file dialog, which appears on
  the user's real screen even when the app runs on a hidden display, and a pending dialog makes later `file.*`/`create.*`
  commands answer "Another file dialog is still open". Chooser commands: `create.file`, `file.open`, `file.open_recent`, `file.pin_folder`, `form.merge_data`, `measure.export`, `ocr.recognize_batch`, `create.multiple`, `create.multiple_separate`, `create.images`, `file.save_as`, `file.properties`, `file.word_count`, `export.image`, `optimize.reduce`, `optimize.advanced`, `export.text`, `export.docx`, `export.pptx`, `export.html`, `export.rtf`, `export.all_images`, `protect.password`, `protect.properties`, `comment.import`, `comment.export`, `form.import_data`, `form.export_data`, `edit.attach`, `edit.image`, `page.insert`, `page.replace`. Treat any other command that reads or writes a file you did not name as one of them, and check `state.pending_opens` after each run.
- Settings are saved to the app's config (theme, recent files, last views): run test instances with their own `HOME`/XDG folders.

## Running the app where the user cannot see it

`<repo>/tools/hidden-display` does everything below in one command, for Flatpaks (see `<repo>/tools/README.md`). There the
app's own `screenshot` was unreliable (2026-12-21, 0.23.2 Flatpak: one of seven tries worked, the others timed out with `no frame
was presented`): save the file and use `pdfcraft-cli render` to look at a page. Editing, reading and saving worked.

GNOME on Wayland gives scripts no way to put a window on another workspace. Instead run a private compositor and start
the app on its X display (the Wayland socket alone does not draw frames, so screenshots time out).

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
  XDG_CACHE_HOME="$D/home/.cache" pdfcraft.appimage --control 0 --control-token-file "$D/token" "$D/test.pdf" > "$D/app.log" 2>&1 </dev/null &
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

## UI commands verified (state, dialog or pixel change read back; dialogs closed with Escape)

- **a11y:** `a11y.alt_text` (Add alternate text…) → dialog AltText; `a11y.autotag_fields` (Tag form fields) → state: right_panel, side_panels.side_panel; `a11y.check` (Check for accessibility…) → dialog AccessibilityOptions; `a11y.find_untagged` (Find untagged content) → state: right_panel, side_panels.side_panel; `a11y.reading_options` (Change reading options…) → dialog Properties(Advanced)
- **actions:** `actions.distribution` (Prepare for distribution…) → dialog "ActionWizard"; `actions.optimize_scans` (Optimize scanned documents…) → dialog "ActionWizard"; `actions.wizard` (Action Wizard…) → dialog "ActionWizard"
- **app:** `app.preferences` (Preferences…) → dialog "Preferences"
- **bookmark:** `bookmark.add` (New bookmark) → state: right_panel, side_panels.side_panel; `bookmark.from_text_styles` (New bookmarks from text styles…) → dialog BookmarksFromTextStyles
- **comment:** `comment.arrow` (Draw an arrow) → state: quick_tool; `comment.attach` (Attach a file) → state: quick_tool; `comment.callout` (Add a callout) → state: quick_tool; `comment.caret` (Insert text) → state: quick_tool; `comment.circle` (Draw an oval) → state: quick_tool; `comment.cloud` (Draw a cloud) → state: quick_tool; `comment.eraser` (Erase drawings) → state: quick_tool; `comment.freehand_highlight` (Freehand-Highlight) → state: quick_tool; `comment.freetext` (Add a text box) → state: quick_tool; `comment.highlight` (Highlight text) → state: quick_tool; `comment.ink` (Draw freehand) → state: quick_tool; `comment.line` (Draw a line) → state: quick_tool; `comment.list` (Comments panel) → state: right_panel, side_panels.side_open, side_panels.side_panel; `comment.note` (Add a sticky note) → state: quick_tool; `comment.polygon` (Draw a polygon) → state: quick_tool; `comment.polyline` (Draw connected lines) → state: quick_tool; `comment.replace` (Replace text) → state: quick_tool; `comment.square` (Draw a rectangle) → state: quick_tool; `comment.squiggly` (Squiggly underline text) → state: quick_tool; `comment.stamp` (Add a stamp) → state: left_panel; `comment.strikeout` (Strikethrough text) → state: quick_tool; `comment.underline` (Underline text) → state: quick_tool
- **create:** `create.blank` (New blank PDF) → state: active.doc; `create.clipboard` (Create PDF from clipboard) → state: notice; `create.file` (Create PDF from file…) → **opens a native file chooser**
- **doc:** `doc.compare` (Compare files…) → dialog CompareFiles
- **edit:** `edit.advanced_search` (Advanced search…) → state: right_panel, side_panels.side_panel; `edit.background` (Add background…) → dialog Marks(Background); `edit.bates` (Add Bates numbering…) → dialog Marks(HeaderFooter); `edit.column_select` (Column select) → state: quick_tool; `edit.edit_text` (Edit text & images) → state: quick_tool; `edit.find` (Find…) → state: find_open; `edit.header_footer` (Add header & footer…) → dialog Marks(HeaderFooter); `edit.link` (Add or edit links) → state: quick_tool; `edit.snapshot` (Take a snapshot) → state: quick_tool; `edit.text` (Add text) → state: left_panel, quick_tool; `edit.watermark` (Add watermark…) → dialog Marks(Watermark)
- **file:** `file.close` (Close file) → state: doc, pages_on_screen, documents; `file.close_all` (Close all) → state: close_prompt; `file.open` (Open…) → **opens a native file chooser**; `file.open_recent` (Open Recent) → **opens a native file chooser**; `file.pin_folder` (Pin folder to Home…) → **opens a native file chooser**
- **form:** `form.add.button` (Add a button) → state: quick_tool; `form.add.checkbox` (Add a checkbox) → state: quick_tool; `form.add.combo` (Add a drop-down list) → state: quick_tool; `form.add.date` (Add a date field) → state: quick_tool; `form.add.image` (Add an image field) → state: quick_tool; `form.add.list` (Add a list box) → state: quick_tool; `form.add.radio` (Add a radio button) → state: quick_tool; `form.add.signature` (Add a digital signature field) → state: quick_tool; `form.add.text` (Add a text field) → state: left_panel, quick_tool; `form.add.text_table` (Add text field table) → state: quick_tool; `form.calculation_order` (Calculation order) → state: left_panel; `form.fields` (Form fields panel) → state: right_panel, side_panels.side_panel; `form.merge_data` (Merge data files into spreadsheet…) → **opens a native file chooser**; `form.prepare` (Prepare a form) → state: left_panel
- **measure:** `measure.area` (Measure area) → state: quick_tool; `measure.distance` (Measure distance) → state: quick_tool; `measure.export` (Export measurements as CSV) → **opens a native file chooser**; `measure.perimeter` (Measure perimeter) → state: quick_tool
- **ocr:** `ocr.enhance_camera` (Enhance camera image) → state: quick_tool; `ocr.recognize` (Recognize text…) → dialog RecognizeText; `ocr.recognize_batch` (Recognize text in multiple files…) → **opens a native file chooser**
- **page:** `page.boxes` (Set page boxes…) → dialog PageBoxes; `page.combine` (Combine files…) → state: active document switched; `page.copy` (Copy pages) → state: notice; `page.crop` (Crop pages) → state: organize, viewport, quick_tool; `page.cut` (Cut pages) → state: notice; `page.duplicate` (Duplicate pages) → state: notice; `page.extract` (Extract pages…) → dialog Extract; `page.insert_blank` (Insert blank page) → state: page, selected_pages, documents; `page.number` (Number pages…) → dialog NumberPages; `page.organize` (Organize pages) → state: organize, viewport; `page.paste` (Paste pages) → state: active.selected_pages; `page.properties` (Page properties…) → dialog PageProps; `page.rotate_dialog` (Rotate pages…) → dialog RotatePages; `page.split` (Split document…) → dialog Split
- **protect:** `protect.remove_hidden` (Remove hidden information…) → dialog RemoveHidden
- **redact:** `redact.mark` (Redact text and images) → state: left_panel, quick_tool; `redact.pages` (Redact pages…) → dialog RedactPages; `redact.properties` (Redaction properties…) → dialog RedactProps; `redact.sanitize` (Sanitize document…) → dialog Sanitize; `redact.search` (Find text and redact…) → dialog RedactSearch
- **sign:** `sign.certify` (Certify (visible signature)) → state: quick_tool; `sign.certify_invisible` (Certify (invisible signature)) → dialog Sign; `sign.digital` (Digitally sign) → state: quick_tool; `sign.fill.check` (Fill & Sign: checkmark) → state: quick_tool; `sign.fill.cross` (Fill & Sign: cross) → state: quick_tool; `sign.fill.date` (Fill & Sign: date) → state: quick_tool; `sign.fill.dot` (Fill & Sign: dot) → state: quick_tool; `sign.fill.initials` (Fill & Sign: initials) → dialog Signature; `sign.fill.initials.change` (Fill & Sign: change initials) → dialog "Signature"; `sign.fill.line` (Fill & Sign: line) → state: quick_tool; `sign.fill.signature` (Fill & Sign: sign) → dialog Signature; `sign.fill.signature.change` (Fill & Sign: change signature) → dialog "Signature"; `sign.fill.text` (Fill & Sign: add text) → state: quick_tool; `sign.validate` (Validate all signatures) → state: right_panel, side_panels.side_panel
- **standards:** `standards.pdfa` (PDF/A…) → dialog PdfA
- **tools:** `tools.document_js` (Document JavaScripts…) → dialog DocumentJs; `tools.js_console` (JavaScript console…) → dialog JsConsole
- **ui:** `ui.dock.reset` (Reset side panels) → state: left_panel,side_panels.tools_open
- **view:** `view.continuous` (Continuous scrolling) → state: continuous; `view.fit_one_page` (Fit one full page) → state: continuous, fit; `view.fit_visible` (Fit visible) → state: fit; `view.fit_width_scrolling` (Fit to width scrolling) → state: continuous, layout, pages_on_screen, zoom_percent; `view.full_screen` (Full screen mode) → state: fit, pages_on_screen, viewport, zoom_percent, quick_tool, window.height, window.width; `view.hand_tool` (Hand) → state: quick_tool; `view.layout.cover` (Show cover page in two-page view) → state: pages_on_screen; `view.layout.two_up` (Two-page view) → state: layout, pages_on_screen, zoom_percent; `view.marquee_zoom` (Marquee zoom) → state: quick_tool; `view.next_tab` (Next tab) → state: active document switched; `view.page_gaps` (Show gaps between pages) → state: page_gaps, pages_on_screen, zoom_percent; `view.palette` (Find tools and commands…) → state: palette_open; `view.previous_tab` (Previous tab) → state: active document switched; `view.read_mode` (Read mode) → state: mode, right_panel, side_panels.side_open, side_panels.side_panel; `view.select_tool` (Select) → state: quick_tool; `view.side_panel` (Show or hide the side panel) → state: right_panel,side_panels.side_open,side_panels.side_panel; `view.theme` (Switch light / dark theme) → state: theme,theme_preference; `view.theme.dark` (Dark gray) → state: theme,theme_preference; `view.theme.light` (Light gray) → state: theme,theme_preference; `view.theme.system` (Use system setting) → state: theme,theme_preference; `view.tools_pane` (Show or hide the Tools panel) → state: left_panel,side_panels.tools_open

- **Second pass (needed a document, selection or undo history first):** `a11y.autotag` → tags the document (documents changed; tag tree in the side panel); `a11y.report` → opens the accessibility report in the side panel ("The checker found N problems…"); `a11y.tags` → opens the Tags side panel; `help.about` → dialog About; `help.shortcuts` → dialog Shortcuts; `measure.info` → opens the measurement info panel (left_panel); `page.delete` → deletes the selected page (documents: pages −1); `page.rotate` → rotates the current page (page size on screen swaps); `page.rotate_ccw` → rotates counter-clockwise; `print.dialog` → dialog Print (nothing was printed); `sign.panel` → opens the Signatures side panel; `edit.redo` → redoes the last undone step ("Redid …"); `file.save` → saves in place ("Saved live.pdf")

Not verified live (ran, but no state, dialog or pixel change could be tied to them, or skipped): `bookmark.from_structure` `comment.export` `comment.flatten` `comment.hide_all` `comment.import` `comment.summarize` `edit.attach` `edit.background.remove` `edit.background.update` `edit.copy` `edit.header_footer.remove` `edit.header_footer.update` `edit.image` `edit.links_from_urls` `edit.remove_links` `edit.undo` `edit.watermark.remove` `edit.watermark.update` `file.clear_recent` `file.revert` `form.clear` `form.detect` `form.export_data` `form.field.properties` `form.flatten` `form.import_data` `form.tab_order.column` `form.tab_order.row` `form.tab_order.structure` `help.app_page` `help.check_updates` `help.discord` `help.github` `help.website` `measure.scale` `measure.snap` `page.insert` `page.replace` `page.reverse` `protect.remove` `protect.unlock` `redact.apply` `redact.clear` `sign.fill.initials.remove` `sign.fill.signature.remove` `ui.panel` `view.focus_page_input` `view.layout.single` `view.next_view` `view.previous_view`.
Skipped on purpose: print, quit, help/website links, and the chooser commands above.

## 0.23.1 changes (checked 2026-12-01 on a private mutter display, invented PDF, by a DeepSeek session; screenshots looked at here)

- **Methods:** `drag` now answers "unknown method". Pointer input is `move`/`click` (with `count`, `hold`, `button`, `page`, `coordinates`),
  `release` and `wheel`; new methods `ime` (preedit/cursor/commit), `drop`, `capsLock`, `dialog.*`, `pick`, `window`, `dock.apply`,
  `dock.reset`, `panel`. `pick` looks meant to answer file choosers; it was not run (untested, never send chooser commands).
- **22 new UI command ids, none removed (213 → 235):** `comment.copy`, `comment.paste`, `edit.replace`, `ocr.correct`, `ocr.enhance`,
  `prepress.convert_colors`, `prepress.hairlines`, `prepress.marks`, `prepress.marks.remove`, `view.first_page`, `view.last_page`,
  `view.next_page`, `view.previous_page`, `view.rotate.ccw`, `view.rotate.cw`, `view.split`, `view.toggle_interface`,
  `view.zoom.actual_size`, `view.zoom.fit_width`, `view.zoom.in`, `view.zoom.out`, `view.zoom.page_level`. Seen working:
  `view.zoom.fit_width` (fit = Width, 73%), `view.zoom.in` (73 → 100 → 200 %). The other new ids were listed, not run.
- **`ui screenshot` timed out twice (60 s) on 0.23.1 under mutter 51.1 headless**, although the app kept repainting. Workaround that
  works at once: ImageMagick `import -window <id of the app's X11 window>` on the private Xwayland display. Not tried on a second display.
- **Dialogs and the control channel:** `state.dialog` reports `null` for some open dialogs (Find text and redact, Recover Unsaved Work,
  Lock your signature into the page?). The recovery prompt and the signature-lock prompt ignore control input (Escape returns
  "input cancelled: the active document or focus changed…", `click id=` does nothing), so "close with Escape" no longer covers every
  modal. Ordinary in-window dialogs (About, Shortcuts, Extract, Split, Boxes, Number pages, Redact pages, page properties) still close
  with a click on their button. **Preferences is its own X11 window**: Escape and control clicks do not close it and `inspect` does not
  list its widgets (it was closed with `WM_DELETE_WINDOW` via Xlib).
- **A killed instance leaves "Recover Unsaved Work" on the next start** (folder `…/pdfcraft/Recovery` under the app's own XDG state);
  it blocks input. Empty that folder in the test HOME before launching. `quit` did not stop the app twice (port stayed bound): kill it by
  its exact PID from `ss -ltnp`, never `pkill -f`.
- **Release items seen live:** a paragraph edited with `edit.edit_text`, then a click on a blank part of the page and `file.save`, was
  in the saved file (`pdfcraft-cli text` read the new words). Rotating page 1 in Organize Pages redrew its thumbnail as landscape with
  rotated text, pages 2–3 unchanged (looked at both screenshots). Add Text's font box offered document and installed fonts
  (typing "Cantarell" listed "Cantarell-Bold", which applied); typing "Noto Sans Bengali" gave "No fonts match" (the installed file is a
  variable font, which the headless `text_font_import` also refuses), and Bengali text in a font without those glyphs shows the warning
  "The PDF text fonts can't draw …". Zoom anchoring was not settled (72 → 100 kept the page's top-left, 100 → 200 matched the viewport centre).
- **Not verified live:** where the Custom reading colours editor sits (`a11y.reading_options` opens Document Properties > Advanced with no
  colour controls; the config has an empty `[view.reading_colors]`), a drawn or typed signature on a rotated page (the lock prompt blocked the save).
- **MCP:** `pdfcraft-cli mcp` answers protocol 2025-06-18 with 217 tools; `doc_open`, `doc_info`, `text_extract`, `doc_close` returned correct content.

## 0.23.2 changes (checked 2026-12-02 on a private mutter display, invented PDF, by DeepSeek sessions; screenshots looked at here)

- **3 new UI command ids, none removed (235 → 238):** `view.rulers` (View › Rulers, Ctrl+R; rulers along the top and left edges),
  `view.full_screen_with_menu_bar` (F11; full screen that keeps the menu bar, tools and page layout), `optimize.audit` (Audit space
  usage…). All three ran with before/after reads. Control methods unchanged; `drag` is still gone.
- **`key` modifiers are a JSON object:** `key key=R 'modifiers={"ctrl":true}'`; `modifiers=ctrl` answers "modifiers must be an object".
- **`ui screenshot` still times out** (30 s). `import -window <id>` works, but the frame can be **stale**: send a control `move` first.
- **Input only through the control channel:** XTest/Xlib clicks do not reach the app on the private display, so Preferences (its own
  X11 window, invisible to `inspect`) cannot be operated; close it with `WM_DELETE_WINDOW`. The 110 %/115 % Interface sizes were not seen.
- **`ui type` is lost when another field has focus** (e.g. the Find bar). Recipe: `edit.text` → control click on the page → `inspect`
  shows the `MultilineTextInput` with `focused: true` → `type` → Done → `file.save`.
- **Release items seen live:** Greek and Cyrillic Add Text drew and saved with the bundled Inter (headless `text` read them back);
  choosing a document font that cannot encode them keeps the draft editable; clicking the current All tools tab brings a closed
  Tools panel back. No page-size label widget was found.
- **Forms:** click a field, type, click the next, type, Tab to a third, type, `file.save`: all three values were in the saved file.
- **Stamp on a zoomed, offset page** (200 %, page top off-screen): the stamp is centred on the clicked point (saved `/Rect` checked
  with qpdf). `comment_list` gives annotation rects top-down (y = page height − y), so compare with `/Rect`, not with it.
- **Compress a PDF › Audit space usage** opens the Space Audit dialog (`state.dialog` = `space-audit`).
- **Signature lock prompt answers a control click now** (coordinate click on "Lock and save"; 0.23.1 ignored it). The locked signature
  sits upright for the reader on a rotated page. Fill & Sign **prefills the signer name with the OS login name**: clear the field
  before typing, or the login name ends up in the signature. `state.dialog` still reports `null` for Create signature and the lock prompt.
- **`quit` stops the app now** (`quitting: true`, port freed at once).
- **The window does not repaint after control-driven changes** (open, tab switch, most commands) until an input event arrives;
  send `move` or `wheel` before every capture, and trust `state` over a screenshot.
- **`pick`** answers a pending native chooser: exactly one of `files`, `folder`, `save`, `cancel`; with none pending `pick cancel=true`
  answers `{"answered":"next"}` and changes nothing. Not tried against a real chooser.
- **Not reproduced:** selection actions staying after Highlight (the toolbar vanished within 0.3 s, twice); drag-selecting OCR words
  (press `click hold=true` + `move` + `release` selected nothing, even on normal text; double-click selects a word on normal text only);
  Bengali Add Text (only variable Noto Sans Bengali installed); the Custom reading colours editor (Preferences cannot be operated).
  Add Text's font picker is now a dropdown whose search box ignored control clicks and typing.
