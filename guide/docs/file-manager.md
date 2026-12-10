# Upload from your file manager

By the end of this page you will have uploaded a file or folder with a right-click and have its link on your clipboard.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/file-manager-light.avif 954w, /_site/shots/file-manager-light@2x.avif 1908w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/file-manager-dark.avif 954w, /_site/shots/file-manager-dark@2x.avif 1908w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/file-manager-light.webp 954w, /_site/shots/file-manager-light@2x.webp 1908w">
  <img src="/_site/shots/file-manager-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/file-manager-dark.webp 954w, /_site/shots/file-manager-dark@2x.webp 1908w" width="954" height="734" loading="lazy" alt="The Files window with a photo selected and its right-click menu open; Upload with put.gd and Upload encrypted with put.gd are near the bottom of the menu.">
</picture>

1. Right-click one or more files or folders.
2. Choose **Upload with put.gd**, or **Upload encrypted with put.gd** for an [encrypted link](#encrypted-uploads). In Thunar they are under **Send To**. With the AppImage, Files and Caja show them under **Scripts**.

## What happens

The upload starts right away, with no confirmation step.

- **Destination.** It goes to your capture destination, or to your only destination. If put.gd can't tell which to use, Settings opens on **Destinations**. See [Set up a destination](destinations.md).
- **Link.** The link is copied, as for a [capture](capture.md). For several files, **After uploading** in [Settings → Save & share](settings.md#save-share) decides whether each link is copied as it finishes or all of them as one list.
- **Notification.** You get one when it finishes or fails, unless **Show desktop notifications** is off.
- **History.** Each file gets its own row in [History](history.md).

## Choose files from put.gd

**Upload files…** does the same without a file manager.

1. Choose **Upload files…** behind the arrow beside **Upload clipboard** on the action bar, or **Files & albums → Upload files…** in the tray.
2. Select one file or several.
3. Confirm. The files upload at once, as **Upload with put.gd** uploads them. **Cancel** uploads nothing.

**Upload encrypted files…**, beside it, uploads only as [encrypted links](encrypted-links.md). It shows wherever your file manager would show **Upload encrypted with put.gd**.

!!! note "In nightly builds for now"
    **Upload files…**, one History row per file and the partial uploads below arrive in the next stable release. See [stable or nightly](index.md#stable-or-nightly).

## Encrypted uploads

**Upload encrypted with put.gd** uploads the same files as [encrypted links](encrypted-links.md), to the same destination, with its passphrase setting. A folder becomes one encrypted `.zip`, or one encrypted link per file with **Upload each file**. Nothing from this entry is ever uploaded unencrypted.

- The destination must have passed **Test upload and link**. If it hasn't, nothing uploads, and the notice opens the destination's **Encrypted links** card with the test one click away.
- Dropbox, Google Drive, Proton Drive, Nextcloud, Uguu, Catbox, Litterbox, Imgur and SFTP without a **Link address** can't make encrypted links. With one of them as your capture destination, most file managers hide the entry until you switch to one that can. Others show a notice instead of uploading. An image-only destination such as Imgur sends encrypted uploads to its [Other uploads](destinations-imgur.md#other-uploads) destination when that one can make them.
- A file too large to encrypt is skipped and the rest still upload. [History](history.md) shows which one.

## Which file managers have it

| File manager | Desktop | Where the entry is |
| --- | --- | --- |
| Files | GNOME, Unity, Flashback, Budgie, Hyprland on Omarchy | Right-click menu; **Scripts** with the AppImage |
| Dolphin | KDE Plasma | Right-click menu |
| Nemo | Cinnamon, Budgie | Right-click menu |
| Thunar | XFCE | **Send To** |
| Caja | MATE | Right-click menu; **Scripts** with the AppImage |
| PCManFM | LXDE, LXQt | Right-click menu |
| COSMIC Files | COSMIC | Right-click menu |
| Pantheon Files | Pantheon | Right-click menu |
| Peony | UKUI | Right-click menu, also on folders and the desktop; DEB only |

Files needs version 43 or later, and COSMIC Files needs epoch-1.0.10 or later.

On Pantheon's Secure Session the upload works but the link is not copied. Find it in History.

## Folders

Choose how folders upload in **Settings → General → File manager → Folders**:

- **Upload as a .zip** (default): one `.zip` named after the folder, and one link.
- **Upload each file**: every file in the folder and its subfolders, with one link each. A folder with more files than **Files in a batch** under **Settings → Advanced** (100 to begin with) is refused.

Symbolic links are skipped either way.

## Turn the entry on or off

With a package the entries are always on. With the AppImage, the first run adds them. To turn them off or on, use **Settings → General → File manager → File manager menu**.

## If the entry does not appear yet

Files keeps running after you close its last window, so the entry may appear only after it restarts. Caja and PCManFM can need a restart too. Logging out and back in restarts them all.

With the AppImage, the first-run notice names the file manager that needs a restart. Where notifications can show buttons, it offers **Restart Files**, or the same for PCManFM, which closes all that file manager's windows.

??? note "Used the AppImage before the package?"
    Old AppImage menu entries can hide the package's, so a file manager shows only **Upload with put.gd**, or entries that still run the AppImage. The package's put.gd moves those old entries aside when it starts, into a dated folder under `~/.local/state/putgd/file-manager-replaced/`. Entries you edited yourself are never deleted.

## What is refused

put.gd checks your selection before it sends anything. It refuses empty files, items with no local path, and files over the size limit: **Largest file** under **Settings → Advanced**, or the most your destination accepts. A folder is checked before it is zipped, so one whose `.zip` would fit can still be refused.

- **Some files don't fit.** They are left out and the rest upload. The notice says, for example, "4 of 5 files uploaded" and names what wasn't sent.
- **Nothing can upload.** The notice says **Upload didn't start** and why. Nothing is sent, and History keeps a **Didn't start** row. This isn't counted as a failure.
