# Make an album

Put several pictures, recordings and other files behind one link, in the order you choose, each with an optional caption. It suits a step-by-step guide or a set of screenshots someone should see together. By the end of this page you will have made an album and shared its link.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/album-light.avif 761w, /_site/shots/album-light@2x.avif 1522w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/album-dark.avif 761w, /_site/shots/album-dark@2x.avif 1522w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/album-light.webp 761w, /_site/shots/album-light@2x.webp 1522w">
  <img src="/_site/shots/album-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/album-dark.webp 761w, /_site/shots/album-dark@2x.webp 1522w" width="761" height="556" loading="lazy" alt="The Album window: the title Earth from far away, Unfinished album · not shared yet, three NASA photos with captions, and at the bottom To demo.put.gd, Encrypt, 3 items · 535 KB and Share album.">
</picture>

!!! note "In nightly builds for now"
    Albums arrive in the next stable release. See [stable or nightly](index.md#stable-or-nightly).

The person you send it to opens the link in any browser and sees one page with your title, the items one under another, and their captions. A click on a picture zooms in. There is no put.gd server and no account: the album is one file on your own destination.

## Make one

1. Start the album in one of these ways:
    - Click **Make an album** on the action bar, or choose **Files & albums → Make an album** in the tray.
    - Choose **Make an album from images…** from the arrow beside **Make an album** (in the tray, **Files & albums → Album from images…**) and pick images on your computer.
    - In [History](history.md), select items and choose **Make an album**. They go in oldest first.
2. Add more with **Add images…**, or drop image files on the window or on the **Make an album** button.
3. Type a title at the top, and a caption under any item.
4. Put the items in order with the arrows, the drag handle, or ++alt+up++ and ++alt+down++. The **×** takes an item out.
5. Choose the destination in **To**, and turn on **Encrypt** if only people with the full link should open it.
6. Click **Share album**, or press ++ctrl+enter++.

The link is copied like any upload's, and the album appears in History under **Other files** with its title and a small album badge.

## The unfinished album

An album you haven't shared yet is kept until you share or discard it, even if you close the window or restart put.gd. There is only one. While you have it, the **Make an album** button shows how many items it holds, the tray's menu reads **Continue album**, and History's action reads **Add to unfinished album**.

**Discard album…** at the bottom of the window throws it away.

## What fits

- Up to 50 items and 64 MB in all. Over that, **Share album** is off and the window says what to remove.
- The album keeps its own copy of every item, so deleting an item or its upload later doesn't change an album you already shared.
- put.gd needs a copy of each file on this computer. A History item whose local copy was cleaned up can't go in; the reason is in its tooltip.

A shared album never changes. To change one, choose **Edit as new album**: you get a copy to edit, and sharing it makes a new link.

## Where albums work

An album needs a destination whose links open as a web page over https (or over http on this computer), after one passed **Test upload and link**: Amazon S3, Cloudflare R2, Backblaze B2, Google Cloud Storage, WebDAV, SFTP with a link address, or a custom uploader. Proton Drive, Dropbox, Google Drive, Nextcloud, Uguu, Catbox, Litterbox and Imgur can't show one; those aren't offered in **To**.

## Private details

With [Check for private details](sensitive-text.md) on, put.gd checks every PNG and JPEG picture in the album when you click **Share album**, and names the item it found something in.
