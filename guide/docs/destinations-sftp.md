# SFTP

Upload captures and files to a folder on your own server over SFTP, using your system's OpenSSH client and your existing `~/.ssh/config`, SSH agent or key files. By the end of this walkthrough you will have prepared an SSH key and upload folder, configured SFTP in put.gd and verified your server's host key.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/sftp-light.avif 1368w, /_site/shots/sftp-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/sftp-dark.avif 1368w, /_site/shots/sftp-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/sftp-light.webp 1368w, /_site/shots/sftp-light@2x.webp 2736w">
  <img src="/_site/shots/sftp-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/sftp-dark.webp 1368w, /_site/shots/sftp-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a new SFTP destination: Server, User, Folder on server with the line saying how ssh will connect, and Link address.">
</picture>

!!! note "Before you start"
    - **OpenSSH client:** put.gd connects through your own `ssh` client, so `~/.ssh/config`, host aliases, jump hosts (`ProxyJump`), SSH agent, FIDO security keys and `known_hosts` work just as they do in a terminal. The DEB, RPM and Arch packages install OpenSSH automatically; with the AppImage, install `openssh-client` (Debian/Ubuntu/Mint), `openssh-clients` (Fedora) or `openssh` (Arch) if `ssh` isn't already installed.
    - **SFTP subsystem required:** Your server must have OpenSSH's `sftp` subsystem enabled. Servers that offer only SCP or a shell without SFTP aren't supported.
    - **Shareable links are optional:** If you want put.gd to copy a public URL for each upload, serve your upload folder over **HTTPS** with a web server such as Nginx or Caddy. Without a **Link address**, uploads still work and put.gd copies nothing to your clipboard (History offers **Copy path**).

## Step 1: Set up an SSH key (recommended)

If you already sign in to your server with an SSH key in your agent or `~/.ssh/config`, skip to Step 2. Otherwise, create a dedicated Ed25519 key:

1. Open a terminal on your computer and generate a key pair:

    ```bash
    ssh-keygen -t ed25519 -f ~/.ssh/id_putgd -C "put.gd uploads"
    ```

    Enter a strong passphrase when prompted (recommended).

2. Before connecting for the first time, get your server's SSH host key fingerprints from your hosting panel or server administrator (on the server, run `ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub` for an Ed25519 key, or inspect the matching `/etc/ssh/ssh_host_*_key.pub` file for the key type `ssh` presents).
3. Copy the public key to your server's `~/.ssh/authorized_keys` (add `-p 2222` if your server uses a non-default SSH port):

    ```bash
    ssh-copy-id -i ~/.ssh/id_putgd.pub alice@files.example.com
    ```

    When `ssh-copy-id` displays the server's host key type and fingerprint on first connect, confirm it matches the fingerprint for that same key type from step 2 before typing `yes`.

4. Confirm the private key is readable only by you (`ssh` refuses keys with open permissions):

    ```bash
    chmod 600 ~/.ssh/id_putgd
    ```

5. Test the login once in your terminal (`ssh -i ~/.ssh/id_putgd alice@files.example.com`, adding `-p 2222` if your server uses a non-default port) and again verify the host key fingerprint if prompted. Adding the key to your desktop SSH agent or an entry in `~/.ssh/config` lets put.gd sign in without typing a key path or passphrase in Settings.

## Step 2: Prepare the server folder and HTTPS URL (optional)

1. On your server, create a directory writable by your SSH user—for example `mkdir -p ~/shots` inside your home directory, or have a server administrator create a web directory (such as `/srv/www/shots`) and grant ownership to your SSH user:

    ```bash
    mkdir -p ~/shots
    ```

    (You can also skip creating it now and click **Create folder** when put.gd's test offers it, as long as your SSH user has permission to create the folder in its parent directory.)

2. If you want shareable links, configure your web server (Nginx, Caddy, Apache, etc.) to serve that upload folder over **HTTPS**—for example at `https://files.example.com/shots/`.
    - **Link address** must start with `https://` and have no user name, password, query string or fragment.
    - Leave directory listing turned off on your web server so visitors cannot browse the upload folder. Anyone who knows or guesses a file's exact URL can still open it; for private files, use [encrypted links](encrypted-links.md) or add your own web server access controls.

## Step 3: Configure put.gd

1. Open put.gd, go to **Destinations**, click **Add destination**, and choose **SFTP**.
2. **Shortcut:** You can paste a full address into **Server**, such as `sftp://alice@files.example.com:2222/srv/www/shots` or `alice@files.example.com:/srv/www/shots`, to fill **Server**, **User** and **Folder on server** at once.
3. Verify each field:

    | Server setup | put.gd field | What to enter |
    | --- | --- | --- |
    | Hostname, `host:port`, `[ipv6]:port`, or `~/.ssh/config` alias | **Server** | For example `files.example.com`, `files.example.com:2222` or an SSH host alias |
    | SSH login name | **User** | Optional—leave empty to use the user `ssh` would (from `~/.ssh/config` or your Linux user) |
    | Remote upload directory | **Folder on server** | Full path such as `/srv/www/shots`, or a relative path like `shots` (starts in your login folder) |
    | Public HTTPS URL for that folder | **Link address** | Optional `https://` URL such as `https://files.example.com/shots/` (under **Links**) |
    | Private key file (if not in agent/config) | **SSH key** | Optional—type a path (such as `~/.ssh/id_putgd`) or click **Choose…** (under **Sign-in**) |
    | Passphrase for an encrypted key | **Key passphrase** | Optional—only if the key isn't already unlocked in your SSH agent |
    | SSH password | **Password** | Optional—only for servers using password authentication |

4. Check the preview line under **Folder on server**—it shows how `ssh` will connect, such as `Connects to files.example.com:2222 as alice with key id_ed25519 (agent)`.
5. If you entered a **Key passphrase** or **Password**, choose **System keychain** or **This session only** under **Keep secrets in** and click **Save to keychain** (or **Use for this session**). A new SFTP destination starts with **Use for this session**.
6. Click **Test upload** (or **Test upload and link** if you entered a **Link address**).
7. Once the test passes, click **Make default**.

## The first connection

If your own `known_hosts` doesn't recognize the server yet, the test fetches the server's host key and displays its fingerprint, such as `ED25519 SHA256:lKD1cde7…`:

1. On the server (or from your server's administrator), verify the fingerprint for the exact key type put.gd displays—for example, for an `ED25519` key (or replace with the matching `/etc/ssh/ssh_host_*_key.pub` file for RSA or ECDSA):

    ```bash
    ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub
    ```

2. Confirm the fingerprint matches exactly, click **Trust key** in put.gd, and run the test again.

put.gd stores keys you trust in its own private file and never modifies your `~/.ssh/known_hosts`. If your own `known_hosts` already lists the server, that file decides, just like in a terminal.

!!! warning "A changed key can mean someone is intercepting the connection"
    If put.gd reports that the server's key changed, confirm with your server's administrator that the host key was legitimately rotated. If your own `known_hosts` lists the server, remove or update the old entry there (see [Troubleshooting](troubleshooting.md)); click **Trust new key** only when your own `known_hosts` does not list the server.

If **Folder on server** doesn't exist yet, the test offers **Create folder**. Regular uploads never create missing folders by themselves.

## Signing in

Leave **SSH key**, **Key passphrase** and **Password** empty to rely on your SSH agent and `~/.ssh/config`. Otherwise:

- **SSH key** passes that private key to `ssh` with `IdentitiesOnly=yes`, limiting authentication to the keys your settings name—this key plus any `IdentityFile` or certificate entries in `~/.ssh/config`—instead of trying unrelated keys from your SSH agent. If you accidentally pick the `.pub` file and the matching private key sits beside it, put.gd selects the private key automatically.
- **Key passphrase** and **Password** are kept separate so a passphrase never answers a password prompt and a password never answers a passphrase prompt. Click **Clear** beside either field to remove just that stored secret.
- **FIDO security keys** (`-sk` keys) work as in a terminal: touch the key when it blinks.
- **One-time codes (OTP / keyboard-interactive)** aren't supported; sign in with an SSH key instead.

## Without a link address

Uploads still work with **Link address** left empty. Nothing is copied to your clipboard, the notification says where the file landed (such as `Saved to files.example.com:/srv/www/shots/shot.png`), and **Copy path** in [History](history.md) copies that same `host:/path`.

With a **Link address** whose web server serves `.html` files as web pages over HTTPS, SFTP also supports [encrypted links](encrypted-links.md).

## Common mistakes

- **Shell startup output breaks SFTP:** If your server's `~/.bashrc` or `~/.profile` prints text (like a banner or `echo`) on non-interactive logins, OpenSSH's SFTP stream breaks. Guard banner commands so they only run in interactive shells.
- **Private key permissions too open:** `ssh` refuses private keys accessible to group or other users. Run `chmod 600 /path/to/your/key`.
- **PuTTY `.ppk` key selected:** Convert it to OpenSSH format first with `puttygen key.ppk -O private-openssh -o key`.
- **Server asks for a one-time code or keyboard-interactive password:** Switch to SSH key authentication instead.
- **Missing folder on upload:** Run **Test upload** and click **Create folder**, or create the directory on the server with write permissions for your SSH user.

## Good to know

- **Names.** An upload never replaces an existing file on the server. A taken name follows **When a name exists** under **Settings → Save & share → File names**.
- **Cancelling.** Cancelling an upload removes the partial file already written on the server, or tells you which file path to check if removal couldn't be confirmed.
- **Deleting.** **Delete from destination…** in [History](history.md) verifies the server's recorded host key and confirms the file hasn't changed before removing it.
- **Keychain unlocking.** See [unlocking saved credentials](destinations-s3.md#unlocking-saved-credentials).
