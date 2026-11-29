# Changes between versions

> **Versions:** baseline SoundCraft 0.18.0 (2026-11-06): 483 command ids, all run once headless
> (see `command-catalogue.md`). When a newer CLI is installed, diff `soundcraft-cli commands --json` ids and
> `params` against this baseline, run the new ids, and add a section here per version.

## 0.20.0 (checked 2026-11-11, from 0.18.0; 0.19.0 not tested on its own)
483 ids, none added or removed; 5 parameter docs changed in wording only (Beat Analysis, MusicXML, Punch Recording, Tempo Sync). Two recipes (demo bounce: 16,095,306 bytes, peak −4.347 dBFS, −19.371 LUFS; convert to 44.1 kHz/16-bit) are identical on both CLIs.

## 0.20.1 (checked 2026-11-15, from 0.20.0)
483 ids, none added or removed; audio formats now come from the shared craft-audio library. `info` / `convert` read **AC-3, E-AC-3 (`.ac3`, `.eac3`, `.ec3`), Opus, MOV, MKA and MPA** in addition to the old list (0.20.0 refused AC-3 with "no suitable format reader found"); `.aifc` is now listed as a write format (it already worked, but writes plain uncompressed AIFF data under the `.aifc` name).
- Compressed inputs report exact frame counts: Opus 96312 to 96000, AAC in MOV 97280 to 96000 for a 2 s tone; the "skipped bytes of junk" warning on `.mov` is gone. MP3 unchanged.
- An AC-3 file converted to WAV decodes to real audio (checked with ffprobe and peak/RMS), 24-bit stereo by default.
- A FLAC inside `.mka` now reports `"format":"Other"` instead of `"Flac"` (label only). `.wav` to `.wav` is byte-identical on both CLIs.
Not tested: 5.1 AC-3, opus or mka inside a `.scraft` session, recording.

## 0.21.0 (checked 2026-11-29, from 0.20.1)
485 ids: 2 added (`file.preview_aaf`, `file.import_aaf`), none removed, 5 parameter docs changed. Checked headless on old and new CLI (`SOUNDCRAFT_NO_PREFS=1`, demo session).
- **`mix.pan` needs `index` on a stereo track** (0 = left panner, 1 = right). Without it: "`Pad` is stereo: give `index` 0 (left channel) or 1 (right channel)"; 0.20.1 silently moved channel 0. Mono track: only `index` 0 ("`Kick` is mono: its only panner is `index` 0"), omit it freely. Scripts that pan a stereo track with no `index` now fail.
- **`track.mute_sends` toggles when `mute` is omitted** (true, false, true ...) and replies `{"mute":..,"sends":n}`; 0.20.1 always returned `mute:true`.
- **`track.input` takes `MIDI:<channel 1-16 or *>:<device or *>`** on MIDI and instrument tracks (read back as `{"Hardware":"MIDI:1:*"}`). 0.20.1 treated the string as a bus name and silently created a bus called `MIDI:1:*`. No validation: channel 17 and an audio track are accepted.
- `mix.send`: `level_db` range -144..12, default -144 (silent), re-targeting without `level_db` keeps the level. Same behaviour as 0.20.1; only the doc text changed.
- `video.list`: when the movie file is gone it now reports `file_found:false, offline:"file not found"` (0.20.1: `offline:null`).
- **AAF import:** `file.preview_aaf {path, media_dir, composition?}` is read-only and returns a plan; `file.import_aaf {plan, media_dir, selected:[track indices], media?: copy, mapping?: absolute|relative, offset_samples?}` makes new undoable tracks. No AAF file could be made or found here, so the real parse is NOT tested; refusals: empty file "not an AAF structured-storage file: Invalid CFB file", missing path "No such file or directory", no `media_dir` "media_dir required", no plan "`plan` from file.preview_aaf is required". With a hand-built plan (schema_version, name, sample_rate, timecode_start [num,den], sources, tracks with clips as [num,den] rationals) the import mechanics worked: one track and clip, bounce peak -14.16 dBFS, `edit.undo` removed it. `media`/`mapping`/`offset_samples` untried.
