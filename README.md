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
2. **Mintgram Settings**: a start screen with the Mintgram icon, version and channel link, and pages for Ghost Mode, Deleted & Edited, Appearance, Privacy and Calls. It is in Settings and in the side menu below your profile. Choices are saved in `tdata/mintgram.json`.
3. **Ghost Mode**, each part a separate switch:
   - Don't send read receipts. Chats are still marked read for you, but not for the sender.
   - Don't send typing and other activity (recording, uploading, choosing a sticker, emoji interactions).
   - Stay offline.
   - Don't mark stories as viewed.
   - Don't mark voice messages, video messages and view-once media as opened.
4. **Anti-Delete**: messages that others delete stay in the chat, faded (transparency slider, 40% by default) and marked with a trash can, until you close Mintgram.
5. **Messages**: edited messages show a pencil instead of "edited". With edit history on, the original text is shown faded above the new text (its own transparency slider, 40% by default, and an option to cross it out); right-click for the full **Edit history**. Text spoilers can be revealed automatically.
6. **Interface**: hide sponsored messages, hide Telegram Premium offers, and add **Copy ID** to the chat list menu. With Ghost Mode on, the chat list menu also has **Send read receipt**, and **Mark as read** sends a real receipt.
7. **Calls**: ask before placing a call, and skip the rating prompt after a call.
8. **Menu and profiles**: Mintgram Settings is also in the side menu. With "Show ID and account date" on, user profiles show the ID and an estimated account date (Telegram doesn't tell apps the real date, so it is worked out from the ID and is only a rough guess). The login code screen says Mintgram.
9. **Anti-caps**: a message written entirely in capitals is sent as normal text.
11. **Ghost Mode switch**: one switch in the side menu and on the Ghost Mode page turns every Ghost Mode part on or off. Extras: mark a chat as read when you send a message there, and always online.
12. **OLED theme**: pure black backgrounds (`make_theme.py --oled`).
13. **Stream proof**: Mintgram windows are left out of screenshots, recordings and screen sharing (Windows 10 2004 or newer).
14. **Tray icon**: the tray always shows the green $ app icon.
16. **Deleted and edit history**: deleted messages and the text before each edit are saved for good, encrypted with your account's local key. Open a chat's profile, click More, then **Deleted history** or **Edit history**.
17. **Restriction Bypass**: copy text and save media in protected chats, and take screenshots there. Forwarding stays blocked (Telegram's servers refuse it) and view-once media stays protected.
19. **Read all chats**: a button in the side menu marks every chat read across all your accounts (with a confirmation).
20. **Taskbar icon**: the green dollar sign shows with a transparent background, and the unread badge sits in the corner so it doesn't cover it.
18. **50 accounts**: add up to 50 accounts, with or without Premium.
15. **Open by ID**: Mintgram Settings → Open profile by ID, or type an ID in the chat search. Works for accounts Mintgram has already seen (Telegram needs that); for others it tries the server once and says so if it can't.
10. **Theme**: a black and green theme is the default on first start (Settings → Chat Settings → the theme called Mintgram). `scripts/make_theme.py` builds it from Telegram's night theme during the build.

The build also turns off auto-update, since that would replace Mintgram with official Telegram, and turns off crash reports to Telegram.

## Building

Every push to `main` starts a build, or you can start one from **Actions → Build Mintgram (Windows) → Run workflow**. When it finishes, download **Mintgram-windows-x64** from the run's **Artifacts** section, unzip it, and run `Mintgram.exe`.

The build needs a repository secret called `API_HASH`, set to the api_hash from my.telegram.org. The api_id is set in the workflow file.

The *Libraries* job compiles Telegram Desktop's dependencies once and caches them. If a library build runs out of time, its progress is saved, so open the run and click **Re-run failed jobs** to continue. With the cache in place, a build takes about 3 hours.

## License

Telegram Desktop is licensed under GPLv3 with an OpenSSL exception, and so is Mintgram. See the [Telegram Desktop LEGAL file](https://github.com/telegramdesktop/tdesktop/blob/master/LEGAL). The feature ideas come from [Ghostgram](https://github.com/ichmagmaus111/ghostgram) (GPL-2.0, iOS); no Ghostgram code is used here.
