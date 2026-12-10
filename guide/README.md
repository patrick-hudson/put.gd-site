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
- **Truth.** The desktop app ships from its `nightly` branch. Its docs and source at
  `/home/patrick/work/put.gd-nightly` (a checkout of that branch) are the source of record; the
  `main` checkout at `/home/patrick/work/put.gd` is stale and must not be used. Where a doc and
  the source disagree, the source and the pictures win: the pictures are the current build. Do
  not invent a menu item, a default, a shortcut or a platform behaviour. If a source is unclear,
  say less rather than guess.
- **Stable and nightly.** The pictures and the text describe the nightly. What the current stable
  release lacks is listed once, in `index.md` under "Stable or nightly"; a page that covers one of
  those features carries a short `!!! note "In nightly builds for now"` that links there. A page
  that is about such a feature as a whole has that note in its introduction and is listed in
  `extra.nightly` in `zensical.toml`, which marks it "nightly" in the sidebar; a test keeps the two
  in step. When a stable release ships, empty that list and remove the notes it made true.
- **The app's internal design codename must never appear.** It is the word in the `SITE_CODENAME_GUARD`
  repository variable; the deploy refuses any file that names it, this folder included.
- **Formatting available:** `!!! note "Title"`, `!!! warning "Title"`, `!!! tip`, collapsible
  `??? note`, tabs `=== "Ubuntu and Mint"`, tables, `++key++`, fenced code.
- **Links** between pages are relative Markdown links to the `.md` file: `[Capture](capture.md)`,
  `[shortcuts](settings.md#shortcuts)`. Link only to pages that exist in `zensical.toml`.

## Pictures

Every page starts with a picture when one fits. All pictures are real windows from the current
nightly, captured by `tools/shots/` on the lab's Fedora 44 GNOME desktop and published under
`/_site/shots/` in dark and light. Paste the block as is; change only the `alt` if a more specific
description fits the page. They follow the reader's colour scheme. There are no pictures of KDE
Plasma, Cinnamon, Budgie or Hyprland: the lab captures only on GNOME, and the guide says so where
it matters.

After a capture run, `python3 tools/guide_pictures.py` rewrites every block here and in `docs/`
from `public/_site/shots/shots.json`, keeping each block's `alt`, so a shot whose size changed
needs no hand edit. `tools/test_userguide.py` fails while a block is out of date.

**desktop** — put.gd running on Fedora 44 with GNOME: the History window open on the desktop.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/desktop-light.avif 1920w, /_site/shots/desktop-light@2x.avif 3840w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/desktop-dark.avif 1920w, /_site/shots/desktop-dark@2x.avif 3840w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/desktop-light.webp 1920w, /_site/shots/desktop-light@2x.webp 3840w">
  <img src="/_site/shots/desktop-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/desktop-dark.webp 1920w, /_site/shots/desktop-dark@2x.webp 3840w" width="1920" height="1080" loading="lazy" alt="put.gd running on Fedora 44 with GNOME: the History window open on the desktop.">
</picture>
```

**tray** — The put.gd tray menu on GNOME: Capture region, Capture region (encrypted) and the other capture actions to Capture scrolling region, then Capture region & edit, Edit image and Record screen, then Copy text from region and Upload clipboard, then Capture delay and Capture output, then Open put.gd, Settings and Quit put.gd.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 489px" srcset="/_site/shots/tray-light.avif 489w, /_site/shots/tray-light@2x.avif 978w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 489px" srcset="/_site/shots/tray-dark.avif 489w, /_site/shots/tray-dark@2x.avif 978w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 489px" srcset="/_site/shots/tray-light.webp 489w, /_site/shots/tray-light@2x.webp 978w">
  <img src="/_site/shots/tray-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 489px" srcset="/_site/shots/tray-dark.webp 489w, /_site/shots/tray-dark@2x.webp 978w" width="489" height="789" loading="lazy" alt="The put.gd tray menu on GNOME: Capture region, Capture region (encrypted) and the other capture actions to Capture scrolling region, then Capture region &amp; edit, Edit image and Record screen, then Copy text from region and Upload clipboard, then Capture delay and Capture output, then Open put.gd, Settings and Quit put.gd.">
</picture>
```

**file-manager** — The Files window with a photo selected and its right-click menu open; Upload with put.gd and Upload encrypted with put.gd are near the bottom of the menu.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/file-manager-light.avif 954w, /_site/shots/file-manager-light@2x.avif 1908w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/file-manager-dark.avif 954w, /_site/shots/file-manager-dark@2x.avif 1908w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/file-manager-light.webp 954w, /_site/shots/file-manager-light@2x.webp 1908w">
  <img src="/_site/shots/file-manager-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/file-manager-dark.webp 954w, /_site/shots/file-manager-dark@2x.webp 1908w" width="954" height="734" loading="lazy" alt="The Files window with a photo selected and its right-click menu open; Upload with put.gd and Upload encrypted with put.gd are near the bottom of the menu.">
</picture>
```

**history** — The History window: today's captures with thumbnails and times, counts beside each list on the left, and the newest capture's details and link on the right.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/history-light.avif 1368w, /_site/shots/history-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/history-dark.avif 1368w, /_site/shots/history-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/history-light.webp 1368w, /_site/shots/history-light@2x.webp 2736w">
  <img src="/_site/shots/history-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/history-dark.webp 1368w, /_site/shots/history-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The History window: today&#x27;s captures with thumbnails and times, counts beside each list on the left, and the newest capture&#x27;s details and link on the right.">
</picture>
```

**gallery** — History in gallery view: a grid of larger thumbnails, each with its name, details and time.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gallery-light.avif 1368w, /_site/shots/gallery-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gallery-dark.avif 1368w, /_site/shots/gallery-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gallery-light.webp 1368w, /_site/shots/gallery-light@2x.webp 2736w">
  <img src="/_site/shots/gallery-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gallery-dark.webp 1368w, /_site/shots/gallery-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="History in gallery view: a grid of larger thumbnails, each with its name, details and time.">
</picture>
```

**capture** — A region being selected over a photo, with its size shown beside the selection.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-light.avif 975w, /_site/shots/capture-light@2x.avif 1950w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-dark.avif 975w, /_site/shots/capture-dark@2x.avif 1950w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-light.webp 975w, /_site/shots/capture-light@2x.webp 1950w">
  <img src="/_site/shots/capture-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-dark.webp 975w, /_site/shots/capture-dark@2x.webp 1950w" width="975" height="1021" loading="lazy" alt="A region being selected over a photo, with its size shown beside the selection.">
</picture>
```

**edit** — The image editor with the Step number tool chosen: numbered steps, a box, a highlight, an arrow, a text label and a redaction on a photo.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/edit-light.avif 1609w, /_site/shots/edit-light@2x.avif 3218w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/edit-dark.avif 1609w, /_site/shots/edit-dark@2x.avif 3218w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/edit-light.webp 1609w, /_site/shots/edit-light@2x.webp 3218w">
  <img src="/_site/shots/edit-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/edit-dark.webp 1609w, /_site/shots/edit-dark@2x.webp 3218w" width="1609" height="1020" loading="lazy" alt="The image editor with the Step number tool chosen: numbered steps, a box, a highlight, an arrow, a text label and a redaction on a photo.">
</picture>
```

**record-bar** — An area of a video outlined and ready to record, with the floating bar below it: Ready to record, System audio, Microphone with its level meter, the format, Start recording and Cancel.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/record-bar-light.avif 1278w, /_site/shots/record-bar-light@2x.avif 2556w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/record-bar-dark.avif 1278w, /_site/shots/record-bar-dark@2x.avif 2556w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/record-bar-light.webp 1278w, /_site/shots/record-bar-light@2x.webp 2556w">
  <img src="/_site/shots/record-bar-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/record-bar-dark.webp 1278w, /_site/shots/record-bar-dark@2x.webp 2556w" width="1278" height="747" loading="lazy" alt="An area of a video outlined and ready to record, with the floating bar below it: Ready to record, System audio, Microphone with its level meter, the format, Start recording and Cancel.">
</picture>
```

**record** — The recording review window with a timeline and trim handles.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/record-light.avif 1488w, /_site/shots/record-light@2x.avif 2976w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/record-dark.avif 1488w, /_site/shots/record-dark@2x.avif 2976w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/record-light.webp 1488w, /_site/shots/record-light@2x.webp 2976w">
  <img src="/_site/shots/record-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/record-dark.webp 1488w, /_site/shots/record-dark@2x.webp 2976w" width="1488" height="948" loading="lazy" alt="The recording review window with a timeline and trim handles.">
</picture>
```

**storage** — The Destinations page with an S3 bucket: S3 service, bucket, region, folder, upload access request, who can open files and link domain.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-light.avif 1368w, /_site/shots/storage-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-dark.avif 1368w, /_site/shots/storage-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-light.webp 1368w, /_site/shots/storage-light@2x.webp 2736w">
  <img src="/_site/shots/storage-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-dark.webp 1368w, /_site/shots/storage-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with an S3 bucket: S3 service, bucket, region, folder, upload access request, who can open files and link domain.">
</picture>
```

**proton** — The Destinations page with a Proton Drive destination that is not connected yet: Connect Proton Drive, Check account and folder, and the Links choice.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/proton-light.avif 1368w, /_site/shots/proton-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/proton-dark.avif 1368w, /_site/shots/proton-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/proton-light.webp 1368w, /_site/shots/proton-light@2x.webp 2736w">
  <img src="/_site/shots/proton-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/proton-dark.webp 1368w, /_site/shots/proton-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a Proton Drive destination that is not connected yet: Connect Proton Drive, Check account and folder, and the Links choice.">
</picture>
```

**b2** — The Destinations page with a Backblaze B2 destination: bucket, folder, who can open files, link domain and the application key fields.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/b2-light.avif 1368w, /_site/shots/b2-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/b2-dark.avif 1368w, /_site/shots/b2-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/b2-light.webp 1368w, /_site/shots/b2-light@2x.webp 2736w">
  <img src="/_site/shots/b2-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/b2-dark.webp 1368w, /_site/shots/b2-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a Backblaze B2 destination: bucket, folder, who can open files, link domain and the application key fields.">
</picture>
```

**custom** — The Destinations page with a custom uploader: Import .sxcu, Method, Request URL, Body, File form name and a secret Authorization header.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/custom-light.avif 1368w, /_site/shots/custom-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/custom-dark.avif 1368w, /_site/shots/custom-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/custom-light.webp 1368w, /_site/shots/custom-light@2x.webp 2736w">
  <img src="/_site/shots/custom-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/custom-dark.webp 1368w, /_site/shots/custom-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a custom uploader: Import .sxcu, Method, Request URL, Body, File form name and a secret Authorization header.">
</picture>
```

**r2** — The Destinations page with a new Cloudflare R2 destination: Account ID, Jurisdiction, Bucket, Folder in bucket, who can open files and the access key fields.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/r2-light.avif 1368w, /_site/shots/r2-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/r2-dark.avif 1368w, /_site/shots/r2-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/r2-light.webp 1368w, /_site/shots/r2-light@2x.webp 2736w">
  <img src="/_site/shots/r2-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/r2-dark.webp 1368w, /_site/shots/r2-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a new Cloudflare R2 destination: Account ID, Jurisdiction, Bucket, Folder in bucket, who can open files and the access key fields.">
</picture>
```

**nextcloud** — The Destinations page with a new Nextcloud destination, signed out: Server, Sign in and Use an app password instead, and the Folder put.gd.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/nextcloud-light.avif 1368w, /_site/shots/nextcloud-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/nextcloud-dark.avif 1368w, /_site/shots/nextcloud-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/nextcloud-light.webp 1368w, /_site/shots/nextcloud-light@2x.webp 2736w">
  <img src="/_site/shots/nextcloud-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/nextcloud-dark.webp 1368w, /_site/shots/nextcloud-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a new Nextcloud destination, signed out: Server, Sign in and Use an app password instead, and the Folder put.gd.">
</picture>
```

**sftp** — The Destinations page with a new SFTP destination: Server, User, Folder on server with the line saying how ssh will connect, and Link address.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/sftp-light.avif 1368w, /_site/shots/sftp-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/sftp-dark.avif 1368w, /_site/shots/sftp-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/sftp-light.webp 1368w, /_site/shots/sftp-light@2x.webp 2736w">
  <img src="/_site/shots/sftp-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/sftp-dark.webp 1368w, /_site/shots/sftp-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a new SFTP destination: Server, User, Folder on server with the line saying how ssh will connect, and Link address.">
</picture>
```

**style** — Settings → Capture → Capture style, last on the page, with Style screenshots on: Look set to Amber, Padding, Rounded corners, Soft shadow and the Preview.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/style-light.avif 1368w, /_site/shots/style-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/style-dark.avif 1368w, /_site/shots/style-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/style-light.webp 1368w, /_site/shots/style-light@2x.webp 2736w">
  <img src="/_site/shots/style-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/style-dark.webp 1368w, /_site/shots/style-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → Capture → Capture style, last on the page, with Style screenshots on: Look set to Amber, Padding, Rounded corners, Soft shadow and the Preview.">
</picture>
```

**sensitive** — The Sensitive text found panel: the capture shows a card number and 2 keys or tokens, with a preview that covers them, and the buttons Cancel, Open in editor, Upload anyway and Redact and upload.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 672px" srcset="/_site/shots/sensitive-light.avif 672w, /_site/shots/sensitive-light@2x.avif 1344w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 672px" srcset="/_site/shots/sensitive-dark.avif 672w, /_site/shots/sensitive-dark@2x.avif 1344w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 672px" srcset="/_site/shots/sensitive-light.webp 672w, /_site/shots/sensitive-light@2x.webp 1344w">
  <img src="/_site/shots/sensitive-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 672px" srcset="/_site/shots/sensitive-dark.webp 672w, /_site/shots/sensitive-dark@2x.webp 1344w" width="672" height="390" loading="lazy" alt="The Sensitive text found panel: the capture shows a card number and 2 keys or tokens, with a preview that covers them, and the buttons Cancel, Open in editor, Upload anyway and Redact and upload.">
</picture>
```

**error-log** — Settings → Error log: two upload errors to demo.put.gd, both Resolved, with the action filter, a search box and Open problems only.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/error-log-light.avif 1368w, /_site/shots/error-log-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/error-log-dark.avif 1368w, /_site/shots/error-log-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/error-log-light.webp 1368w, /_site/shots/error-log-light@2x.webp 2736w">
  <img src="/_site/shots/error-log-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/error-log-dark.webp 1368w, /_site/shots/error-log-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → Error log: two upload errors to demo.put.gd, both Resolved, with the action filter, a search box and Open problems only.">
</picture>
```

**general** — Settings → General: Startup and notifications, Appearance, File manager with the upload entries and Folders, and Updates.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/general-light.avif 1368w, /_site/shots/general-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/general-dark.avif 1368w, /_site/shots/general-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/general-light.webp 1368w, /_site/shots/general-light@2x.webp 2736w">
  <img src="/_site/shots/general-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/general-dark.webp 1368w, /_site/shots/general-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → General: Startup and notifications, Appearance, File manager with the upload entries and Folders, and Updates.">
</picture>
```

**capture-settings** — Settings → Capture: Region selection with While selecting, Capture delay, and Scrolling capture with Maximum height and the auto-scroll choices.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-settings-light.avif 1368w, /_site/shots/capture-settings-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-settings-dark.avif 1368w, /_site/shots/capture-settings-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-settings-light.webp 1368w, /_site/shots/capture-settings-light@2x.webp 2736w">
  <img src="/_site/shots/capture-settings-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/capture-settings-dark.webp 1368w, /_site/shots/capture-settings-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → Capture: Region selection with While selecting, Capture delay, and Scrolling capture with Maximum height and the auto-scroll choices.">
</picture>
```

**save-share** — Settings → Save & share: Capture output with Destination, Sharing, After uploading and Different output for some actions, then Local copies and File names.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-light.avif 1368w, /_site/shots/save-share-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-dark.avif 1368w, /_site/shots/save-share-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-light.webp 1368w, /_site/shots/save-share-light@2x.webp 2736w">
  <img src="/_site/shots/save-share-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-dark.webp 1368w, /_site/shots/save-share-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → Save &amp; share: Capture output with Destination, Sharing, After uploading and Different output for some actions, then Local copies and File names.">
</picture>

**encrypted** — The Destinations page with the demo.put.gd destination scrolled to its Encrypted links card: Encrypted links is On, and the card says Test upload and link showed this destination opens encrypted pages.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/encrypted-light.avif 1368w, /_site/shots/encrypted-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/encrypted-dark.avif 1368w, /_site/shots/encrypted-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/encrypted-light.webp 1368w, /_site/shots/encrypted-light@2x.webp 2736w">
  <img src="/_site/shots/encrypted-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/encrypted-dark.webp 1368w, /_site/shots/encrypted-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with the demo.put.gd destination scrolled to its Encrypted links card: Encrypted links is On, and the card says Test upload and link showed this destination opens encrypted pages.">
</picture>

**text-settings** — Settings → Text & redaction: Text recognition with its three languages, then My redaction list with Words and phrases and Regular expressions.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/text-settings-light.avif 1368w, /_site/shots/text-settings-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/text-settings-dark.avif 1368w, /_site/shots/text-settings-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/text-settings-light.webp 1368w, /_site/shots/text-settings-light@2x.webp 2736w">
  <img src="/_site/shots/text-settings-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/text-settings-dark.webp 1368w, /_site/shots/text-settings-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → Text &amp; redaction: Text recognition with its three languages, then My redaction list with Words and phrases and Regular expressions.">
</picture>
```

**settings** — Settings → Hotkeys: a key for each action, with Capture region, Capture window and Capture desktop set and the rest Not set.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/settings-light.avif 1368w, /_site/shots/settings-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/settings-dark.avif 1368w, /_site/shots/settings-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/settings-light.webp 1368w, /_site/shots/settings-light@2x.webp 2736w">
  <img src="/_site/shots/settings-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/settings-dark.webp 1368w, /_site/shots/settings-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → Hotkeys: a key for each action, with Capture region, Capture window and Capture desktop set and the rest Not set.">
</picture>
```

**advanced** — Settings → Advanced: History, Resource limits, Performance with Unhinged mode, and Diagnostics.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/advanced-light.avif 1368w, /_site/shots/advanced-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/advanced-dark.avif 1368w, /_site/shots/advanced-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/advanced-light.webp 1368w, /_site/shots/advanced-light@2x.webp 2736w">
  <img src="/_site/shots/advanced-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/advanced-dark.webp 1368w, /_site/shots/advanced-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → Advanced: History, Resource limits, Performance with Unhinged mode, and Diagnostics.">
</picture>
```

**updates** — Settings → General scrolled to Updates: Check for updates once a day, Channel, Status with Check now, and Other channel.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/updates-light.avif 1368w, /_site/shots/updates-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/updates-dark.avif 1368w, /_site/shots/updates-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/updates-light.webp 1368w, /_site/shots/updates-light@2x.webp 2736w">
  <img src="/_site/shots/updates-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/updates-dark.webp 1368w, /_site/shots/updates-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → General scrolled to Updates: Check for updates once a day, Channel, Status with Check now, and Other channel.">
</picture>
```

**about** — The About put.gd window: the app icon, its version, Build details and a link to the put.gd website.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 528px" srcset="/_site/shots/about-light.avif 528w, /_site/shots/about-light@2x.avif 1056w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 528px" srcset="/_site/shots/about-dark.avif 528w, /_site/shots/about-dark@2x.avif 1056w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 528px" srcset="/_site/shots/about-light.webp 528w, /_site/shots/about-light@2x.webp 1056w">
  <img src="/_site/shots/about-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 528px" srcset="/_site/shots/about-dark.webp 528w, /_site/shots/about-dark@2x.webp 1056w" width="528" height="361" loading="lazy" alt="The About put.gd window: the app icon, its version, Build details and a link to the put.gd website.">
</picture>
```

**album** — The Album window: the title Earth from far away, Unfinished album · not shared yet, three NASA photos with captions, and at the bottom To demo.put.gd, Encrypt, 3 items · 535 KB and Share album.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/album-light.avif 761w, /_site/shots/album-light@2x.avif 1522w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/album-dark.avif 761w, /_site/shots/album-dark@2x.avif 1522w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/album-light.webp 761w, /_site/shots/album-light@2x.webp 1522w">
  <img src="/_site/shots/album-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/album-dark.webp 761w, /_site/shots/album-dark@2x.webp 1522w" width="761" height="556" loading="lazy" alt="The Album window: the title Earth from far away, Unfinished album · not shared yet, three NASA photos with captions, and at the bottom To demo.put.gd, Encrypt, 3 items · 535 KB and Share album.">
</picture>
```

**didnt-start** — History in a nightly build: the newest row, Selected file, says Didn't start · old-invoice.pdf was moved or deleted, above today's captures.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/didnt-start-light.avif 1368w, /_site/shots/didnt-start-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/didnt-start-dark.avif 1368w, /_site/shots/didnt-start-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/didnt-start-light.webp 1368w, /_site/shots/didnt-start-light@2x.webp 2736w">
  <img src="/_site/shots/didnt-start-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/didnt-start-dark.webp 1368w, /_site/shots/didnt-start-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="History in a nightly build: the newest row, Selected file, says Didn&#x27;t start · old-invoice.pdf was moved or deleted, above today&#x27;s captures.">
</picture>
```

**imgur** — The Destinations page with a new Imgur destination: what Imgur takes, Account set to Anonymous, Upload with, and Other uploads.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/imgur-light.avif 1368w, /_site/shots/imgur-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/imgur-dark.avif 1368w, /_site/shots/imgur-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/imgur-light.webp 1368w, /_site/shots/imgur-light@2x.webp 2736w">
  <img src="/_site/shots/imgur-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/imgur-dark.webp 1368w, /_site/shots/imgur-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a new Imgur destination: what Imgur takes, Account set to Anonymous, Upload with, and Other uploads.">
</picture>
```

**imgur-other** — The Imgur destination scrolled to Other uploads, with Go to set to demo.put.gd, and How uploads reach Imgur with Test upload and link and Check browser.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/imgur-other-light.avif 1368w, /_site/shots/imgur-other-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/imgur-other-dark.avif 1368w, /_site/shots/imgur-other-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/imgur-other-light.webp 1368w, /_site/shots/imgur-other-light@2x.webp 2736w">
  <img src="/_site/shots/imgur-other-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/imgur-other-dark.webp 1368w, /_site/shots/imgur-other-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Imgur destination scrolled to Other uploads, with Go to set to demo.put.gd, and How uploads reach Imgur with Test upload and link and Check browser.">
</picture>
```

**catbox** — The Destinations page with a new Catbox destination: a note on what Catbox does with your files, Uploads set to Anonymous, and Test connection.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/catbox-light.avif 1368w, /_site/shots/catbox-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/catbox-dark.avif 1368w, /_site/shots/catbox-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/catbox-light.webp 1368w, /_site/shots/catbox-light@2x.webp 2736w">
  <img src="/_site/shots/catbox-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/catbox-dark.webp 1368w, /_site/shots/catbox-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a new Catbox destination: a note on what Catbox does with your files, Uploads set to Anonymous, and Test connection.">
</picture>
```

**litterbox** — The Destinations page with a new Litterbox destination: Expiry with Delete after set to 24 hours, and Test connection.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/litterbox-light.avif 1368w, /_site/shots/litterbox-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/litterbox-dark.avif 1368w, /_site/shots/litterbox-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/litterbox-light.webp 1368w, /_site/shots/litterbox-light@2x.webp 2736w">
  <img src="/_site/shots/litterbox-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/litterbox-dark.webp 1368w, /_site/shots/litterbox-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a new Litterbox destination: Expiry with Delete after set to 24 hours, and Test connection.">
</picture>
```

**uguu** — The Destinations page with a new Uguu destination: a note that links are public and put.gd can't delete files, the Server address https://files.example.com and Test connection.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/uguu-light.avif 1368w, /_site/shots/uguu-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/uguu-dark.avif 1368w, /_site/shots/uguu-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/uguu-light.webp 1368w, /_site/shots/uguu-light@2x.webp 2736w">
  <img src="/_site/shots/uguu-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/uguu-dark.webp 1368w, /_site/shots/uguu-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a new Uguu destination: a note that links are public and put.gd can&#x27;t delete files, the Server address https://files.example.com and Test connection.">
</picture>
```

**gcs** — The Destinations page with a new Google Cloud Storage destination: Bucket, Folder in bucket, who can open files and the service account key.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gcs-light.avif 1368w, /_site/shots/gcs-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gcs-dark.avif 1368w, /_site/shots/gcs-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gcs-light.webp 1368w, /_site/shots/gcs-light@2x.webp 2736w">
  <img src="/_site/shots/gcs-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gcs-dark.webp 1368w, /_site/shots/gcs-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a new Google Cloud Storage destination: Bucket, Folder in bucket, who can open files and the service account key.">
</picture>
```

**gdrive** — The Destinations page with a new Google Drive destination, signed out: Sign in with Google and the upload folder.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gdrive-light.avif 1368w, /_site/shots/gdrive-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gdrive-dark.avif 1368w, /_site/shots/gdrive-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gdrive-light.webp 1368w, /_site/shots/gdrive-light@2x.webp 2736w">
  <img src="/_site/shots/gdrive-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gdrive-dark.webp 1368w, /_site/shots/gdrive-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a new Google Drive destination, signed out: Sign in with Google and the upload folder.">
</picture>
```

**dropbox** — The Destinations page with a new Dropbox destination, signed out: Sign in with Dropbox and the upload folder.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/dropbox-light.avif 1368w, /_site/shots/dropbox-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/dropbox-dark.avif 1368w, /_site/shots/dropbox-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/dropbox-light.webp 1368w, /_site/shots/dropbox-light@2x.webp 2736w">
  <img src="/_site/shots/dropbox-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/dropbox-dark.webp 1368w, /_site/shots/dropbox-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a new Dropbox destination, signed out: Sign in with Dropbox and the upload folder.">
</picture>
```

**hotkeys-nightly** — Settings → Hotkeys in a nightly build: the actions grouped in the Screen capture, Copy to clipboard, Upload and Albums cards.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/hotkeys-nightly-light.avif 1368w, /_site/shots/hotkeys-nightly-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/hotkeys-nightly-dark.avif 1368w, /_site/shots/hotkeys-nightly-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/hotkeys-nightly-light.webp 1368w, /_site/shots/hotkeys-nightly-light@2x.webp 2736w">
  <img src="/_site/shots/hotkeys-nightly-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/hotkeys-nightly-dark.webp 1368w, /_site/shots/hotkeys-nightly-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → Hotkeys in a nightly build: the actions grouped in the Screen capture, Copy to clipboard, Upload and Albums cards.">
</picture>
```

**save-share-nightly** — Settings → Save & share in a nightly build: Capture output with Destination, Sharing, After uploading, Link format and Different output for some actions.

```html
<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-nightly-light.avif 1368w, /_site/shots/save-share-nightly-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-nightly-dark.avif 1368w, /_site/shots/save-share-nightly-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-nightly-light.webp 1368w, /_site/shots/save-share-nightly-light@2x.webp 2736w">
  <img src="/_site/shots/save-share-nightly-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/save-share-nightly-dark.webp 1368w, /_site/shots/save-share-nightly-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="Settings → Save &amp; share in a nightly build: Capture output with Destination, Sharing, After uploading, Link format and Different output for some actions.">
</picture>
```
