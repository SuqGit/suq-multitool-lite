# suq_multitool lite

The lightweight fork of [suq_multitool](https://github.com/SuqGit/suq-multitool) — same download/organize toolbox, trimmed for the weakest PCs possible.

**Current version: 1.5.5-lite** · [Download](https://github.com/SuqGit/suq-multitool-lite/releases/latest)

## Why lite exists

Built for old hardware and antivirus-sensitive machines:

- **~30% less RAM** than the full build (48 MB vs 69 MB with the window open)
- **Folder build, no UPX, no temp extraction** — starts instantly, cleanest antivirus profile of any build
- **Zero startup network calls** — no update check, no telemetry, nothing phones home
- Portable: unzip anywhere, run `suq_multitool_lite.exe`, no installer, no admin rights

## What's included

| Tab | What it does |
|---|---|
| yt-dlp | YouTube / X / Facebook downloads (uses yt-dlp + ffmpeg, fetched on demand) |
| Rename | Plex file-naming: Clean up mode (scan/preview/apply/undo) + Show builder (sorts loose episode files into `Show/Season XX/` libraries) |
| Compress | VideoProc-style compressor: set a target size per file, ffmpeg forces the output under it |
| Quick | Quick actions |
| Links | Link index (add, scan, re-check, export/import CSV) |
| Gofile | Gofile downloads |
| TitanCloud | TitanCloud pack downloads |
| Archive.org | Archive.org item downloads |
| Settings | Themes (light/dark), accent colors, options |

## What's removed

| Removed | Why |
|---|---|
| Transfer.it download tab | heavy dependency chain (websockets/httpx/crypto) |
| Upload tab | same |
| Mega tab | same |
| Auto-updater | saves startup network calls; update manually by downloading a new zip |
| Tray icon (pystray) | one more dependency; closing the window just exits |

Those three tabs show a small stub explaining they're not in the lite build. Use the [full suq_multitool](https://github.com/SuqGit/suq-multitool) for them.

## System requirements

- Windows 10/11 **64-bit**
- ~1–2 GB RAM works (that's the point)
- ~30 MB free disk
- No Python, no .NET, no admin rights
- Internet only for the download tabs

## Install

1. Download `suq_multitool_lite.zip` from the releases page
2. Unzip anywhere (your own folder, not Program Files)
3. Run `suq_multitool_lite\suq_multitool_lite.exe` — keep the `_internal` folder next to it

If Windows SmartScreen warns, click *More info → Run anyway*. This build avoids the packed-exe patterns that trip antivirus heuristics, but it is unsigned.

## Building from source

```
pip install pyinstaller
pyinstaller suq_multitool_lite.spec --noconfirm --distpath dist_dir
```

The result lands in `dist_dir/suq_multitool_lite/`.

---

Fork of [SuqGit/suq-multitool](https://github.com/SuqGit/suq-multitool) — full features, auto-update, Transfer.it/Upload/Mega included there.
