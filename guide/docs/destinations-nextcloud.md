# Nextcloud and WebDAV

Upload to a folder in your Nextcloud and get a share link for each file, or upload to any WebDAV server. You will sign in, pick a folder and test an upload.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/nextcloud-light.avif 1368w, /_site/shots/nextcloud-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/nextcloud-dark.avif 1368w, /_site/shots/nextcloud-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/nextcloud-light.webp 1368w, /_site/shots/nextcloud-light@2x.webp 2736w">
  <img src="/_site/shots/nextcloud-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/nextcloud-dark.webp 1368w, /_site/shots/nextcloud-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a new Nextcloud destination, signed out: Server, Sign in and Use an app password instead, and the Folder put.gd.">
</picture>

## Nextcloud

!!! note "Before you start"
    Your Nextcloud must allow **public link sharing** without a required link password. If your administrator turned public links off, or requires a password on every link, put.gd can't make share links. The test tells you.

1. In put.gd, open **Destinations**, click **Add destination** and choose **Cloud drives → Nextcloud**.
2. Enter your **Server** address, the one you open Nextcloud at, such as `https://cloud.example.com`. You can paste any Nextcloud link; put.gd keeps only the server part.
3. Click **Sign in…**. Your browser opens Nextcloud's **Connect to your account** page.
4. Log in and click **Grant access**. put.gd shows **Signed in as** and your account name.
5. Under **Where files go**, keep the **Folder** `put.gd` or enter another, such as `Screenshots/put.gd`. put.gd creates it.
6. Click **Test upload and link**. It uploads a small file, makes a share link, opens it without signing in and deletes the file.
7. When the test passes, click **Make default**.

If the browser didn't open, click **Try opening browser again**. Sign-in waits up to 20 minutes, or click **Cancel sign-in**. To stay signed in only until put.gd closes, set **Credential storage** to **This session only** before you sign in.

Your Nextcloud password never reaches put.gd. Nextcloud makes a separate app password for it, listed as `put.gd` under **Personal settings → Security → Devices & sessions**.

### Nextcloud links

Each upload gets a view-only share link such as `https://cloud.example.com/s/…`. Anyone with it can view and download the file. Your server's sharing rules apply:

- If your administrator sets a maximum expiry, put.gd asks for the longest allowed, and [History](history.md) shows when each link expires.
- If the file uploaded but the link couldn't be made, the file stays and History offers **Finish share link**. **Inspect link** checks a link, and **Revoke link…** turns it off while keeping the file.

Files over 50 MiB upload in pieces that Nextcloud joins on the server, which can take a while for long recordings.

### Signing out

**Sign out** removes the app password from put.gd and asks your Nextcloud to cancel it. If the server can't be reached, remove the `put.gd` entry under **Personal settings → Security → Devices & sessions** yourself. Sign out **before** you change the **Server** address: an app password works only on the server that made it.

## WebDAV

Use **WebDAV** for any WebDAV server, such as Apache, Nginx, Caddy or a storage box. For Nextcloud, use **Nextcloud** above, which makes share links for you.

1. Find the address of your WebDAV upload folder, such as `https://dav.example.com/uploads/`. Many providers show it under WebDAV or remote access settings.
2. In put.gd, open **Destinations**, click **Add destination** and choose **File servers → WebDAV**.
3. Fill in the form:

    | Server detail | put.gd field | What to enter |
    | --- | --- | --- |
    | WebDAV folder address | **Folder address** | Such as `https://dav.example.com/uploads/` |
    | Public address of the same folder | **Link address** | Optional, such as `https://files.example.com/uploads/` |
    | WebDAV user name | **User** | Under **Credentials** |
    | WebDAV password | **Password** | Under **Credentials** |

4. Click **Save to keychain**. To keep the password only until put.gd closes, set **Credential storage** to **This session only** first; the button then reads **Use for this session**.
5. Click **Test upload and link**. If the folder doesn't exist, the test offers **Create folder**; its parent must exist. If the server is a Nextcloud, the test suggests the **Nextcloud** service.
6. When the test passes, click **Make default**.

With **Link address** empty, put.gd copies the WebDAV address of the file, which works only if visitors can read it without signing in.

## Common mistakes

- **Nextcloud refuses public links.** Check **Administration settings → Sharing**, or ask your administrator, that public links are on and don't need a password.
- **WebDAV test fails at the link.** Your server needs a login to read files. Enter a **Link address** where your web server shows the same folder to everyone.
- **Changed the Nextcloud server without signing out.** Put the old **Server** address back, click **Sign out**, then enter the new address and sign in. If the old server is gone, remove the `put.gd` entry in its **Devices & sessions** from your browser.
- **Self-signed certificate.** put.gd trusts only your system's certificate authorities. The error shows the certificate's fingerprint and how to add your own authority to your Linux system.
- **Plain HTTP on your local network.** An `http://` address on another computer needs **Allow plain HTTP for this destination**, beside the address. Your files and password then travel unencrypted, so use HTTPS when you can.

## Good to know

- **Names.** put.gd asks the server never to upload over a file that exists. Some WebDAV servers ignore this; see the note below. Under **Settings → Save & share → File names**, choose **Add a unique suffix** or **Skip duplicate names**.
- **Deleting.** **Delete from destination…** in [History](history.md) leaves a file alone if it changed on the server since the upload, unless your WebDAV server ignores that check (see below). Nextcloud moves deleted files to its trash bin when the Deleted files app is on.
- **Encrypted links.** Not on Nextcloud, whose share pages download web pages instead of opening them. On WebDAV, they work when your server opens `.html` files as web pages over HTTPS. See [encrypted links](encrypted-links.md).
- **Saved passwords.** See [unlocking saved credentials](destinations-s3.md#unlocking-saved-credentials).

## Advanced

??? note "Nextcloud with an app password you make yourself"
    Use this when your server doesn't support browser sign-in.

    1. In Nextcloud, click your avatar and open **Personal settings → Security**.
    2. Under **Devices & sessions**, type `put.gd` in **App name** and click **Create new app password**.
    3. Keep the **Username** and **Password** on screen.
    4. In put.gd, enter your **Server** and click **Use an app password instead**.
    5. Under **Credentials**, paste the username into **Login name** and the password into **App password**, then click **Save to keychain** (**Use for this session** with **This session only**).
    6. Pick a **Folder**, click **Test upload and link**, then **Make default**.

??? note "WebDAV servers that don't protect against overwrites"
    put.gd asks the server not to replace an existing file, and not to delete a file that changed since the upload. The test checks that your server honours both and shows a warning under the form if it doesn't. Uploads still work. On such a server, two uploads of the same name at the same moment can replace each other, and **Delete from destination…** can remove a file that was replaced since. If the server can't identify a file's version at all, deleting from History isn't available.
