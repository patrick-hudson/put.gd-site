# Troubleshooting

Find your problem below. Each entry starts with the fix that works most often.

Jump to: [Capturing](#capturing) · [Uploads and links](#uploads-and-links) · [Destinations](#destinations) · [Copy text, right-click and recording](#copy-text-right-click-and-recording) · [Get help](#get-help)

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/error-log-light.avif 1368w, /_site/shots/error-log-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/error-log-dark.avif 1368w, /_site/shots/error-log-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/error-log-light.webp 1368w, /_site/shots/error-log-light@2x.webp 2736w">
  <img src="/_site/shots/error-log-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/error-log-dark.webp 1368w, /_site/shots/error-log-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → Error log: two upload errors to demo.put.gd, both Resolved, with the action filter, a search box and Open problems only.">
</picture>

Missed a notification? Open [**Settings → Error log**](settings.md#error-log). It keeps every error with its full message, and some offer a button for what to do next.

## Capturing

### Nothing captures on GNOME

GNOME needs put.gd's Shell extension, loaded in your current login.

1. Start put.gd. If it asks you to log out, log out and back in, then start put.gd again.
2. Capture again.

If put.gd names something else, such as extensions being turned off in the Extensions app, fix that and capture again.

### A hotkey does nothing

1. Open [**Settings → Hotkeys**](settings.md#hotkeys) and read the action's row.
2. If it reports a problem, record a different combination.
3. On GNOME, check [the extension](#nothing-captures-on-gnome).

### Region selection will not start while a menu is open

An open menu or another app is holding the keyboard or mouse.

1. Press ++esc++ or click outside the menu.
2. Capture again.

To capture the menu itself, set **While selecting** to **Screenshot first** in [**Settings → Capture**](settings.md#capture).

### Capture window is unavailable on Budgie

Budgie's Wayland session needs labwc 0.20 or newer to capture one window. Fedora 44 and Ubuntu 26.04 ship an older one. Use **Capture region** instead.

### Captures are refused on Hyprland

Hyprland's permission enforcement hands put.gd an empty picture until you allow it. put.gd's message gives the rule to add.

1. For the package, add these lines to your Hyprland configuration:

    ```lua
    hl.permission({ binary = [[/usr/bin/putgd]], type = "screencopy", mode = "allow" })
    hl.permission({ binary = [[/usr/bin/putgd-record]], type = "screencopy", mode = "allow" })
    ```

2. Restart Hyprland.

The AppImage runs from a new temporary folder each time, so approve it at Hyprland's prompt on each run.

## Uploads and links

### The link was not copied

Something else used the clipboard during the upload, so put.gd left it alone.

1. Open [History](history.md) and select the upload.
2. Click **Copy link**.

### Upload didn't start

put.gd stopped before sending anything. History keeps a **Didn't start** row that says why. The usual reasons:

- **The file moved or was deleted** since you chose it. Choose it again.
- **The clipboard is empty**, or holds nothing put.gd uploads.
- **The file is too big** for a limit in **Settings → Advanced → Resource limits**, or for the destination. The notice names a saved destination that would take it.
- **The destination refuses that kind of file**, such as anything but an image on [Imgur](destinations-imgur.md).
- **The disk is nearly full.**

When only some files are too big for the destination, put.gd leaves those out and uploads the rest. Any other problem stops the whole batch: fix the selection and try again.

!!! note "In nightly builds for now"
    The **Upload didn't start** notice and **Didn't start** rows arrive in the next stable release. See [stable or nightly](index.md#stable-or-nightly).

### Upload fails with access denied

- **On Dropbox or Google Drive:** open it in **Destinations** and sign in again.
- **On a bucket:** check the bucket name and keys in **Destinations**, and that the keys can upload. The [S3](destinations-s3.md), [R2](destinations-r2.md), [B2](destinations-b2.md) and [Google Cloud Storage](destinations-gcs.md) pages list the permissions.

Then click **Retry upload** on the item in History.

### The public link does not open

The file uploaded, but its link domain or access setting doesn't serve it publicly.

1. In **Destinations**, fix the link domain or access choice.
2. Click **Test upload and link**.
3. Upload again. Older items keep their original link.

### A link has expired

Expiring links on S3, R2, B2 and Google Cloud Storage stop working after the time you set. The file is still there.

1. In History, select the item.
2. Click **Refresh and copy link**.

See [when a link expires](history.md#when-a-link-expires).

### An upload says its state is unknown

The reply was lost, so the file may or may not have arrived. History shows **Upload status unknown**.

1. On a [custom uploader](destinations-custom.md), [Uguu](destinations-uguu.md), [Catbox or Litterbox](destinations-catbox.md) or [Imgur](destinations-imgur.md), look on the host first. put.gd can't check there, so a retry can leave a second copy.
2. In History, click **Retry upload** on the item. On other destinations, put.gd checks what arrived before it uploads again.

On Dropbox, a file of the same size and content already at that path keeps the item unknown after the retry. Check your Dropbox App folder.

Don't clear temporary files first; the retry needs them.

### An encrypted upload was refused

Nothing was uploaded. The notice says why.

1. **Not tested yet, or the test failed:** open the destination's **Encrypted links** card, fix what it reports, and click **Test upload and link**.
2. **Passphrase not loaded:** unlock it in **Destinations**.
3. **File too large:** over 2 GB, or over 64 MB on expiring links. Turn off **Encrypt** to upload it as an ordinary link.

See [Share with encrypted links](encrypted-links.md).

## Destinations

!!! note "In nightly builds for now"
    Dropbox and Google Drive arrive in the next stable release. See [stable or nightly](index.md#stable-or-nightly).

### Dropbox sign-in, folder or sharing fails

1. **Signed out or access expired:** in **Destinations**, open Dropbox and click **Sign in with Dropbox…** (or **Sign in again…**). Use the same Dropbox account and App key the upload used.
2. **Credentials locked:** click **Unlock saved credentials** in **Destinations** or **Settings → Error log**.
3. **Folder deleted or renamed:** click the refresh button beside **Upload folder**, pick a folder, then upload again. A retry still goes to the old folder.

Also:

- **Dropbox is full:** free up space, then click **Retry upload** in History.
- **No share link** (a team policy may block public links): fix the cause, then click **Finish share link** in History. To stop making links, set **Links** to **Keep private (upload only)**.
- **A file with that name already exists:** Dropbox never overwrites. Choose **Add a unique suffix** in [**Settings → Save & share**](settings.md#save-share).

More on the [Dropbox page](destinations-dropbox.md#common-mistakes).

### Google Drive sign-in, folder or sharing fails

1. **Signed out or access expired:** in **Destinations**, open Google Drive and click **Sign in with Google…** (or **Sign in again…**). If it says credentials are locked, click **Unlock saved credentials** first.
2. **Private upload refused:** the folder is shared with anyone or your organization. Pick an unshared folder, **My Drive (root)**, or **New folder…**.
3. **No share link:** fix the cause, then click **Finish share link** in History. Nothing uploads again.

Folder deleted in Drive? Pick another folder under **Upload folder** and upload again. A retry still goes to the old folder.

More on the [Google Drive page](destinations-gdrive.md#common-mistakes).

### A Nextcloud upload has no link

The file is in your Nextcloud, but the share link couldn't be made. Your server may require a password on links, have links turned off, or have been unreachable.

1. Fix the cause, or ask your Nextcloud's admin.
2. In History, select the item and click **Finish share link**. Nothing uploads again.

### SFTP says the server's key is unknown or changed

- **Unknown:** click **Test upload** in Destinations, compare the key with the one from your server's admin, then click **Trust key**. See [the first connection](destinations-sftp.md#the-first-connection).
- **Changed:** someone may be intercepting the connection. Ask your server's admin whether the key was replaced before you trust the new one. If the old key is in your own `known_hosts`, the message gives the command that removes it.

## Copy text, right-click and recording

### Copy text doesn't work

The **Copy text** button and the tray entry say why. Match the message:

| Message says it needs | Fix |
| --- | --- |
| The Tesseract English data | Install `tesseract-ocr-eng` (Ubuntu, Mint, Debian), `tesseract-langpack-eng` (Fedora) or `tesseract-data-eng` (Arch). |
| The data for a language | Install that language, or choose another in **Settings → Text & redaction**. See [other languages](copy-text.md#other-languages). |
| The putgd-ocr helper | Reinstall put.gd. |
| A system that can confine the helper | Update to Linux 6.2 or newer with Landlock turned on. |
| A smaller image | Select a smaller area. |

Using PaddleOCR? See [PaddleOCR problems](#paddleocr-problems) below.

### Upload with put.gd is missing from the right-click menu

1. Log out and back in. **Files** keeps running after its last window closes, so it may not have loaded the entry yet.
2. With the AppImage, check **Settings → General → File manager → File manager menu** is on.
3. On PCManFM or PCManFM-Qt, restart it.

The entry may also sit in a submenu; see [where it appears](file-manager.md).

### The file manager upload was refused

A notification names the problem and the files.

- **No local path:** network locations need the `gvfs-fuse` package.
- **Empty file:** put.gd won't upload a file of 0 bytes.
- **Over the limit:** raise **Largest file**, **Files in a batch** or **Largest batch** in **Settings → Advanced → Resource limits**.
- **You updated put.gd:** quit put.gd from its tray menu, then try again.

### Recording will not start

put.gd's message names what is missing: an [encoder](record.md#if-recording-will-not-start), the [GNOME extension](#nothing-captures-on-gnome) or disk space.

### The recording bar says No microphone

1. Plug a microphone in. The bar offers it within a second or two.
2. Still missing? Make it your input device in your desktop's sound settings, or choose it in [**Settings → Capture → Screen recording → Microphone**](settings.md#capture).

## Get help

For one failed upload, click **Save diagnostics…** on its History item and attach the file to [a new issue](https://github.com/patrick-hudson/put.gd-desktop/issues).

For anything else, make a diagnostics package:

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/advanced-light.avif 1368w, /_site/shots/advanced-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/advanced-dark.avif 1368w, /_site/shots/advanced-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/advanced-light.webp 1368w, /_site/shots/advanced-light@2x.webp 2736w">
  <img src="/_site/shots/advanced-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/advanced-dark.webp 1368w, /_site/shots/advanced-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → Advanced: History, Resource limits, Performance with Unhinged mode, and Diagnostics.">
</picture>

1. In **Settings → Advanced → Diagnostics**, tick **Keep detailed debug logs for 24 hours**.
2. Make the problem happen again.
3. Beside **Diagnostics package**, click **Create…**.
4. Leave **Include file names** off.
5. To keep the package on this computer, untick **Also upload to … and copy a link** if it appears, then click **Save package**.
6. Attach the file to [a new issue](https://github.com/patrick-hudson/put.gd-desktop/issues).

The package never holds credentials, tokens, signed links, file contents, screenshots or clipboard text. The one exception is a [false-alarm report](sensitive-text.md#report-a-false-alarm) you saved: it holds a picture of your screen and the text read from it, unredacted. Look through the preview before you attach the package to a public issue.

## Advanced

Rare cases. Most people never need these.

### PaddleOCR problems

!!! note "In nightly builds for now"
    The optional [PaddleOCR engine](copy-text.md#recognition-engine) is in nightly builds. See [stable or nightly](index.md#stable-or-nightly).

The quickest fix for any of these is to switch **Recognition engine** back to **Tesseract (built-in)** in **Settings → Text & redaction**.

??? note "PaddleOCR needs ONNX Runtime"
    Install `libonnxruntime1.21` (Debian 13), `libonnxruntime1.23` (Ubuntu 26.04), `onnxruntime` (Fedora 44 and 45) or `onnxruntime-cpu` (Arch). The Ubuntu 24.04 and Linux Mint 22.3 DEB and the AppImage bundle it. Reopen **Settings → Text & redaction** to detect it.

??? note "Model not downloaded, outdated, incomplete or damaged"
    Open [**Settings → Text & redaction → Text recognition**](copy-text.md#recognition-engine) and click **Download model**. **Update available** means an older pack is installed: **Download model** replaces it. If that is refused, click **Delete model**, then **Download model**. Deleting waits until text recognition, the editor or a sensitive-text check has finished.

??? note "Model folder failed safety checks"
    put.gd won't download into or delete a model folder that holds symbolic links, files it didn't put there, or unsafe owners or permissions. That protects your own files. Look in `~/.local/share/putgd/models/paddleocr/` (or `$XDG_DATA_HOME/putgd/models/paddleocr/`), move anything of yours somewhere else, and make the folder yours only. Then try again.

??? note "PaddleOCR doesn't support this language"
    **PP-OCRv6 Tiny** reads English, Simplified Chinese and most Latin-script languages. For any other script, or for automatic script detection, use **Tesseract (built-in)**.

### Your own Dropbox App key or Google OAuth client

Only for source builds, or if you chose to use your own app. Official packages don't need either.

- **Dropbox:** see [your own App key](destinations-dropbox.md#advanced-use-your-own-app-key). Sign-in fails when a redirect address or permission is missing in the Dropbox App Console.
- **Google Drive:** see [your own OAuth client](destinations-gdrive.md#advanced-use-your-own-google-cloud-oauth-client). Only a **Desktop app** client works.

### Full error reference

Every error code and its recovery is in the [desktop app's error reference](https://github.com/patrick-hudson/put.gd-desktop/blob/nightly/docs/user/errors.md).
