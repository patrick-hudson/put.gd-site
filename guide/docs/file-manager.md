# Upload from your file manager

Right-click a file or folder to upload it and get its link on your clipboard.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/file-manager-light.avif 954w, /_site/shots/file-manager-light@2x.avif 1908w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/file-manager-dark.avif 954w, /_site/shots/file-manager-dark@2x.avif 1908w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/file-manager-light.webp 954w, /_site/shots/file-manager-light@2x.webp 1908w">
  <img src="/_site/shots/file-manager-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/file-manager-dark.webp 954w, /_site/shots/file-manager-dark@2x.webp 1908w" width="954" height="734" loading="lazy" alt="The Files window with a photo selected and its right-click menu open; Upload with put.gd and Upload encrypted with put.gd are near the bottom of the menu.">
</picture>

1. Right-click one or more files or folders.
2. Choose **Upload with put.gd**, or **Upload encrypted with put.gd** for an [encrypted link](#encrypted-uploads). In Thunar they are under **Send To**. With the AppImage, Files and Caja show them under **Scripts**.

The upload starts right away, with no confirmation step. It goes to your capture destination, and if put.gd can't tell which one to use, Settings opens on **Destinations**. The link is copied as for a [capture](capture.md), and each file gets its own row in [History](history.md). For several files, **After uploading** in [**Settings → Save & share**](settings.md#save-share) decides whether links are copied one at a time or as one list.

## Choose files from put.gd

**Upload files…** does the same without a file manager.

1. Choose **Upload files…** behind the arrow beside **Upload clipboard** on the action bar, or **Files & albums → Upload files…** in the tray.
2. Select one file or several, and confirm.

**Upload encrypted files…**, beside it, uploads only as [encrypted links](encrypted-links.md).

!!! note "In nightly builds for now"
    **Upload files…**, one History row per file and the partial uploads below arrive in the next stable release. See [stable or nightly](index.md#stable-or-nightly).

## Encrypted uploads

**Upload encrypted with put.gd** uploads the same files as [encrypted links](encrypted-links.md). Nothing from this entry is ever uploaded unencrypted.

- The destination must have passed **Test upload and link**. If it hasn't, nothing uploads, and the notice opens the destination's **Encrypted links** card.
- If your capture destination [can't make encrypted links](encrypted-links.md#where-it-works), most file managers hide the entry. Others show a notice instead of uploading.
- A file too large to encrypt is skipped and the rest still upload.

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

Files needs version 43 or later, and COSMIC Files needs epoch-1.0.10 or later. On Pantheon's Secure Session the link is not copied. Find it in History.

## Folders

Choose how folders upload in **Settings → General → File manager → Folders**:

- **Upload as a .zip** (default): one `.zip` named after the folder, and one link.
- **Upload each file**: every file in the folder and its subfolders, with one link each, up to **Files in a batch** under **Settings → Advanced**.

Symbolic links are skipped either way.

## If the entry does not appear yet

Log out and back in. Files, Caja and PCManFM keep running after you close their windows, so they may show the entry only after a restart. With the AppImage, check that **Settings → General → File manager → File manager menu** is on. See [Troubleshooting](troubleshooting.md#upload-with-putgd-is-missing-from-the-right-click-menu).

??? note "Used the AppImage before the package?"
    Old AppImage menu entries can hide the package's, so a file manager shows only **Upload with put.gd**, or entries that still run the AppImage. The package's put.gd moves those old entries aside when it starts, into a dated folder under `~/.local/state/putgd/file-manager-replaced/`. Entries you edited yourself are never deleted.

## What is refused

put.gd checks your selection before it sends anything. Files too large for the destination, or for **Largest file** under **Settings → Advanced**, are left out and the rest upload. Any other refusal, such as a missing or empty file, a type the destination refuses or a batch over its limit, stops the whole batch: nothing uploads until you fix the selection. See [The file manager upload was refused](troubleshooting.md#the-file-manager-upload-was-refused).
