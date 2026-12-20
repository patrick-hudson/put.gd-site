# Set up a destination

A destination is the place put.gd uploads your files to, such as a storage bucket, a cloud drive or your own server, together with how it makes your links. By the end of this page you will have picked a service, added it in put.gd and made it your default.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-light.avif 1368w, /_site/shots/storage-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-dark.avif 1368w, /_site/shots/storage-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-light.webp 1368w, /_site/shots/storage-light@2x.webp 2736w">
  <img src="/_site/shots/storage-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-dark.webp 1368w, /_site/shots/storage-dark@2x.webp 2736w" width="1368" height="814" loading="lazy" alt="An S3 destination in put.gd with its bucket, region and link settings.">
</picture>

## Pick a service

put.gd has no hosting service of its own. Your files go to storage you choose: your own bucket, drive or server, or a public host run by someone else.

| Destination | Good for | You need |
| --- | --- | --- |
| [**Cloudflare R2**](destinations-r2.md) | Direct links and custom domains at low cost | A bucket and an API token |
| [**Amazon S3 and compatible**](destinations-s3.md) | AWS accounts and S3-compatible hosts | A bucket and an access key |
| [**Backblaze B2**](destinations-b2.md) | Low-cost object storage | A bucket and an application key |
| [**Google Cloud Storage**](destinations-gcs.md) | Google Cloud projects | A bucket and a service account key |
| [**Dropbox**](destinations-dropbox.md) | The quickest setup with a Dropbox account | Browser sign-in |
| [**Google Drive**](destinations-gdrive.md) | The quickest setup with a Google account | Browser sign-in |
| [**Nextcloud**](destinations-nextcloud.md) | Your own or a hosted Nextcloud | Browser sign-in |
| [**Proton Drive**](destinations-proton.md) | An end-to-end encrypted drive | Browser sign-in |
| [**SFTP**](destinations-sftp.md) | Your own Linux server | SSH access |
| [**WebDAV**](destinations-nextcloud.md#webdav) | Any WebDAV server | An address, user name and password |
| [**Uguu**](destinations-uguu.md) | An Uguu file host you or someone you trust runs | The server's address |
| [**Catbox / Litterbox**](destinations-catbox.md) | Quick public links on a host you don't control | Nothing |
| [**Imgur**](destinations-imgur.md) | Images on Imgur | Nothing, or an Imgur sign-in |
| [**Custom uploader (HTTP)**](destinations-custom.md) | Zipline, Chibisafe, XBackBone or your own API | A ShareX `.sxcu` file, or the server's details |

[Encrypted links](encrypted-links.md) lists which destinations can encrypt your files.

## Add a destination

1. Open the put.gd window and choose **Destinations**.
2. Click **Add destination**, below the list.
3. Choose your service and follow its walkthrough, linked in the table above.
4. Click the test button, usually **Test upload and link**.
5. When the test passes, click **Make default** to send your captures there.

Fields save by themselves once they are valid. Keys and secrets are the exception: save them with **Save to keychain**. With **Credential storage** set to **This session only**, the same button reads **Use for this session** and keeps them only until put.gd closes. Secrets never enter your settings file or History.

The list shows each destination's state: **Ready to test**, **Connected** once a test passes, **Test failed**, or **Needs testing** after an upload was refused for its sign-in, permissions or a missing bucket. Proton Drive shows **Account and folder checked** or **Needs checking** instead. **Connected** stays across restarts until you change where or how the destination connects.

## Shorten public links

In nightly builds, [set up a shortener](settings.md#shorteners) once. Open a destination and choose it under **Public links → Shorten links**. Leave **None** selected to keep the original address.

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
