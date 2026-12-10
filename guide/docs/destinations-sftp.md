# SFTP

Upload to a folder on your own server over SFTP. put.gd uses your system's `ssh`, so your `~/.ssh/config`, SSH agent and keys work as they do in a terminal. You will prepare a key and a folder, add the server in put.gd and check its host key.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/sftp-light.avif 1368w, /_site/shots/sftp-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/sftp-dark.avif 1368w, /_site/shots/sftp-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/sftp-light.webp 1368w, /_site/shots/sftp-light@2x.webp 2736w">
  <img src="/_site/shots/sftp-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/sftp-dark.webp 1368w, /_site/shots/sftp-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a new SFTP destination: Server, User, Folder on server with the line saying how ssh will connect, and Link address.">
</picture>

!!! note "Before you start"
    - **OpenSSH client.** The DEB, RPM and Arch packages install it. With the AppImage, install `openssh-client` (Debian, Ubuntu, Mint), `openssh-clients` (Fedora) or `openssh` (Arch) if `ssh` is missing.
    - **SFTP on the server.** The server must offer SFTP. Servers with only SCP or a shell don't work.
    - **Links are optional.** To get a link for each upload, your web server must serve the upload folder over HTTPS. Without one, uploads still work.

## Step 1: Set up an SSH key

If you already sign in to the server with a key from your agent or `~/.ssh/config`, skip to Step 2.

1. Make a key, and give it a passphrase when asked:

    ```bash
    ssh-keygen -t ed25519 -f ~/.ssh/id_putgd -C "put.gd uploads"
    ```

2. Copy it to the server. Add `-p 2222` if the server uses another port:

    ```bash
    ssh-copy-id -i ~/.ssh/id_putgd.pub alice@files.example.com
    ```

    On the first connection, check the fingerprint it shows against the one from your server's administrator or hosting panel before you type `yes`.

3. Make the key readable only by you:

    ```bash
    chmod 600 ~/.ssh/id_putgd
    ```

4. Sign in once from a terminal to check it works: `ssh -i ~/.ssh/id_putgd alice@files.example.com`. Add `-p 2222` if the server uses another port.

A key with a passphrase needs unlocking. Either add it to your SSH agent with `ssh-add ~/.ssh/id_putgd`, or type the passphrase into put.gd in Step 3.

## Step 2: Prepare the folder

1. On the server, create a folder your SSH user can write to:

    ```bash
    mkdir -p ~/shots
    ```

    You can also skip this and click **Create folder** when put.gd's test offers it.

2. For links, serve that folder over **HTTPS** with Nginx, Caddy or Apache, for example at `https://files.example.com/shots/`. Leave directory listing off so visitors can't browse the folder.

## Step 3: Configure put.gd

1. In put.gd, open **Destinations**, click **Add destination** and choose **File servers → SFTP**.
2. Fill in the form:

    | Server setup | put.gd field | What to enter |
    | --- | --- | --- |
    | Host name, `host:port` or SSH alias | **Server** | Such as `files.example.com:2222` |
    | SSH login name | **User** | Optional. Empty uses the user `ssh` would |
    | Upload folder | **Folder on server** | Such as `/srv/www/shots`, or `shots` inside your home folder |
    | HTTPS address of that folder | **Link address** | Optional, such as `https://files.example.com/shots/` |
    | Key file, if not in your agent or config | **SSH key** | Optional. Type a path or click **Choose…** |

3. If your key has a passphrase and isn't in your agent, type it into **Key passphrase** and click **Use for this session**.
4. Check the line under **Folder on server**. It shows how put.gd will connect, such as `Connects to files.example.com:2222 as alice with key id_ed25519 (agent)`.
5. Click **Test upload**, or **Test upload and link** if you entered a **Link address**.
6. When the test passes, click **Make default**.

You can paste a whole address into **Server**, such as `sftp://alice@files.example.com:2222/srv/www/shots`, to fill **Server**, **User** and **Folder on server** at once.

## The first connection

If your `known_hosts` doesn't know the server yet, the test shows the server's key fingerprint, such as `ED25519 SHA256:lKD1cde7…`.

1. Check it on the server, or ask its administrator. For an `ED25519` key:

    ```bash
    ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub
    ```

2. If it matches exactly, click **Trust key** in put.gd and test again.

put.gd keeps keys you trust in its own file and never changes your `~/.ssh/known_hosts`. If your `known_hosts` already lists the server, it decides, as in a terminal.

!!! warning "A changed key can mean someone is intercepting the connection"
    If put.gd says the server's key changed, confirm with the server's administrator that it was changed on purpose. If your `known_hosts` lists the server, update the entry there (see [Troubleshooting](troubleshooting.md)). Click **Trust new key** only when your `known_hosts` doesn't list the server.

## Without a link address

Uploads still work. Nothing is copied, the notification says where the file landed, such as `Saved to files.example.com:/srv/www/shots/shot.png`, and **Copy path** in [History](history.md) copies that path.

With a **Link address** whose server opens `.html` files as web pages over HTTPS, SFTP also supports [encrypted links](encrypted-links.md). Anyone who knows or guesses a file's address can open it; use encrypted links or your web server's access rules for private files.

## Common mistakes

- **Text printed at login breaks SFTP.** If your server's `~/.bashrc` or `~/.profile` prints a banner or runs `echo`, make it do so only in interactive shells.
- **Key permissions too open.** `ssh` refuses a key others can read. Run `chmod 600` on it.
- **PuTTY `.ppk` key.** Convert it first: `puttygen key.ppk -O private-openssh -o key`.
- **Server asks for a one-time code.** put.gd can't answer those. Sign in with an SSH key.
- **Missing folder.** Run the test and click **Create folder**. Normal uploads never create folders.

## Good to know

- **Names.** An upload never replaces a file on the server. A taken name follows **When a name exists** under **Settings → Save & share → File names**.
- **Cancelling** an upload removes the part already written, or tells you which file to check.
- **Deleting.** **Delete from destination…** in [History](history.md) checks the server's key and that the file hasn't changed before it removes it.
- **Saved secrets.** See [unlocking saved credentials](destinations-s3.md#unlocking-saved-credentials).

## Advanced

??? note "Passwords, passphrases and key choice"
    Leave **SSH key**, **Key passphrase** and **Password** empty to use your SSH agent and `~/.ssh/config`. Otherwise:

    - **SSH key** makes `ssh` try only that key and the keys your `~/.ssh/config` names, not every key in your agent. If you pick the `.pub` file by mistake, put.gd uses the private key beside it.
    - **Key passphrase** is for a key that isn't unlocked in your agent. **Password** is for servers that sign in with a password. put.gd keeps them apart, so one never answers the other's prompt. **Clear** beside either removes it.
    - To save a passphrase or password, choose under **Keep secrets in**, then click the button below it: **Save to keychain**, or **Use for this session** for this session only. A new SFTP destination starts with **Use for this session**.
    - **FIDO security keys** (`-sk` keys) work: touch the key when it blinks.
    - Host aliases, jump hosts and `known_hosts` from your `~/.ssh/config` all apply.

??? note "Address forms and the link rule"
    - **Server** takes a host name, `host:port`, `[ipv6]:port` or an alias from `~/.ssh/config`. It also takes `alice@files.example.com:/srv/www/shots`.
    - **Link address** must start with `https://` and have no user name, password, `?` or `#`.
