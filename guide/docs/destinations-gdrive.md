# Google Drive

Upload to a folder in your Google Drive and get a share link for each file.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gdrive-light.avif 1368w, /_site/shots/gdrive-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gdrive-dark.avif 1368w, /_site/shots/gdrive-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gdrive-light.webp 1368w, /_site/shots/gdrive-light@2x.webp 2736w">
  <img src="/_site/shots/gdrive-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gdrive-dark.webp 1368w, /_site/shots/gdrive-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a new Google Drive destination, signed out: Sign in with Google and the upload folder.">
</picture>

!!! note "In nightly builds for now"
    Google Drive arrives in the next stable release. See [stable or nightly](index.md#stable-or-nightly).

## Set it up

1. In put.gd, open **Destinations**, click **Add destination** and choose **Cloud drives → Google Drive**.
2. Click **Sign in with Google…**.
3. In your browser, sign in to Google and allow access.
4. Back in put.gd, under **Where files go**, click **New folder…** and name it, for example `put.gd`.
5. Under **Links**, keep **Create a share link**, or choose **Keep private (upload only)**.
6. Click **Test upload and link** (**Test upload** if you chose **Keep private**).
7. When the test passes, click **Make default**.

If the browser didn't open, click **Try opening browser again**.

put.gd only sees the files and folders it made itself. It can't read the rest of your Drive. Shared drives aren't supported.

## Links

- **Create a share link** (default): anyone with the link can view the file. The link is copied as set in [**Settings → Save & share → After uploading**](settings.md#save-share).
- **Keep private (upload only)**: no link, and your clipboard stays as it was. Files take on their folder's sharing, so put.gd won't upload privately into a folder you shared with anyone or your organization.

A choice in [**Settings → Save & share → Sharing**](settings.md#save-share), for all captures or one action, overrides the destination. In [History](history.md) you can **Create share link**, **Finish share link**, **Inspect link** or **Revoke link…** without deleting the file.

## Common mistakes

- **Your folders don't show up in Upload folder.** put.gd only sees folders it made. Click **New folder…**.
- **A private upload was refused.** The folder is shared. Pick an unshared folder or **My Drive (root)**, or click **New folder…**.
- **Your Google Workspace blocks public links.** Set **Links** to **Keep private (upload only)**, or ask your Workspace admin.
- **You signed in as a different Google account.** put.gd clears **Upload folder**, so pick one again.

## Good to know

- **Signing out.** **Sign out** disconnects put.gd from Google. To stay signed in only until put.gd closes, set **Credential storage** to **This session only** under **Credentials** before you sign in. See [unlocking saved credentials](destinations-s3.md#unlocking-saved-credentials). You can also remove access in your Google Account under **Security → Third-party apps & services**.
- **Deleting.** **Delete from destination…** in [History](history.md) deletes the file for good. It skips Google Drive's Trash. put.gd refuses if the file changed in Drive since the upload, but Drive can't guard against a change in the instant after that check.
- **Encrypted links and albums** aren't available: Drive links open Google's own viewer.
- **File sizes.** Up to 5 TiB per file.
- **The test** uploads a small file and removes it. With **Create a share link**, it also checks the link opens without signing in, then removes the link. It also starts and cancels a large-file upload without sending the data.

## Advanced: use your own Google Cloud OAuth client

Official packages have this built in. You only need your own client on a source build without one, or to sign in through your own Google Cloud project.

??? note "Create an OAuth client and connect it"
    1. Open the [Google Cloud Console](https://console.cloud.google.com/) and create or select a project.
    2. Go to **APIs & Services → Library**, find **Google Drive API** and click **Enable**.
    3. Open **Google Auth Platform** (or **APIs & Services → OAuth consent screen**) and set up the app:
        - Choose **External**, or **Internal** for Google Workspace.
        - Under **Data Access**, add the scope `https://www.googleapis.com/auth/drive.file`.
        - Under **Audience**, add your own Google account as a test user.
    4. Go to **Clients** (or **APIs & Services → Credentials**) and choose **Create Credentials → OAuth client ID**.
    5. Set **Application type** to **Desktop app**, name it and click **Create**.
    6. Click **Download JSON**.
    7. In put.gd's Google Drive destination, expand **Use your own OAuth client** under **Account**. Builds without a built-in client show it already.
    8. Under **Credentials**, click **Import JSON file…** and pick the file, or paste it into **OAuth client JSON**.
    9. Click **Save to keychain** (**Use for this session** with **This session only**), then **Sign in with Google…**.

??? note "If sign-in with your own client fails"
    - **The file was refused:** only a **Desktop app** client works. **Web application** and **Service Account** files are refused.
    - **You have to sign in again every week:** Google expires sign-ins after 7 days for an **External** app left in **Testing**. Publish the app, or use an **Internal** app on Google Workspace.

??? note "How signing out works"
    - **Sign out** keeps a custom OAuth client so you can sign back in. **Clear** removes it; **Remove destination…** removes both.
    - If another saved destination uses the same Google account and client, **Sign out** leaves Google access on so that one keeps working. If Google can't be reached, put.gd still signs out locally.
    - Re-adding a removed destination for the same account, folder and OAuth client brings back deleting and link actions in History. A deletion that was interrupted before the removal is only checked, not resumed.
