# Capture

Capture a region, a window, one monitor or the whole desktop, or upload what you copied, and choose where the results go. For a page longer than the screen, see [Capture a scrolling page](scrolling.md). To copy the words out of a picture, see [Copy text from the screen](copy-text.md).

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-light.avif 975w, /_site/shots/capture-light@2x.avif 1950w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-dark.avif 975w, /_site/shots/capture-dark@2x.avif 1950w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-light.webp 975w, /_site/shots/capture-light@2x.webp 1950w">
  <img src="/_site/shots/capture-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-dark.webp 975w, /_site/shots/capture-dark@2x.webp 1950w" width="975" height="1021" loading="lazy" alt="A rectangular selection around Earth above the Moon, with the size beside the selection.">
</picture>

The main button starts with **Capture region** and shows where the result goes. Open its arrow or press ++alt+down++ with the button focused to choose a different capture once. To keep that choice, set **Settings → Capture → Main capture button**.

Use **Edit** for an image, **Record** for video, or **Copy text** to read the screen. **Upload** sends the clipboard contents. Its arrow lets you choose files. **Album** groups files behind one link. In a narrow window some buttons show only their icons.

In the tray, choose **Capture region** or open **Other captures**. You can change the keys in [Hotkeys](settings.md#hotkeys).

The put.gd window closes during a screen capture to stay out of the picture.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-menu-light.avif 1368w, /_site/shots/capture-menu-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-menu-dark.avif 1368w, /_site/shots/capture-menu-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-menu-light.webp 1368w, /_site/shots/capture-menu-light@2x.webp 2736w">
  <img src="/_site/shots/capture-menu-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-menu-dark.webp 1368w, /_site/shots/capture-menu-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The menu beside Capture region lists other capture actions, Capture output and Capture delay.">
</picture>

## Capture region

1. Press ++ctrl+shift+1++, or choose **Capture region**.
2. Drag across the area you want, then let go. To cancel, press ++esc++.

### Capture an open menu

1. Go to **Settings → Capture → Region selection** and set **While selecting** to **Screenshot first**.
2. Open the menu you want, then press ++ctrl+shift+1++.
3. Close the menu if it is still open. The selector appears over a frozen picture of your screen.
4. Drag across the area you want.

### Repeat last region

Choose **Other captures → Repeat last region** in the tray menu, or open the arrow beside the **Capture region** button. put.gd captures the same rectangle as last time, with nothing to drag. It has no key until you set one.

The result goes where **Capture region** sends its captures. put.gd forgets the rectangle when it quits, and tells you when there is nothing to repeat or your monitors have changed.

## Capture window

1. Click the window you want. put.gd does not capture its own windows.
2. Press ++ctrl+shift+2++, or choose **Capture window**.

Support varies by desktop. See [your desktop](desktops.md).

## Capture monitor

1. Move the pointer onto the monitor you want.
2. Choose **Capture monitor**. It has no key until you set one.

You get that one monitor at its full size, instead of the wide picture **Capture desktop** makes of all of them.

## Capture desktop

Press ++ctrl+shift+3++, or choose **Capture desktop**. You get all your enabled monitors, panels included.

## Capture after a delay

A delay gives you time to open a menu, hover over a button or hold a key before the capture.

1. Open **Capture delay** from the arrow beside the main capture button, in the tray menu, or in **Settings → Capture**. All three show the same choice.
2. Choose **3 seconds**, **5 seconds** or **10 seconds**.
3. Start a region, window, monitor or desktop capture, **Repeat last region**, **Capture region & edit**, **Copy text from region** or **Copy image from region**.

A small pill at the top of the screen counts down. It never appears in the picture. Click it to cancel. The delay stays until you set it back to **None**.

- For a region, you drag the area first and the countdown runs afterwards. With **Screenshot first**, the countdown runs first.
- A window or monitor capture takes the active window, or the monitor under the pointer, when the countdown ends.
- A capture started with a key doesn't wait, unless you turn on **Also delay captures started by a hotkey** in **Settings → Capture → Capture delay**.
- Scrolling captures and recordings never wait. If the screen is locked when the countdown ends, nothing is captured.

## Upload clipboard

1. Copy what you want to upload.
2. Choose **Upload** in the header or **Upload clipboard** in the tray. It has no key until you set one.

put.gd looks for copied files first, then an image, then text. A copied web address uploads as text. To upload files without copying them, see [Upload from your file manager](file-manager.md).

## After a capture

- **Link.** The link is copied to your clipboard. Uploads set to **Keep private** create no link and leave your clipboard alone.
- **Local copy.** The file is also saved on this computer if **Keep a local copy** is on.
- **History.** The capture appears in [History](history.md), which is also where you recover from a failed upload.

## Where captures go

Go to **Settings → Save & share**, or open the **Output** submenu in the tray menu and choose **Change output…**.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-light.avif 1368w, /_site/shots/save-share-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-dark.avif 1368w, /_site/shots/save-share-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-light.webp 1368w, /_site/shots/save-share-light@2x.webp 2736w">
  <img src="/_site/shots/save-share-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-dark.webp 1368w, /_site/shots/save-share-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Save &amp; share settings show demo.put.gd as the destination, Plain link as the format and Keep a local copy turned on.">
</picture>

- **Destination** is where uploads go. **No destination** turns uploads off. To add one, see [Set up a destination](destinations.md).
- **Sharing** decides whether an upload gets a link.
- **Different output for some actions** sends one action somewhere else.
- **Keep a local copy**, under **Local copies**, also saves files to the **Save to** folder: `put.gd` inside your Documents folder to begin with.

[Settings → Save & share](settings.md#save-share) explains every row.

| Destination | Keep a local copy | What happens |
| --- | --- | --- |
| Chosen | Off | Uploads the file |
| Chosen | On | Saves the file on this computer and uploads it |
| None | On | Saves the file on this computer only |
| None | Off | Shows an error and captures nothing |

## Make captures look finished

**Capture style** puts each screenshot on a backdrop with padding, rounded corners and a shadow before it uploads. It starts off. See [Style your screenshots](style.md).
