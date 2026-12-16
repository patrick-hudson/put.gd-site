# What's new in 26.1216

The redesigned window puts your usual capture one click away. Browse photos in a filmstrip, share an album with one link, and read text offline.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/history-light.avif 1368w, /_site/shots/history-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/history-dark.avif 1368w, /_site/shots/history-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/history-light.webp 1368w, /_site/shots/history-light@2x.webp 2736w">
  <img src="/_site/shots/history-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/history-dark.webp 1368w, /_site/shots/history-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="History with recent uploads in a list and a preview of the selected capture on the right.">
</picture>

## Choose your main capture

Open [Settings → Capture](settings.md#capture) and set **Main capture button** to the action you use most. For a different capture, open its arrow. The button still remembers your usual choice.

Use **Edit** for a region, an existing file or the clipboard. To mark up a long page, try [Capture scrolling region & edit](scrolling.md#edit-it-first).

## Find and share files

- In [History](history.md#browse-a-filmstrip), choose **Filmstrip** and move between pictures with the arrow keys. Press ++space++ for a larger preview.
- Open the arrow beside **Upload** to [choose files](file-manager.md#choose-files-from-putgd). Each file gets its own row in History.
- Use **Album** to [share several images](albums.md) in the order you choose, with a title and captions.
- Choose **Link format** under [Save & share](settings.md#save-share) to paste a plain link, Markdown or HTML.

## New destinations

Add [Dropbox](destinations-dropbox.md), [Google Drive](destinations-gdrive.md) or [Google Cloud Storage](destinations-gcs.md). For public links, see [Imgur](destinations-imgur.md), [Catbox and Litterbox](destinations-catbox.md) and [Uguu](destinations-uguu.md).

## Read text offline

[Copy text](copy-text.md#recognition-engine) uses the included PaddleOCR model by default. If it can't run, put.gd uses Tesseract. Your saved engine choice carries over.

## Earlier: 26.1201

This stable release follows 26.1124. It adds encrypted links, splits **Settings → Capture** into clearer pages, lets you report a false alarm from the private-details check, and brings shorter wording and many fixes. To get it, see [Keeping it updated](updating.md).

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/encrypted-light.avif 928w, /_site/shots/encrypted-light@2x.avif 1856w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/encrypted-dark.avif 928w, /_site/shots/encrypted-dark@2x.avif 1856w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/encrypted-light.webp 928w, /_site/shots/encrypted-light@2x.webp 1856w">
  <img src="/_site/shots/encrypted-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/encrypted-dark.webp 928w, /_site/shots/encrypted-dark@2x.webp 1856w" width="928" height="228" loading="lazy" alt="Encrypted links set to On after the destination passed the link test.">
</picture>

### Encrypted links

An [encrypted link](encrypted-links.md) opens only for people who have the link. put.gd encrypts the file on your computer and uploads it inside a small page that unlocks itself in the browser, so your bucket, its CDN and their logs see only scrambled data.

- Turn it on per destination in its **Encrypted links** card once **Test upload and link** has passed. The test checks that the destination's links open the page safely, over https.
- **On with a passphrase** asks for a passphrase as well, so a forwarded link alone opens nothing.
- Encrypt a single upload with **Encrypt** in the editor and the recording review, or **Capture region (encrypted)** in the tray.
- Your file manager gains **Upload encrypted with put.gd**, shown where your destination can encrypt. See [Upload from your file manager](file-manager.md#encrypted-uploads).

It works on S3, Cloudflare R2, Backblaze B2, WebDAV, SFTP with a link address and custom uploaders. Proton Drive already encrypts end to end, and Nextcloud can't serve the page.

### Settings in clearer pages

**Settings → Capture** is now three pages:

- **Capture**: region selection, capture delay, scrolling capture, screen recording and capture style.
- **Save & share**: where captures go and whether they get a link, local copies, and file names.
- **Text & redaction**: the languages put.gd reads, your redaction list, and the sensitive-text check.

No setting changes. See [Settings](settings.md).

### Report a false alarm

When the [private-details check](sensitive-text.md#report-a-false-alarm) flags something harmless, select **Not sensitive**. put.gd saves a false-alarm report on your computer for diagnostics. What to upload stays your choice.

### Shorter, plainer words

- Tray, status, notification and error messages say what happened in fewer words.
- Settings descriptions, titles, tooltips and dialogs are shorter. The recording review reads more plainly.
- Sizes show as KB and MB everywhere, counted in 1024s.
- **Add destination** and **Storage service** group the services into Object storage, Cloud drives and File servers.
- The Proton Drive page shows what it is waiting for, such as **Loading your Proton account and folders…**.
- Rounded outlines are crisp, and the recording bar counts the time smoothly in milliseconds.

### Fixes

- The tray menu no longer shows up in a capture you start from it.
- Several files uploaded together copy their links once, as one list.
- Scrolling capture on X11 follows at 60 frames per second, or 30 when the computer can't keep up, and auto-scroll recovers when its first step misses.
- Deleting from History no longer leaves files behind on S3, and an XBackBone deletion counts as done once the link is gone.
- The editor no longer crashes on some pen strokes, and an upload from an editor that is slow to close goes through.
- The scroll wheel over a closed dropdown or number field scrolls the page instead of changing the value.
- The tray menu opens faster on Cinnamon.
- The private-details check flags fewer harmless words, numbers and codes.
- If you used the AppImage before the DEB or RPM, the package moves the AppImage's old right-click entries aside so both entries show.

### Under the hood

Qt 6.12.1, FFmpeg 9.1, Tesseract 5.5.5 and a newer AWS SDK.

## Earlier: 26.1124

This stable release follows 26.1105.3906. It adds new places to upload to, a check that catches passwords, keys and card numbers before a capture leaves your computer, styled screenshots, text reading in more languages, and many reliability fixes. To get it, see [Keeping it updated](updating.md).

### New places to upload

- **[SFTP](destinations-sftp.md)** uploads to your own server over SSH, signing in with a password or a key file.
- **[Nextcloud and WebDAV](destinations-nextcloud.md)** uploads to a Nextcloud server or any WebDAV share, and copies a share link for you.
- **[Cloudflare R2](destinations-r2.md)** is its own destination, with tokens for a single bucket.
- **[Custom uploader](destinations-custom.md)** sends captures to your own upload address, and imports a ShareX `.sxcu` file.
- S3 can hand out [links that expire](destinations-s3.md#links), and you can [renew an S3 or B2 link](history.md#when-a-link-expires) from History.
- Large B2 uploads send four parts at a time. Proton Drive, still experimental, uploads with a share link in under two seconds.

### Catch private details before they upload

Turn on **Check captures for sensitive text before uploading** in **Settings → Text & redaction → Sensitive text**. put.gd then reads each capture before it uploads and looks for card numbers, keys and tokens, email addresses, phone numbers, IP addresses, your username and name, and your own words and patterns. For each kind you choose **Off**, **Warn** or **Redact automatically**.

When it warns, a small panel shows a preview with the covers in place, never the text itself, and four buttons: **Redact and upload**, **Open in editor**, **Upload anyway** and **Cancel**. Kinds set to **Redact automatically** are covered and uploaded without asking. If the check can't finish, put.gd asks before uploading. See [Check for private details](sensitive-text.md).

### Quick redact covers much more

The editor's [Quick redact](edit.md#quick-redact) now finds passwords in connection strings, commands, forms and diffs, secret settings, webhook addresses, 2FA secrets and QR codes that hold one, keys from many more providers, your username and name, and your own list. It leaves hashes, dates, version numbers and other look-alikes alone far more often.

### Capture style

[Capture style](style.md) puts screenshots on a backdrop with padding, rounded corners and a soft shadow: a dark grey gradient, **Amber**, **Paper**, **Clear** or your own. The original is kept beside the styled copy, and the editor's **Style** tool changes the look later.

### Text in more languages

[Copy text](copy-text.md) and the private-details check read Chinese, Russian and other non-Latin pages in their own language while you leave the languages on **Automatic** (see [text in another script](copy-text.md#text-in-another-script)). Emoji copy as emoji, faint lines get a second read, and dense 4K screens finish faster.

### Unhinged mode

**Unhinged mode**, under [Settings → Advanced](settings.md#advanced), lets text reading, recording and History previews use more of the processor. They finish sooner, and your other apps may slow down. It is off by default.

### More ways to capture

- [Scrolling capture](scrolling.md) for pages taller than the screen, scrolled by you or by put.gd.
- [Capture monitor, Capture after a delay and Repeat last region](capture.md).
- [Copy text from region](copy-text.md) and QR codes.
- The editor's line, ellipse, pen, step number and pixelate tools, and **Copy image**.
- Recordings with your [microphone](record.md#record-your-voice) and [click highlights](record.md#show-your-clicks), and a new [review window](record.md#the-review-window) with cuts and a filmstrip.
- The [error log](settings.md#error-log) in Settings, and a [QR code](history.md#show-a-link-as-a-qr-code) for any link in History.

### More desktops and packages

- [Budgie on Wayland and Hyprland](desktops.md).
- A Fedora 45 package, and Arch packages from a signed repository.
- On GNOME 50, setup takes [a single logout](index.md#on-gnome-log-out-once).

### Reliability

- A recording whose screen share disappears stops with a clear error instead of getting stuck.
- A region you accepted is kept when capture is slow to finish.
- An unclear reply from the server no longer sends an upload twice, and slow S3 and B2 uploads are allowed to finish.
- An upload whose link didn't finish is no longer shown as failed, and one **Retry** finishes it.
- Settings save one change at a time, and a destination keeps its passed test.
- The AppImage bundles a newer FFmpeg with known security fixes.

### Known limits

- The private-details check only covers text put.gd can read. Very small, faint or low-contrast text, and a number split across two lines, can be missed.
- On a page in a script you haven't chosen, the check can mistake text for a key. Choose **Upload anyway** when nothing is secret.
- On Fedora with GNOME, about one time in a hundred the editor closes as it opens. Open it again.
