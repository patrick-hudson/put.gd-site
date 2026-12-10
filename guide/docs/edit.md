# Edit before uploading

By the end of this page you will have hidden private details, added marks to an image and uploaded only the finished result.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/edit-light.avif 1609w, /_site/shots/edit-light@2x.avif 3218w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/edit-dark.avif 1609w, /_site/shots/edit-dark@2x.avif 3218w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/edit-light.webp 1609w, /_site/shots/edit-light@2x.webp 3218w">
  <img src="/_site/shots/edit-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/edit-dark.webp 1609w, /_site/shots/edit-dark@2x.webp 3218w" width="1609" height="1020" loading="lazy" alt="The image editor with the Step number tool chosen: numbered steps, a box, a highlight, an arrow, a text label and a redaction on a photo.">
</picture>

1. Choose **Capture region & edit** at the top of the put.gd window or in the tray menu. It has no key until you set one in [hotkeys](settings.md#hotkeys).
2. Drag across the area you want to edit. To cancel, press ++esc++.
3. Make your changes in the editor.
4. Choose **Upload**, or press ++ctrl+enter++.

## Edit an image you already have

- **From the tray.** Choose **Edit image**, then **Edit clipboard image** or **Edit an image file…**.
- **From the window.** Open the arrow beside **Capture region & edit**, or right-click the button, for the same two choices. You can also drop a PNG or JPEG file on the button.
- **From History.** Select an item and choose **Edit…**, or open its **⋯** menu and choose **Edit image…**. This needs **Keep a local copy** to have been on when you captured it. The result is a new item, and the original stays as it was.

## Tools

| Tool | Key | What it does |
| --- | --- | --- |
| **Select** | ++v++ | Moves or resizes a mark. ++delete++ removes it |
| **Crop** | ++c++ | Keeps the area you drag. Choose **Apply crop** or press ++enter++; ++esc++ cancels |
| **Arrow** | ++a++ | Draws an arrow |
| **Line** | ++l++ | Draws a straight line |
| **Rectangle** | ++r++ | Draws an outlined box |
| **Ellipse** | ++e++ | Draws an outlined oval |
| **Pen** | ++p++ | Draws freehand |
| **Highlight** | ++h++ | Marks text like a highlighter pen. The text stays readable on light and dark pages |
| **Text** | ++t++ | Adds one line of text |
| **Step number** | ++n++ | Drops a numbered disc at each click, counting up from 1 |
| **Redact** | ++x++ | Covers an area with solid black and removes those pixels from the image |
| **Blur** | ++b++ | Blurs an area, with a slider for strength. **Pixelate** draws square blocks instead |
| **Style** | ++s++ | Puts the image on a backdrop. See [Style your screenshots](style.md) |
| **Copy text** | ++g++ | Reads the text in the image so you can copy it. See [Copy text from the screen](copy-text.md#in-the-editor) |

Hold ++shift++ to keep a line or arrow level, upright or at 45°, and to draw a square or a circle.

**Highlight** snaps to lines of text: click a word, double-click a whole line, or drag along one. Hold ++shift++ and click to add a word, or hold ++alt++ to draw a free box.

For **Step number**, change **Next number** in the side panel to start somewhere else. Deleting a step leaves the other numbers as they are.

You can also drag a mark with any drawing tool. To draw a new mark on top of one, hold ++ctrl++. **Keyboard help** in the side panel lists more keys.

!!! warning "Blur and Pixelate are not private"
    They only change how the image looks, and can leave enough detail to guess the text.
    Use **Redact** for passwords, tokens, names and anything else private. Redact changes only
    this edited image, so your original file and any earlier uploads stay as they were.

## Quick redact

**Quick redact**, a menu in the **Redact** tool's side panel, finds private text for you and covers it with ordinary Redact marks:

- **Email addresses**, **Phone numbers**, **IP addresses** and **Card numbers**.
- **Keys and tokens**: keys from about 25 services, passwords in connection addresses and in commands such as `mysql -p…`, a password shown beside its label in a form or a password manager, Wi-Fi passphrases, session cookies, webhook addresses and the values of settings named like secrets. Hover over it to see the list.
- **My username and name**: your login name and real name, as a terminal prompt or a home folder path shows them.
- **My redaction list**: the words and patterns you keep in [**Settings → Text & redaction → My redaction list**](sensitive-text.md#your-own-words-and-patterns).
- **All of these**, and **Remove suggestions**, which takes away every suggestion still there and leaves marks you drew.

The result says how many it added, such as "Added 3 suggested redactions". Move, resize or delete a suggestion with **Select** (++v++). One ++ctrl+z++ undoes the whole run. Quick redact and the editor's **Copy text** tool use the languages chosen in **Settings → Text & redaction → Text recognition** (and, in nightly builds, the chosen [recognition engine](copy-text.md#recognition-engine)).

!!! note "In nightly builds for now"
    Choosing **PaddleOCR (higher accuracy)** as the [recognition engine](copy-text.md#recognition-engine) for Quick redact and the editor's **Copy text** tool arrives in the next stable release. See [stable or nightly](index.md#stable-or-nightly).

!!! warning "Quick redact only suggests"
    Recognition can miss text, and a page with no matches can still hold some. Check the image yourself before you upload.

To have every capture checked before it uploads, see [Check for private details before uploading](sensitive-text.md).

## Undo and zoom

To undo, press ++ctrl+z++. To redo, press ++ctrl+shift+z++ or ++ctrl+y++.

To zoom, press ++ctrl+1++ for 100%, which is the best way to check the edges of a redaction. Press ++ctrl+0++ to fit the window, or hold ++ctrl++ and scroll.

## Finish your edit

- **Upload** (++ctrl+enter++) sends only the edited image to the destination shown at the bottom of the window. Your link, local copy and [History](history.md) entry work as they do for any [capture](capture.md). Pressing ++enter++ alone never uploads.
- **Save a copy…** (++ctrl+s++) writes the same edited PNG to a file you choose.
- **Copy image** (++ctrl+shift+c++) puts the same edited image on your clipboard to paste somewhere else. It uploads nothing and adds nothing to History.
- **Cancel** closes the editor. Once you have made changes, the button reads **Discard…** and asks you first. Nothing is uploaded, and copies you already saved stay.

If you quit put.gd during an edit, History lists the edit as interrupted. It never uploads by itself.

**Too large for the destination** (nightly). When the edited PNG is over the destination's size limit, **Upload** sends nothing and you keep editing. The notice gives the image's size and the limit, and offers **Upload to … instead** for a saved destination that takes it, beside **Keep editing** and **Save a copy…**. The **Upload to** list beside **Upload** shows the destinations that would take it; choosing one there only changes where **Upload** goes.

To edit a page longer than your screen, see [Capture a scrolling page](scrolling.md#edit-it-first).

## Limits

- Images above 24 megapixels are refused.
- The finished image is always a PNG.
