# Copy text from the screen

Copy the words out of something you can see but can't select, such as an error in a dialog, a terminal in a screenshot, a slide or a video frame. QR codes in the area are read too.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-light.avif 975w, /_site/shots/capture-light@2x.avif 1950w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-dark.avif 975w, /_site/shots/capture-dark@2x.avif 1950w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-light.webp 975w, /_site/shots/capture-light@2x.webp 1950w">
  <img src="/_site/shots/capture-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-dark.webp 975w, /_site/shots/capture-dark@2x.webp 1950w" width="975" height="1021" loading="lazy" alt="A region being selected with put.gd. Copy text from region uses the same selector: drag over the text you want.">
</picture>

1. Choose **Copy text from region** in the tray menu, or **Copy text** at the top of the put.gd window. It has no key until you set one in [hotkeys](settings.md#hotkeys).
2. Drag a rectangle over the text. To cancel, press ++esc++.
3. Paste. The text is on your clipboard, and a notification says how much was copied.

Nothing is saved or uploaded, and nothing is added to History. put.gd reads the area on your computer, and the text never goes into its logs or settings.

## Copy an image instead

**Copy image from region** puts a picture of the area on your clipboard, to paste into a chat, an issue or a document, without leaving a file or an upload behind. Choose it in the tray under **Copy from region**, from the arrow beside **Copy text** in the put.gd window, or give it a key in [hotkeys](settings.md#hotkeys). Drag a rectangle; ++esc++ cancels.

The picture is a PNG of the pixels only. put.gd saves no file, uploads nothing and adds nothing to History, so it works even with no destination. Because nothing is shared, put.gd doesn't check it for private details, so look at what you paste.

!!! note "In nightly builds for now"
    **Copy image from region** arrives in the next stable release. See [stable or nightly](index.md#stable-or-nightly).

## What you get

| put.gd found | On your clipboard | The notification says |
| --- | --- | --- |
| Text | The text | **Copied 214 characters** |
| Text and QR codes | The text, then what each code holds on a line of its own | **Copied 214 characters and 1 code** |
| Only codes | What the codes hold, one per line | **Copied 1 code** |
| Nothing | No change | **No text found** |

put.gd reads QR, Micro QR, Data Matrix and Aztec codes. It never opens a link it finds here.

Check what you paste, because recognition can make mistakes, especially with unusual fonts, small type and columns side by side. Text too faint or too small for a person to read is left out. Emoji are copied as emoji.

!!! warning "Your clipboard manager may keep the text"
    put.gd doesn't mark the copy as private. If you use a clipboard manager, clear sensitive text there.

## Recognition engine

!!! note "In nightly builds for now"
    The **Recognition engine** selector and optional PaddleOCR engine arrive in the next stable release (Stable 26.1201 uses Tesseract). See [stable or nightly](index.md#stable-or-nightly).

In **Settings → Text & redaction → Text recognition**, **Recognition engine** chooses the engine used across **Copy text from region**, the editor's **Copy text** and **Quick redact** tools, the pre-upload [check for private details](sensitive-text.md), and **Copy text** in [History](history.md). QR codes and emoji work the same with either engine.

- **Tesseract (built-in)** is the default. It works out of the box, supports multiple languages and automatic script detection, and needs no download.
- **PaddleOCR (higher accuracy)** uses the optional **PP-OCRv6 Tiny** model on your CPU inside the same confined `putgd-ocr` helper (no GPU access and no network access while reading text).

When you choose **PaddleOCR (higher accuracy)**, a **Model** row appears below it. If you haven't downloaded the pack yet, it reads **Not downloaded (PP-OCRv6 Tiny, 6.02 MB)**; if the files are already on disk while ONNX Runtime is missing, it reads **Downloaded (PP-OCRv6 Tiny, 6.02 MB), waiting for ONNX Runtime**; if an earlier validated put.gd-managed **PP-OCRv5 Mobile English** install is present (passing folder safety checks with its `.putgd-pack-owner` marker), it reads **Update available (PP-OCRv6 Tiny, 6.02 MB)**:

- **Download model** explicitly downloads the Apache-2.0 **PP-OCRv6 Tiny** pack (6.02 MB / 6,310,176 bytes) from pinned, commit-immutable upstream URLs to `~/.local/share/putgd/models/paddleocr/` (or `$XDG_DATA_HOME/putgd/models/paddleocr/` when `XDG_DATA_HOME` is an absolute path) and verifies every file's exact size and SHA-256 digest before installing it. If an earlier validated put.gd-managed **PP-OCRv5 Mobile English** pack is installed and passes folder safety checks (with no unexpected files), **Download model** atomically replaces it; if the filesystem doesn't support atomic replacement, put.gd preserves the old pack and you should click **Delete model**, then **Download model**. put.gd never downloads the model automatically in the background. When ready, the status line reads **Ready (PP-OCRv6 Tiny, 6.02 MB)** based on local file checks; put.gd verifies the files' SHA-256 integrity again when reading text.
- **Cancel** stops an in-progress download and removes its temporary files. If the files have already been installed (including during final checksum verification), **Cancel** can't undo the installation; check the status line afterwards and choose **Delete model** if you want to remove it.
- **Delete model** removes the downloaded model files from this computer. It also appears beside **Download model** for an outdated put.gd pack (**Update available (PP-OCRv6 Tiny, 6.02 MB)**) and for recoverable incomplete or damaged installations (**Model files are incomplete or damaged (6.02 MB)**) so you can clear them first, but not when the folder fails safety checks (**Model folder failed safety checks**), which put.gd refuses to delete automatically. Deletion is refused while a download, text recognition, the editor, or a sensitive-text check is active; cancel or finish that work first and try again.
- **ONNX Runtime.** PaddleOCR needs a CPU-compatible ONNX Runtime library (`libonnxruntime`). The Ubuntu 24.04 / Linux Mint 22.3 DEB and the AppImage bundle it automatically; Debian 13 (`libonnxruntime1.21`), Ubuntu 26.04 (`libonnxruntime1.23`) and Fedora 44/45 (`onnxruntime`) recommend it, and Arch lists `onnxruntime-cpu` as an optional dependency. If it isn't installed, Settings disables **Download model** and shows an installation hint; once installed, reopening **Settings → Text & redaction** detects it without restarting put.gd.
- **Language coverage.** **PP-OCRv6 Tiny** covers 34 languages — English (`eng`), Simplified Chinese (`chi_sim`), and 32 Latin-script languages whose alphabets are in its dictionary — and automatic script detection is off while PaddleOCR is selected. When **PaddleOCR (higher accuracy)** is selected, the language dropdowns in **Settings → Text & redaction → Text recognition** list those 34 covered languages directly without needing Tesseract language packages. Left on **Automatic**, **Language** uses your desktop language followed by English when your desktop locale is covered (for example **Automatic: German (deu), then English (eng)**, or **Automatic: English (eng)** on an English or uncovered locale). If you choose an uncovered language (such as Cyrillic, Arabic, Hebrew, Japanese, Korean, Greek, Indic and non-Latin Southeast Asian scripts, or Traditional Chinese — shown as **(not covered)** if saved from Tesseract) or leave **Language** on **Automatic** on an uncovered desktop locale, Settings shows a note explaining that those languages aren't covered; **Copy text** and the editor skip uncovered languages (or fail if no covered language is included), and **Check captures for sensitive text before uploading** pauses and asks instead of silently passing as clean.
- **No automatic fallback.** If PaddleOCR can't run (because ONNX Runtime is missing, the model isn't downloaded or is outdated, incomplete, damaged or unsafe, or a selected language isn't supported), put.gd reports the problem instead of silently switching to Tesseract. Switch **Recognition engine** back to **Tesseract (built-in)** yourself to use Tesseract, uncovered scripts, or automatic script detection.

## How long it takes

With **Tesseract (built-in)** (the engine in Stable 26.1201 and the default in nightly), reading takes about half a second for a paragraph, several seconds for an area packed with text, and longer for a whole 4K screen. With **PaddleOCR (higher accuracy)** (nightly), reading runs a tiled neural pipeline on your CPU, so timing depends on image resolution and detected text boxes rather than character count. If put.gd can't read it all in about 16 seconds, you get what it read so far, and the notification says the text was cut. Select a smaller area to read the rest.

## Other languages

With **PaddleOCR (higher accuracy)** selected in nightly builds, the downloaded **PP-OCRv6 Tiny** pack includes its own dictionary for all 34 covered languages (English, Simplified Chinese `chi_sim`, and covered Latin-script languages) — no separate Tesseract `.traineddata` files are needed, and **Settings → Text & redaction → Text recognition** lists those covered languages directly.

With **Tesseract (built-in)** (the engine in Stable 26.1201 and the default in nightly), English comes with put.gd, and put.gd also reads your desktop's language by default, if its data is installed.

1. Install your distribution's Tesseract package for the language. For German that is `tesseract-ocr-deu` on Ubuntu, Mint and Debian, `tesseract-langpack-deu` on Fedora, or `tesseract-data-deu` on Arch.
2. Open **Settings → Text & redaction → Text recognition**.
3. Choose up to three: **Language**, **Second language** and **Third language**.

You can also put a language's `.traineddata` file in `~/.local/share/putgd/tessdata/`. put.gd never downloads Tesseract language data.

### Text in another script

With **Tesseract (built-in)** and the languages left on **Automatic**, put.gd can often tell when lines are in another script, such as Chinese, Japanese, Korean, Russian, Arabic, Hebrew, Hindi, Thai or Greek, and reads them again in that language. It doesn't always manage: a page with only a little such text, or one whose script it can't tell, is read as before.

The AppImage carries those languages. The DEB and RPM recommend their packages, so apt and dnf install them unless you turned recommended packages off. If the language is missing, the notification of the copied text names it, for example "(Chinese data is missing)".

If you often read pages in another language, choose it in **Settings**. It is then used from the start, and the automatic check is off.

## In the editor

In the [editor](edit.md), choose the **Copy text** tool (++g++), the last one.

- Drag from one word to another to select them. Double-click takes a line, and ++ctrl+a++ takes everything.
- **Copy selection** and **Copy all text** are in the side panel, with each QR code and its own **Copy**.
- A link in a code is shown in full, so you can check it before you click **Open link**.
- Words under a **Redact** are never read. **Blur** doesn't hide text from this tool.

## From History

Select an image in [History](history.md) and choose **Copy text**. This reads the copy kept on your computer, so it needs **Keep a local copy** to have been on. put.gd never downloads an upload to read it.

## If it won't run

The button and the tray entry say why. The usual reasons are missing English data (for Tesseract), missing ONNX Runtime or a model that isn't downloaded or updated yet (for PaddleOCR in nightly builds), or an old kernel. See [troubleshooting](troubleshooting.md#copy-text-doesnt-work).
