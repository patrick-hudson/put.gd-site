# Check for private details before uploading

Have put.gd read each capture before it uploads, and warn you or cover it when it shows a card number, a key, your name or other private text.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 672px" srcset="/_site/shots/sensitive-light.avif 672w, /_site/shots/sensitive-light@2x.avif 1344w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 672px" srcset="/_site/shots/sensitive-dark.avif 672w, /_site/shots/sensitive-dark@2x.avif 1344w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 672px" srcset="/_site/shots/sensitive-light.webp 672w, /_site/shots/sensitive-light@2x.webp 1344w">
  <img src="/_site/shots/sensitive-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 672px" srcset="/_site/shots/sensitive-dark.webp 672w, /_site/shots/sensitive-dark@2x.webp 1344w" width="672" height="390" loading="lazy" alt="The Sensitive text found panel: the capture shows a card number and 2 keys or tokens, with a preview that covers them, and the buttons Cancel, Open in editor, Upload anyway and Redact and upload.">
</picture>

1. Open **Settings → Text & redaction**.
2. Turn on **Check captures for sensitive text before uploading**. It is off until you do. The kinds below it show once it is on.
3. For each kind of text, choose **Off**, **Warn** or **Redact automatically**.

**Card numbers**, **Keys and tokens** and **My redaction list** start on **Warn**. **Email addresses**, **Phone numbers**, **IP addresses** and **My username and name** start **Off**, because many screenshots show some of those. **Apply to all kinds** sets them all at once.

!!! warning "It only covers what it detects"
    Recognition can miss very small, faint or low-contrast text, and a number split across two lines. A capture that uploads without a prompt can still show something private. Look before you share.

## When it finds something

If only kinds set to **Redact automatically** turn up, put.gd covers them and uploads without asking.

For a kind set to **Warn**, nothing uploads yet. A small panel says what it found, with a preview that shows the suggested covers. It never shows the text itself.

- **Redact and upload** (++enter++) covers what the preview shows and uploads.
- **Open in editor** opens the [editor](edit.md) with the covers in place. Check them, then click **Upload**.
- **Upload anyway** uploads without covering the **Warn** kinds. What was covered automatically stays covered.
- **Cancel** (++esc++) uploads nothing. With **Keep a local copy** on, the capture is saved on this computer as taken.

The panel has no title bar: drag it by its body. If another window hides it, click **Show** on put.gd's notification, where your desktop's notifications have buttons.

If put.gd couldn't finish checking — for example if recognition failed or timed out, a chosen language has no data installed, or (in nightly builds) **PaddleOCR (higher accuracy)** is selected without ONNX Runtime, a valid downloaded **PP-OCRv6 Tiny** model, or coverage for a selected language, or for your desktop language when **Language** is set to **Automatic** — it asks you anyway with the title **Couldn't finish checking this capture** and the reason. It never uploads a capture it couldn't check without asking.

!!! note "In nightly builds for now"
    Choosing **PaddleOCR (higher accuracy)** as the [recognition engine](copy-text.md#recognition-engine) for the pre-upload check arrives in the next stable release (Stable 26.1201 uses Tesseract). See [stable or nightly](index.md#stable-or-nightly).

## Report a false alarm

If the panel flagged something that isn't sensitive, select **Not sensitive** on its "Check the image before uploading" line. put.gd saves a false-alarm report for diagnostics and says "Report saved for diagnostics." Nothing uploads or changes: the panel stays open, and you still choose what happens to the capture. **Not sensitive** is also beside **Quick redact** in the editor that **Open in editor** opens.

The report stays on this computer, in put.gd's state folder next to its logs (normally `~/.local/state/putgd/false-alarms/`). It holds the capture as it was checked, the capture with the suggested covers, the text put.gd read and which rule matched. It leaves out your destination settings, saved keys and the words on your redaction list. The pictures and text aren't redacted, though: whatever was on your screen is in the report as it was. Reports are removed after 14 days, or sooner when they pass 50 MB, like the logs, and **Clear logs…** in [Settings → Advanced](settings.md#advanced) deletes them. A [diagnostics package](troubleshooting.md#get-help) you create includes them.

A page in a script put.gd isn't reading, such as Chinese, Russian or Hebrew on an English system, can come back as random-looking letters that the check mistakes for a key. Choosing that language in **Settings → Text & redaction → Text recognition** — directly from PaddleOCR's covered list for Simplified Chinese in nightly builds, or after installing its data with **Tesseract (built-in)** (the only engine in Stable 26.1201, and needed for scripts outside PaddleOCR's coverage such as Russian or Hebrew) — can help (see [other languages](copy-text.md#other-languages)). A row of menu words run together, such as a news site's trending links, can also be taken for a key now and then. Choose **Upload anyway** when nothing in the capture is secret. IP address checks skip `127.0.0.1` and `0.0.0.0`.

After an upload it covered, the notification says what, such as "Covered 1 card number." With **Keep a local copy** on, both the covered image and the original, with `-original` in its name, stay on this computer.

## What is checked

Region, window, monitor, desktop and [scrolling](scrolling.md) captures, images uploaded from the clipboard, and PNG and JPEG files you upload [from your file manager](file-manager.md).

Not checked: **Capture region & edit**, recordings, other kinds of file, and retries of an earlier upload. A capture that only saves on this computer isn't read either.

The check uses the languages chosen in **Settings → Text & redaction → Text recognition** (and, in nightly builds, the chosen [recognition engine](copy-text.md#recognition-engine)). With **Tesseract (built-in)** (the engine in Stable 26.1201 and the default in nightly), it takes about a quarter to half a second for a region on our test machines, and longer for a screen full of small text.

## Your own words and patterns

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/text-settings-light.avif 1368w, /_site/shots/text-settings-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/text-settings-dark.avif 1368w, /_site/shots/text-settings-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/text-settings-light.webp 1368w, /_site/shots/text-settings-light@2x.webp 2736w">
  <img src="/_site/shots/text-settings-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/text-settings-dark.webp 1368w, /_site/shots/text-settings-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → Text &amp; redaction: Text recognition with its three languages, then My redaction list with Words and phrases and Regular expressions. The Sensitive text check is below these.">
</picture>

**My redaction list** covers words you choose, such as a host name, a client or a project name. Add them in **Settings → Text & redaction → My redaction list**:

- **Words and phrases** takes one word or phrase per line. Case and accents don't matter, and `Project Aurora` also covers `project-aurora`.
- **Regular expressions** takes one pattern per line, such as `\bJIRA-\d+\b` for ticket numbers.

The list stays on this computer. It is never uploaded or written to put.gd's logs.

**My username and name** covers your login name and the real name on your account, as a terminal prompt or a home folder path shows them.
