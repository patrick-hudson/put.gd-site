# Share with encrypted links

An encrypted link opens your file only for people who have the link. put.gd encrypts the file on your computer before it uploads, so your storage and its logs only ever see scrambled data.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/encrypted-light.avif 1368w, /_site/shots/encrypted-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/encrypted-dark.avif 1368w, /_site/shots/encrypted-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/encrypted-light.webp 1368w, /_site/shots/encrypted-light@2x.webp 2736w">
  <img src="/_site/shots/encrypted-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/encrypted-dark.webp 1368w, /_site/shots/encrypted-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with the demo.put.gd destination scrolled to its Encrypted links card: Encrypted links is On, and the card says Test upload and link showed this destination opens encrypted pages.">
</picture>

## Turn it on

Encrypted links are off until you turn them on, one destination at a time.

1. Open the put.gd window and choose **Destinations**.
2. Select your destination and find its **Encrypted links** card.
3. Click **Test upload and link** in the card. Every destination needs one passed test, even one whose uploads already work.
4. When the test passes, set **Encrypted links** to **On**, or to **On with a passphrase**.

From then on, uploads to that destination are encrypted. If the test fails, the card says why. Fix that and test again. Changing where the destination uploads, or its keys, needs a new test.

## Encrypt one upload

On a destination that has passed its test:

- **Encrypt**, beside **Upload** in the [editor](edit.md) and in the [recording review](record.md).
- **Other captures → Capture region (encrypted)** in the tray menu.
- **Upload encrypted with put.gd** in your [file manager's right-click menu](file-manager.md#encrypted-uploads).

Something meant to be encrypted is never uploaded unencrypted. If put.gd can't encrypt it, nothing is sent and History says why.

## What the recipient sees

The key is the part of the link after `#`, which browsers never send to a server. The recipient opens the link and the page unlocks itself in their browser. Pictures show, videos and audio play, and other files offer **Download**. For a phone, use **Show QR code** in [History](history.md).

## Add a passphrase

**On with a passphrase** asks for a passphrase as well as the link, so a forwarded link alone opens nothing. Type it in **Passphrase** and click **Save passphrase**.

Send the passphrase another way than the link, and use several random words. A new passphrase applies to new uploads only.

## Where it works

- **Yes:** Amazon S3, Cloudflare R2, Backblaze B2, [Google Cloud Storage](destinations-gcs.md) (nightly), WebDAV and SFTP with a **Link address** when the web server opens `.html` files as web pages, and a custom uploader whose test shows the page opening.
- **No:** [Dropbox](destinations-dropbox.md) (nightly), [Google Drive](destinations-gdrive.md) (nightly), Nextcloud, Proton Drive, SFTP without a **Link address**, [Uguu](destinations-uguu.md), [Catbox and Litterbox](destinations-catbox.md) and [Imgur](destinations-imgur.md) (nightly). Imgur can send encrypted uploads to the destination you chose under [Other uploads](destinations-imgur.md#other-uploads).

Where it doesn't work, there is no **Encrypted links** card and no **Encrypt** toggle. Files over 2 GB can't be encrypted.

??? note "Why some destinations can't, and size limits"
    - Dropbox and Google Drive share links open their own viewer. Nextcloud share links download web pages instead of opening them. Proton Drive already encrypts your files end to end. Without a **Link address**, an SFTP file has no link to open from. Uguu, Catbox, Litterbox and Imgur refuse web pages or serve them as plain text.
    - S3, R2, B2 and Google Cloud Storage encrypt files up to 2 GB with public links, and up to 64 MB with expiring links. A custom uploader takes up to 64 MB.
    - A file over 64 MB uploads as the page plus a `.bin` file beside it, which needs a destination with public links.

## Only over https

An encrypted link must arrive over `https`, or someone on the network could swap the page for one that reads the key. **Test upload and link** refuses a link that isn't `https`, unless the address is on this computer. If a destination still returns a plain `http` link, put.gd doesn't copy it and forgets the key, so the upload can't be opened.

!!! note "In nightly builds for now"
    Holding back a plain `http` link that a destination returns arrives in the next stable release. See [stable or nightly](index.md#stable-or-nightly).

## What it protects, and what it doesn't

- **Protected:** anyone who can read your storage, and server logs, CDNs and link scanners. They never get the key.
- **Not protected:** anyone with the whole link: the chat service you send it through, anyone it's forwarded to, and the recipient's browser. A passphrase sent another way helps against the first two.
- Keep write access to your storage to yourself. Someone who can change files there could swap the page for one that steals the key.

Chat apps such as Slack or Discord usually show no preview for an encrypted link. The link works until the file is deleted or its link expires.

## In History

Encrypted items show a lock. **Copy link** and **Show QR code** include the key, so treat a copied link like the file itself. **Forget key** removes the key from History, but anyone who already has the link can open the file until you delete it.
