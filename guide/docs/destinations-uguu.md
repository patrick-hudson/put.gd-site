# Uguu

Upload to your own [Uguu](https://github.com/nokonoko/Uguu) server, a small self-hosted file host that answers each upload with a public link.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/uguu-light.avif 1368w, /_site/shots/uguu-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/uguu-dark.avif 1368w, /_site/shots/uguu-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/uguu-light.webp 1368w, /_site/shots/uguu-light@2x.webp 2736w">
  <img src="/_site/shots/uguu-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/uguu-dark.webp 1368w, /_site/shots/uguu-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a new Uguu destination: a note that links are public and put.gd can&#x27;t delete files, the Server address https://files.example.com and Test connection.">
</picture>

!!! note "In nightly builds for now"
    Uguu arrives in the next stable release. See [stable or nightly](index.md#stable-or-nightly).

There is no public Uguu service in put.gd. This is for an Uguu install that you, or someone you trust, runs.

## Add your server

1. Open **Destinations**, click **Add destination** and choose **File servers → Uguu**.
2. Enter the **Server address**: the address you open your Uguu site at, such as `https://files.example.com`, or `https://example.com/uguu` for an install in a folder. put.gd adds `https://` to a bare name and trims a pasted upload or page address back to the site.
3. If your server only speaks plain `http` on another computer, enter its `http://` address, then turn on **Allow plain HTTP for this destination** in the **Plain HTTP** row that appears. Files then travel unencrypted, so use it only on a network you trust.
4. Click **Test connection**.

**Test connection** uploads nothing, because a file on an Uguu server can't be taken back. It checks that the address answers the way an Uguu install does, and if it doesn't, says why: not an Uguu install, a server error, a redirect elsewhere, or no answer. It can't check the server's limits, which show only when a file arrives.

## What to expect

- **Links are public.** Anyone with a link can open the file.
- **put.gd can't delete a file.** Uguu has no way to delete through its API. Files go when your server expires them, or when you delete them on the server. History says so instead of offering **Delete from destination**.
- **The server sets the limits**: the largest file, how long files stay and which types it refuses.
- **No encrypted links or albums.** Uguu refuses `.html` files by default and can't replace a file.
- **No account.** put.gd keeps no credentials for Uguu.

## When a file is refused

The message names the server and quotes its words: a file type it doesn't allow, a file over its size limit, or too many uploads in a short time (wait, then **Retry upload**).

If the reply is lost after the whole file was sent, the upload's status is unknown: History can't tell whether the file arrived. **Retry upload** sends it again and may leave a second copy.

A server with its own certificate authority needs that authority in your system's trust store, as for any other destination.
