# Settings

Change how put.gd behaves, from where captures go to which keys start them.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/general-light.avif 1368w, /_site/shots/general-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/general-dark.avif 1368w, /_site/shots/general-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/general-light.webp 1368w, /_site/shots/general-light@2x.webp 2736w">
  <img src="/_site/shots/general-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/general-dark.webp 1368w, /_site/shots/general-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → General: Startup and notifications, Appearance, File manager with the upload entries and Folders, and Updates.">
</picture>

1. From the tray menu, choose **Settings**.
2. Pick **General**, **Capture**, **Save & share**, **Text & redaction**, **Hotkeys**, **Advanced** or **Error log**.
3. Make your change. It saves by itself.

## How settings save

Each finished change saves automatically. If a field is invalid, it says why while your other settings stay active.

If saving fails, your changes stay in the window and **Retry saving** appears.

## General

- **Launch at login** is off by default.
- **Unlock saved credentials when put.gd starts** is on by default. See [unlocking saved credentials](destinations-s3.md#unlocking-saved-credentials).
- **Show desktop notifications** is on by default.
- **Theme** is **Match the desktop** (the default), **Dark** or **Light**, and changes at once.

### File manager

These rows control [uploading from your file manager](file-manager.md).

- **Add the put.gd upload entries to the right-click menu** adds **Upload with put.gd** and **Upload encrypted with put.gd** to your file manager. It is always on with a package, because the package adds them for everyone. With the AppImage it is a switch, and turning it off removes only the entries the AppImage wrote.
- **Folders** is **Upload as a .zip** (the default), which makes one file and one link, or **Upload each file**, which gives each file its own link.

### Updates

**Check for updates once a day**, **Channel**, **Status** with **Check now**, and **Other channel** on a package are covered in [Keeping it updated](updating.md). Nothing installs automatically.

!!! note "In nightly builds for now"
    **Send an anonymous version count** arrives with the next nightly build and reaches Stable with the next stable release. See [stable or nightly](index.md#stable-or-nightly).

**Send an anonymous version count** (on by default) sends app.put.gd one small count a day for the public page [app.put.gd/versions](https://app.put.gd/versions): this put.gd version and five yes-or-no answers (first count this week, first this month, first ever, updated since the last count, and counted last month). It sends no ID of any kind, no settings, and nothing about your system, desktop or language, and app.put.gd keeps no request and no IP address. **What the count sends** shows the same list.

- Turn it off here, or start put.gd with `PUTGD_VERSION_COUNT=0` in its environment.
- An administrator can turn it off for every user of a computer by creating the empty file `/etc/putgd/version-count-off`.
- Turning it off stops future counts. It can't remove earlier ones, because nothing in them leads back to you.
- Development and source builds never send it.

## Capture

How captures and recordings are taken.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-settings-light.avif 1368w, /_site/shots/capture-settings-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-settings-dark.avif 1368w, /_site/shots/capture-settings-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-settings-light.webp 1368w, /_site/shots/capture-settings-light@2x.webp 2736w">
  <img src="/_site/shots/capture-settings-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-settings-dark.webp 1368w, /_site/shots/capture-settings-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → Capture: Region selection with While selecting, Capture delay, and Scrolling capture with Maximum height and the auto-scroll choices.">
</picture>

- **Region selection** sets **While selecting**: **Live desktop** (the default), or **Screenshot first** so open menus and tooltips are included. Recording always selects over the live desktop.
- **Capture delay** sets **Wait before capturing**, the same choice as at the bottom of the window. **Also delay captures started by a hotkey** is off by default. See [capture after a delay](capture.md#capture-after-a-delay).
- **Scrolling capture** sets **Maximum height (px)**, **Start with auto-scroll** and **Auto-scroll goes to the top first**. See [Capture a scrolling page](scrolling.md).
- **Screen recording** sets the **Frame rate**: 30 frames per second (the default) or 60. **Microphone** chooses which microphone [recordings use](record.md#record-your-voice), and starts as **System default**. **Draw a ring at each click** [shows your clicks](record.md#show-your-clicks) in recordings, and is off by default.
- **Capture style**, last on the page, puts screenshots on a backdrop. See [Style your screenshots](style.md).

## Save & share

Where captures go, whether they get a link, and what the files are called.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-light.avif 1368w, /_site/shots/save-share-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-dark.avif 1368w, /_site/shots/save-share-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-light.webp 1368w, /_site/shots/save-share-light@2x.webp 2736w">
  <img src="/_site/shots/save-share-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-dark.webp 1368w, /_site/shots/save-share-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → Save &amp; share: Capture output with Destination, Sharing, After uploading and Different output for some actions, then Local copies and File names.">
</picture>

**Capture output:**

- **Destination** is your [default destination](destinations.md#choose-the-default-destination), or **No destination**.
- **Sharing** is **Destination default**, **Create a share link** or **Keep private**.
- **After uploading** is **Copy each link as it finishes** or **Copy a list when uploads finish**. Files uploaded together, such as a folder uploaded file by file, copy one list. In nightly builds, with the first choice, they each copy their own link as they finish instead, so the clipboard ends with the last one.
- **Link format** (nightly) is **Plain link**, **Markdown** or **HTML**. Markdown shows a picture inline when the destination gives a direct link to the image, and anything else as a named link, ready for an issue or a chat. History's **Copy link** always copies the bare link; **Copy as Markdown** is in a row's menu.
- **Different output for some actions** holds your exceptions, and reads **None** until you add one. Open it, click **Add an exception…** and pick an action, then set its **Destination** and **Sharing**.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-nightly-light.avif 1368w, /_site/shots/save-share-nightly-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-nightly-dark.avif 1368w, /_site/shots/save-share-nightly-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-nightly-light.webp 1368w, /_site/shots/save-share-nightly-light@2x.webp 2736w">
  <img src="/_site/shots/save-share-nightly-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-nightly-dark.webp 1368w, /_site/shots/save-share-nightly-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → Save &amp; share in a nightly build: Capture output with Destination, Sharing, After uploading, Link format and Different output for some actions.">
</picture>

**Local copies** has **Keep a local copy**, off by default, which saves files to the **Save to** folder, normally `put.gd` in Documents. **Different folders by file type** gives images, recordings, clipboard text and other files their own folders.

Under **File names**, **Naming** is **Keep original names**, **Random names** or **Custom template**. Random names are a long UUID unless you set **Random name** to **Random characters**: then choose the **Length**, from 4 to 64 (12 by default), and whether to **Include capital letters** and **Include numbers**. Shorter names repeat sooner, and put.gd picks a new one if a name is taken. Open **Custom file-name pattern** to write templates for screen captures, clipboard images, clipboard text and copied files. Templates can use `{name}`, `{ext}`, `{yyyy}`, `{MM}`, `{dd}`, `{HH}`, `{mm}`, `{ss}` and `{uuid}`. The pattern row is hidden while **Random names** is chosen, and your templates are kept. **When a name exists** applies to uploads; local files always get a suffix.

## Text & redaction

The languages put.gd reads (and, in nightly builds, the recognition engine), your own words to hide, and the check before uploading.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/text-settings-light.avif 1368w, /_site/shots/text-settings-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/text-settings-dark.avif 1368w, /_site/shots/text-settings-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/text-settings-light.webp 1368w, /_site/shots/text-settings-light@2x.webp 2736w">
  <img src="/_site/shots/text-settings-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/text-settings-dark.webp 1368w, /_site/shots/text-settings-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → Text &amp; redaction: Text recognition with its three languages, then My redaction list with Words and phrases and Regular expressions.">
</picture>

!!! note "In nightly builds for now"
    **Recognition engine** and its optional PaddleOCR **Model** controls arrive in the next stable release (the screenshot above shows Stable 26.1201). See [stable or nightly](index.md#stable-or-nightly).

- **Text recognition** holds the languages for [Copy text](copy-text.md#other-languages), Quick redact and the sensitive-text check: **Language**, **Second language** and **Third language**. In nightly builds, it also holds **Recognition engine** (**Tesseract (built-in)** by default, or optional **PaddleOCR (higher accuracy)** with on-demand **Download model**, **Cancel** and **Delete model** controls for the 6.02 MB **PP-OCRv6 Tiny** pack; see [Recognition engine](copy-text.md#recognition-engine)). When **PaddleOCR (higher accuracy)** is selected, the language dropdowns list the 34 languages covered by **PP-OCRv6 Tiny** directly without needing Tesseract language packages.
- **My redaction list** holds your [own words and patterns](sensitive-text.md#your-own-words-and-patterns): **Words and phrases**, one per line, and **Regular expressions**.
- **Sensitive text** has **Check captures for sensitive text before uploading**, off by default. While it is on, each kind, such as **Card numbers** or **Keys and tokens**, is **Off**, **Warn** or **Redact automatically**, and **Apply to all kinds** sets them all at once. See [Check for private details](sensitive-text.md).

## Hotkeys

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/settings-light.avif 1368w, /_site/shots/settings-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/settings-dark.avif 1368w, /_site/shots/settings-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/settings-light.webp 1368w, /_site/shots/settings-light@2x.webp 2736w">
  <img src="/_site/shots/settings-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/settings-dark.webp 1368w, /_site/shots/settings-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → Hotkeys: a key for each action, with Capture region, Capture window and Capture desktop set and the rest Not set.">
</picture>

1. Click the field next to an action.
2. Press one key with optional modifiers.
3. Release all keys.

++esc++ cancels. The **×** in the field turns the hotkey off.

**Capture region**, **Capture window** and **Capture desktop** start as ++ctrl+shift+1++, ++ctrl+shift+2++ and ++ctrl+shift+3++. The other actions, including **Repeat last region** and **Capture monitor**, read **Not set** until you give them a key.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/hotkeys-nightly-light.avif 1368w, /_site/shots/hotkeys-nightly-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/hotkeys-nightly-dark.avif 1368w, /_site/shots/hotkeys-nightly-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/hotkeys-nightly-light.webp 1368w, /_site/shots/hotkeys-nightly-light@2x.webp 2736w">
  <img src="/_site/shots/hotkeys-nightly-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/hotkeys-nightly-dark.webp 1368w, /_site/shots/hotkeys-nightly-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → Hotkeys in a nightly build: the actions grouped in the Screen capture, Copy to clipboard, Upload and Albums cards.">
</picture>

In nightly builds the page groups the actions into four cards, **Screen capture**, **Copy to clipboard**, **Upload** and **Albums**, and adds keys for **Capture region (encrypted)**, **Copy image from region**, **Capture scrolling region & edit**, **Upload files…**, **Upload encrypted files…**, **Make an album** and **Make an album from images…**. None of them has a key until you set one.

A row with no status line works as you set it. Otherwise it reports the problem, such as **Conflict** or **Unsupported hotkey**. Your desktop holds these hotkeys, so choose another combination.

Capture hotkeys also work while a menu is open, in put.gd or another app. On X11, **Capture region** starts once the menu closes: press ++esc++ or click outside it within 3 seconds.

## Error log

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/error-log-light.avif 1368w, /_site/shots/error-log-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/error-log-dark.avif 1368w, /_site/shots/error-log-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/error-log-light.webp 1368w, /_site/shots/error-log-light@2x.webp 2736w">
  <img src="/_site/shots/error-log-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/error-log-dark.webp 1368w, /_site/shots/error-log-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → Error log: two upload errors to demo.put.gd, both Resolved, with the action filter, a search box and Open problems only.">
</picture>

**Settings → Error log** keeps every error put.gd reported, newest first: when it happened, what was being done, the file, the destination and a short message.

1. Select an entry to see the whole message and what put.gd recorded.
2. Use the buttons it offers, such as **Retry**, **Unlock saved credentials**, **Open destination settings**, **Show in History** or **Save diagnostics for this operation**.

An entry whose problem went away later, such as a retry that worked, says **Resolved**. Filter by kind or search, and use **Clear…** to remove resolved entries or all of them. put.gd keeps the newest 500 entries from the last 90 days.

## Advanced

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/advanced-light.avif 1368w, /_site/shots/advanced-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/advanced-dark.avif 1368w, /_site/shots/advanced-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/advanced-light.webp 1368w, /_site/shots/advanced-light@2x.webp 2736w">
  <img src="/_site/shots/advanced-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/advanced-dark.webp 1368w, /_site/shots/advanced-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → Advanced: History, Resource limits, Performance with Unhinged mode, and Diagnostics.">
</picture>

- **Keep history for** defaults to **Forever**. **Keep files for retry** defaults to 7 days.
- **Desktop support details** lists what your desktop offers put.gd: capture, hotkeys, the tray, recording and click rings.
- **Resource limits** opens the limits for uploads, images, the clipboard, memory and the **Thumbnail cache**, which defaults to 256 MB. **Reset resource and history limits…** restores these limits and nothing else.
- **Performance** has **Unhinged mode**, off by default. Turned on, put.gd may use more of the processor to read text, encode recordings and make previews, so that work finishes sooner while your other apps may slow down. Its memory limits stay.
- **Diagnostics** holds **Keep detailed debug logs for 24 hours**, **Clear logs…**, **Last unclean exit** and **Diagnostics package**. Logs and packages stay on this computer unless you choose to upload a package.
- **Configuration file** shows the file's path. **Reload from file…** replaces this window's settings with the file and asks first if that discards edits.
