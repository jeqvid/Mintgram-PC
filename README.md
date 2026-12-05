# Nullgram PC

Nullgram for Windows: a custom Telegram client based on [Telegram Desktop](https://github.com/telegramdesktop/tdesktop).

This repo doesn't hold a full copy of Telegram Desktop. It holds the Nullgram changes as patches, and the build downloads Telegram Desktop and applies them.

## Layout

| Path | What it is |
|---|---|
| `TDESKTOP_VERSION` | The Telegram Desktop release Nullgram is built on (a tag such as `v7.5.1`). |
| `patches/` | Nullgram's changes, applied in order. |
| `branding/icon.png` | The app icon (see `branding/README.md`). |
| `scripts/apply_icon.py` | Turns `icon.png` into every icon size Windows uses. |
| `.github/workflows/build-windows.yml` | The Windows build. |

## What the patches change

- **0001 branding**: the app is called Nullgram (window title, tray, notifications, and the Task Manager name); the process is `Nullgram.exe`; it keeps its own data folder (`%APPDATA%\Nullgram`, or `tdata` next to the exe) and its own taskbar group and autostart entry, so it runs alongside official Telegram without clashing.
- **0002 settings section**: a **Nullgram Settings** row at the top of Settings, which opens an empty section for future client options.

The build also turns off auto-update, since that would replace Nullgram with official Telegram, and turns off crash reports to Telegram.

## Building

Every push to `main` starts a build, or you can start one from **Actions → Build Nullgram (Windows) → Run workflow**. When it finishes, download **Nullgram-windows-x64** from the run's **Artifacts** section, unzip it, and run `Nullgram.exe`.

The build needs a repository secret called `API_HASH`, set to the api_hash from my.telegram.org. The api_id is set in the workflow file.

**The first build is slow.** The *Libraries* job compiles all of Telegram Desktop's dependencies, which can take most of GitHub's 6-hour job limit. If it runs out of time, its progress is saved, so open the run and click **Re-run failed jobs** to pick up where it stopped. After the libraries are cached once, builds only compile Nullgram itself.

## License

Telegram Desktop is licensed under GPLv3 with an OpenSSL exception, and so is Nullgram. See the [Telegram Desktop LEGAL file](https://github.com/telegramdesktop/tdesktop/blob/master/LEGAL).
