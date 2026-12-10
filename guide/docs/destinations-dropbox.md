# Dropbox

Upload to your Dropbox and get a share link for each file.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/dropbox-light.avif 1368w, /_site/shots/dropbox-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/dropbox-dark.avif 1368w, /_site/shots/dropbox-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/dropbox-light.webp 1368w, /_site/shots/dropbox-light@2x.webp 2736w">
  <img src="/_site/shots/dropbox-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/dropbox-dark.webp 1368w, /_site/shots/dropbox-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a new Dropbox destination, signed out: Sign in with Dropbox and the upload folder.">
</picture>

!!! note "In nightly builds for now"
    Dropbox arrives in the next stable release. See [stable or nightly](index.md#stable-or-nightly).

## Set it up

1. In put.gd, open **Destinations**, click **Add destination** and choose **Cloud drives → Dropbox**.
2. Click **Sign in with Dropbox…**.
3. In your browser, sign in to Dropbox and allow access.
4. Back in put.gd, under **Where files go**, keep **App folder (/Apps/put.gd)** or click **New folder…** to make a subfolder.
5. Under **Links**, keep **Create a share link**, or choose **Keep private (upload only)**.
6. Click **Test upload and link** (**Test upload** if you chose **Keep private**).
7. When the test passes, click **Make default**.

If the browser didn't open, click **Try opening browser again**.

put.gd only ever sees its own folder in your Dropbox, `/Apps/put.gd`. It can't read your other files.

## Links

- **Create a share link** (default): anyone with the link can view the file in Dropbox. The link is copied as set in [**Settings → Save & share → After uploading**](settings.md#save-share).
- **Keep private (upload only)**: no link, and your clipboard stays as it was.

A choice in [**Settings → Save & share → Sharing**](settings.md#save-share), for all captures or one action, overrides the destination. In [History](history.md) you can **Create share link**, **Finish share link**, **Inspect link** or **Revoke link…** without deleting the file.

## Common mistakes

- **Your Dropbox team blocks public links.** Set **Links** to **Keep private (upload only)**, or ask your Dropbox admin.
- **You deleted or renamed the upload folder in Dropbox.** Click the refresh button beside **Upload folder** and pick a folder. Failed uploads retry to the old folder, so upload them again.
- **A file with that name already exists.** Dropbox never overwrites. In [**Settings → Save & share → File names**](settings.md#save-share), choose **Add a unique suffix** or **Skip duplicate names**.
- **You signed in as a different Dropbox account.** put.gd resets **Upload folder** to **App folder (/Apps/put.gd)**, so uploads can't land in the wrong account.

## Good to know

- **Signing out.** **Sign out** disconnects put.gd from Dropbox. To stay signed in only until put.gd closes, set **Credential storage** to **This session only** under **Credentials** before you sign in. See [unlocking saved credentials](destinations-s3.md#unlocking-saved-credentials).
- **Deleting.** **Delete from destination…** in [History](history.md) leaves the file alone if it changed in Dropbox since the upload. Deleted files stay in Dropbox's **Deleted files** for your plan's recovery time.
- **Encrypted links and albums** aren't available: Dropbox links open Dropbox's own viewer.
- **File sizes.** Up to 350 GiB per file.
- **The test** uploads a small file and removes it. With **Create a share link**, it also checks the link opens without signing in, then removes the link. If it can't confirm the clean-up, look in your App folder (`/Apps/put.gd`, or your own app's folder) for a leftover `putgd-test-…` file.

## Advanced: use your own App key

Official packages have this built in. You only need your own App key on a source build without one, or if you want uploads in your own Dropbox app's folder.

??? note "Create a Dropbox app and connect it"
    1. Open the [Dropbox App Console](https://www.dropbox.com/developers/apps) and click **Create app**.
    2. Choose **Scoped access** and **App folder** (not **Full Dropbox**), name the app and click **Create app**.
    3. On the **Settings** tab, under **OAuth 2 → Redirect URIs**, add each of these exactly:

        ```text
        http://127.0.0.1:45821/callback
        http://127.0.0.1:45822/callback
        http://127.0.0.1:45823/callback
        http://127.0.0.1:45824/callback
        ```

    4. On the **Permissions** tab, tick `account_info.read`, `files.metadata.read`, `files.content.write`, `sharing.read` and `sharing.write`. Click **Submit**.
    5. Back on **Settings**, copy the **App key**. put.gd doesn't use the App secret.
    6. In put.gd's Dropbox destination, expand **Use your own App key** under **Account**. Builds without a built-in key show the **App key** field already.
    7. Paste the key into **App key** under **Credentials**, then click **Save to keychain** (**Use for this session** with **This session only**).
    8. Click **Sign in with Dropbox…**.

??? note "If sign-in with your own App key fails"
    - **Redirect URI mismatch:** add all four addresses above exactly, with `http://127.0.0.1`, no `localhost` and no trailing slash.
    - **Missing permissions:** tick all five permissions and click **Submit** before you sign in. Then click **Sign in again…** in put.gd.
    - **Looking for the App secret:** there isn't one to enter. Paste only the **App key**.

??? note "How sign-in and signing out work"
    - Sign-in uses Dropbox's browser sign-in with PKCE and no App secret. put.gd asks only for the five permissions above, never `files.content.read`.
    - Tokens and any custom App key stay in your system keychain, or in memory with **This session only**.
    - **Sign out** keeps a custom App key so you can sign back in. **Clear** removes it; **Remove destination…** removes both.
    - If another saved Dropbox destination uses the same Dropbox account, **Sign out** leaves Dropbox access on so that one keeps working. If Dropbox can't be reached, put.gd still signs out locally. To remove access yourself, use **Settings → Connected apps** in your Dropbox account.
    - A retried or deleted upload must use the same Dropbox account and App key it was uploaded with.
    - Re-adding a removed destination for the same account, App folder path and App key brings back deleting and link actions in History.
    - If an interrupted upload left a file of the same size and content at that path, put.gd keeps it as **Upload status unknown** rather than assume it is its own. Check your app's folder.
