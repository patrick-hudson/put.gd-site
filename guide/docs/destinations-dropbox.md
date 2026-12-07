# Dropbox

Connect your Dropbox account so that put.gd uploads files to its dedicated Dropbox App folder and optionally creates a share link for each upload. By the end of this walkthrough you will have signed in with Dropbox, picked an upload folder and tested an upload in put.gd.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-light.avif 1368w, /_site/shots/storage-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-dark.avif 1368w, /_site/shots/storage-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-light.webp 1368w, /_site/shots/storage-light@2x.webp 2736w">
  <img src="/_site/shots/storage-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-dark.webp 1368w, /_site/shots/storage-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page in put.gd, showing an S3 bucket and the Add destination button below the list where you add Dropbox.">
</picture>

!!! note "In nightly builds for now"
    Dropbox arrives in the next stable release. See [stable or nightly](index.md#stable-or-nightly).

## Before you start

- You need a Dropbox account (personal or Dropbox Business/team).
- **App folder isolation by design:** Official put.gd packages use an **App folder** application (`/Apps/put.gd`), so Dropbox restricts every file operation to that single folder. put.gd cannot see, read or modify any other files in your Dropbox.
- **Least-privilege permissions:** Sign-in uses browser OAuth2 with PKCE (`S256`) and no App secret, requesting only five permissions: `account_info.read`, `files.metadata.read`, `files.content.write`, `sharing.read` and `sharing.write`. put.gd never requests `files.content.read`.

## Step 1: Sign in with Dropbox

Official put.gd packages include a built-in Dropbox App key so **Sign in with Dropbox…** works right away. If you built put.gd from source without a built-in App key—or prefer to use your own Dropbox App Console application—switch to the second tab.

=== "Official package"

    1. Open put.gd, go to **Destinations**, click **Add destination**, and choose **Cloud drives → Dropbox**.
    2. Optional: if you only want to stay signed in until put.gd closes, scroll to **Credentials** and set **Credential storage** to **This session only** before signing in.
    3. Under **Account**, click **Sign in with Dropbox…**.
    4. Your browser opens Dropbox's sign-in and consent screen using PKCE (`S256`) and a local loopback callback (`http://127.0.0.1:45821/callback` through `45824/callback`, using the first free port). Sign in and approve access to `/Apps/put.gd`.
        - While put.gd waits, you can click **Open browser again** (or **Try opening browser again** if your browser didn't launch) or **Cancel sign-in**.
    5. Once approved, put.gd shows **Signed in as** with your Dropbox account, loads subfolders inside `/Apps/put.gd`, and changes the button to **Sign in again…**.

=== "Bring your own App key"

    Use this on source builds without a built-in App key, or if you want files to upload into your own Dropbox app's App folder.

    1. Open the [Dropbox App Console](https://www.dropbox.com/developers/apps) and click **Create app**.
    2. Choose **Scoped access** for the API and **App folder** for the type of access (not **Full Dropbox**), enter an app name (for example `putgd-uploads`), and click **Create app**.
    3. Open the **Settings** tab, scroll to **OAuth 2 → Redirect URIs**, and add all four exact loopback callback URIs (one at a time):

        ```text
        http://127.0.0.1:45821/callback
        http://127.0.0.1:45822/callback
        http://127.0.0.1:45823/callback
        http://127.0.0.1:45824/callback
        ```

    4. Open the **Permissions** tab, check only these five least-privilege scopes, and click **Submit** at the bottom of the page:
        - `account_info.read` — show your connected Dropbox account and isolate sessions per account
        - `files.metadata.read` — list subfolders inside the App folder and verify uploaded files
        - `files.content.write` — upload files, create subfolders and delete files from History
        - `sharing.read` — inspect and verify share links
        - `sharing.write` — create and revoke public share links

        Leave `files.content.read` **unchecked**—put.gd never requests or needs it.

    5. Return to the **Settings** tab and copy the **App key**. Ignore **App secret**—put.gd uses public-client PKCE (`S256`) and never asks for or accepts an App secret.
    6. In put.gd, open **Destinations → Add destination → Cloud drives → Dropbox**. On official builds, expand **Use your own App key** under **Account** first (the **App key** field is already visible on builds without a built-in App key).
    7. Fill in the **Credentials** card using your Dropbox App Console values:

        | Dropbox App Console value | put.gd field | What to enter |
        | --- | --- | --- |
        | **App key** (from **Settings**) | **App key** | Paste your public-client App key (masked; stored only in keychain or session memory, never in settings) |
        | **App secret** | *(not used)* | Leave unused—no App secret is used or accepted |
        | Storage preference | **Credential storage** | **System keychain** (default) or **This session only** |

    8. Click **Save to keychain** (or **Use for this session**).
    9. Under **Account**, click **Sign in with Dropbox…** and approve access in your browser. Uploads go into your custom app's dedicated App folder.

    !!! warning "App folder access and saving permissions"
        - Always configure your Dropbox app with **App folder** access (not **Full Dropbox**). put.gd checks App key syntax, not the app's Dropbox access type.
        - Click **Submit** on the **Permissions** tab *before* signing in. Unsaved permission checkboxes aren't granted during OAuth sign-in.

## Step 2: Choose an upload folder and link mode

1. Under **Where files go**, choose where uploads land in **Upload folder**:
    - Keep **App folder (/Apps/put.gd)** to upload to the App folder root (or the root of your custom app's App folder).
    - Or pick an existing subfolder, or click **New folder…** (enter a folder name such as `Screenshots` and click **Create folder**) to organize uploads into a subfolder. Click the refresh icon beside **Upload folder** if you added or renamed a subfolder in Dropbox.
2. Under **Links**, choose what happens after each upload:
    - **Create a share link** (default): creates a public Dropbox share link after upload and copies it according to [**Settings → Save & share → After uploading**](settings.md#save-share).
    - **Keep private (upload only)**: uploads the file into your App folder with no share link and leaves your clipboard unchanged. This applies when [**Settings → Save & share → Sharing**](settings.md#save-share) is set to **Destination default**; an explicit **Create a share link** setting there (or on a per-action exception) still creates a link.
3. Click **Test upload and link** (shown as **Test upload** in private mode).
4. Once the test passes, click **Make default**.

## Links

- **Create a share link** (default): creates a public Dropbox share link after the upload finishes (anyone with the link can view the file in Dropbox) and copies it per [**Settings → Save & share → After uploading**](settings.md#save-share).
- **Keep private (upload only)**: uploads into your App folder without creating a share link and leaves your clipboard untouched when [**Settings → Save & share → Sharing**](settings.md#save-share) is **Destination default** (an explicit **Create a share link** setting there or on an action exception still creates a link).

You can override sharing globally or per capture action in [Settings → Save & share](settings.md#save-share). In [History](history.md), use **Create share link**, **Finish share link** (when an upload arrived without its link), **Inspect link** or **Revoke link…** (disables the Dropbox share link while keeping the file in your App folder).

## Credentials and signing out

- **System keychain** saves your Dropbox tokens and any custom App key across restarts; **This session only** keeps them in memory until put.gd closes. See [unlocking saved credentials](destinations-s3.md#unlocking-saved-credentials).
- Each destination binds its session to the signed-in Dropbox account and App key. Signing in again as a **different Dropbox account** resets **Upload folder** to **App folder (/Apps/put.gd)** so uploads can't land in the wrong account's folder.
- **Sign out** revokes your Dropbox token and clears your local session while keeping any custom App key so signing back in stays one click away (**Clear** removes the custom App key; **Remove destination…** erases both). If another saved Dropbox destination shares that same Dropbox account and App key—or uses the same Dropbox account while its saved credentials are locked or unavailable—put.gd conservatively skips remote revocation so the other destination stays connected, meaning Dropbox access may remain active even after local sign-out. If remote revocation fails (for example offline), local sign-out or removal still completes. When you want to revoke access in Dropbox manually under **Settings → Connected apps**, sign out or remove any other destination sharing that same Dropbox account and App key first (or proceed only if you accept that it will lose access until you sign in again).

## What the test does

- **Test upload and link** (share-link mode): uploads a small test file into your chosen folder, creates and verifies a public share link, checks that it opens anonymously without signing in, attempts to revoke the test share link (only after verifying the link belongs to that test file), and attempts to delete the test file using Dropbox's atomic revision check (`parent_rev`).
- **Test upload** (private mode): skips share-link creation and anonymous link checking; uploads a small test file and attempts to delete it with Dropbox's atomic revision check (`parent_rev`).
- If test link revocation or file deletion can't be confirmed (for example if link identity couldn't be verified or a network drop interrupted cleanup), check your Dropbox App folder for any leftover `putgd-test-*` file and check its shared links in Dropbox.

## Common mistakes

- **Redirect URI mismatch with a custom App key:** Register all four exact loopback URLs (`http://127.0.0.1:45821/callback` through `http://127.0.0.1:45824/callback`) under **OAuth 2 → Redirect URIs** in the Dropbox App Console. Do not use `localhost`, `https://` or a trailing slash.
- **Missing scopes after editing permissions:** After checking all five required scopes (`account_info.read`, `files.metadata.read`, `files.content.write`, `sharing.read`, `sharing.write`) on the **Permissions** tab, click **Submit** before signing in, then click **Sign in with Dropbox…** (or **Sign in again…** if already signed in) in put.gd.
- **Looking for an App secret field:** Dropbox public-client PKCE uses no App secret. Paste only the **App key** into put.gd's **App key** field.
- **Dropbox team blocks public links:** Some Dropbox Business teams disable public ("anyone with the link") sharing. Switch **Links** to **Keep private (upload only)** (and keep [**Settings → Save & share → Sharing**](settings.md#save-share) and any per-action exceptions on **Destination default** or **Keep private**, rather than **Create a share link**), or ask your Dropbox team admin about external link sharing.
- **Selected subfolder deleted or renamed in Dropbox:** Click the refresh icon beside **Upload folder**, then pick **App folder (/Apps/put.gd)**, choose another subfolder, or click **New folder…**.
- **File with the same name already exists:** Dropbox uploads are create-only and never overwrite an existing file. Under [**Settings → Save & share → File names → When a name exists**](settings.md#save-share), choose **Add a unique suffix** or **Skip duplicate names**.

## Good to know

- **Encrypted links and albums.** Unavailable: Dropbox share links open Dropbox's viewer page rather than serving raw HTML directly, so [encrypted links](encrypted-links.md) and albums can't open there.
- **Deleting.** **Delete from destination…** in [History](history.md) uses Dropbox's server-side atomic conditional deletion (`parent_rev`): if the file was modified externally, Dropbox rejects the delete and put.gd leaves the file alone. Deleted files stay in Dropbox's **Deleted files** recovery window per your plan, and share links stop working. Re-adding a removed destination for the same Dropbox account, App folder path and App key restores new deletions, share-link actions and **Unlock saved credentials**.
- **File sizes.** Up to 350 GiB per file. Files up to 150 MiB upload in one request; larger files upload in resumable 4 MiB-aligned chunks.
