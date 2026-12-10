# Copy text from the screen

Copy the words out of something you can see but can't select, such as an error in a dialog, a terminal in a screenshot, a slide or a video frame. QR codes in the area are read too.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-light.avif 975w, /_site/shots/capture-light@2x.avif 1950w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-dark.avif 975w, /_site/shots/capture-dark@2x.avif 1950w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-light.webp 975w, /_site/shots/capture-light@2x.webp 1950w">
  <img src="/_site/shots/capture-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-dark.webp 975w, /_site/shots/capture-dark@2x.webp 1950w" width="975" height="1021" loading="lazy" alt="A region being selected with put.gd. Copy text from region uses the same selector: drag over the text you want.">
</picture>

1. Choose **Copy from region → Copy text from region** in the tray menu, or **Copy text** at the top of the put.gd window. It has no key until you set one in [hotkeys](settings.md#hotkeys).
2. Drag a rectangle over the text. To cancel, press ++esc++.
3. Paste. The text is on your clipboard, and a notification says how much was copied.

Nothing is saved or uploaded. put.gd reads the area on your computer, and the text never goes into its logs or settings. A failed attempt shows in History as **Text recognition failed**, with the reason.

## Copy an image instead

**Copy image from region** puts a picture of the area on your clipboard, to paste into a chat, an issue or a document, without leaving a file or an upload behind. Choose it in the tray under **Copy from region**, from the arrow beside **Copy text** in the put.gd window, or give it a key in [hotkeys](settings.md#hotkeys). Drag a rectangle; ++esc++ cancels.

The picture is a PNG of the pixels only. put.gd saves no file, uploads nothing and adds nothing to History, so it works even with no destination. Because nothing is shared, put.gd doesn't check it for private details. Look at what you paste.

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

Recognition can make mistakes, especially with unusual fonts, small type and columns side by side, so check what you paste. Text too faint or too small for a person to read is left out. Emoji are copied as emoji.

A paragraph takes about half a second. If put.gd can't read everything in about 16 seconds, you get what it read so far and the notification says the text was cut. Select a smaller area to read the rest.

!!! warning "Your clipboard manager may keep the text"
    put.gd doesn't mark the copy as private. If you use a clipboard manager, clear sensitive text there.

## Recognition engine

!!! note "In nightly builds for now"
    The **Recognition engine** selector and optional PaddleOCR engine arrive in the next stable release (Stable 26.1201 uses Tesseract). See [stable or nightly](index.md#stable-or-nightly).

put.gd has two engines for reading text. The one you choose is used everywhere put.gd reads text: here, in the editor, in [History](history.md) and in the [check for private details](sensitive-text.md).

- **Tesseract (built-in)** is the default. It needs no download and reads many languages and scripts.
- **PaddleOCR (higher accuracy)** reads more accurately, on your computer's processor. It needs a 6 MB model download.

To switch to PaddleOCR:

1. Open **Settings → Text & redaction → Text recognition**.
2. Set **Recognition engine** to **PaddleOCR (higher accuracy)**. The model starts downloading.
3. Wait until **Model** reads **Ready**.

PaddleOCR reads English, Simplified Chinese and most languages written in the Latin alphabet. For other scripts, switch back to **Tesseract (built-in)**. put.gd never switches engines on its own.

??? note "Advanced: PaddleOCR model and ONNX Runtime"
    - **ONNX Runtime.** PaddleOCR needs the ONNX Runtime library. The Ubuntu 24.04 and Linux Mint 22.3 DEB and the AppImage include it. On Debian 13, Ubuntu 26.04 and Fedora it is a recommended package, and on Arch it is the optional `onnxruntime-cpu`. Without it, Settings names the package to install and **Download model** stays off. Reopen **Settings → Text & redaction** after installing it; you don't need to restart put.gd.
    - **Download model.** The download starts on its own only when you choose PaddleOCR in Settings. If you cancelled it, it failed, or the model files are damaged, click **Download model**. put.gd never downloads in the background, and it checks the files before using them.
    - **Delete model** removes the model from your computer. It also appears when the files are outdated or damaged, so you can clear them and download again. It is refused while a download or text reading is in progress.
    - **Cancel** stops a download in progress. If the model was already installed, check the **Model** line and use **Delete model** to remove it.
    - **Uncovered languages.** If you pick a language PaddleOCR doesn't cover, Settings says so. Copy text skips that language, and the [check for private details](sensitive-text.md) asks you before uploading instead of passing the capture.

## Other languages

With **PaddleOCR (higher accuracy)**, the languages it covers come with the model, and you choose them in **Settings → Text & redaction → Text recognition**.

With **Tesseract (built-in)**, English comes with put.gd, and put.gd also reads your desktop's language if its data is installed. To add a language:

1. Install your distribution's Tesseract package for it. For German that is `tesseract-ocr-deu` on Ubuntu, Mint and Debian, `tesseract-langpack-deu` on Fedora, or `tesseract-data-deu` on Arch.
2. Open **Settings → Text & redaction → Text recognition**.
3. Choose up to three: **Language**, **Second language** and **Third language**.

You can also put a language's `.traineddata` file in `~/.local/share/putgd/tessdata/`. put.gd never downloads Tesseract language data.

### Text in another script

With **Tesseract (built-in)** and the languages left on **Automatic**, put.gd can often tell when lines are in another script, such as Chinese, Japanese, Korean, Russian, Arabic, Hebrew, Hindi, Thai or Greek, and reads them again in that language. A page with only a little such text may be read as before.

The AppImage carries those languages. The DEB and RPM recommend their packages, so apt and dnf install them unless you turned recommended packages off. If a language is missing, the notification names it, for example "(Chinese data is missing)".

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

The button and the tray entry say why. The usual reasons are missing English data for Tesseract, missing ONNX Runtime or model for PaddleOCR, or an old kernel. See [troubleshooting](troubleshooting.md#copy-text-doesnt-work).
