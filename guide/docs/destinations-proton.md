# Proton Drive

Upload to a folder in your Proton Drive and, if you like, get a share link for each file.


<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/proton-light.avif 1368w, /_site/shots/proton-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/proton-dark.avif 1368w, /_site/shots/proton-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/proton-light.webp 1368w, /_site/shots/proton-light@2x.webp 2736w">
  <img src="/_site/shots/proton-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/proton-dark.webp 1368w, /_site/shots/proton-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a Proton Drive destination that is not connected yet: Connect Proton Drive, Check account and folder, and the Links choice.">
</picture>

!!! note "Experimental third-party integration"
    put.gd talks to Proton Drive with Proton's own software, but Proton doesn't officially support this integration. Everything it needs comes with put.gd: you install nothing else.

## Set it up

You need a [Proton](https://proton.me/drive) account with Proton Drive, and an unlocked default keyring on your desktop, where put.gd keeps your Proton sign-in.

1. In put.gd, open **Destinations**, click **Add destination** and choose **Cloud drives → Proton Drive**.
2. Under **Account**, click **Connect Proton Drive…**.
3. In your browser, sign in to Proton, with your two-factor code and mailbox password if your account uses them.
4. Back in put.gd, check that your Proton email address appears. The button now reads **Reconnect account…**.
5. Under **Where files go**, pick an **Upload folder** from the top level of **My files**, or click **New folder…** to make one.
6. Under **Links**, keep **Create a share link**, or choose **Keep private**.
7. Click **Check account and folder**.
8. When the check passes, click **Make default**.

While put.gd waits for Proton, a strip at the top of the page says what it is doing, such as **Loading your Proton account and folders…**.

**Check account and folder** only confirms put.gd can reach your account and folder. It uploads nothing and makes no link.

## Links

- **Create a share link** (default): anyone with the full link can view the file, along with any link password you set. The link is copied as set in [**Settings → Save & share → After uploading**](settings.md#save-share).
- **Keep private**: no link, and your clipboard stays as it was. Folder or member access you gave in Proton still applies.

To choose differently for one capture action, use the [exceptions in **Settings → Save & share**](settings.md#save-share). In [History](history.md) you can **Create share link** for a private upload, **Finish share link** when Proton hadn't finished with a new upload, or **Revoke link…** to turn a link off.

A Proton link opens a Proton Drive share page, not the image itself, so chat apps don't show the picture inline. Proton encrypts your files end to end, so put.gd's [encrypted links](encrypted-links.md) option isn't shown here. Treat each link like a password: its end is the key that unlocks the file.

## Common mistakes

- **"The private keychain is unavailable."** Your desktop has no default keyring, or it is locked. Create or unlock your login keyring, for example in GNOME's Passwords and Keys, then click **Connect Proton Drive…** again.
- **A large file is refused.** If your Proton Drive is full, free up space. If the file is over your plan's limit for one file, upload a smaller file or change plan.
- **A slow upload times out.** Raise **Request deadline** under **Advanced link settings**.
- **You renamed the upload folder in Proton.** Click **Refresh folders** beside **Upload folder** to show the new name. Uploads keep going to the same folder.

## What isn't available

- **Deleting from put.gd.** put.gd can't safely delete files from Proton Drive. Use **Revoke link…** in [History](history.md) to stop access through the link, and delete the file or change other access in Proton Drive itself.
- **Replacing files.** When a file name already exists, put.gd adds a suffix or skips the file. It never overwrites.

## Advanced link settings

Open **Advanced link settings** on the destination:

| Setting | What it does |
| --- | --- |
| **Link expiration** | How long new links stay active: 0 to 365 days, where 0 means **No expiration**. |
| **Request deadline** | How long each request to Proton may take: 1 to 86,400 seconds, 120 by default. Raise it for large recordings on a slow connection. |
| **New link password** | Type a password and click **Store link password** to require it on new links. **Use no link password** clears it. |

**Link expiration** and **New link password** apply only to new links. When a link expires, History says so and turns off **Copy link** and **Open in browser**. The file stays in your Drive.
