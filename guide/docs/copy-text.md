# Copy text from the screen

Copy the words out of something you can see but can't select, such as an error in a dialog, a slide or a video frame. QR codes in the area are read too.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-light.avif 975w, /_site/shots/capture-light@2x.avif 1950w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-dark.avif 975w, /_site/shots/capture-dark@2x.avif 1950w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-light.webp 975w, /_site/shots/capture-light@2x.webp 1950w">
  <img src="/_site/shots/capture-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-dark.webp 975w, /_site/shots/capture-dark@2x.webp 1950w" width="975" height="1021" loading="lazy" alt="A rectangular selection around Earth above the Moon, with the size beside the selection.">
</picture>

1. Choose **Copy from region → Copy text from region** in the tray menu, or **Copy text** at the top of the put.gd window. It has no key until you set one in [hotkeys](settings.md#hotkeys).
2. Drag a rectangle over the text. To cancel, press ++esc++.
3. Paste. The text is on your clipboard, and a notification says how much was copied.

Nothing is saved or uploaded. put.gd reads the area on your computer and never logs the text.

## Copy an image instead

**Copy image from region**, in the tray under **Copy from region** or behind the arrow beside **Copy text**, puts a picture of the area on your clipboard with no file and no upload. put.gd doesn't check it for private details, so look at what you paste.

## What you get

The text comes first, then what each QR, Micro QR, Data Matrix or Aztec code holds, one per line. put.gd never opens a link it finds. If it finds nothing, the notification says **No text found** and your clipboard stays as it was.

Recognition can make mistakes with unusual fonts, small type and columns, so check what you paste. After about 16 seconds you get what was read so far. Select a smaller area for the rest.

!!! warning "Your clipboard manager may keep the text"
    put.gd doesn't mark the copy as private. If you use a clipboard manager, clear sensitive text there.

## Recognition engine

put.gd uses the engine you choose everywhere it reads text, including the [check for private details](sensitive-text.md).

Open **Settings → Text & redaction → Text recognition** and choose **Recognition engine**.

- **PaddleOCR (default)** reads English, Simplified Chinese and most Latin-script languages offline. The PP-OCRv6 Tiny model comes with put.gd. If PaddleOCR is unavailable, put.gd uses Tesseract and tells you in Settings.
- **PaddleOCR only** keeps your choice even if the engine cannot start. Check [PaddleOCR problems](troubleshooting.md#paddleocr-problems) for help.
- **Tesseract** supports more scripts and automatic script detection.

If PaddleOCR doesn't cover a selected language, Settings warns you. Copy text skips that language, and the [check for private details](sensitive-text.md) asks before uploading.

**Model** shows the included pack. If you previously downloaded a copy, **Delete downloaded copy** removes only that copy.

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
