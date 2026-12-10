# History

By the end of this page you can find anything you captured, copy its link again and recover an upload that failed.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/history-light.avif 1368w, /_site/shots/history-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/history-dark.avif 1368w, /_site/shots/history-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/history-light.webp 1368w, /_site/shots/history-light@2x.webp 2736w">
  <img src="/_site/shots/history-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/history-dark.webp 1368w, /_site/shots/history-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The History window: today&#x27;s captures with thumbnails and times, counts beside each list on the left, and the newest capture&#x27;s details and link on the right.">
</picture>

1. Click the tray icon, or choose **Open put.gd** in the tray menu.
2. Type in **Search history**, or pick a list on the left such as **Images** or **Recordings**.
3. Select an item. Its preview, link and details open on the right.
4. Click **Copy link**. This never uploads anything again.

## Find an item

Items are grouped by day, with work in progress first. Every uploaded file has its own row, also when you uploaded several together. The heading counts what you see, such as **12 of 168 items** while a search or filter narrows it.

- **Search** looks through the stored file names.
- **Filter** adds a filter for dates, file type, destination or state. Each one shows as a chip you can change or remove.
- **Previous** and **Next** move between pages, as do ++alt+left++ and ++alt+right++.
- **List** and **Gallery**, the two icons beside **Filter**, switch the view.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gallery-light.avif 1368w, /_site/shots/gallery-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gallery-dark.avif 1368w, /_site/shots/gallery-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gallery-light.webp 1368w, /_site/shots/gallery-light@2x.webp 2736w">
  <img src="/_site/shots/gallery-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gallery-dark.webp 1368w, /_site/shots/gallery-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="History in gallery view: a grid of larger thumbnails, each with its name, details and time.">
</picture>

History works from what is stored on your computer. It doesn't list or download your cloud files.

## The details pane

Close the pane with its **×** or ++esc++. It stays closed while you select other items. To open it again, press ++enter++, double-click an item or use the details button beside **Manage**.

With the pane closed, select several items to act on them together: copy all their links, **Delete from destination…** or **Clear selection**.

## Use a result

- **Copy link** puts the link on your clipboard. An item with only a local copy offers **Copy result** instead.
- **Open** opens the link in your browser.
- **Edit…** starts a new edit of the saved image when a local PNG or JPEG copy was kept. Your earlier marks are flattened, and the result uploads as a new item.
- **Save a copy…**, in the **⋯** menu, writes the original file somewhere you choose. **Copy image** is in the same menu.
- **Copy text** reads the text in a saved PNG or JPEG copy. See [Copy text from the screen](copy-text.md#from-history).
- **Copy path**, for an [SFTP](destinations-sftp.md) upload with no link address, copies where the file went on the server.

## Show a link as a QR code

Select an uploaded item and click **QR code**, or choose **Show QR code** in its **⋯** menu. A phone can scan the code to open the link.

**Copy image** puts the code on your clipboard, and **Save…** writes it as a PNG. An expired link is renewed first where it can be. A private, removed or revoked link has no code.

## When a link expires

Expiring links from [S3](destinations-s3.md#links), [Cloudflare R2](destinations-r2.md), [Backblaze B2](destinations-b2.md) or [Google Cloud Storage](destinations-gcs.md#links) stop working after the time you chose, and History shows when. The file stays in your bucket.

1. Select the item.
2. Click **Refresh and copy link**.

You get a fresh link to the same file, with nothing uploaded again. If your saved keys aren't loaded, click **Unlock saved credentials** first. History never opens your keyring by itself.

## When something failed

Open **Failed uploads** on the left, or find the item in any list.

- **Retry upload** sends every file of that upload that hasn't arrived yet, not only the one you selected. With several, it says how many, such as **Retry 3 uploads**.
- **Retry local save** saves the local copy again without uploading.
- **Save diagnostics…** saves a report you can [send for help](troubleshooting.md#get-help).

A failure also shows for a few seconds at the bottom of History, with **Open error log**. The [Error log](settings.md#error-log) keeps every failure and what to do next.

On [Dropbox](destinations-dropbox.md) (in [nightly builds](index.md#stable-or-nightly)), [Google Drive](destinations-gdrive.md) (nightly) or [Nextcloud](destinations-nextcloud.md), an upload can arrive without its share link. The file stays in your drive, and **Finish share link** makes the link without uploading again.

If nothing was stored, the item is marked **Edit failed**, **Upload failed** or **Capture failed** with the reason, and has no retry. Start a new capture instead.

### Didn't start

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/didnt-start-light.avif 1368w, /_site/shots/didnt-start-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/didnt-start-dark.avif 1368w, /_site/shots/didnt-start-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/didnt-start-light.webp 1368w, /_site/shots/didnt-start-light@2x.webp 2736w">
  <img src="/_site/shots/didnt-start-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/didnt-start-dark.webp 1368w, /_site/shots/didnt-start-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="History in a nightly build: the newest row, Selected file, says Didn&#x27;t start · old-invoice.pdf was moved or deleted, above today&#x27;s captures.">
</picture>

An upload that put.gd refused before sending anything, such as a file that was moved or one the destination doesn't take, keeps a **Didn't start** row with the reason. It isn't a failure, so it isn't in **Failed uploads**. Select it to see which files were refused. For an image-only destination such as [Imgur](destinations-imgur.md), its details offer **Choose what happens**. See [Upload didn't start](troubleshooting.md#upload-didnt-start).

!!! note "In nightly builds for now"
    One row per uploaded file and **Didn't start** rows arrive in the next stable release. See [stable or nightly](index.md#stable-or-nightly).

## Delete a file from its destination

1. Select one or more items.
2. Click **Delete from destination…**.
3. Read the confirmation. It lists each file, its destination and what deleting does there.
4. Confirm, or click **Cancel** to send nothing.

Your local copies and History entries stay. Browsers or a CDN can show cached copies for a while.

??? note "What deleting does on each destination"
    - **Proton Drive:** put.gd can't safely delete there.
    - **[Custom uploader](destinations-custom.md):** only where the server gave a deletion address.
    - **Nextcloud** keeps deleted files in its trash bin, and **Dropbox** in **Deleted files** for your plan's recovery time.
    - **Google Drive** deletes permanently, without Trash.

    put.gd checks that a file is still the one it uploaded before deleting it. On [SFTP](destinations-sftp.md), [Cloudflare R2](destinations-r2.md), [Google Drive](destinations-gdrive.md#good-to-know) and S3-compatible services that ignore conditional deletes, a file replaced right after that check can still be deleted.

### When the destination was removed

Removing a destination leaves its files where they are, and History marks them **Destination removed**. **Delete from destination…** then offers **Remove from History only**, which forgets the record and touches no file.

To delete them after all, add a destination for the same place again: the same bucket, account and folder, or server and folder. Deleting then works through it.

??? note "When adding it back doesn't finish the job"
    - A deletion that was already under way isn't finished through the new destination. **Retry deletion** only checks whether the file is still there, and History says what to do.
    - Proton Drive and custom uploader files stay tied to the destination they were uploaded through.
    - If one file of a deletion of several failed because its destination was gone, delete that file again on its own once the destination is back and the first deletion has finished.

## Clear local history

1. Click **Manage** at the top of History.
2. Choose **Clear history records…** and confirm.

Uploaded files and your local copies remain. A file whose deletion hasn't finished stays in History until that is settled.

To forget a single item, use **Remove from History only…**. History offers it when the item's destination was removed, or when a deletion ended without removing the file.

**Clear temporary files…**, in the same menu, removes cached previews and temporary upload files, so some failed uploads can no longer be retried.

## What the tray icon shows

Hover over the tray icon to see current work. The tooltip lists up to three active items and a count of the rest.

- **Gold** from the moment you start a capture until it is taken.
- **Blue** while it is edited, encoded or saved.
- **A green fill** climbing over the blue while it uploads, then **green with a check** for a moment when it is done.
- **A red badge** for about 8 seconds when something fails. The tray menu then has a row such as **Failed uploads** that opens it. Cancelling a capture isn't a failure.
