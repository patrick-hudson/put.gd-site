# Proton Drive

Connect your Proton account so that put.gd uploads files to a folder in your Proton Drive and, if you like, creates a share link for each file. By the end of this walkthrough you will have connected your account, picked an upload folder and verified access in put.gd.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/proton-light.avif 1368w, /_site/shots/proton-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/proton-dark.avif 1368w, /_site/shots/proton-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/proton-light.webp 1368w, /_site/shots/proton-light@2x.webp 2736w">
  <img src="/_site/shots/proton-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/proton-dark.webp 1368w, /_site/shots/proton-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a Proton Drive destination that is not connected yet: Connect Proton Drive, Check account and folder, and the Links choice.">
</picture>

!!! note "Experimental third-party integration"
    put.gd talks to Proton Drive using Proton's own software, but Proton doesn't officially support this integration. You don't need to install any separate CLI or runtime—everything needed is bundled with put.gd.

## Before you start

- You need a [Proton](https://proton.me/drive) account with Proton Drive (free or paid plan; Proton enforces storage quota and per-file size limits based on your plan).
- Your Linux desktop needs an active, unlocked **default keyring** (Secret Service) to store the Proton session securely.

## Step 1: Connect your Proton account

1. Open put.gd, go to **Destinations**, click **Add destination**, and choose **Proton Drive**.
2. Under **Account**, click **Connect Proton Drive…**.
3. Finish signing in to Proton in your browser, including two-factor authentication (2FA) and your mailbox password if your account uses two-password mode.
4. Return to put.gd. Your Proton email address appears on the form, the button changes to **Reconnect account…**, and the folder controls appear below.

While put.gd waits for Proton, a status strip at the top of the page says what it is doing (such as **Waiting for you to sign in to Proton…** or **Loading your Proton account and folders…**).

## Step 2: Choose an upload folder and link defaults

1. Under **Where files go**, select an **Upload folder** from the top level of **My files**, or click **New folder…** to create a dedicated folder (such as `put.gd`).
    - If you rename that folder in Proton later, click **Refresh folders** beside **Upload folder** to update its displayed name; uploads keep going to the same folder by ID.
2. Under **Links**, choose how uploads are shared by default:
    - **Create a share link** (default): creates a Proton share link for each upload and copies it per [**Settings → Save & share → After uploading**](settings.md#save-share).
    - **Keep private**: uploads without creating a share link and leaves your clipboard unchanged.
3. Optional: open **Advanced link settings** to configure default expiration, link passwords or request timeouts (see below).
4. Click **Check account and folder**.
5. Once the check passes, click **Make default**.

Setting up the account never uploads a file. **Check account and folder** is a read-only check that confirms put.gd can reach your Proton account and selected upload folder—it does not test uploading or creating share links.

## Private and shared links

- **Create a share link** is selected by default. Anyone with the full link can view the file, and they also need any link password you set.
- **Keep private** creates no link and leaves your clipboard alone. Existing folder or member access in Proton still applies.

To override sharing for a single capture action, use the [exceptions in Settings → Save & share](settings.md#save-share). In [History](history.md), you can click **Create share link** on a private upload later, **Finish share link** if Proton hadn't finished indexing a new upload yet, or **Revoke link…** to disable a link without re-uploading.

## Advanced link settings

Open **Advanced link settings** on the destination to customize future links:

| Setting | Range / default | What it does |
| --- | --- | --- |
| **Link expiration** | 0 to 365 days (0 = **No expiration**) | Sets how long new share links stay active |
| **Request deadline** | 1 to 86,400 seconds (default 120 seconds) | Limits how long each request to Proton (encryption + upload) may take; increase for large recordings on slow uplinks |
| **New link password** | Optional | Type a password and click **Store link password** to require it on new share links |
| **Use no link password** | Button | Clears the stored link password for future links |

Expiration and password changes apply only to **new** links. Existing links keep the settings they were created with. Once a link expires, History says so and disables **Copy link** and **Open in browser**, while the file stays in your Drive.

## What the links look like

A Proton link opens a Proton Drive share page rather than serving a raw image file, so chat apps won't embed it directly as an inline image.

Proton already encrypts your files end to end (so put.gd's separate [encrypted links](encrypted-links.md) feature isn't needed or shown here). Treat each copied link like a password: the secret fragment at the end of the URL is what unlocks the file.

## Common mistakes

- **"The private keychain is unavailable."** Your desktop has no default keyring, or the keyring is locked. Create or unlock your login keyring (for example in GNOME Passwords and Keys / Seahorse), then click **Connect Proton Drive…** again.
- **Upload refused for storage or file size:** Free and paid Proton plans enforce both total storage quota and per-file size limits. Check your available Proton Drive space if a large capture or recording is refused.
- **Share link not finished:** Occasionally Proton takes a few extra seconds to index a freshly uploaded file. The file stays safely in your Drive; click **Finish share link** on that item in [History](history.md) to create the link without uploading again.
- **Slow upload timing out:** If large recordings hit the default 120-second limit, open **Advanced link settings** and increase **Request deadline**.

## What isn't available

- **Deleting from put.gd.** put.gd can't safely delete files from Proton Drive. Use **Revoke link…** in [History](history.md) to stop access through the share link; to remove existing folder or member access, or to delete the file itself, manage it in Proton Drive's web app.
- **Replacing files.** When a file name already exists, put.gd adds a suffix or skips the file—it never overwrites an existing file.
