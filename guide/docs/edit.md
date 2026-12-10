# Edit before uploading

Hide private details, add marks to an image, and upload only the finished result.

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
- **From the window.** Open the arrow beside **Capture region & edit**, or drop a PNG or JPEG file on the button.
- **From History.** Select an item and choose **Edit…**. This needs **Keep a local copy** to have been on when you captured it.

## Tools

| Tool | Key | What it does |
| --- | --- | --- |
| **Select** | ++v++ | Moves or resizes a mark. ++delete++ removes it |
| **Crop** | ++c++ | Keeps the area you drag. ++enter++ applies it |
| **Arrow** | ++a++ | Draws an arrow |
| **Line** | ++l++ | Draws a straight line |
| **Rectangle** | ++r++ | Draws an outlined box |
| **Ellipse** | ++e++ | Draws an outlined oval |
| **Pen** | ++p++ | Draws freehand |
| **Highlight** | ++h++ | Marks text like a highlighter pen |
| **Text** | ++t++ | Adds one line of text |
| **Step number** | ++n++ | Drops a numbered disc at each click, counting up from 1 |
| **Redact** | ++x++ | Covers an area with solid black and removes those pixels |
| **Blur** | ++b++ | Blurs or pixelates an area |
| **Style** | ++s++ | Puts the image on a backdrop. See [Style your screenshots](style.md) |
| **Copy text** | ++g++ | Reads the text in the image. See [Copy text from the screen](copy-text.md#in-the-editor) |

Hold ++shift++ to keep a line level or at 45°, or to draw a square or a circle. ++ctrl+z++ undoes, and ++ctrl+1++ zooms to 100% so you can check the edges of a redaction. **Keyboard help** in the side panel lists more keys.

??? note "Highlight, Step number and drawing over marks"
    - **Highlight** snaps to lines of text: click a word, double-click a whole line, or drag along one. Hold ++shift++ and click to add a word, or hold ++alt++ to draw a free box.
    - For **Step number**, change **Next number** in the side panel to start somewhere else. Deleting a step leaves the other numbers as they are.
    - Any drawing tool can drag an existing mark. To draw a new mark on top of one, hold ++ctrl++.

!!! warning "Blur and Pixelate are not private"
    They can leave enough detail to guess the text. Use **Redact** for passwords, tokens, names and anything else private.

## Quick redact

**Quick redact**, a menu in the **Redact** tool's side panel, finds private text and covers it with ordinary Redact marks. It looks for **Email addresses**, **Phone numbers**, **IP addresses**, **Card numbers**, **Keys and tokens**, **My username and name** and [**My redaction list**](sensitive-text.md#your-own-words-and-patterns), or **All of these**.

Adjust a suggestion with **Select** (++v++), or undo the whole run with one ++ctrl+z++. Quick redact reads text with the languages and [recognition engine](copy-text.md#recognition-engine) set in [**Settings → Text & redaction**](settings.md#text-redaction).

!!! note "In nightly builds for now"
    Choosing **PaddleOCR (higher accuracy)** as the [recognition engine](copy-text.md#recognition-engine) for Quick redact and the editor's **Copy text** tool arrives in the next stable release. See [stable or nightly](index.md#stable-or-nightly).

!!! warning "Quick redact only suggests"
    Recognition can miss text. Check the image yourself before you upload.

To have every capture checked before it uploads, see [Check for private details before uploading](sensitive-text.md).

## Finish your edit

- **Upload** (++ctrl+enter++) sends only the edited image. Your link and [History](history.md) entry work as for any [capture](capture.md). ++enter++ alone never uploads.
- **Save a copy…** (++ctrl+s++) writes the edited PNG to a file.
- **Copy image** (++ctrl+shift+c++) puts the edited image on your clipboard. It uploads nothing.
- **Cancel** closes the editor. After changes it reads **Discard…** and asks first.

If the edited image is too large for the destination (nightly), **Upload** sends nothing and the notice offers a saved destination that takes it. An edit interrupted by quitting put.gd never uploads by itself.

To edit a page longer than your screen, see [Capture a scrolling page](scrolling.md#edit-it-first).

## Limits

Images above 24 megapixels are refused. The finished image is always a PNG.
