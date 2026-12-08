# Mintgram for Windows

Mintgram for Windows: a custom Telegram client based on [Telegram Desktop](https://github.com/telegramdesktop/tdesktop), with Ghostgram-style privacy features. It's the PC version of the Mintgram iPhone app.

This repo doesn't hold a full copy of Telegram Desktop. It holds Mintgram's changes as patches, and the build downloads Telegram Desktop and applies them.

## Layout

| Path | What it is |
|---|---|
| `TDESKTOP_VERSION` | The Telegram Desktop release Mintgram is built on (a tag such as `v7.5.1`). |
| `patches/` | Mintgram's changes, applied in order. |
| `branding/icon.png` | The app icon: a green $ on black. |
| `scripts/apply_icon.py` | Turns `icon.png` into every icon size Windows uses. |
| `.github/workflows/build-windows.yml` | The Windows build. |

## What the patches change

1. **Branding**: the app is called Mintgram everywhere (window title, tray, About, welcome screen, notifications, Task Manager), and the program is `Mintgram.exe`. It keeps its own data folder (`tdata` next to the exe, or `%APPDATA%\Mintgram`), taskbar group and autostart entry, so it runs alongside official Telegram.
2. **Mintgram Settings**: a row at the top of Settings. Choices are saved in `tdata/mintgram.json`.
3. **Ghost Mode**, each part a separate switch:
   - Don't send read receipts. Chats are still marked read for you, but not for the sender.
   - Don't send typing and other activity (recording, uploading, choosing a sticker, emoji interactions).
   - Stay offline.
   - Don't mark stories as viewed.
   - Don't mark voice messages, video messages and view-once media as opened.
4. **Anti-Delete**: messages that others delete stay in the chat with a "deleted" label until you close Mintgram.
5. **Messages**: keep the earlier versions of edited messages (right-click an edited message, then **Edit history**), and reveal text spoilers automatically.
6. **Interface**: hide sponsored messages, hide Telegram Premium offers, and add **Copy ID** to the chat list menu. With Ghost Mode on, the chat list menu also has **Send read receipt**, and **Mark as read** sends a real receipt.
7. **Calls**: ask before placing a call, and skip the rating prompt after a call.
8. **Menu and profiles**: Mintgram Settings is also in the side menu. With "Show ID and account date" on, user profiles show the ID and an estimated account date (Telegram doesn't tell apps the real date, so it is worked out from the ID and is only a rough guess). The login code screen says Mintgram.
9. **Anti-caps**: a message written entirely in capitals is sent as normal text.
10. **Theme**: a black and green theme is the default on first start (Settings → Chat Settings → the theme called Mintgram). `scripts/make_theme.py` builds it from Telegram's night theme during the build.

The build also turns off auto-update, since that would replace Mintgram with official Telegram, and turns off crash reports to Telegram.

## Building

Every push to `main` starts a build, or you can start one from **Actions → Build Mintgram (Windows) → Run workflow**. When it finishes, download **Mintgram-windows-x64** from the run's **Artifacts** section, unzip it, and run `Mintgram.exe`.

The build needs a repository secret called `API_HASH`, set to the api_hash from my.telegram.org. The api_id is set in the workflow file.

The *Libraries* job compiles Telegram Desktop's dependencies once and caches them. If a library build runs out of time, its progress is saved, so open the run and click **Re-run failed jobs** to continue. With the cache in place, a build takes about 3 hours.

## License

Telegram Desktop is licensed under GPLv3 with an OpenSSL exception, and so is Mintgram. See the [Telegram Desktop LEGAL file](https://github.com/telegramdesktop/tdesktop/blob/master/LEGAL). The feature ideas come from [Ghostgram](https://github.com/ichmagmaus111/ghostgram) (GPL-2.0, iOS); no Ghostgram code is used here.
