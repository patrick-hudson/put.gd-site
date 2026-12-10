# Imgur

Upload your screenshots to Imgur, anonymously or into your own Imgur account, and choose where everything Imgur doesn't take goes instead.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/imgur-light.avif 1368w, /_site/shots/imgur-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/imgur-dark.avif 1368w, /_site/shots/imgur-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/imgur-light.webp 1368w, /_site/shots/imgur-light@2x.webp 2736w">
  <img src="/_site/shots/imgur-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/imgur-dark.webp 1368w, /_site/shots/imgur-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a new Imgur destination: what Imgur takes, Account set to Anonymous, Upload with, and Other uploads.">
</picture>

!!! note "In nightly builds for now"
    Imgur arrives in the next stable release. See [stable or nightly](index.md#stable-or-nightly).

!!! warning "Imgur may stop working without notice"
    Imgur doesn't give apps like put.gd access to its upload API, so put.gd uploads through imgur.com's own upload page in a browser on your computer. When Imgur changes that page, uploads can break until put.gd is updated. Expect this destination to be less reliable than the others.

## Before you start

- **Imgur is a public image host you don't control.** Anyone with a link can open the image. There are no private uploads, albums or encrypted links.
- **Images only.** Imgur takes PNG, JPEG and GIF. Anonymous uploads can be up to 20 MB (GIFs 200 MB), and signed-in uploads up to 50 MB (GIFs 400 MB).
- **It uses a browser on your computer.** For each upload, put.gd opens imgur.com's upload page out of sight and closes it afterwards, in its own browser profile, never your everyday one.
- **You need a supported browser:** Chromium, Google Chrome, Brave, Microsoft Edge, Vivaldi or Firefox, from your distribution, a Snap or Flathub.

## Add Imgur

1. Open **Destinations**, click **Add destination** and choose **Image hosts → Imgur**.
2. Under **Account**, choose:
    - **Anonymous**: no Imgur account. Imgur may remove anonymous images after a while, but put.gd can still delete each one from History.
    - **Signed in**: uploads go to your Imgur account. Click **Sign in** and sign in to Imgur in the window that opens. Google and Apple sign-in work too. The window closes by itself and the panel says **Signed in**.
3. Under **Upload with**, leave **Browser** on **Automatic**, or pick one of the browsers put.gd found. **Automatic** uses your default browser when put.gd can drive it, otherwise the first supported browser it finds.
4. Under **Other uploads**, choose where everything else goes (see [below](#other-uploads)).
5. Click **Test upload and link**. put.gd uploads a small test image, opens its link, then deletes it.

**Check browser** only checks that the browser is ready and signed in. It uploads nothing.

## Other uploads

The **Other uploads** card's **Go to** box decides what happens to everything Imgur doesn't take, such as copied text, a WebP, a video recording, an encrypted link or an album:

- **Don't upload** (the default): an upload that holds anything Imgur doesn't take doesn't start at all. The notice says **Upload didn't start** and offers **Choose what happens**, which brings you back to this card.
- **One of your other destinations**, such as an S3 bucket: those files go there without asking. When you upload a mix of files, the images go to Imgur and the rest go to the other destination, with one notice for both. History says why a file went there.

The tray's **Output** submenu shows your choice.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/imgur-other-light.avif 1368w, /_site/shots/imgur-other-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/imgur-other-dark.avif 1368w, /_site/shots/imgur-other-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/imgur-other-light.webp 1368w, /_site/shots/imgur-other-light@2x.webp 2736w">
  <img src="/_site/shots/imgur-other-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/imgur-other-dark.webp 1368w, /_site/shots/imgur-other-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Imgur destination scrolled to Other uploads, with Go to set to demo.put.gd, and How uploads reach Imgur with Test upload and link and Check browser.">
</picture>

## When Imgur asks for a check

Now and then Imgur asks whether a person is uploading, or signs a profile out. put.gd never answers for you. It opens a browser window with a note at the top asking you to complete the check or sign in again, then finishes the upload and closes the window. If you close the window instead, nothing is uploaded.

## Links and deleting

The link is the image's own `i.imgur.com` address, so **Copy as Markdown** shows the picture inline. A large PNG may come back as a JPEG, because Imgur converts it.

**Delete from destination** in History deletes the image and the post Imgur made for it. **Sign out** deletes the browser profile put.gd kept for this destination.

If an upload stops after the image was handed to Imgur, the upload's status is unknown: the image may already be on Imgur. **Retry upload** sends it again and may leave a second copy.
