# Share with encrypted links

An encrypted link opens your file only for people who have the link. put.gd encrypts the file on your computer before it uploads, so your storage, its CDN and their logs only ever see scrambled data under a random name. By the end of this page you will have turned it on for a destination and shared your first encrypted link.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/encrypted-light.avif 1368w, /_site/shots/encrypted-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/encrypted-dark.avif 1368w, /_site/shots/encrypted-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/encrypted-light.webp 1368w, /_site/shots/encrypted-light@2x.webp 2736w">
  <img src="/_site/shots/encrypted-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/encrypted-dark.webp 1368w, /_site/shots/encrypted-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with the demo.put.gd destination scrolled to its Encrypted links card: Encrypted links is On, and the card says Test upload and link showed this destination opens encrypted pages.">
</picture>

## How it works

put.gd uploads the file inside a small web page that unlocks itself in the recipient's browser. The key is the part of the link after `#`. Browsers never send that part to a server, so only someone holding the whole link can open the file. There is no put.gd server and no account.

The recipient opens the link and sees the picture, video or file in their browser. It works on phones too: use **Show QR code** in [History](history.md).

## Turn it on

Encrypted links are off until you turn them on, one destination at a time.

1. Open the put.gd window and choose **Destinations**.
2. Select your destination and find its **Encrypted links** card.
3. Click **Test upload and link** in the card. A destination needs one passed test before it can encrypt, even one whose uploads already work.
4. When the test passes, set **Encrypted links** to **On**, or to **On with a passphrase**. For a passphrase, type it in **Passphrase** and click **Save passphrase**.

From then on, uploads to that destination are encrypted. Encrypted links need sharing that creates a link: with **Keep private**, **Encrypt** can't be turned on. If the test fails, the card says why, for example when the destination's links aren't https or it serves web pages as downloads. Fix that and test again.

Changing where the destination uploads, or storing new keys for it, needs a new test before it encrypts again.

## Encrypt just one upload

You can also choose for a single upload, on any destination that has passed its check:

- **Encrypt**, beside **Upload** in the [editor](edit.md) and in the [recording review](record.md).
- **Capture region (encrypted)** in the tray menu.
- **Upload encrypted with put.gd** in your [file manager's right-click menu](file-manager.md#encrypted-uploads).

Something meant to be encrypted is never uploaded unencrypted. If put.gd can't encrypt it, nothing is sent and History says why.

## Add a passphrase

**On with a passphrase** asks for a passphrase as well as the link. Someone with only one of the two can't open the file, so a forwarded link alone opens nothing.

- Send the passphrase another way than the link: say it on a call, or use a different app.
- Use several random words rather than one short word.
- put.gd keeps it in your keychain, or for this session only, like your other secrets.
- A new passphrase applies to new uploads. Links you already shared keep the passphrase they were made with.

## Where it works

| Destination | Encrypted links |
| --- | --- |
| Amazon S3, Cloudflare R2, Backblaze B2, [Google Cloud Storage](destinations-gcs.md) (nightly) | Yes. Files up to 2 GB with public links, up to 64 MB with expiring links. |
| WebDAV, and SFTP with a **Link address** | Yes, when the web server opens `.html` files as web pages. |
| Custom uploader | Files up to 64 MB, when the test shows the page opening. |
| [Dropbox](destinations-dropbox.md) (nightly) | No: its share links open Dropbox's viewer page instead of serving web pages directly. |
| [Google Drive](destinations-gdrive.md) (nightly) | No: its share links open Google's viewer page instead of serving web pages directly. |
| Nextcloud | No: its share links download web pages instead of opening them. |
| Proton Drive | No: Proton already encrypts your files end to end. |
| SFTP without a **Link address** | No: an encrypted file opens only from its link. |
| [Uguu](destinations-uguu.md), [Catbox and Litterbox](destinations-catbox.md), [Imgur](destinations-imgur.md) (nightly) | No: these hosts refuse web pages or serve them as plain text. On Imgur, an encrypted upload can go to the destination you chose under [Other uploads](destinations-imgur.md#other-uploads). |

Where it doesn't work, there is no **Encrypted links** card and no **Encrypt** toggle.

A file over 64 MB uploads as the page plus a `.bin` file beside it, which needs a destination with public links. Files over 2 GB can't be encrypted.

## Only over https

An encrypted link must arrive over `https`. Over plain `http`, someone on the network path could swap the page for one that reads the key. So:

- **Test upload and link** refuses a destination whose test link isn't `https`, unless it's an address on this computer.
- If a destination answers an encrypted upload, or an album, with a plain `http` link that isn't on this computer, for example a custom uploader that returns an `http://` address, put.gd doesn't give the link out. Nothing is copied and the notice says why. For an encrypted upload the key is forgotten at once, so what was uploaded can't be opened.
- A page opened over plain `http` from another computer says "This browser decrypts only on secure pages. Ask for an https link." and decrypts nothing.

!!! note "In nightly builds for now"
    Holding back a plain `http` link that a destination returns arrives in the next stable release. See [stable or nightly](index.md#stable-or-nightly).

## What it protects, and what it doesn't

| Who | Can they open the file? |
| --- | --- |
| Someone who can read your bucket: a leaked key, the cloud provider, a backup | No. They see scrambled data. |
| Someone who can change files in your bucket | Possibly. They could swap the page for one that steals the key from the next person who opens the link. Keep write access to your storage to yourself. |
| Server logs, CDNs and link scanners that fetch the address | No. They never get the part after `#`. |
| The chat or email service you send the link through | Yes. It receives the whole link. Add a passphrase and send it another way. |
| Anyone the link is forwarded to | Yes, unless you set a passphrase. |
| The recipient's browser history and extensions | Yes. The key stays in the address bar, like any link that grants access. |

**Chat apps** such as Slack, Discord or Teams usually show no preview for an encrypted link, because their preview bots don't get the key. Use an ordinary upload when you want a preview.

There is no "burn after reading" and no view count. An encrypted link works for as long as the file stays at the destination. Expiring links still expire, and **Delete from destination** in History removes it.

## In History

Encrypted items show a lock, in the list and in the gallery.

- **Copy link**, **Open in browser** and **Show QR code** include the key, so treat a copied link like the file itself.
- **Retry upload** sends the same encrypted file again, so a link you already shared keeps working.
- **Forget key** removes the key from History. put.gd can no longer open the file or show its link, but anyone who already has the link can still open it until you delete the file.

## What the recipient sees

Pictures show in the page, videos and audio play in the browser, and plain text shows as text. Other files offer **Download**, so a web page someone uploads never runs in the recipient's browser. A damaged or cut-off link says "This link is incomplete or damaged." instead of showing part of the file.
