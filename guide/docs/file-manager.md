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

There is no confirmation step. The upload starts right away.

- **Destination.** It goes to your capture destination, or to your only destination if you have not chosen one. If put.gd cannot tell which to use, Settings opens on **Destinations**. See [Set up a destination](destinations.md).
- **Link.** The link is copied, as for a [capture](capture.md). Several files copy their links once, as one list. In nightly builds, each copies its own link as it finishes instead, so your clipboard ends with the last one and a clipboard manager keeps every one. To get one list instead, set **After uploading** in [Settings → Save & share](settings.md#save-share). Uploads set to **Keep private** create no link and leave your clipboard alone.
- **Notification.** You get one when it finishes or fails, unless **Show desktop notifications** is off.
- **History.** Each file gets its own row in [History](history.md), so four selected images are four rows.

## Choose files from put.gd

**Upload files…** does the same without a file manager. Find it behind the arrow beside **Upload clipboard** on the action bar, or under **Files & albums** in the tray.

1. Choose **Upload files…**.
2. Select one file or several in the file chooser.
3. Confirm your choice. The files upload at once, exactly as **Upload with put.gd** uploads them; there is no second confirmation. **Cancel** uploads nothing.

**Upload encrypted files…**, beside it, uploads only as [encrypted links](encrypted-links.md), wherever your file manager would show **Upload encrypted with put.gd**.

!!! note "In nightly builds for now"
    **Upload files…**, one History row per file and the partial uploads below arrive in the next stable release. See [stable or nightly](index.md#stable-or-nightly).

## Encrypted uploads

**Upload encrypted with put.gd**, beside **Upload with put.gd**, uploads the same files as [encrypted links](encrypted-links.md): to the same destination, with its passphrase setting. A folder becomes one encrypted `.zip`, or one encrypted link per file with **Upload each file**. Nothing is ever uploaded unencrypted from this entry.

- It needs a destination that has passed **Test upload and link**. If yours hasn't, nothing uploads: the notice says so and opens the destination's **Encrypted links** card, with the test one click away.
- Dropbox (nightly), Google Drive (nightly), Proton Drive, Nextcloud and SFTP without a **Link address** can't make encrypted links. With one of them as your capture destination, most file managers hide the entry, and it comes back when you switch to one that can, with no restart. File managers that keep it show a notice instead of uploading.
- A file too large to encrypt is skipped and the rest still upload. [History](history.md) shows which one wasn't uploaded.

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

- **Upload as a .zip** is the default. You get one `.zip` named after the folder, and one link. Symbolic links are skipped.
- **Upload each file** uploads every file in the folder and its subfolders, with one link each. Symbolic links are skipped. **Files in a batch** under **Settings → Advanced** (100 by default, up to 10,000) counts every file, so a larger folder is refused.

## Turn the entry on or off

With a package the entries are always on. With the AppImage, the first run adds them and shows a notice saying it added **Upload with put.gd** and **Upload encrypted with put.gd** to your file manager's right-click menu. To turn it off or back on, use **Settings → General → File manager → File manager menu**.

## If the entry does not appear yet

Files keeps running after you close its last window, so the entry may appear only after it restarts. Caja and PCManFM can also need a restart. Logging out and back in restarts them all.

With the AppImage, the first-run notice names the file manager if it needs a restart. If your desktop's notifications can show buttons, the notice offers **Restart Files**, or the same for PCManFM. This closes all of that file manager's windows.

If you used the AppImage before installing the DEB or RPM, its old menu entries could hide the package's, so Dolphin and some others showed only **Upload with put.gd**, or entries that still ran the AppImage. When the package's put.gd starts, it moves those old entries aside, into a dated folder under `~/.local/state/putgd/file-manager-replaced/`, so both entries show. Files you edited yourself are never deleted: most stay where they are, and the rest are moved to that folder too.

## What is refused

put.gd checks your selection before it sends anything.

- **Some files don't fit.** A file too large for the destination, or over **Largest file**, is left out and the rest upload. The notice says, for example, "4 of 5 files uploaded" and names the file that wasn't sent.
- **Nothing can upload.** The notice says **Upload didn't start** and why, such as a selected file that was moved or deleted, every file too large, or too many files at once. Nothing is sent, and History keeps a **Didn't start** row so you can see what happened. This isn't counted as a failure.

The reasons include:

- **Empty files.**
- **Files over the size limit.** That is **Largest file** under **Settings → Advanced**, or the most your destination accepts. A folder uploaded as a `.zip` is checked before it is zipped, so one whose `.zip` would fit can still be refused.
- **Items with no local path.** put.gd can't read them.
