# Troubleshooting

Find your problem below. If you are still stuck, [get help](#get-help).

Every error put.gd reported is kept in [**Settings → Error log**](settings.md#error-log), with the whole message and buttons for what to do next. Start there when a notification went by too fast.

## The link was not copied

Something else used the clipboard during the upload, so put.gd left it alone.

1. Open [History](history.md) and select the upload.
2. Click **Copy link**.

## Region selection will not start while a menu is open

An open menu or another app is holding the keyboard or mouse.

Press ++esc++ or click outside the menu, then capture again.

To capture the menu itself, set **While selecting** to **Screenshot first** in [**Settings → Capture**](settings.md#capture).

## A hotkey does nothing

The desktop may not have given put.gd that key.

1. Open [**Settings → Hotkeys**](settings.md#hotkeys) and read the action's row.
2. If it reports a problem, record a different combination.
3. On GNOME, check [the extension](#nothing-captures-on-gnome).

## Upload fails with access denied

Your storage refused the request, usually because the credentials lack a permission.

1. In **Destinations**, check the bucket or folder and credentials.
2. On S3, ask the bucket owner for `s3:GetObject` and `s3:PutObject`, plus `s3:PutObjectAcl` for public-read. On Google Cloud Storage, grant the service account `storage.objects.create`, `storage.objects.get` and `storage.objects.delete` on the bucket (such as **Storage Object User** or **Storage Object Admin**). For Dropbox (nightly), click **Sign in with Dropbox…** (or **Sign in again…**) if access expired or was revoked. For Google Drive (nightly), click **Sign in with Google…** (or **Sign in again…**) if access expired or was revoked.
3. In History, click **Retry upload** on the item's row. If the upload failed because the **Upload folder** on Dropbox or Google Drive was deleted, changing **Upload folder** in **Destinations** applies to new uploads—retrying an existing failed item still targets its original folder, so start a new upload after picking **App folder (/Apps/put.gd)**, **My Drive (root)**, another folder or **New folder…**.

## The public link does not open

The file uploaded, but its link domain or access settings don't serve it publicly.

1. In **Destinations**, correct the link domain and access choice.
2. Click **Test upload and link**.
3. Upload again. Existing items keep their original link.

## An upload says its state is unknown

The reply was lost, so the file may or may not have arrived. History shows **Upload status unknown**.

In History, click **Retry upload** on the item's row. put.gd checks what arrived before uploading again. Don't clear temporary files first; the retry needs them.

A [custom uploader](destinations-custom.md) is the exception: its server names each file, so put.gd can't check. Look on the server first, because a retry there can leave a second copy.

## A link has expired

Expiring links from S3, Cloudflare R2, Backblaze B2 or Google Cloud Storage stop working after the time set on the destination. The file is still in your bucket.

In History, select the item and click **Refresh and copy link**. See [when a link expires](history.md#when-a-link-expires).

## A Nextcloud upload has no link

The file is in your Nextcloud, but the share link couldn't be made. Your Nextcloud may require a password on public links, have them turned off, or have been unreachable.

1. Fix the cause, or ask your Nextcloud's admin.
2. In History, select the item and click **Finish share link**. Nothing uploads again.

## Dropbox sign-in, folder or sharing fails

Dropbox is available in [nightly builds](index.md#stable-or-nightly); see the [Dropbox setup walkthrough](destinations-dropbox.md) for full steps.

- **Missing App key or sign-in rejected:** on builds without a built-in Dropbox App key, enter an **App folder** App key from the Dropbox App Console under **Credentials** (no App secret is used), click **Save to keychain** or **Use for this session**, make sure all four exact loopback redirect URIs (`http://127.0.0.1:45821/callback` through `45824/callback`) and all five required scopes are saved, and then click **Sign in with Dropbox…**.
- **Locked credentials, expired session or account mismatch:** if your saved Dropbox credentials are locked, click **Unlock saved credentials** in **Destinations** (or [History](history.md)). If access expired or was revoked, click **Sign in with Dropbox…** (or **Sign in again…**) in **Destinations** and allow access. To retry or manage an existing upload, sign in with the same Dropbox account and App key it was originally uploaded with—signing in with a different Dropbox account or App key cannot recover an upload bound to the original account or app.
- **Subfolder missing or name already exists:** if your subfolder was deleted or renamed in Dropbox, click the refresh icon beside **Upload folder** and pick **App folder (/Apps/put.gd)**, another subfolder or **New folder…** (this applies to new uploads; retrying an existing failed item still targets its original folder). Because Dropbox uploads never overwrite existing files, choose **Add a unique suffix** or **Skip duplicate names** under [**Settings → Save & share → File names**](settings.md#save-share).
- **Dropbox storage full:** free up space in your Dropbox account, then click **Retry upload** in [History](history.md).
- **Interrupted upload stays Upload status unknown:** if a Dropbox upload was interrupted before it finished, clicking **Retry upload** checks Dropbox first. If the file isn't there, put.gd uploads it; if an identically sized, matching file already exists at that path, put.gd leaves it as **Upload status unknown** rather than assuming the file is its own—check your Dropbox App folder first.
- **Upload has no link or team policy blocks sharing:** the file is in your Dropbox App folder, but its share link couldn't be made (for example a Dropbox team policy blocks public links). Fix the cause, then select the item in [History](history.md) and click **Finish share link** (nothing uploads again). To skip share links on future uploads, switch **Links** to **Keep private (upload only)** in **Destinations** and make sure [**Settings → Save & share → Sharing**](settings.md#save-share) (and any per-action exceptions) are set to **Destination default** or **Keep private**, rather than **Create a share link** (this does not clear an existing item's unfinished link state).
- **Sign-out busy or couldn't revoke remotely:** if another Dropbox request or token refresh is still running, wait a moment and click **Sign out** again. Local sign-out still finishes if remote revocation fails (for example while offline) or is conservatively skipped because another saved destination shares the same Dropbox account and App key—or uses the same Dropbox account while its saved credentials are locked or unavailable. If you want to revoke access in Dropbox manually under **Settings → Connected apps**, sign out or remove any other destination sharing that same Dropbox account and App key first (or disconnect the corresponding app only if you accept that any destination still using it will lose access until you sign in again).

## Google Drive sign-in, folder or sharing fails

- **Missing OAuth client or sign-in rejected:** on builds without a built-in OAuth client, import a Google Cloud Console **Desktop app** (`"installed"`) OAuth client JSON under **Credentials** (web and Service Account JSON files are rejected). If access expired or was revoked, click **Sign in with Google…** (or **Sign in again…**) in **Destinations** and allow Google Drive file access.
- **Private upload refused in a shared folder:** put.gd won't upload privately into a non-root Google Drive folder shared with anyone or a domain. Choose a private folder, select **My Drive (root)**, or switch **Links** to **Create a share link**.
- **Upload has no link:** the file is in your Google Drive, but its share link couldn't be made. Fix the cause, then select the item in History and click **Finish share link**. Nothing uploads again.

## SFTP says the server's key is unknown or changed

- **Unknown.** put.gd hasn't seen this server before. Click **Test upload** in Destinations, compare the key it shows with the one from your server's admin, then click **Trust key**. See [the first connection](destinations-sftp.md#the-first-connection).
- **Changed.** This can mean someone is intercepting the connection. Ask your server's admin whether the key was replaced before you trust the new one. If the old key is in your own `known_hosts`, the message gives the command that removes it.

## Copy text doesn't work

The **Copy text** button and the tray entry say why.

- **It needs the Tesseract English data.** Install `tesseract-ocr-eng` on Ubuntu, Mint and Debian, `tesseract-langpack-eng` on Fedora, or `tesseract-data-eng` on Arch. The packages normally bring it.
- **This system cannot confine the recognition helper.** put.gd reads text only in a locked-down helper, which needs Linux 6.2 or newer with Landlock turned on. Update your kernel.
- **It needs the putgd-ocr helper.** Reinstall put.gd.
- **The data for a language is not installed.** Install that language's package, or choose another in **Settings → Text & redaction → Text recognition**. See [other languages](copy-text.md#other-languages).
- **The image is too large.** Select a smaller area.

!!! note "In nightly builds for now"
    The PaddleOCR troubleshooting items below apply to the optional [PaddleOCR engine](copy-text.md#recognition-engine) in nightly builds. See [stable or nightly](index.md#stable-or-nightly).

- **PaddleOCR needs ONNX Runtime.** Install `libonnxruntime1.21` on Debian 13, `libonnxruntime1.23` on Ubuntu 26.04, `onnxruntime` on Fedora 44/45, or `onnxruntime-cpu` on Arch — or use the Ubuntu 24.04 / Linux Mint 22.3 DEB or the AppImage, which bundle it. Reopen **Settings → Text & redaction** to detect it without restarting put.gd, or switch **Recognition engine** back to **Tesseract (built-in)**.
- **PaddleOCR model is not downloaded, outdated, incomplete or damaged.** Open [**Settings → Text & redaction → Text recognition**](copy-text.md#recognition-engine) and click **Download model**. If you previously installed the retired **PP-OCRv5 Mobile English** pack and the folder passes safety checks with its validated `.putgd-pack-owner` marker, Settings shows **Update available (PP-OCRv6 Tiny, 6.02 MB)** (reported in CLI and diagnostics as `outdated_pack`): click **Download model** to atomically replace it with **PP-OCRv6 Tiny**, or click **Delete model** to remove it. Even with a valid marker, unexpected files cause put.gd to refuse replacement or deletion to protect your data; if your filesystem doesn't support atomic replacement, put.gd preserves the old pack and you should click **Delete model**, then **Download model**. If recoverable incomplete or damaged files remain, click **Delete model** first, then **Download model** again. Deletion is refused while a download, text recognition, the editor or a sensitive-text check is active; cancel or finish that work first.
- **PaddleOCR model folder failed safety checks, or download/deletion was refused for unexpected files.** put.gd reports **Model folder failed safety checks** when `~/.local/share/putgd/models/paddleocr/` (or `$XDG_DATA_HOME/putgd/models/paddleocr/`), another component of its parent path (other than a system home-directory alias such as `/home/<user>` → `/var/home/<user>` on Atomic Linux, which put.gd allows), or its reader lock file (`.putgd-rd-*.lock`) involves a symbolic link or unsafe ownership or permissions; an unsafe mutation lock file (`.putgd-mut-*.lock`) also causes put.gd to refuse downloads and deletions. Separately, put.gd refuses to download into or delete the model folder if it contains unexpected files outside the current PaddleOCR pack — or, only when the folder carries a validated retired-pack `.putgd-pack-owner` marker, a retired put.gd-managed pack — so it won't touch your own data (without a valid retired-pack marker, retired-pack-exclusive filenames such as `ppocrv5_en_dict.txt` are treated as unexpected files and aren't removed automatically). Inspect that path without following symbolic links, move any unexpected files somewhere safe, clear only unexpected symlinks (without deleting their targets or touching a system home-directory alias) and ensure owner-only permissions — or switch back to **Tesseract (built-in)**.
- **PaddleOCR doesn't support this language.** **PP-OCRv6 Tiny** covers 34 languages — English (`eng`), Simplified Chinese (`chi_sim`), and covered Latin-script languages — not Cyrillic, Arabic, Hebrew, Japanese, Korean, Greek, Indic and non-Latin Southeast Asian scripts, or Traditional Chinese. Switch **Recognition engine** to **Tesseract (built-in)** for uncovered scripts or automatic script detection.

## Upload with put.gd is missing from the right-click menu

The file manager may not have loaded the entry yet, or it may sit in a submenu; see [where it appears](file-manager.md).

- **Files** keeps running after its last window closes, so the entry may appear only after it restarts. Log out and back in. With the AppImage, put.gd's first-run notice also offers **Restart Files** if your notifications can show buttons. That closes all Files windows.
- **PCManFM and PCManFM-Qt** load their entries at the first file menu they show. Restart one that has already shown a menu.
- **With the AppImage**, check that **Settings → General → File manager → File manager menu** is on.

## Upload didn't start

**Upload didn't start** means put.gd refused the upload before sending anything, because of what you chose or a limit. It isn't a failure: nothing goes into **Failed uploads**, the tray shows no failure badge, and History keeps a **Didn't start** row that says why. The usual reasons:

- **A copied or selected file was moved or deleted** since you chose it. Copy or select it again from where it is now.
- **The clipboard is empty**, or holds nothing put.gd uploads.
- **Something is over a limit**, such as **Largest file**, **Files in a batch** or the clipboard text limit, under **Settings → Advanced → Resource limits**.
- **The destination doesn't take the file**: it's too large, or of a type the destination refuses, such as anything but an image on [Imgur](destinations-imgur.md). The notice names a saved destination that would take it. On an image-only destination, **Choose what happens** opens its [Other uploads](destinations-imgur.md#other-uploads) choice.
- **Too little disk space** to queue the upload.

When only some of several files can't go, the rest still upload and the notice says, for example, "4 of 5 files uploaded".

!!! note "In nightly builds for now"
    The **Upload didn't start** notice and **Didn't start** rows arrive in the next stable release. See [stable or nightly](index.md#stable-or-nightly).

## The file manager upload was refused

A notification names the problem and every file affected.

- **No local path:** the location has no path on this computer. Network locations through GVfs need the `gvfs-fuse` package.
- **Empty file:** put.gd won't upload a file of 0 bytes.
- **Over the limit:** raise **Largest file** or **Largest batch** under **Settings → Advanced → Resource limits**. A destination's own maximum still applies.
- **put.gd was just updated:** quit put.gd from its tray menu, then try again.

## An encrypted upload was refused

Nothing was uploaded, and the notice says why.

- **The destination needs one passed test.** The notice opens the destination's **Encrypted links** card. Click **Test upload and link** there, and when it passes, try again.
- **The test failed.** The card gives the reason, such as links that aren't https, or a server that downloads `.html` files instead of opening them. Fix that and test again.
- **The file is too large.** A file over 2 GB can't be encrypted, nor one over 64 MB where the destination's links are expiring. Turn off **Encrypt** to upload it as an ordinary link.
- **The passphrase isn't loaded.** Unlock it in **Destinations**, then try again.

See [Share with encrypted links](encrypted-links.md).

## Nothing captures on GNOME

GNOME needs put.gd's Shell extension, loaded in your current login.

1. Start put.gd. If it asks you to log out, log out and back in, then start put.gd again.
2. Capture again.

If put.gd names something else in the way, such as extensions being turned off in the Extensions app, fix that and capture again.

On the stable release, also turn the extension on after logging back in. With the stable AppImage, [install the extension first](desktops.md#gnome).

```bash
gnome-extensions enable putgd@put.gd
```

## Capture window is unavailable on Budgie

Budgie's Wayland session needs labwc 0.20 or newer to capture one window, and Fedora 44 and Ubuntu 26.04 ship an older one. The **Capture window** button shows a warning and its tooltip names what is missing.

Use **Capture region** instead.

## Captures are refused on Hyprland

With Hyprland's permission enforcement on, Hyprland hands put.gd an empty picture until you allow it. put.gd's message gives the rule to add.

For the package, add these to your Hyprland configuration, then restart Hyprland:

```lua
hl.permission({ binary = [[/usr/bin/putgd]], type = "screencopy", mode = "allow" })
hl.permission({ binary = [[/usr/bin/putgd-record]], type = "screencopy", mode = "allow" })
```

The AppImage runs from a different temporary folder each time, so approve it at Hyprland's prompt on each run.

## Recording will not start

put.gd's message names what is missing: an [encoder](record.md#if-recording-will-not-start), the [GNOME extension](#nothing-captures-on-gnome) or disk space.

## The recording bar says No microphone

put.gd found no microphone it can open. Hover over the box for the reason.

1. Plug a microphone in. The bar offers it within a second or two.
2. If it is still missing, make it your system's input device in your desktop's sound settings, or choose it in [**Settings → Capture → Screen recording → Microphone**](settings.md#capture).

## Get help

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/advanced-light.avif 1368w, /_site/shots/advanced-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/advanced-dark.avif 1368w, /_site/shots/advanced-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/advanced-light.webp 1368w, /_site/shots/advanced-light@2x.webp 2736w">
  <img src="/_site/shots/advanced-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/advanced-dark.webp 1368w, /_site/shots/advanced-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → Advanced: History, Resource limits, Performance with Unhinged mode, and Diagnostics.">
</picture>

1. In **Settings → Advanced → Diagnostics**, tick **Keep detailed debug logs for 24 hours**.
2. Make the problem happen again.
3. Beside **Diagnostics package**, click **Create…**.
4. Leave **Include file names** off to keep names hashed.
5. To keep the package on this computer, untick **Also upload to … and copy a link** if it appears, then click **Save package**.
6. Attach the file to [a new issue](https://github.com/patrick-hudson/put.gd-desktop/issues).

For one failed upload, click **Save diagnostics…** on its History item, or **Save diagnostics for this operation** on its [Error log](settings.md#error-log) entry, instead.

Apart from any [false-alarm reports](sensitive-text.md#report-a-false-alarm) you saved, the package never holds credentials, tokens, signed links, file contents, screenshots or clipboard text. A false-alarm report is a picture of your screen and the text read from it, unredacted, so it can show a password, a key or anything else that was on screen. The preview says when the package includes reports: look through them before you attach the package to a public issue.
