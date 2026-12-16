# put.gd user guide source

This folder is the source of <https://app.put.gd/userguide>. `tools/userguide.py` builds it with
[Zensical](https://zensical.org/) into `public/userguide/` (not committed); the deploy publishes
that folder. Pages are Markdown in `docs/`, the order is `nav` in `zensical.toml`.

```bash
python3 -m pip install -r tools/requirements-guide.txt
python3 tools/userguide.py            # build into public/userguide/
python3 -m http.server 4411 --directory public   # then open /userguide/
```

## Who it is for and how it reads

The reader has just installed put.gd and wants to get something done. Write to them directly,
in the present tense, with plain words. Every page answers "how do I ..." and shows the screen.

- **Page shape.** An `#` title that names the task. One or two sentences saying what the reader
  will have done by the end. A picture. Numbered steps. Then short `##` sections for the details.
  150 to 600 words for most pages; step-by-step destination configuration walkthroughs
  (`destinations-*.md`) may be longer as needed for complete provider console steps, field
  mappings and copy-paste policies or examples.
- **Steps.** One action per step. Bold UI labels exactly as the app shows them, with arrows for
  paths: **Settings → Capture**. Keys as `++ctrl+shift+4++`. Put a result sentence after a step
  only when the reader needs to know what to expect.
- **Words to avoid.** No internal error codes, internal JSON configuration paths, put.gd CLI commands
  or MCP outside the Command line and Troubleshooting pages (external setup commands such as
  `ssh-keygen` and user-facing custom-uploader response templates such as `{json:url}` are fine in
  destination walkthroughs). No issue numbers. No "resident", "helper process", "receipt",
  "artifact", "publication", "acceptance", "witness", "adapter". Say the app, the tray, the link,
  the upload, the file.
- **Truth.** Check labels, shortcuts and defaults against the desktop tag recorded in
  `public/_site/shots/shots.json`. Check any later changes against the desktop's
  `nightly` branch before documenting them.
- **Stable and nightly.** These pictures and instructions describe 26.1216.8709.
  Identify any features available only in nightly builds on their own pages.
- **The app's internal design codename must never appear.** It is the word in the `SITE_CODENAME_GUARD`
  repository variable; the deploy refuses any file that names it, this folder included.
- **Formatting available:** `!!! note "Title"`, `!!! warning "Title"`, `!!! tip`, collapsible
  `??? note`, tabs `=== "Ubuntu and Mint"`, tables, `++key++`, fenced code.
- **Links** between pages are relative Markdown links to the `.md` file: `[Capture](capture.md)`,
  `[Hotkeys](settings.md#hotkeys)`. Link only to pages that exist in `zensical.toml`.

## Pictures

Every page starts with a picture when one fits. All pictures are real windows from the 26.1216.8709
release draft, captured with `tools/shots/` in a Fedora 44 GNOME 50 Wayland guest and published under
`/_site/shots/` in dark and light. Paste the block as is; change only the `alt` if a more specific
description fits the page. They follow the reader's colour scheme. There are no pictures of KDE
Plasma, Cinnamon, Budgie or Hyprland: the lab captures only on GNOME, and the guide says so where
it matters.

After a capture run, `python3 tools/guide_pictures.py` rewrites every block here and in `docs/`
from `public/_site/shots/shots.json`, keeping each block's `alt`, so a shot whose size changed
needs no hand edit. `tools/test_userguide.py` fails while a block is out of date.

**desktop** — History on Fedora 44 GNOME with Images selected and the Earth capture ready to share.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/desktop-light.avif 1920w, /_site/shots/desktop-light@2x.avif 3840w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/desktop-dark.avif 1920w, /_site/shots/desktop-dark@2x.avif 3840w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/desktop-light.webp 1920w, /_site/shots/desktop-light@2x.webp 3840w">
  <img src="/_site/shots/desktop-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/desktop-dark.webp 1920w, /_site/shots/desktop-dark@2x.webp 3840w" width="1920" height="1080" loading="lazy" alt="History on Fedora 44 GNOME with Images selected and the Earth capture ready to share.">
</picture>
```

**tray** — The put.gd tray menu on GNOME with capture, recording and upload actions.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 270px" srcset="/_site/shots/tray-light.avif 270w, /_site/shots/tray-light@2x.avif 540w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 270px" srcset="/_site/shots/tray-dark.avif 270w, /_site/shots/tray-dark@2x.avif 540w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 270px" srcset="/_site/shots/tray-light.webp 270w, /_site/shots/tray-light@2x.webp 540w">
  <img src="/_site/shots/tray-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 270px" srcset="/_site/shots/tray-dark.webp 270w, /_site/shots/tray-dark@2x.webp 540w" width="270" height="603" loading="lazy" alt="The put.gd tray menu on GNOME with capture, recording and upload actions.">
</picture>
```

**file-manager** — The Files context menu for a selected photo offers Upload with put.gd and Upload encrypted with put.gd.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/file-manager-light.avif 954w, /_site/shots/file-manager-light@2x.avif 1908w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/file-manager-dark.avif 954w, /_site/shots/file-manager-dark@2x.avif 1908w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/file-manager-light.webp 954w, /_site/shots/file-manager-light@2x.webp 1908w">
  <img src="/_site/shots/file-manager-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/file-manager-dark.webp 954w, /_site/shots/file-manager-dark@2x.webp 1908w" width="954" height="734" loading="lazy" alt="The Files context menu for a selected photo offers Upload with put.gd and Upload encrypted with put.gd.">
</picture>
```

**history** — History with recent uploads in a list and a preview of the selected capture on the right.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/history-light.avif 1368w, /_site/shots/history-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/history-dark.avif 1368w, /_site/shots/history-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/history-light.webp 1368w, /_site/shots/history-light@2x.webp 2736w">
  <img src="/_site/shots/history-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/history-dark.webp 1368w, /_site/shots/history-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="History with recent uploads in a list and a preview of the selected capture on the right.">
</picture>
```

**gallery** — Gallery view in History shows the uploaded images and recording as a grid of thumbnails.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gallery-light.avif 1368w, /_site/shots/gallery-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gallery-dark.avif 1368w, /_site/shots/gallery-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gallery-light.webp 1368w, /_site/shots/gallery-light@2x.webp 2736w">
  <img src="/_site/shots/gallery-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gallery-dark.webp 1368w, /_site/shots/gallery-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Gallery view in History shows the uploaded images and recording as a grid of thumbnails.">
</picture>
```

**capture** — A rectangular selection around Earth above the Moon, with the size beside the selection.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-light.avif 975w, /_site/shots/capture-light@2x.avif 1950w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-dark.avif 975w, /_site/shots/capture-dark@2x.avif 1950w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-light.webp 975w, /_site/shots/capture-light@2x.webp 1950w">
  <img src="/_site/shots/capture-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-dark.webp 975w, /_site/shots/capture-dark@2x.webp 1950w" width="975" height="1021" loading="lazy" alt="A rectangular selection around Earth above the Moon, with the size beside the selection.">
</picture>
```

**edit** — The Step number tool is active in the editor. Two numbered markers, a box, an arrow, a label, a highlight and a redaction mark the Apollo 11 plaque.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/edit-light.avif 1609w, /_site/shots/edit-light@2x.avif 3218w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/edit-dark.avif 1609w, /_site/shots/edit-dark@2x.avif 3218w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/edit-light.webp 1609w, /_site/shots/edit-light@2x.webp 3218w">
  <img src="/_site/shots/edit-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/edit-dark.webp 1609w, /_site/shots/edit-dark@2x.webp 3218w" width="1609" height="1020" loading="lazy" alt="The Step number tool is active in the editor. Two numbered markers, a box, an arrow, a label, a highlight and a redaction mark the Apollo 11 plaque.">
</picture>
```

**record-bar** — A selection over a video with the recording bar below it. Both audio inputs are off and Start recording is available.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/record-bar-light.avif 1278w, /_site/shots/record-bar-light@2x.avif 2556w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/record-bar-dark.avif 1278w, /_site/shots/record-bar-dark@2x.avif 2556w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/record-bar-light.webp 1278w, /_site/shots/record-bar-light@2x.webp 2556w">
  <img src="/_site/shots/record-bar-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/record-bar-dark.webp 1278w, /_site/shots/record-bar-dark@2x.webp 2556w" width="1278" height="747" loading="lazy" alt="A selection over a video with the recording bar below it. Both audio inputs are off and Start recording is available.">
</picture>
```

**record** — Review recording with an arrow over the video, trim handles on the timeline and the arrow’s timing controls above the timeline.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/record-light.avif 1488w, /_site/shots/record-light@2x.avif 2976w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/record-dark.avif 1488w, /_site/shots/record-dark@2x.avif 2976w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/record-light.webp 1488w, /_site/shots/record-light@2x.webp 2976w">
  <img src="/_site/shots/record-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/record-dark.webp 1488w, /_site/shots/record-dark@2x.webp 2976w" width="1488" height="948" loading="lazy" alt="Review recording with an arrow over the video, trim handles on the timeline and the arrow’s timing controls above the timeline.">
</picture>
```

**storage** — An S3 destination in put.gd with its bucket, region and link settings.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-light.avif 1368w, /_site/shots/storage-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-dark.avif 1368w, /_site/shots/storage-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-light.webp 1368w, /_site/shots/storage-light@2x.webp 2736w">
  <img src="/_site/shots/storage-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-dark.webp 1368w, /_site/shots/storage-dark@2x.webp 2736w" width="1368" height="814" loading="lazy" alt="An S3 destination in put.gd with its bucket, region and link settings.">
</picture>
```

**proton** — A signed-out Proton Drive destination with Connect Proton Drive, Check account and folder, and the sharing choices.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/proton-light.avif 1368w, /_site/shots/proton-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/proton-dark.avif 1368w, /_site/shots/proton-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/proton-light.webp 1368w, /_site/shots/proton-light@2x.webp 2736w">
  <img src="/_site/shots/proton-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/proton-dark.webp 1368w, /_site/shots/proton-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="A signed-out Proton Drive destination with Connect Proton Drive, Check account and folder, and the sharing choices.">
</picture>
```

**b2** — A Backblaze B2 destination with fields for the bucket, folder and application key.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/b2-light.avif 1368w, /_site/shots/b2-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/b2-dark.avif 1368w, /_site/shots/b2-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/b2-light.webp 1368w, /_site/shots/b2-light@2x.webp 2736w">
  <img src="/_site/shots/b2-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/b2-dark.webp 1368w, /_site/shots/b2-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="A Backblaze B2 destination with fields for the bucket, folder and application key.">
</picture>
```

**custom** — A custom uploader with an HTTP request URL, method and form fields.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/custom-light.avif 1368w, /_site/shots/custom-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/custom-dark.avif 1368w, /_site/shots/custom-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/custom-light.webp 1368w, /_site/shots/custom-light@2x.webp 2736w">
  <img src="/_site/shots/custom-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/custom-dark.webp 1368w, /_site/shots/custom-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="A custom uploader with an HTTP request URL, method and form fields.">
</picture>
```

**r2** — A Cloudflare R2 destination with fields for the account ID, jurisdiction and bucket.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/r2-light.avif 1368w, /_site/shots/r2-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/r2-dark.avif 1368w, /_site/shots/r2-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/r2-light.webp 1368w, /_site/shots/r2-light@2x.webp 2736w">
  <img src="/_site/shots/r2-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/r2-dark.webp 1368w, /_site/shots/r2-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="A Cloudflare R2 destination with fields for the account ID, jurisdiction and bucket.">
</picture>
```

**nextcloud** — A Nextcloud destination with fields for the server address, account and folder.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/nextcloud-light.avif 1368w, /_site/shots/nextcloud-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/nextcloud-dark.avif 1368w, /_site/shots/nextcloud-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/nextcloud-light.webp 1368w, /_site/shots/nextcloud-light@2x.webp 2736w">
  <img src="/_site/shots/nextcloud-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/nextcloud-dark.webp 1368w, /_site/shots/nextcloud-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="A Nextcloud destination with fields for the server address, account and folder.">
</picture>
```

**sftp** — An SFTP destination with connection details and a remote folder.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/sftp-light.avif 1368w, /_site/shots/sftp-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/sftp-dark.avif 1368w, /_site/shots/sftp-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/sftp-light.webp 1368w, /_site/shots/sftp-light@2x.webp 2736w">
  <img src="/_site/shots/sftp-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/sftp-dark.webp 1368w, /_site/shots/sftp-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="An SFTP destination with connection details and a remote folder.">
</picture>
```

**style** — Capture style with the Amber backdrop, medium padding, rounded corners and a soft shadow.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/style-light.avif 1368w, /_site/shots/style-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/style-dark.avif 1368w, /_site/shots/style-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/style-light.webp 1368w, /_site/shots/style-light@2x.webp 2736w">
  <img src="/_site/shots/style-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/style-dark.webp 1368w, /_site/shots/style-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Capture style with the Amber backdrop, medium padding, rounded corners and a soft shadow.">
</picture>
```

**sensitive** — A warning before upload reports a possible card number and two keys.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 696px" srcset="/_site/shots/sensitive-light.avif 696w, /_site/shots/sensitive-light@2x.avif 1392w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 696px" srcset="/_site/shots/sensitive-dark.avif 696w, /_site/shots/sensitive-dark@2x.avif 1392w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 696px" srcset="/_site/shots/sensitive-light.webp 696w, /_site/shots/sensitive-light@2x.webp 1392w">
  <img src="/_site/shots/sensitive-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 696px" srcset="/_site/shots/sensitive-dark.webp 696w, /_site/shots/sensitive-dark@2x.webp 1392w" width="696" height="390" loading="lazy" alt="A warning before upload reports a possible card number and two keys.">
</picture>
```

**error-log** — An empty Error log with the All actions filter, search box and Open problems only option.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/error-log-light.avif 1368w, /_site/shots/error-log-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/error-log-dark.avif 1368w, /_site/shots/error-log-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/error-log-light.webp 1368w, /_site/shots/error-log-light@2x.webp 2736w">
  <img src="/_site/shots/error-log-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/error-log-dark.webp 1368w, /_site/shots/error-log-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="An empty Error log with the All actions filter, search box and Open problems only option.">
</picture>
```

**general** — General settings for launching put.gd and choosing its appearance.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/general-light.avif 1368w, /_site/shots/general-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/general-dark.avif 1368w, /_site/shots/general-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/general-light.webp 1368w, /_site/shots/general-light@2x.webp 2736w">
  <img src="/_site/shots/general-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/general-dark.webp 1368w, /_site/shots/general-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="General settings for launching put.gd and choosing its appearance.">
</picture>
```

**capture-settings** — Capture settings with the main button set to Capture region, Live desktop selection, no delay and high-quality History previews.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-settings-light.avif 1368w, /_site/shots/capture-settings-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-settings-dark.avif 1368w, /_site/shots/capture-settings-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-settings-light.webp 1368w, /_site/shots/capture-settings-light@2x.webp 2736w">
  <img src="/_site/shots/capture-settings-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-settings-dark.webp 1368w, /_site/shots/capture-settings-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Capture settings with the main button set to Capture region, Live desktop selection, no delay and high-quality History previews.">
</picture>
```

**save-share** — Save & share settings show demo.put.gd as the destination, Plain link as the format and Keep a local copy turned on.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-light.avif 1368w, /_site/shots/save-share-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-dark.avif 1368w, /_site/shots/save-share-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-light.webp 1368w, /_site/shots/save-share-light@2x.webp 2736w">
  <img src="/_site/shots/save-share-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-dark.webp 1368w, /_site/shots/save-share-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Save &amp; share settings show demo.put.gd as the destination, Plain link as the format and Keep a local copy turned on.">
</picture>

**encrypted** — Encrypted links set to On after the destination passed the link test.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/encrypted-light.avif 928w, /_site/shots/encrypted-light@2x.avif 1856w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/encrypted-dark.avif 928w, /_site/shots/encrypted-dark@2x.avif 1856w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/encrypted-light.webp 928w, /_site/shots/encrypted-light@2x.webp 1856w">
  <img src="/_site/shots/encrypted-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/encrypted-dark.webp 928w, /_site/shots/encrypted-dark@2x.webp 1856w" width="928" height="228" loading="lazy" alt="Encrypted links set to On after the destination passed the link test.">
</picture>

**text-settings** — Text & redaction settings with PaddleOCR selected, the included model, language choices and My redaction list.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/text-settings-light.avif 1368w, /_site/shots/text-settings-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/text-settings-dark.avif 1368w, /_site/shots/text-settings-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/text-settings-light.webp 1368w, /_site/shots/text-settings-light@2x.webp 2736w">
  <img src="/_site/shots/text-settings-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/text-settings-dark.webp 1368w, /_site/shots/text-settings-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Text &amp; redaction settings with PaddleOCR selected, the included model, language choices and My redaction list.">
</picture>
```

**settings** — Settings → Hotkeys groups shortcuts by action, including screen capture and uploads.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/settings-light.avif 1368w, /_site/shots/settings-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/settings-dark.avif 1368w, /_site/shots/settings-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/settings-light.webp 1368w, /_site/shots/settings-light@2x.webp 2736w">
  <img src="/_site/shots/settings-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/settings-dark.webp 1368w, /_site/shots/settings-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → Hotkeys groups shortcuts by action, including screen capture and uploads.">
</picture>
```

**advanced** — Advanced settings with a numbered marker preview and a 1,024 MB rolling limit for History previews.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/advanced-light.avif 1368w, /_site/shots/advanced-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/advanced-dark.avif 1368w, /_site/shots/advanced-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/advanced-light.webp 1368w, /_site/shots/advanced-light@2x.webp 2736w">
  <img src="/_site/shots/advanced-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/advanced-dark.webp 1368w, /_site/shots/advanced-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Advanced settings with a numbered marker preview and a 1,024 MB rolling limit for History previews.">
</picture>
```

**updates** — The Updates section in General shows the Stable channel, version count option and Check now button.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/updates-light.avif 1368w, /_site/shots/updates-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/updates-dark.avif 1368w, /_site/shots/updates-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/updates-light.webp 1368w, /_site/shots/updates-light@2x.webp 2736w">
  <img src="/_site/shots/updates-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/updates-dark.webp 1368w, /_site/shots/updates-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Updates section in General shows the Stable channel, version count option and Check now button.">
</picture>
```

**about** — About put.gd shows version 26.1216.8709, a collapsed Build details section and the website link.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 528px" srcset="/_site/shots/about-light.avif 528w, /_site/shots/about-light@2x.avif 1056w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 528px" srcset="/_site/shots/about-dark.avif 528w, /_site/shots/about-dark@2x.avif 1056w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 528px" srcset="/_site/shots/about-light.webp 528w, /_site/shots/about-light@2x.webp 1056w">
  <img src="/_site/shots/about-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 528px" srcset="/_site/shots/about-dark.webp 528w, /_site/shots/about-dark@2x.webp 1056w" width="528" height="361" loading="lazy" alt="About put.gd shows version 26.1216.8709, a collapsed Build details section and the website link.">
</picture>
```

**album** — An unfinished album titled Earth from far away, with three captioned NASA photos and a Share album button.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/album-light.avif 808w, /_site/shots/album-light@2x.avif 1616w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/album-dark.avif 808w, /_site/shots/album-dark@2x.avif 1616w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/album-light.webp 808w, /_site/shots/album-light@2x.webp 1616w">
  <img src="/_site/shots/album-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/album-dark.webp 808w, /_site/shots/album-dark@2x.webp 1616w" width="808" height="688" loading="lazy" alt="An unfinished album titled Earth from far away, with three captioned NASA photos and a Share album button.">
</picture>
```

**didnt-start** — The newest History entry says the upload didn’t start because old-invoice.pdf was moved or deleted.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/didnt-start-light.avif 1368w, /_site/shots/didnt-start-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/didnt-start-dark.avif 1368w, /_site/shots/didnt-start-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/didnt-start-light.webp 1368w, /_site/shots/didnt-start-light@2x.webp 2736w">
  <img src="/_site/shots/didnt-start-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/didnt-start-dark.webp 1368w, /_site/shots/didnt-start-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The newest History entry says the upload didn’t start because old-invoice.pdf was moved or deleted.">
</picture>
```

**imgur** — An Imgur destination set to upload anonymously.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/imgur-light.avif 1368w, /_site/shots/imgur-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/imgur-dark.avif 1368w, /_site/shots/imgur-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/imgur-light.webp 1368w, /_site/shots/imgur-light@2x.webp 2736w">
  <img src="/_site/shots/imgur-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/imgur-dark.webp 1368w, /_site/shots/imgur-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="An Imgur destination set to upload anonymously.">
</picture>
```

**imgur-other** — The Other uploads section of the Imgur destination routes unsupported files to demo.put.gd.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/imgur-other-light.avif 1368w, /_site/shots/imgur-other-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/imgur-other-dark.avif 1368w, /_site/shots/imgur-other-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/imgur-other-light.webp 1368w, /_site/shots/imgur-other-light@2x.webp 2736w">
  <img src="/_site/shots/imgur-other-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/imgur-other-dark.webp 1368w, /_site/shots/imgur-other-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Other uploads section of the Imgur destination routes unsupported files to demo.put.gd.">
</picture>
```

**catbox** — A Catbox destination set to upload anonymously.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/catbox-light.avif 1368w, /_site/shots/catbox-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/catbox-dark.avif 1368w, /_site/shots/catbox-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/catbox-light.webp 1368w, /_site/shots/catbox-light@2x.webp 2736w">
  <img src="/_site/shots/catbox-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/catbox-dark.webp 1368w, /_site/shots/catbox-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="A Catbox destination set to upload anonymously.">
</picture>
```

**litterbox** — A Litterbox destination with Delete after set to 24 hours.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/litterbox-light.avif 1368w, /_site/shots/litterbox-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/litterbox-dark.avif 1368w, /_site/shots/litterbox-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/litterbox-light.webp 1368w, /_site/shots/litterbox-light@2x.webp 2736w">
  <img src="/_site/shots/litterbox-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/litterbox-dark.webp 1368w, /_site/shots/litterbox-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="A Litterbox destination with Delete after set to 24 hours.">
</picture>
```

**uguu** — A Uguu destination with an example server address and a Test connection button.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/uguu-light.avif 1368w, /_site/shots/uguu-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/uguu-dark.avif 1368w, /_site/shots/uguu-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/uguu-light.webp 1368w, /_site/shots/uguu-light@2x.webp 2736w">
  <img src="/_site/shots/uguu-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/uguu-dark.webp 1368w, /_site/shots/uguu-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="A Uguu destination with an example server address and a Test connection button.">
</picture>
```

**gcs** — A Google Cloud Storage destination with bucket, folder and service account settings.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gcs-light.avif 1368w, /_site/shots/gcs-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gcs-dark.avif 1368w, /_site/shots/gcs-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gcs-light.webp 1368w, /_site/shots/gcs-light@2x.webp 2736w">
  <img src="/_site/shots/gcs-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gcs-dark.webp 1368w, /_site/shots/gcs-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="A Google Cloud Storage destination with bucket, folder and service account settings.">
</picture>
```

**gdrive** — A Google Drive destination before sign-in, with an option to choose an upload folder.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gdrive-light.avif 1368w, /_site/shots/gdrive-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gdrive-dark.avif 1368w, /_site/shots/gdrive-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gdrive-light.webp 1368w, /_site/shots/gdrive-light@2x.webp 2736w">
  <img src="/_site/shots/gdrive-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gdrive-dark.webp 1368w, /_site/shots/gdrive-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="A Google Drive destination before sign-in, with an option to choose an upload folder.">
</picture>
```

**dropbox** — A Dropbox destination before sign-in, with an option to choose an upload folder.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/dropbox-light.avif 1368w, /_site/shots/dropbox-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/dropbox-dark.avif 1368w, /_site/shots/dropbox-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/dropbox-light.webp 1368w, /_site/shots/dropbox-light@2x.webp 2736w">
  <img src="/_site/shots/dropbox-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/dropbox-dark.webp 1368w, /_site/shots/dropbox-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="A Dropbox destination before sign-in, with an option to choose an upload folder.">
</picture>
```

**filmstrip** — Filmstrip view in History shows a large preview of the selected capture above a row of thumbnails.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/filmstrip-light.avif 1368w, /_site/shots/filmstrip-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/filmstrip-dark.avif 1368w, /_site/shots/filmstrip-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/filmstrip-light.webp 1368w, /_site/shots/filmstrip-light@2x.webp 2736w">
  <img src="/_site/shots/filmstrip-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/filmstrip-dark.webp 1368w, /_site/shots/filmstrip-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Filmstrip view in History shows a large preview of the selected capture above a row of thumbnails.">
</picture>
```

**capture-menu** — The menu beside Capture region lists other capture actions, Capture output and Capture delay.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-menu-light.avif 1368w, /_site/shots/capture-menu-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-menu-dark.avif 1368w, /_site/shots/capture-menu-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-menu-light.webp 1368w, /_site/shots/capture-menu-light@2x.webp 2736w">
  <img src="/_site/shots/capture-menu-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-menu-dark.webp 1368w, /_site/shots/capture-menu-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The menu beside Capture region lists other capture actions, Capture output and Capture delay.">
</picture>
```
