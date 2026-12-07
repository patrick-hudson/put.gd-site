# Nextcloud and WebDAV

Upload captures and files to a folder in your Nextcloud and copy a public share link for each file, or upload to any standard WebDAV server. By the end of this walkthrough you will have signed in, chosen an upload folder and tested an upload in put.gd.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/nextcloud-light.avif 1368w, /_site/shots/nextcloud-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/nextcloud-dark.avif 1368w, /_site/shots/nextcloud-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/nextcloud-light.webp 1368w, /_site/shots/nextcloud-light@2x.webp 2736w">
  <img src="/_site/shots/nextcloud-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/nextcloud-dark.webp 1368w, /_site/shots/nextcloud-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a new Nextcloud destination, signed out: Server, Sign in and Use an app password instead, and the Folder put.gd.">
</picture>

## Nextcloud

!!! note "Before you start"
    - Your Nextcloud account must allow **public link sharing** without a mandatory link password. If your administrator disables public links or enforces a password on every public link, put.gd can't create share links (the test tells you right away).
    - **Recommended:** Sign in through your browser so Nextcloud creates a dedicated app password automatically—your Nextcloud password never reaches put.gd.

### Option 1: Sign in with your browser (recommended)

1. Open put.gd, go to **Destinations**, click **Add destination**, and choose **Nextcloud**.
2. Enter your **Server** address—the URL you open Nextcloud at, such as `https://cloud.example.com` (subfolder installs like `https://example.com/nextcloud` work too, and pasting any Files or share link trims to the base server address automatically).
3. Optional: if you only want to stay signed in until put.gd closes, set **Credential storage** to **This session only** before signing in.
4. Click **Sign in…**. Your browser opens Nextcloud's **Connect to your account** page.
5. Log in to Nextcloud and click **Grant access**. put.gd shows **Signed in as** followed by your account name.
    - If your browser didn't open, click **Open browser again** (or **Try opening browser again**). Sign-in waits up to 20 minutes; click **Cancel sign-in** to stop early.
6. Under **Where files go**, keep the default **Folder** (`put.gd`) or enter another path inside your Nextcloud files, such as `Screenshots/put.gd`. The test or your first upload creates the folder automatically.
7. Click **Test upload and link**. It uploads a small test file, makes a share link, checks it without signing in and deletes the test file again.
8. Once the test passes, click **Make default**.

Nextcloud lists the generated app password under **Personal settings → Security → Devices & sessions** as `put.gd` with your computer's name.

**Sign out** tries to revoke that app password on your Nextcloud and always clears it locally in put.gd. If the server can't be reached, the old app password may stay active on Nextcloud—remove its `put.gd` entry under **Personal settings → Security → Devices & sessions**. Always click **Sign out** *before* changing the **Server** address, because an app password only works for the server it was issued for.

### Option 2: Use an app password instead

Use this if your Nextcloud-compatible server doesn't support browser sign-in:

1. Open Nextcloud in your browser, click your profile avatar in the top-right corner, and open **Personal settings**.
2. In the left sidebar, click **Security** and scroll down to **Devices & sessions**.
3. Type an app name (for example `put.gd`) in the **App name** box and click **Create new app password**.
4. Keep the **Username** and generated **Password** visible on screen.
5. In put.gd, open your Nextcloud destination, enter your **Server** URL, and click **Use an app password instead**.
6. Map the values into put.gd:

    | Nextcloud value | put.gd field |
    | --- | --- |
    | Server base URL (for example `https://cloud.example.com`) | **Server** |
    | **Username** from **Devices & sessions** | **Login name** (under **Credentials**) |
    | Generated **Password** from **Devices & sessions** | **App password** (under **Credentials**) |

7. Choose **System keychain** or **This session only** and click **Save to keychain** (or **Use for this session**).
8. Under **Where files go**, keep the default **Folder** (`put.gd`) or enter another folder path.
9. Click **Test upload and link**, then click **Make default** once the test passes.

### Nextcloud links

Every upload receives a view-only public share link such as `https://cloud.example.com/s/…`. Anyone with the link can view and download the file. Your Nextcloud server's own sharing rules apply:

- **Admin-enforced expiry:** put.gd requests the longest allowed expiry date, and [History](history.md) displays when each link expires.
- **Admin-enforced link passwords or disabled public sharing:** put.gd cannot create a share link; the test reports this immediately.
- **Unfinished or revoked links:** If an upload succeeds but the share link couldn't be made, the file stays in your Nextcloud and History offers **Finish share link** to retry only the link step. Use **Inspect link** to check a link or **Revoke link…** to disable it while keeping the file.

Files larger than 50 MiB upload in chunks; Nextcloud reassembles them on the server, which can take extra time for very large recordings.

## WebDAV

Use **WebDAV** for any standard WebDAV server (Apache `mod_dav`, Nginx WebDAV, Caddy WebDAV, storage boxes, etc.). If your server is Nextcloud, use the **Nextcloud** service above instead so put.gd can create share links automatically.

1. Find your WebDAV target folder URL—for example `https://dav.example.com/uploads/` (on many providers, this is shown under WebDAV or Remote Access settings).
2. Open put.gd, go to **Destinations**, click **Add destination**, and choose **WebDAV**.
3. Fill in the form:

    | Server detail | put.gd field | What to enter |
    | --- | --- | --- |
    | WebDAV folder URL | **Folder address** | Full `https://` WebDAV path to the upload folder, such as `https://dav.example.com/uploads/` |
    | Public HTTPS URL for the same folder | **Link address** | Optional, such as `https://files.example.com/uploads/`. Left empty, put.gd copies the WebDAV file URL (works only if visitors can read it without signing in) |
    | WebDAV username | **User** | Paste under **Credentials** |
    | WebDAV password | **Password** | Paste under **Credentials** |

4. Under **Credentials**, choose **System keychain** or **This session only**, then click **Save to keychain** (or **Use for this session**).
5. Click **Test upload and link**.
    - The target folder must exist on the server. If it doesn't, the test offers **Create folder** (its parent folder must already exist).
    - If the test detects a Nextcloud server, it suggests switching to the **Nextcloud** service.
    - The test also checks that your server refuses to overwrite an existing file (`If-None-Match`) and checks ETags on delete; if not, put.gd shows a warning under the form while still allowing uploads.
6. Once the test passes, click **Make default**.

## Common mistakes

- **Public link refused on Nextcloud:** Check **Administration settings → Sharing** in Nextcloud (or ask your admin) to confirm public link sharing is enabled and doesn't require a password on every link.
- **WebDAV test fails on the link check:** If your WebDAV endpoint requires a login to read files, enter a separate public HTTPS **Link address** where your web server serves that same folder anonymously.
- **Changed Nextcloud server address without signing out:** Restore the previous **Server** address, click **Sign out**, then enter the new address and sign in again. If the previous server can't be reached, sign in to it in your browser and remove the `put.gd` entry under **Personal settings → Security → Devices & sessions**.
- **Self-signed TLS certificate:** put.gd trusts only your system's certificate authorities. If your private server uses its own CA, the error message shows the certificate fingerprint and the command to add your CA certificate to your Linux distribution's trust store.
- **Plain HTTP server on a local network:** An `http://` address on another computer requires turning on **Allow plain HTTP for this destination** (which appears beside the address). Plain HTTP sends your files and password unencrypted—use HTTPS whenever possible.

## Good to know

- **Names.** put.gd checks whether a name already exists before uploading and asks the server not to overwrite existing files (`If-None-Match`). Under **Settings → Save & share → File names → When a name exists**, choose **Add a unique suffix** or **Skip duplicate names**. On a WebDAV server that ignores conditional writes (which **Test upload and link** warns about), two simultaneous uploads with the same name can still overwrite each other.
- **Deleting.** **Delete from destination…** in [History](history.md) sends the file's recorded ETag (`If-Match`) so a file changed on the server is refused and left alone. On a WebDAV server that ignores `If-Match` (which **Test upload and link** warns about), a file replaced on the server since its upload can still be deleted; on a WebDAV server that provides no usable ETag, deletion from History isn't available. Nextcloud moves deleted files to its trash bin while its Deleted files app is enabled (otherwise deletion removes the file immediately).
- **Encrypted links.** Not available on Nextcloud (its share pages download `.html` files instead of opening them in the browser). Available on **WebDAV** when your server serves `.html` files as web pages over HTTPS. See [encrypted links](encrypted-links.md).
- **Keychain unlocking.** See [unlocking saved credentials](destinations-s3.md#unlocking-saved-credentials).
