# Copy text from the screen

Copy the words out of something you can see but can't select, such as an error in a dialog, a slide or a video frame. QR codes in the area are read too.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-light.avif 975w, /_site/shots/capture-light@2x.avif 1950w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-dark.avif 975w, /_site/shots/capture-dark@2x.avif 1950w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-light.webp 975w, /_site/shots/capture-light@2x.webp 1950w">
  <img src="/_site/shots/capture-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-dark.webp 975w, /_site/shots/capture-dark@2x.webp 1950w" width="975" height="1021" loading="lazy" alt="A region being selected with put.gd. Copy text from region uses the same selector: drag over the text you want.">
</picture>

1. Choose **Copy from region → Copy text from region** in the tray menu, or **Copy text** at the top of the put.gd window. It has no key until you set one in [hotkeys](settings.md#hotkeys).
2. Drag a rectangle over the text. To cancel, press ++esc++.
3. Paste. The text is on your clipboard, and a notification says how much was copied.

Nothing is saved or uploaded. put.gd reads the area on your computer and never logs the text.

## Copy an image instead

**Copy image from region**, in the tray under **Copy from region** or behind the arrow beside **Copy text**, puts a picture of the area on your clipboard with no file and no upload. put.gd doesn't check it for private details, so look at what you paste.

!!! note "In nightly builds for now"
    **Copy image from region** arrives in the next stable release. See [stable or nightly](index.md#stable-or-nightly).

## What you get

The text comes first, then what each QR, Micro QR, Data Matrix or Aztec code holds, one per line. put.gd never opens a link it finds. If it finds nothing, the notification says **No text found** and your clipboard stays as it was.

Recognition can make mistakes with unusual fonts, small type and columns, so check what you paste. After about 16 seconds you get what was read so far. Select a smaller area for the rest.

!!! warning "Your clipboard manager may keep the text"
    put.gd doesn't mark the copy as private. If you use a clipboard manager, clear sensitive text there.

## Recognition engine

!!! note "In nightly builds for now"
    The **Recognition engine** selector and optional PaddleOCR engine arrive in the next stable release (Stable 26.1201 uses Tesseract). See [stable or nightly](index.md#stable-or-nightly).

put.gd uses the engine you choose everywhere it reads text, including the [check for private details](sensitive-text.md).

- **Tesseract (built-in)** is the default. It needs no download and reads many languages and scripts.
- **PaddleOCR (higher accuracy)** reads more accurately. It needs a 6 MB model download, and reads English, Simplified Chinese and most languages written in the Latin alphabet.

To switch to PaddleOCR:

1. Open **Settings → Text & redaction → Text recognition**.
2. Set **Recognition engine** to **PaddleOCR (higher accuracy)**. The model starts downloading.
3. Wait until **Model** reads **Ready**.

put.gd never switches engines on its own.

??? note "Advanced: PaddleOCR model and ONNX Runtime"
    - **ONNX Runtime.** PaddleOCR needs the ONNX Runtime library. The Ubuntu 24.04 and Linux Mint 22.3 DEB and the AppImage include it. On Debian 13, Ubuntu 26.04 and Fedora it is a recommended package, and on Arch it is the optional `onnxruntime-cpu`. Without it, Settings names the package to install and **Download model** stays off. Reopen **Settings → Text & redaction** after installing it; you don't need to restart put.gd.
    - **Download model.** The download starts on its own only when you choose PaddleOCR in Settings. If you cancelled it, it failed, or the model files are damaged, click **Download model**. put.gd never downloads in the background, and it checks the files before using them.
    - **Delete model** removes the model from your computer. It also appears when the files are outdated or damaged, so you can clear them and download again. It is refused while a download or text reading is in progress.
    - **Cancel** stops a download in progress. If the model was already installed, check the **Model** line and use **Delete model** to remove it.
    - **Uncovered languages.** If you pick a language PaddleOCR doesn't cover, Settings says so. Copy text skips that language, and the [check for private details](sensitive-text.md) asks you before uploading instead of passing the capture.

## Other languages

With PaddleOCR, its languages come with the model. With Tesseract, English comes with put.gd, and your desktop's language is read too if its data is installed. To add a language to Tesseract:

1. Install your distribution's Tesseract package for it. For German that is `tesseract-ocr-deu` on Ubuntu, Mint and Debian, `tesseract-langpack-deu` on Fedora, or `tesseract-data-deu` on Arch.
2. Open **Settings → Text & redaction → Text recognition**.
3. Choose up to three: **Language**, **Second language** and **Third language**.

### Text in another script

With Tesseract and the languages left on **Automatic**, put.gd can often spot lines in another script, such as Chinese, Russian or Arabic, and reads them again in that language. If that language's data is missing, the notification names it.

??? note "Where language data comes from"
    The AppImage carries the languages for other scripts. The DEB and RPM recommend their packages, so apt and dnf install them unless you turned recommended packages off. You can also put a language's `.traineddata` file in `~/.local/share/putgd/tessdata/`. put.gd never downloads Tesseract language data.

## In the editor

In the [editor](edit.md), choose the **Copy text** tool (++g++).

Drag across words to select them, then use **Copy selection** or **Copy all text** in the side panel. Words under a **Redact** are never read, but **Blur** doesn't hide text from this tool.

## From History

Select an image in [History](history.md) and choose **Copy text**. This reads the copy kept on your computer, so it needs **Keep a local copy** to have been on.

## If it won't run

The button and the tray entry say why. See [Copy text doesn't work](troubleshooting.md#copy-text-doesnt-work).
