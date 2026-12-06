# Set up a destination

A destination is the place put.gd uploads your files to, such as a storage bucket or a Proton Drive folder, together with how it makes your links. By the end of this page you will have added one and made it your default.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-light.avif 1368w, /_site/shots/storage-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-dark.avif 1368w, /_site/shots/storage-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-light.webp 1368w, /_site/shots/storage-light@2x.webp 2736w">
  <img src="/_site/shots/storage-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-dark.webp 1368w, /_site/shots/storage-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with an S3 bucket: S3 service, bucket, region, folder, upload access request, who can open files and link domain.">
</picture>

1. Open the put.gd window and choose **Destinations**.
2. Click **Add destination**, below the list.
3. Choose your storage service, then follow its page to fill in the form. The menu groups them:
    - **Object storage**:
        - [**Amazon S3 / S3-compatible**](destinations-s3.md): your own bucket on Amazon S3 or a similar service.
        - [**Backblaze B2**](destinations-b2.md): a Backblaze bucket with public or expiring links.
        - [**Cloudflare R2**](destinations-r2.md): an R2 bucket, from its account ID or its S3 API address.
        - [**Google Cloud Storage**](destinations-gcs.md) (nightly): a Google Cloud bucket with public, custom-domain or expiring links.
    - **Cloud drives**:
        - [**Google Drive**](destinations-gdrive.md) (nightly): a folder in your Google Drive, with optional public share links.
        - [**Nextcloud**](destinations-nextcloud.md): a folder on your Nextcloud, with a share link for each file.
        - [**Proton Drive**](destinations-proton.md): a folder in your Proton account, shared through Proton's own page.
    - **File servers**:
        - [**SFTP**](destinations-sftp.md): a folder on your own server, through your own SSH setup.
        - [**WebDAV**](destinations-nextcloud.md#webdav): a folder on any WebDAV server.
    - [**Custom uploader (HTTP)**](destinations-custom.md), at the end: your own server, or any service that gives you a ShareX `.sxcu` file.
4. Click **Test upload and link**. On Proton Drive the button is **Check account and folder**, and on SFTP without a link address or Google Drive set to **Keep private (upload only)** it is **Test upload**. On destinations that support them, a passed **Test upload and link** also checks whether the destination can make [encrypted links](encrypted-links.md) (private tests skip linking).
5. Click **Make default…** to send your captures there.

Valid fields save by themselves. Keys are the exception: each form has its own button for them. A destination you haven't finished never stops another one from saving.

The list shows each destination's state: **Ready to test**, **Connected** once a test passes, **Test failed**, or **Needs testing** after an upload was refused for its sign-in, permissions or a missing bucket. **Connected** stays across restarts, until you change where or how the destination connects.

## Choose the default destination

1. Open **Settings → Save & share**.
2. Under **Capture output**, choose a destination in **Destination**.

**Make default…** at the top of the destination does the same thing. It asks you to confirm because the destination hasn't passed a test in this session. After a test passes, the button reads **Make default** and doesn't ask. The destination that is already the default has no button, as in the picture.

The new default applies to new captures. Earlier uploads stay where they are, and actions with their own [exception](settings.md#save-share) keep it.

## Turn uploads off

In **Settings → Save & share**, set **Destination** to **No destination**. put.gd then stops uploading your captures.

Local copies are a separate choice. Turn on **Keep a local copy** to keep saving captures on this computer. With no destination and no local copy, captures can't run, and the page offers both ways out: **Keep a local copy** and **Choose a destination**.

## The ⋯ menu

Select a destination and click **⋯** beside its name:

- **Rename destination** changes the name shown in put.gd. It doesn't rename a bucket, change keys or move uploaded files.
- **Storage service** switches to another service, such as from **Amazon S3 / S3-compatible** to **Backblaze B2**. It is grouped the same way as **Add destination**.
- **Remove destination…** is covered below.
- **Move up** and **Move down** change the order.

## Change the order

Drag a destination up or down the list. A line shows where it will land.

From the keyboard, select a destination and press ++alt+up++ or ++alt+down++.

The new order saves right away and also sets the order of the **Destination** lists. Nothing else changes: your default, exceptions and history stay with the same destinations.

## Remove a destination

1. Select the destination.
2. Open its **⋯** menu and choose **Remove destination…**.
3. Click **Remove destination** to confirm.

Your history, your local copies and the files already in storage all stay. The confirmation says how many History items were uploaded there, and History marks them **Destination removed**. If the default or an exception used this destination, that choice is cleared, so check **Settings → Save & share** afterwards.
