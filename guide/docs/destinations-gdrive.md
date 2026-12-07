# Google Drive

Connect your Google account so that put.gd uploads files to a folder in Google Drive and optionally creates a share link for each upload. By the end of this walkthrough you will have signed in with Google, picked an upload folder and tested an upload in put.gd.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-light.avif 1368w, /_site/shots/storage-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-dark.avif 1368w, /_site/shots/storage-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-light.webp 1368w, /_site/shots/storage-light@2x.webp 2736w">
  <img src="/_site/shots/storage-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-dark.webp 1368w, /_site/shots/storage-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page in put.gd, showing an S3 bucket and the Add destination button below the list where you add Google Drive.">
</picture>

!!! note "In nightly builds for now"
    Google Drive arrives in the next stable release. See [stable or nightly](index.md#stable-or-nightly).

## Before you start

- You need a Google account (personal Gmail or Google Workspace).
- **Limited access by design:** put.gd requests only Google's `drive.file` permission, meaning it can see and manage **only files and folders that put.gd itself creates or opens**. It cannot read or modify any other files in your Google Drive.
- **My Drive only:** Shared Drives aren't supported.

## Step 1: Sign in with Google

1. Open put.gd, go to **Destinations**, click **Add destination**, and choose **Google Drive**.
2. Optional: if you only want to stay signed in until put.gd closes, scroll to **Credentials** and set **Credential storage** to **This session only** before signing in.
3. Under **Account**, click **Sign in with Google…**.
4. Your browser opens Google's sign-in and consent screen. Sign in and approve the limited `drive.file` permission.
    - While put.gd waits, you can click **Open browser again** (or **Try opening browser again** if your browser didn't launch) or **Cancel sign-in**.
5. Once approved, put.gd shows **Signed in as** with your Google account and changes the button to **Sign in again…**.

## Step 2: Choose an upload folder and link mode

1. Under **Where files go**, choose where uploads land in **Upload folder**:
    - Click **New folder…** to create a dedicated folder in My Drive (such as `put.gd`)—recommended so captures stay tidy.
    - Or choose **My Drive (root)** or a folder put.gd already created. Click **Refresh folders** if you renamed a folder in Google Drive.
2. Under **Links**, choose what happens after each upload:
    - **Create a share link** (default): creates a view-only link for anyone with the link and copies it according to [**Settings → Save & share → After uploading**](settings.md#save-share).
    - **Keep private (upload only)**: uploads the file with no share link and leaves your clipboard unchanged.
3. Click **Test upload and link** (shown as **Test upload** in private mode).
4. Once the test passes, click **Make default**.

## Optional: Use your own Google Cloud OAuth client

Official put.gd builds include a built-in Desktop OAuth client so **Sign in with Google…** works immediately. If you are running a source build without a built-in client—or want to use your own Google Cloud project—create a **Desktop app** OAuth client:

1. Open the [Google Cloud Console](https://console.cloud.google.com/) and create or select a project.
2. Go to **APIs & Services → Library**, search for **Google Drive API**, and click **Enable**.
3. Open **Google Auth Platform** (or **APIs & Services → OAuth consent screen**) and configure your app:
    - Choose **External** (or **Internal** for Google Workspace).
    - Under **Data Access / Scopes**, add `https://www.googleapis.com/auth/drive.file`.
    - Under **Audience / Test users**, add your own Google account email while the app is in Testing mode.
4. Go to **Clients** (or **APIs & Services → Credentials**) → **Create Credentials → OAuth client ID**.
5. Set **Application type** to **Desktop app**, enter a name (for example `put.gd`), and click **Create**.
6. Click **Download JSON** to save the `"installed"` client file.
7. In put.gd, under **Account** expand **Use your own OAuth client** (already visible on builds without a built-in client).
8. Under **Credentials**, click **Import JSON file…** and pick the downloaded file (or paste the JSON into **OAuth client JSON**).
9. Choose **System keychain** or **This session only**, click **Save to keychain** (or **Use for this session**), then click **Sign in with Google…**.

!!! warning "Desktop app JSON and Testing-mode token expiry"
    - Google Cloud **Web application** and **Service Account** JSON files are rejected—always choose **Desktop app** when creating the OAuth client ID.
    - For an **External** OAuth app left in **Testing** mode, Google expires refresh tokens after **7 days**, so you will need to click **Sign in again…** weekly. To keep sessions long-lived, publish your OAuth app (subject to Google's publishing and verification requirements) or use an **Internal** app on Google Workspace.

## Links

- **Create a share link** (default): adds a view-only (`anyone`) permission after upload and copies the Google Drive share URL.
- **Keep private (upload only)**: skips sharing and leaves your clipboard untouched. Because files in Google Drive inherit their parent folder's permissions, put.gd checks non-root folders before uploading privately and refuses to upload if the folder is shared with anyone or a domain (or if folder permissions cannot be verified).

You can override sharing per capture action in [Settings → Save & share](settings.md#save-share). In [History](history.md), use **Create share link**, **Finish share link**, **Inspect link** or **Revoke link…** (removes put.gd's share link while keeping the file in Drive).

## Credentials and signing out

- **System keychain** saves your Google tokens and any custom OAuth client JSON across restarts; **This session only** keeps them in memory until put.gd closes. See [unlocking saved credentials](destinations-s3.md#unlocking-saved-credentials).
- Signing in again as a **different Google account** clears **Upload folder** so uploads can't land in the wrong account's folder.
- **Sign out** revokes access and clears your session while keeping any custom OAuth client JSON (**Clear** removes the custom JSON; **Remove destination…** erases both). If another saved destination shares that same Google account and OAuth client, put.gd skips remote revocation so the other destination stays connected. If remote revocation fails (for example offline), local sign-out still completes—you can also revoke access anytime in your Google Account under **Security → Third-party apps & services**.

## What the test does

- **Test upload and link** (share-link mode): uploads a small test file, creates a share link, checks it anonymously without signing in, revokes the share link, deletes the test file, and starts and cancels a resumable upload without sending large-file bytes.
- **Test upload** (private mode): verifies a non-root folder isn't shared publicly, skips link creation, and verifies upload, cleanup and resumable upload start/cancel.

## Common mistakes

- **Private upload refused for a folder:** If you chose **Keep private (upload only)**, make sure **Upload folder** is not shared with anyone or your organization in Google Drive—or click **New folder…** to create a fresh private folder.
- **Google Workspace blocks public links:** Some Workspace administrators restrict external "anyone with the link" sharing. Switch **Links** to **Keep private (upload only)** or ask your Workspace admin about external Drive sharing.
- **Can't see existing folders in Upload folder:** Under Google's `drive.file` scope, put.gd only sees folders it created or opened. Click **New folder…** to create a folder inside My Drive for put.gd.

## Good to know

- **Encrypted links and albums.** Unavailable: Google Drive links open Google's viewer page rather than serving raw HTML directly, so [encrypted links](encrypted-links.md) and albums can't open there.
- **Deleting.** **Delete from destination…** in [History](history.md) verifies the file's identity, revision and checksum, refuses if the file was modified externally, and **permanently deletes the file (bypassing Google Drive Trash)**. Drive lacks atomic conditional delete, so a file replaced right after the check can still be deleted. Re-adding a removed destination for the same account and folder restores new deletions, share-link actions and **Unlock saved credentials**; interrupted deletions from before removal only check status and aren't resumed.
- **File sizes.** Up to 5 TiB per file. Files up to 5 MiB upload in one request; larger files use resumable uploads.
