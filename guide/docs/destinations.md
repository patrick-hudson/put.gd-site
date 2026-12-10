# Set up a destination

A destination is the place put.gd uploads your files to, such as a storage bucket, a cloud drive or your own server, together with how it makes your links. By the end of this page you will have picked a service, added it in put.gd and made it your default.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-light.avif 1368w, /_site/shots/storage-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-dark.avif 1368w, /_site/shots/storage-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-light.webp 1368w, /_site/shots/storage-light@2x.webp 2736w">
  <img src="/_site/shots/storage-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-dark.webp 1368w, /_site/shots/storage-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with an S3 bucket: S3 service, bucket, region, folder, upload access request, who can open files and link domain.">
</picture>

## Which destination should I pick?

put.gd never runs its own hosting service: your files go straight to storage you control. Pick the service that best fits how you want to share links.

| Destination | Best for | Free tier / billing | Setup | Link types | Encrypted links |
| --- | --- | --- | --- | --- | --- |
| [**Cloudflare R2**](destinations-r2.md) | Direct links & custom domains with low cost | Generous free tier, no egress fees (card required) | Bucket + API token | Expiring (1–7 days), `r2.dev`, or custom HTTPS domain | Yes (up to 2 GB public / 64 MB expiring) |
| [**Amazon S3 & compatible**](destinations-s3.md) | AWS accounts, teams, or S3-compatible hosts | Usage-billed (AWS) or varies by provider | Bucket + IAM access key | Public, custom HTTPS domain, or expiring (1–7 days) | Yes (up to 2 GB public / 64 MB expiring) |
| [**Backblaze B2**](destinations-b2.md) | Simple, low-cost object storage | 10 GB free (public buckets need payment history) | Bucket + application key | Public, custom HTTPS domain, or expiring (1–7 days) | Yes (up to 2 GB public / 64 MB expiring) |
| [**Google Cloud Storage**](destinations-gcs.md) (nightly) | Google Cloud projects & teams | Usage-billed (Always Free allowance in select US regions) | Bucket + service account JSON | Public, custom HTTPS domain, or expiring (1–7 days) | Yes (up to 2 GB public / 64 MB expiring) |
| [**Dropbox**](destinations-dropbox.md) (nightly) | Fastest setup with an existing Dropbox account | Uses your Dropbox storage | Browser sign-in | Public share link or private (upload only) | No |
| [**Google Drive**](destinations-gdrive.md) (nightly) | Fastest setup with an existing Google account | Uses your Google Drive storage | Browser sign-in | Public share link or private (upload only) | No |
| [**Nextcloud**](destinations-nextcloud.md) | Self-hosted or hosted Nextcloud users | Uses your Nextcloud server | Browser sign-in or app password | Nextcloud public share page | No |
| [**Proton Drive**](destinations-proton.md) | End-to-end encrypted cloud drive | Uses your Proton plan (free or paid) | Browser sign-in | Proton share page (optional expiry & password) or private | No (Proton encrypts files end to end) |
| [**SFTP**](destinations-sftp.md) | Your own Linux server or VPS | Uses your server | SSH key, agent, or password | Custom HTTPS URL or upload only (**Copy path** in History) | Yes (with a **Link address**) |
| [**WebDAV**](destinations-nextcloud.md#webdav) | Any standard WebDAV server | Uses your server | URL + user & password | WebDAV URL or custom HTTPS **Link address** | Yes (when server serves `.html`) |
| [**Uguu**](destinations-uguu.md) (nightly) | Your own Uguu file host | Uses your server | Server address | Public link from your server (put.gd can't delete) | No |
| [**Catbox / Litterbox**](destinations-catbox.md) (nightly) | Quick public links with no account | Free | Nothing (optional Catbox userhash) | Public link; Litterbox deletes after 1–72 hours | No |
| [**Imgur**](destinations-imgur.md) (nightly) | Images on Imgur, anonymously or in your account | Free | Your installed browser (optional sign-in) | Public `i.imgur.com` image link | No |
| [**Custom uploader (HTTP)**](destinations-custom.md) | Zipline, Chibisafe, XBackBone, or your own API | Uses your server or host | Import `.sxcu` file or fill form | Whatever URL the server returns | Up to 64 MB (when test passes) |

!!! tip "Quick recommendations"
    - **Fastest 1-click sign-in:** [**Dropbox**](destinations-dropbox.md) (nightly), [**Google Drive**](destinations-gdrive.md) (nightly), [**Nextcloud**](destinations-nextcloud.md) or [**Proton Drive**](destinations-proton.md) — no buckets or IAM policies required.
    - **Best for direct image embeds & custom domains:** [**Cloudflare R2**](destinations-r2.md) — zero bandwidth fees, built-in custom domain TLS and single-bucket API tokens.
    - **Best for private expiring links or encrypted links:** [**Cloudflare R2**](destinations-r2.md), [**Amazon S3**](destinations-s3.md), [**Backblaze B2**](destinations-b2.md) or [**Google Cloud Storage**](destinations-gcs.md) (nightly).
    - **Already using a self-hosted uploader?** [**Custom uploader (HTTP)**](destinations-custom.md) imports ShareX `.sxcu` files directly.

## Add a destination

1. Open the put.gd window and choose **Destinations**.
2. Click **Add destination**, below the list.
3. Choose your storage service, then follow its walkthrough to configure the provider and fill in the form. The menu groups them:
    - **Object storage**:
        - [**Amazon S3 / S3-compatible**](destinations-s3.md): your own bucket on Amazon S3 or a similar service.
        - [**Backblaze B2**](destinations-b2.md): a Backblaze bucket with public or expiring links.
        - [**Cloudflare R2**](destinations-r2.md): an R2 bucket, from its account ID or its S3 API address.
        - [**Google Cloud Storage**](destinations-gcs.md) (nightly): a Google Cloud bucket with public, custom-domain or expiring links.
    - **Cloud drives**:
        - [**Dropbox**](destinations-dropbox.md) (nightly): put.gd's dedicated App folder in your Dropbox, with optional public share links.
        - [**Google Drive**](destinations-gdrive.md) (nightly): a folder in your Google Drive, with optional public share links.
        - [**Nextcloud**](destinations-nextcloud.md): a folder on your Nextcloud, with a share link for each file.
        - [**Proton Drive**](destinations-proton.md): a folder in your Proton account, shared through Proton's own page.
    - **File servers**:
        - [**SFTP**](destinations-sftp.md): a folder on your own server, through your own SSH setup.
        - [**Uguu**](destinations-uguu.md) (nightly): your own Uguu file host, with a public link for each file.
        - [**WebDAV**](destinations-nextcloud.md#webdav): a folder on any WebDAV server.
    - **Public file hosts** (nightly), after your own storage:
        - [**Catbox**](destinations-catbox.md): public links, kept for a long time, no account needed.
        - [**Litterbox (temporary)**](destinations-catbox.md#add-litterbox): public links that expire after 1 to 72 hours.
    - **Image hosts** (nightly):
        - [**Imgur**](destinations-imgur.md): PNG, JPEG and GIF images on imgur.com, anonymously or in your account. Everything else goes to the destination you choose under [Other uploads](destinations-imgur.md#other-uploads), or isn't uploaded.
    - [**Custom uploader (HTTP)**](destinations-custom.md), at the end: your own server, or any service that gives you a ShareX `.sxcu` file.
4. Click **Test upload and link**. On Uguu, Catbox and Litterbox it is **Test connection**, which uploads nothing. On Proton Drive the button is **Check account and folder**, and on SFTP without a link address, or Dropbox or Google Drive set to **Keep private (upload only)**, it is **Test upload**. On destinations that support them, a passed **Test upload and link** also checks whether the destination can make [encrypted links](encrypted-links.md) (private tests skip linking).
5. Click **Make default** (or **Make default…** before testing) to send your captures there.

Valid fields save by themselves (grouped fields, such as Cloudflare R2's **Account ID**, **Jurisdiction** and **Bucket**, save together once all fields in the group are valid). Keys and secrets are the exception: each form has its own **Save to keychain** / **Use for this session** button for them, and secrets never enter your settings file or History. A destination you haven't finished never stops another one from saving.

The list shows each destination's state: **Ready to test**, **Connected** once a test passes, **Test failed**, or **Needs testing** after an upload was refused for its sign-in, permissions or a missing bucket. Proton Drive uses its own read-only account check states (**Configured**, **Account and folder checked**, **Check failed**, or **Needs checking**), which verify account and folder access without uploading a test file. **Connected** (and **Account and folder checked**) stay across restarts until you change where or how the destination connects, or until an upload is refused for sign-in, permissions or a missing bucket or folder.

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
