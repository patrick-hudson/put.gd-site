# History

Find anything you captured, copy its link again and recover an upload that failed.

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

Items are grouped by day, with work in progress first. Every uploaded file has its own row.

- **Search** looks through the stored file names.
- **Filter** narrows the list by date, file type, destination or state.
- **List** and **Gallery**, the two icons beside **Filter**, switch the view.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gallery-light.avif 1368w, /_site/shots/gallery-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gallery-dark.avif 1368w, /_site/shots/gallery-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gallery-light.webp 1368w, /_site/shots/gallery-light@2x.webp 2736w">
  <img src="/_site/shots/gallery-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gallery-dark.webp 1368w, /_site/shots/gallery-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="History in gallery view: a grid of larger thumbnails, each with its name, details and time.">
</picture>

To act on several items at once, close the details pane with ++esc++ and select them. ++enter++ opens the pane again.

## Use a result

- **Copy link** puts the link on your clipboard. An item with only a local copy offers **Copy result** instead.
- **Open** opens the link in your browser.
- **Edit…** edits the kept local copy again. The result uploads as a new item.
- **Copy text** reads the text in the kept copy. See [Copy text from the screen](copy-text.md#from-history).
- **Save a copy…** and **Copy image** are in the **⋯** menu.
- **Copy path** shows where an [SFTP](destinations-sftp.md) upload with no link address went on the server.

## Show a link as a QR code

Select an uploaded item and click **QR code**. A phone can scan the code to open the link. **Copy image** and **Save…** share the code itself.

## When a link expires

Expiring links from [S3](destinations-s3.md#links), [Cloudflare R2](destinations-r2.md), [Backblaze B2](destinations-b2.md) or [Google Cloud Storage](destinations-gcs.md#links) stop working after the time you chose. The file stays in your bucket.

1. Select the item.
2. Click **Refresh and copy link**.

You get a fresh link to the same file, with nothing uploaded again. If your saved keys aren't loaded, click **Unlock saved credentials** first.

## When something failed

Open **Failed uploads** on the left.

- **Retry upload** sends every file of that upload that hasn't arrived yet.
- **Retry local save** saves the local copy again without uploading.
- **Save diagnostics…** saves a report you can [send for help](troubleshooting.md#get-help).

The [Error log](settings.md#error-log) keeps every failure and what to do next. On [Dropbox](destinations-dropbox.md) (nightly), [Google Drive](destinations-gdrive.md) (nightly) or [Nextcloud](destinations-nextcloud.md), an upload can arrive without its share link: **Finish share link** makes it without uploading again.

An item marked **Capture failed**, **Edit failed** or **Upload failed** with no retry has nothing stored. Start a new capture instead.

### Didn't start

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/didnt-start-light.avif 1368w, /_site/shots/didnt-start-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/didnt-start-dark.avif 1368w, /_site/shots/didnt-start-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/didnt-start-light.webp 1368w, /_site/shots/didnt-start-light@2x.webp 2736w">
  <img src="/_site/shots/didnt-start-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/didnt-start-dark.webp 1368w, /_site/shots/didnt-start-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="History in a nightly build: the newest row, Selected file, says Didn&#x27;t start · old-invoice.pdf was moved or deleted, above today&#x27;s captures.">
</picture>

An upload that put.gd refused before sending anything keeps a **Didn't start** row with the reason. It isn't counted as a failure. Select it to see which files were refused, then see [Upload didn't start](troubleshooting.md#upload-didnt-start).

!!! note "In nightly builds for now"
    One row per uploaded file and **Didn't start** rows arrive in the next stable release. See [stable or nightly](index.md#stable-or-nightly).

## Delete a file from its destination

1. Select one or more items.
2. Click **Delete from destination…**.
3. Read the confirmation, which says what deleting does on each destination, and confirm.

Your local copies and History entries stay. Browsers or a CDN can show cached copies for a while.

??? note "What deleting does on each destination"
    - **Proton Drive:** put.gd can't safely delete there.
    - **[Custom uploader](destinations-custom.md):** only where the server gave a deletion address.
    - **Nextcloud** keeps deleted files in its trash bin, and **Dropbox** in **Deleted files** for your plan's recovery time.
    - **Google Drive** deletes permanently, without Trash.

    put.gd checks that a file is still the one it uploaded before deleting it. On [SFTP](destinations-sftp.md), [Cloudflare R2](destinations-r2.md), [Google Drive](destinations-gdrive.md#good-to-know) and S3-compatible services that ignore conditional deletes, a file replaced right after that check can still be deleted.

??? note "When the destination was removed"
    Removing a destination leaves its files where they are, and History marks them **Destination removed**. **Delete from destination…** then offers **Remove from History only**, which forgets the record and touches no file.

    To delete them after all, add a destination for the same place again: the same bucket, account and folder, or server and folder. Deleting then works through it, with these exceptions:

    - A deletion that was already under way isn't finished through the new destination. **Retry deletion** only checks whether the file is still there, and History says what to do.
    - Proton Drive and custom uploader files stay tied to the destination they were uploaded through.
    - Google Drive files need the same OAuth client that uploaded them. Official packages always use the same one.
    - If one file of a deletion of several failed because its destination was gone, delete that file again on its own once the destination is back and the first deletion has finished.

## Clear local history

1. Click **Manage** at the top of History.
2. Choose **Clear history records…** and confirm.

Uploaded files and your local copies remain. **Clear temporary files…**, in the same menu, removes cached previews and temporary upload files, so some failed uploads can no longer be retried.

## What the tray icon shows

Hover over the tray icon to see current work. It turns **gold** while you capture, **blue** while put.gd edits, encodes or saves, fills **green** while it uploads and shows a **check** when done. A **red badge** shows for about 8 seconds when something fails.
