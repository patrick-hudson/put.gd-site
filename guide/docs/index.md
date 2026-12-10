# Install put.gd

By the end of this page, put.gd is installed and running in your tray.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/desktop-light.avif 1920w, /_site/shots/desktop-light@2x.avif 3840w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/desktop-dark.avif 1920w, /_site/shots/desktop-dark@2x.avif 3840w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/desktop-light.webp 1920w, /_site/shots/desktop-light@2x.webp 3840w">
  <img src="/_site/shots/desktop-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/desktop-dark.webp 1920w, /_site/shots/desktop-dark@2x.webp 3840w" width="1920" height="1080" loading="lazy" alt="put.gd running on Fedora 44 with GNOME: the History window open on the desktop.">
</picture>

## Install with one line

This works on x86_64 Linux.

1. Open a terminal.
2. Run the installer, and enter your password if asked:

    ```bash
    curl -fsSL https://app.put.gd/install | sh
    ```

It picks the right package for Ubuntu 24.04 or 26.04, Linux Mint 22, Debian 13, Fedora 44 or 45, and Arch-based systems such as EndeavourOS, CachyOS and Omarchy. Anywhere else, it installs the AppImage.

??? note "What the installer does"
    - It checks the download against the release's checksums before it installs anything.
    - It asks for your password only to run `apt`, `dnf` or `pacman`.
    - On Arch it adds put.gd's signed repository. On Omarchy it first asks to run Omarchy's own system update. If your Arch-based system hasn't caught up with the OpenSSL version the package needs, it installs the AppImage instead and says why.
    - On Fedora it also installs the H.264 encoder that recording needs. If the `fedora-cisco-openh264` repository is turned off, it prints the commands for you to run.

To install the AppImage without a password, run this instead. put.gd goes to `~/.local/bin/putgd.AppImage`; run that file to start it.

```bash
curl -fsSL https://app.put.gd/install | sh -s -- --appimage
```

## Stable or nightly

The installer gives you the stable release, 26.1201 ([what's new](whats-new.md)). A nightly build comes out every day with everything finished since. The pictures show the stable release, so a nightly can look a little different. Pictures in a section about a nightly feature show nightly 26.1209.

Until the next stable release, these need a nightly:

- The [Dropbox](destinations-dropbox.md), [Google Cloud Storage](destinations-gcs.md) and [Google Drive](destinations-gdrive.md) destinations.
- The [Imgur](destinations-imgur.md), [Catbox and Litterbox](destinations-catbox.md) and [Uguu](destinations-uguu.md) destinations, and [Other uploads](destinations-imgur.md#other-uploads) for an image-only destination.
- Backblaze B2 through its [S3-compatible API](destinations-s3.md#s3-compatible-services) as an S3 destination.
- [Albums](albums.md): several files behind one link.
- [Copy image from region](copy-text.md#copy-an-image-instead), [Upload files…](file-manager.md#choose-files-from-putgd) and [Capture scrolling region & edit](scrolling.md#edit-it-first).
- [Upload didn't start](troubleshooting.md#upload-didnt-start) notices and History's **Didn't start** rows, one History row per uploaded file, and the "4 of 5 files uploaded" notice.
- In [Settings → Save & share](settings.md#save-share), **Link format** (plain, Markdown or HTML), and files uploaded together copying each link as it finishes.
- **Upload to … instead** when an edited image is [too large for the destination](edit.md#finish-your-edit).
- The optional [PaddleOCR](copy-text.md#recognition-engine) (**PP-OCRv6 Tiny**) text recognition engine.
- The [anonymous version count](settings.md#updates) in Settings → General → Updates, which you can turn off.

To install the nightly:

```bash
curl -fsSL https://app.put.gd/install | sh -s -- --channel nightly
```

To change channel later, see [Keeping it updated](updating.md#switch-between-nightly-and-stable).

## Or download it yourself

If you'd rather not run the installer, each package comes as a stable release and a nightly build.

??? note "Download a package"
    === "Ubuntu and Mint"

        1. Download the package for your release:
            - Ubuntu 24.04 or Linux Mint 22: [stable](https://app.put.gd/dl/stable/ubuntu24.04) or [nightly](https://app.put.gd/dl/nightly/ubuntu24.04)
            - Ubuntu or Kubuntu 26.04: [stable](https://app.put.gd/dl/stable/ubuntu26.04) or [nightly](https://app.put.gd/dl/nightly/ubuntu26.04)
        2. Open a terminal in your download folder.
        3. Install the package:

            ```bash
            sudo apt install ./putgd-*.deb
            ```

    === "Debian"

        1. Download the package for Debian 13: [stable](https://app.put.gd/dl/stable/debian13) or [nightly](https://app.put.gd/dl/nightly/debian13).
        2. Open a terminal in your download folder.
        3. Install the package:

            ```bash
            sudo apt install ./putgd-*.deb
            ```

    === "Fedora"

        1. Download the package for your release:
            - Fedora 44: [stable](https://app.put.gd/dl/stable/fedora44) or [nightly](https://app.put.gd/dl/nightly/fedora44)
            - Fedora 45: [stable](https://app.put.gd/dl/stable/fedora45) or [nightly](https://app.put.gd/dl/nightly/fedora45)
        2. Open a terminal in your download folder.
        3. Install the package:

            ```bash
            sudo dnf install ./putgd-*.rpm
            ```

        4. Install Cisco's H.264 encoder, which recording needs. The package can't do this for you:

            ```bash
            sudo dnf install openh264 gstreamer1-plugin-openh264
            ```

            If the `fedora-cisco-openh264` repository is turned off, first run `sudo dnf config-manager setopt fedora-cisco-openh264.enabled=1`.

    === "Arch"

        Use the [one-line installer](#install-with-one-line). It adds put.gd's signed repository, so put.gd updates with the rest of your system when you run `sudo pacman -Syu`. On Omarchy, run `omarchy update` instead; see [Keeping it updated](updating.md).

    === "AppImage"

        For any distribution with glibc 2.39 or newer.

        1. Download the AppImage: [stable](https://app.put.gd/dl/stable/appimage) or [nightly](https://app.put.gd/dl/nightly/appimage).
        2. Open a terminal in your download folder.
        3. Make the file executable and start it:

            ```bash
            chmod +x putgd-*.AppImage && ./putgd-*.AppImage
            ```

??? note "Check a download yourself"
    Download the checksums for the [stable](https://app.put.gd/dl/stable/checksums) or [nightly](https://app.put.gd/dl/nightly/checksums) release into the same folder as `SHA256SUMS`, then run:

    ```bash
    sha256sum --check --ignore-missing SHA256SUMS
    ```

## Start put.gd

After a package install, start put.gd from your applications menu or run `putgd`. Closing its window keeps it running in the tray. Click the tray icon to open History again.

## On GNOME, log out once

On GNOME 50, put.gd captures through a GNOME Shell extension. put.gd sets it up itself, however you installed it.

1. Start put.gd.
2. When it asks, log out and back in.
3. Start put.gd again, unless you turned on **Launch at login**.

## Right-click upload

The packages also add **Upload with put.gd** to your file manager's right-click menu. If Files doesn't show it, log out and back in: Files keeps running after you close its last window, and picks up the entry only when it starts. See [Upload from your file manager](file-manager.md).

[Next: your first capture](quickstart.md)
