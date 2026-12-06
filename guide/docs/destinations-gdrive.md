# Google Drive

Connect your Google account so put.gd uploads to a folder in your Google Drive and, if you like, creates a share link for each file.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-light.avif 1368w, /_site/shots/storage-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-dark.avif 1368w, /_site/shots/storage-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-light.webp 1368w, /_site/shots/storage-light@2x.webp 2736w">
  <img src="/_site/shots/storage-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-dark.webp 1368w, /_site/shots/storage-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page in put.gd, showing an S3 bucket and the Add destination button below the list where you add Google Drive.">
</picture>

!!! note "In nightly builds for now"
    Google Drive arrives in the next stable release. See [stable or nightly](index.md#stable-or-nightly).

## Set it up

1. In **Destinations**, click **Add destination** → **Google Drive**.
2. If your build has no built-in Google OAuth client—or if you click **Use your own OAuth client** in **Account**—add a Google Cloud Console **Desktop app** OAuth client JSON (`"installed"`) under **Credentials**: paste it into **OAuth client JSON** or click **Import JSON file…**, choose **Credential storage**, then click **Save to keychain** or **Use for this session**. Web and Service Account JSON files are rejected.
3. Click **Sign in with Google…**. Your browser opens Google sign-in with PKCE and a local loopback callback (`127.0.0.1`), requesting only the non-sensitive `drive.file` scope so put.gd accesses only files and folders it creates or opens. Use **Open browser again** (or **Try opening browser again** if launching failed) to reopen it, or **Cancel sign-in** to stop waiting.
4. Under **Where files go**, choose **My Drive (root)** in **Upload folder**, pick an accessible folder (use **Refresh folders** to reload names), or click **New folder…** to create a dedicated folder. Shared Drives aren't supported.
5. Under **Links**, choose **Create a share link** (default) or **Keep private (upload only)**.
6. Click **Test upload and link** (shown as **Test upload** when **Keep private (upload only)** is selected).

## Links

- **Create a share link** (default): creates a view-only link (`anyone` with the link can view) and copies it per [**Settings → Save & share → After uploading**](settings.md#save-share).
- **Keep private (upload only)**: creates no link and leaves your clipboard alone. Because Drive files inherit parent folder permissions, uploading into a shared folder can still expose files; put.gd checks non-root folders and refuses private uploads into folders shared with anyone or a domain (or whose permissions can't be verified).

Use [exceptions in Settings → Save & share](settings.md#save-share) to override sharing per action. In [History](history.md), use **Create share link** on a private upload, **Finish share link** if a link wasn't made, **Inspect link** to verify status, or **Revoke link…** to end put.gd's link without deleting the file.

## Credentials and signing out

**System keychain** saves tokens and any custom OAuth client JSON; **This session only** keeps them in memory until quit. Pick **This session only** before signing in if you don't want tokens saved. [Unlocking saved credentials](destinations-s3.md#unlocking-saved-credentials) matches S3.

Once signed in, the button reads **Sign in again…**. Signing in as a different Google account clears **Upload folder** so uploads never land in another account's folder.

**Sign out** revokes access and clears the session while keeping any custom OAuth client JSON for one-click sign-in (click **Clear** to remove it, or **Remove destination…** to erase both). Because Google revokes a grant across every destination sharing that account and OAuth client, put.gd skips remote revocation when another saved Google Drive destination shares that grant (or uses the same account while its credentials can't be checked). If remote revocation fails (such as offline), local sign-out still finishes and you can remove put.gd under **Security → Third-party apps & services** in your Google Account.

## What the test does

**Test upload and link** uploads a small test file, creates and checks its share link anonymously, revokes the link, deletes the file, and starts and cancels a resumable upload without sending large-file bytes. **Test upload** (private mode) checks a non-root folder isn't shared publicly, skips link creation, and verifies private upload, cleanup and resumable start/cancel.

## Good to know

- **Encrypted links and albums.** Not available: Drive share links open Google's viewer instead of serving HTML directly, so [encrypted links](encrypted-links.md) and albums can't open there.
- **Deleting.** **Delete from destination…** in [History](history.md) verifies file identity, revision and checksum, refuses if modified externally, and permanently deletes the file without moving it to Trash. Drive has no atomic conditional delete, so a file replaced right after the check can still be deleted. Re-adding a removed destination for the same Google account and folder restores History deletions, share-link actions and **Unlock saved credentials** (an interrupted deletion runs a read-only check first rather than deleting automatically).
- **File sizes.** Up to 5 TB. Files up to 5 MB upload in one request; larger files use resumable uploads.
