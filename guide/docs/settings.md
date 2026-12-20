# Settings

Change how put.gd behaves, from where captures go to which keys start them.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/general-light.avif 1368w, /_site/shots/general-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/general-dark.avif 1368w, /_site/shots/general-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/general-light.webp 1368w, /_site/shots/general-light@2x.webp 2736w">
  <img src="/_site/shots/general-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/general-dark.webp 1368w, /_site/shots/general-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="General settings for launching put.gd and choosing its appearance.">
</picture>

1. From the tray menu, choose **Settings**.
2. Pick **General**, **Capture**, **Save & share**, **Text & redaction**, **Hotkeys**, **Advanced** or **Error log**.
3. Make your change. In nightly builds, you can also [set up a shortener](#shorteners).

## How settings save

Changes save automatically except when you add or edit a shortener. There, choose **Save**. If a field is invalid, it says why while your other settings stay active.

If saving fails, your changes stay in the window and **Retry saving** appears.

## General

- **Launch at login** is off by default.
- **Unlock saved credentials when put.gd starts** is on by default. See [unlocking saved credentials](destinations-s3.md#unlocking-saved-credentials).
- **Show desktop notifications** is on by default.
- Under **Appearance**, choose **Match the desktop** (the default), **Dark** or **Light**. The window changes immediately.

### File manager

These rows control [uploading from your file manager](file-manager.md).

- **Add the put.gd upload entries to the right-click menu** adds **Upload with put.gd** and **Upload encrypted with put.gd** to your file manager. It is always on with a package, because the package adds them for everyone. With the AppImage it is a switch, and turning it off removes only the entries the AppImage wrote.
- **Folders** is **Upload as a .zip** (the default), which makes one file and one link, or **Upload each file**, which gives each file its own link.

### Updates

**Check for updates once a day**, **Channel**, **Status** with **Check now**, and **Other channel** on a package are covered in [Keeping it updated](updating.md). Nothing installs automatically.

**Send an anonymous version count** (on by default) sends app.put.gd one small count a day for the public page [app.put.gd/versions](https://app.put.gd/versions). It holds this put.gd version and five yes-or-no answers, such as whether this is the first count this week. It sends no ID, no settings and nothing about your system, and app.put.gd keeps no request and no IP address. **What the count sends** shows the full list.

- Turn it off here.
- Turning it off stops future counts. It can't remove earlier ones, because nothing in them leads back to you.
- Development and source builds never send it.

??? note "Turn it off without Settings"
    Start put.gd with `PUTGD_VERSION_COUNT=0` in its environment. An administrator can turn it off for every user of a computer by creating the empty file `/etc/putgd/version-count-off`.

## Capture

How captures and recordings are taken.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-settings-light.avif 1368w, /_site/shots/capture-settings-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-settings-dark.avif 1368w, /_site/shots/capture-settings-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-settings-light.webp 1368w, /_site/shots/capture-settings-light@2x.webp 2736w">
  <img src="/_site/shots/capture-settings-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-settings-dark.webp 1368w, /_site/shots/capture-settings-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Capture settings with the main button set to Capture region, Live desktop selection, no delay and high-quality History previews.">
</picture>

- **Main capture button** sets the action at the top of the window. Use its arrow to choose a different action just once.
- **Region selection** sets **While selecting**: **Live desktop** (the default), or **Screenshot first** so open menus and tooltips are included. Recording always selects over the live desktop.
- **Capture delay** sets **Wait before capturing**, the same choice as in the main capture menu. **Also delay captures started by a hotkey** is off by default. See [capture after a delay](capture.md#capture-after-a-delay).
- **History previews** keeps thumbnails on this device even when you don’t save the original. **High** also saves a larger preview up to 1,280 pixels. Choose **Low** for thumbnails only. **Manage preview storage…** opens the storage limit in **Advanced**.
- **Scrolling capture** sets **Maximum height (px)**, **Start with auto-scroll** and **Auto-scroll goes to the top first**. See [Capture a scrolling page](scrolling.md).
- **Screen recording** sets the **Frame rate**: 30 frames per second (the default) or 60. **Microphone** chooses which microphone [recordings use](record.md#record-your-voice), and starts as **System default**. **Draw a ring at each click** [shows your clicks](record.md#show-your-clicks) in recordings, and is off by default.
- **Capture style**, last on the page, puts screenshots on a backdrop. See [Style your screenshots](style.md).

## Save & share

Where captures go, whether they get a link, and what the files are called.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-light.avif 1368w, /_site/shots/save-share-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-dark.avif 1368w, /_site/shots/save-share-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-light.webp 1368w, /_site/shots/save-share-light@2x.webp 2736w">
  <img src="/_site/shots/save-share-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-dark.webp 1368w, /_site/shots/save-share-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Save &amp; share settings show demo.put.gd as the destination, Plain link as the format and Keep a local copy turned on.">
</picture>

**Capture output:**

- **Destination** is your [default destination](destinations.md#choose-the-default-destination), or **No destination**.
- **Sharing** is **Destination default**, **Create a share link** or **Keep private**.
- **After uploading** is **Copy each link as it finishes** or **Copy a list when uploads finish**. The first choice leaves the last link on the clipboard. Choose the second to paste all the links together.
- **Link format** is **Plain link**, **Markdown** or **HTML**. Markdown shows a picture inline when the destination gives a direct link to the image, and anything else as a named link, ready for an issue or a chat. History's **Copy link** always copies the bare link; **Copy as Markdown** is in a row's menu.
- **Different output for some actions** holds your exceptions, and reads **None** until you add one. Open it, click **Add an exception…** and pick an action, then set its **Destination** and **Sharing**.

**Local copies** has **Keep a local copy**, off by default, which saves files to the **Save to** folder, normally `put.gd` in Documents. **Different folders by file type** gives images, recordings, clipboard text and other files their own folders.

**File names:**

- **Naming** is **Keep original names**, **Random names** or **Custom template**.
- **Random name** is a long UUID unless you choose **Random characters**. Then set the **Length**, from 4 to 64 (12 by default), and whether to **Include capital letters** and **Include numbers**. Shorter names repeat sooner; put.gd picks a new one if a name is taken.
- **Custom file-name pattern** holds templates for screen captures, clipboard images, clipboard text and copied files. They can use `{name}`, `{ext}`, `{yyyy}`, `{MM}`, `{dd}`, `{HH}`, `{mm}`, `{ss}` and `{uuid}`. The row is hidden while **Random names** is chosen, and your templates are kept.
- **When a name exists** decides what an upload does when its name is taken, such as **Add a unique suffix** (the default) or **Skip duplicate names**. Local copies always get a suffix.

## Shorteners

!!! note "In nightly builds for now"
    You can shorten public links for one destination and keep the full address for another.

1. Open **Settings → Shorteners**.
2. Choose **Add shortener**.
3. Select a service and give it a name.
4. Fill in the details for your service.
5. Choose **Test connection**. This checks the service without saving changes or creating a link.
6. Choose **Save**.
7. Open your destination in **Destinations**.
8. Under **Public links → Shorten links**, choose the name you saved.

| Service | What you need |
| --- | --- |
| is.gd or v.gd | No account. The test checks whether the site responds. v.gd shows visitors a preview. |
| Bitly or TinyURL | A token. You can also enter a domain. Bitly accepts a group GUID. |
| Short.io | Your API key and short domain. |
| Shlink or YOURLS | Your server address and a Shlink API key or YOURLS signature. |
| Kutt | An API key for kutt.to or your own server. |

Keys stay in your system keychain. To load a saved key, select the shortener and choose **Load key from keychain**. If you change the server address, enter a key for the new server.

For uploads, the shortener sees the original public address and can count visits. Private, encrypted, signed and diagnostics links skip automatic shortening. Proton Drive links also stay unchanged.

You can choose the same shortener for several destinations. Select **None** to stop shortening links for one destination. Removing the shortener turns it off everywhere you used it. Existing short links stay with the service.

### Shorten a clipboard link

In nightly builds, choose a saved service under **Settings → Shorteners → Clipboard links**. This starts at **None** and works independently of your upload destinations.

1. In **Settings → Hotkeys → Copy to clipboard**, assign a shortcut to **Shorten clipboard link**.
2. Copy one HTTP or HTTPS address.
3. Press your shortcut or choose **Files & albums → Shorten clipboard link** in the tray.
4. Paste the short link.

The service receives the whole address, including any signature or access code. Only shorten addresses you want to share with that service.

If you copy something else while you wait, put.gd keeps the newer text. [Find the short link in History](history.md#shortened-clipboard-links). If the service refuses the link or times out, the clipboard stays unchanged.

## Text & redaction

The languages put.gd reads and the recognition engine, your own words to hide, and the check before uploading.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/text-settings-light.avif 1368w, /_site/shots/text-settings-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/text-settings-dark.avif 1368w, /_site/shots/text-settings-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/text-settings-light.webp 1368w, /_site/shots/text-settings-light@2x.webp 2736w">
  <img src="/_site/shots/text-settings-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/text-settings-dark.webp 1368w, /_site/shots/text-settings-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Text &amp; redaction settings with PaddleOCR selected, the included model, language choices and My redaction list.">
</picture>

- **Text recognition** holds the languages for [Copy text](copy-text.md#other-languages), Quick redact and the sensitive-text check: **Language**, **Second language** and **Third language**.
- **Recognition engine** starts on **PaddleOCR (default)**. It reads text offline and falls back to Tesseract if PaddleOCR is unavailable. See [Recognition engine](copy-text.md#recognition-engine).
- **My redaction list** holds your [own words and patterns](sensitive-text.md#your-own-words-and-patterns): **Words and phrases**, one per line, and **Regular expressions**.
- **Sensitive text** has **Check captures for sensitive text before uploading**, off by default. While it is on, each kind, such as **Card numbers** or **Keys and tokens**, is **Off**, **Warn** or **Redact automatically**, and **Apply to all kinds** sets them all at once. See [Check for private details](sensitive-text.md).

## Hotkeys

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/settings-light.avif 1368w, /_site/shots/settings-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/settings-dark.avif 1368w, /_site/shots/settings-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/settings-light.webp 1368w, /_site/shots/settings-light@2x.webp 2736w">
  <img src="/_site/shots/settings-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/settings-dark.webp 1368w, /_site/shots/settings-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → Hotkeys groups shortcuts by action, including screen capture and uploads.">
</picture>

1. Click the field next to an action.
2. Press one key with optional modifiers.
3. Release all keys.

++esc++ cancels. The **×** in the field turns the hotkey off.

**Capture region**, **Capture window** and **Capture desktop** start as ++ctrl+shift+1++, ++ctrl+shift+2++ and ++ctrl+shift+3++. The other actions, including **Repeat last region** and **Capture monitor**, read **Not set** until you give them a key.

The page groups the actions into four cards, **Screen capture**, **Copy to clipboard**, **Upload** and **Albums**, and lets you assign keys for **Capture region (encrypted)**, **Copy image from region**, **Capture scrolling region & edit**, **Upload files…**, **Upload encrypted files…**, **Make an album** and **Make an album from images…**. None of them has a key until you set one.

A row with no status line works as you set it. Otherwise it reports the problem, such as **Conflict** or **Unsupported hotkey**. Your desktop holds these hotkeys, so choose another combination.

Capture hotkeys also work while a menu is open, in put.gd or another app. On X11, **Capture region** starts once the menu closes: press ++esc++ or click outside it within 3 seconds.

## Error log

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/error-log-light.avif 1368w, /_site/shots/error-log-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/error-log-dark.avif 1368w, /_site/shots/error-log-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/error-log-light.webp 1368w, /_site/shots/error-log-light@2x.webp 2736w">
  <img src="/_site/shots/error-log-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/error-log-dark.webp 1368w, /_site/shots/error-log-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="An empty Error log with the All actions filter, search box and Open problems only option.">
</picture>

**Settings → Error log** lists reported problems, newest first: when it happened, what was being done, the file, the destination and a short message.

1. Select an entry to see the whole message and what put.gd recorded.
2. Use the buttons it offers, such as **Retry**, **Unlock saved credentials**, **Open destination settings**, **Show in History** or **Save diagnostics for this operation**.

An entry whose problem went away later, such as a retry that worked, says **Resolved**. Filter by kind or search, and use **Clear…** to remove resolved entries or all of them. put.gd keeps the newest 500 entries from the last 90 days.

## Advanced

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/advanced-light.avif 1368w, /_site/shots/advanced-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/advanced-dark.avif 1368w, /_site/shots/advanced-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/advanced-light.webp 1368w, /_site/shots/advanced-light@2x.webp 2736w">
  <img src="/_site/shots/advanced-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/advanced-dark.webp 1368w, /_site/shots/advanced-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Advanced settings with a numbered marker preview and a 1,024 MB rolling limit for History previews.">
</picture>

- **Annotation defaults** sets the appearance of new marks. Choose **Photo** or **Video**, then a tool. **Mirror from Video** or **Mirror from Photo** copies shared settings once. Existing marks stay as they are.
- **History preview storage** starts with a rolling limit of 1,024 MB on a new install. An upgrade keeps your previous limit. When the cache fills, the oldest detailed previews go first. **Regenerate missing previews…** looks for the original files. Clearing previews leaves originals and uploads untouched.
- **Keep history for** defaults to **Forever**. **Keep files for retry** defaults to 7 days.
- **Desktop support details** lists what your desktop offers put.gd: capture, hotkeys, the tray, recording and click rings.
- **Resource limits** opens the limits for uploads, images, the clipboard and memory. **Reset resource and history limits…** restores these limits and the **History** limits above. Performance and Diagnostics stay as they are.
- **Performance** has **Unhinged mode**, off by default. Turned on, put.gd may use more of the processor to read text, encode recordings and make previews, so that work finishes sooner while your other apps may slow down. Its memory limits stay.
- **Diagnostics** holds **Keep detailed debug logs for 24 hours**, **Clear logs…**, **Last unclean exit** and **Diagnostics package**. Logs and packages stay on this computer unless you choose to upload a package.
- **Configuration file** shows the file's path. **Reload from file…** replaces this window's settings with the file and asks first if that discards edits.
