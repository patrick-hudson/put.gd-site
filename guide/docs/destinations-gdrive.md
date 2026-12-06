# Google Drive

Connect your Google account so put.gd uploads to a folder in Google Drive and optionally creates a share link.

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
2. Click **Sign in with Google…** and approve access in your browser. Sign-in uses OAuth2 PKCE (`127.0.0.1` loopback) with the non-sensitive `drive.file` scope (files and folders put.gd creates or opens). Use **Open browser again** (**Try opening browser again** on failure) or **Cancel sign-in** while waiting.
3. Under **Where files go**, choose **My Drive (root)** or a folder in **Upload folder** (**Refresh folders** reloads names), or click **New folder…**. Shared Drives aren't supported.
4. Under **Links**, choose **Create a share link** (default) or **Keep private (upload only)**.
5. Click **Test upload and link** (**Test upload** in private mode).

Without a built-in OAuth client—or after clicking **Use your own OAuth client** in **Account**—paste a Google Cloud Console **Desktop app** (`"installed"`) JSON into **OAuth client JSON** under **Credentials** or click **Import JSON file…**, then **Save to keychain** or **Use for this session**. Web and Service Account JSONs are rejected.

## Links

- **Create a share link** (default): makes a view-only link (`anyone`) and copies it per [**Settings → Save & share → After uploading**](settings.md#save-share).
- **Keep private (upload only)**: makes no link and leaves the clipboard alone. Drive files inherit folder permissions, so uploading into a shared folder can expose them; put.gd checks non-root folders and refuses private uploads into folders shared with anyone or a domain (or when permissions can't be verified).

Override sharing per action in [Settings → Save & share](settings.md#save-share). In [History](history.md), use **Create share link**, **Finish share link**, **Inspect link** or **Revoke link…** (ends put.gd's link while keeping the file).

## Credentials and signing out

**System keychain** saves tokens and any custom OAuth client JSON; **This session only** keeps them in memory until quit (choose it under **Credential storage** before signing in). [Unlocking saved credentials](destinations-s3.md#unlocking-saved-credentials) matches S3.

Once signed in, the button reads **Sign in again…**. Signing in as another Google account clears **Upload folder**.

**Sign out** revokes access and clears the session while keeping any custom OAuth client JSON (**Clear** removes it; **Remove destination…** erases both). If another saved destination shares that account and OAuth client (or account while unreadable), put.gd skips remote revocation so it stays connected. If revocation fails, local sign-out finishes anyway; remove access under **Security → Third-party apps & services** in your Google Account.

## What the test does

**Test upload and link** uploads a test file, verifies its share link anonymously, revokes it, deletes the file, and starts/cancels a resumable upload without sending large-file bytes. **Test upload** (private mode) checks a non-root folder isn't shared publicly, skips linking, and verifies upload, cleanup and resumable start/cancel.

## Good to know

- **Encrypted links and albums.** Unavailable: Drive links open Google's viewer rather than serving HTML directly, so [encrypted links](encrypted-links.md) and albums can't open there.
- **Deleting.** **Delete from destination…** in [History](history.md) verifies identity, revision and checksum, refuses external edits, and permanently deletes the file (bypassing Trash). Drive lacks atomic conditional delete, so a file replaced right after the check can still be deleted. Re-adding a removed destination for the same account and folder restores new deletions, share-link actions and **Unlock saved credentials**; interrupted deletions from before removal only check status and aren't resumed.
- **File sizes.** Up to 5 TiB. Files up to 5 MiB upload in one request; larger files use resumable uploads.
