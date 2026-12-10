# Keeping it updated

put.gd checks once a day and tells you when a new version is out. Nothing installs until you choose to. This page shows how to install an update and how to change channel.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/updates-light.avif 1368w, /_site/shots/updates-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/updates-dark.avif 1368w, /_site/shots/updates-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/updates-light.webp 1368w, /_site/shots/updates-light@2x.webp 2736w">
  <img src="/_site/shots/updates-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/updates-dark.webp 1368w, /_site/shots/updates-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → General scrolled to Updates: Check for updates once a day, Channel, Status with Check now, and Other channel.">
</picture>

## What the Updates section shows

Open **Settings → General** and scroll to **Updates**. The picture shows a nightly Fedora package with the daily check off.

- **Check for updates once a day** is on by default. **Check now** works either way.
- **Channel** is *Stable* or *Nightly*. On an AppImage you choose it here. On a package, the line below names the repository file that sets it.
- **Status** gives the last result and when the next check runs.
- **Other channel**, on a package, lists the commands that change channel.

The request carries nothing that identifies you, and your computer does the comparison.

## Which version you have

The version is at the bottom right of the main window. For more, open the menu (☰) and choose **About put.gd**: **Build details** has what to quote in a bug report.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 528px" srcset="/_site/shots/about-light.avif 528w, /_site/shots/about-light@2x.avif 1056w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 528px" srcset="/_site/shots/about-dark.avif 528w, /_site/shots/about-dark@2x.avif 1056w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 528px" srcset="/_site/shots/about-light.webp 528w, /_site/shots/about-light@2x.webp 1056w">
  <img src="/_site/shots/about-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 528px" srcset="/_site/shots/about-dark.webp 528w, /_site/shots/about-dark@2x.webp 1056w" width="528" height="361" loading="lazy" alt="The About put.gd window: the app icon, its version, Build details and a link to the put.gd website.">
</picture>

## Who is told

**Update available** appears beside the version at the bottom right of the main window. Click it to open **Updates**. Some installs also show it in the tray menu.

| Your install | Notification | Tray menu |
| --- | --- | --- |
| Nightly, any format | Never | No |
| Stable DEB, RPM or Arch package | Never: your system's updater tells you | Yes |
| Stable AppImage | Once per version | Yes |

## Update a DEB or RPM

The packages add put.gd's repository, so updates arrive like any other package's.

1. In **Updates**, click **Open software updates**. This opens Update Manager on Cinnamon, Discover on Plasma or GNOME Software on GNOME.
2. Install the update there.

To use a terminal instead, copy the command from the **Or in a terminal** row.

On GNOME, an update that changes put.gd's Shell extension asks you to log out and back in. Until you do, window and desktop captures work, but region captures and recordings are refused.

## Update the Arch package

The installer added put.gd's signed pacman repository, so put.gd updates with the rest of your system:

```bash
sudo pacman -Syu
```

On Omarchy, run `omarchy update` instead. Omarchy refuses a direct `pacman -Syu`.

## Update the AppImage

1. In **Updates**, click **Download and install**.
2. Click **Restart put.gd**.

put.gd checks the download and replaces your AppImage, keeping its name. It won't update during a recording or upload, or when the folder isn't writable or is short of space, and says which.

### If the new version won't start

The old version stays beside the AppImage as a hidden file until the new one has started once.

1. If put.gd is still running, choose **Quit put.gd** in the tray menu.
2. In a terminal, go to the AppImage's folder: `~/.local/bin` if you used the one-line installer.
3. Find the backup:

    ```bash
    ls -a .putgd-update-backup-*.AppImage
    ```

4. Move it over your AppImage, using `mv` and not `cp`, with the names from your folder:

    ```bash
    mv .putgd-update-backup-VERSION.AppImage putgd.AppImage
    ```

5. Start put.gd as usual. It runs the old version and offers the update again.

## Switch between nightly and stable

Nightly builds carry [what's new since the last stable release](index.md#stable-or-nightly), so a stable release is usually older than the nightly you have.

=== "AppImage"

    1. In **Updates**, choose the other **Channel**.
    2. Click **Switch to** and the version. If it's older, put.gd asks first: an older version may not open settings or history saved by a newer one.
    3. Click **Restart put.gd**.

=== "DEB, RPM or Arch package"

    Your system's repository sets the channel.

    1. In **Updates**, find **Other channel** and click **Copy**.
    2. Paste the commands into a terminal and run them.

    The last command installs stable as a downgrade. Leave it out to keep your version until a newer stable release is out.
