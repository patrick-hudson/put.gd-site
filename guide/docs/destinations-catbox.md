# Catbox and Litterbox

Get a quick public link from Catbox, which keeps files for a long time, or Litterbox, which deletes them after a few hours. Neither needs an account.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/catbox-light.avif 1368w, /_site/shots/catbox-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/catbox-dark.avif 1368w, /_site/shots/catbox-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/catbox-light.webp 1368w, /_site/shots/catbox-light@2x.webp 2736w">
  <img src="/_site/shots/catbox-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/catbox-dark.webp 1368w, /_site/shots/catbox-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a new Catbox destination: a note on what Catbox does with your files, Uploads set to Anonymous, and Test connection.">
</picture>

!!! note "In nightly builds for now"
    Catbox and Litterbox arrive in the next stable release. See [stable or nightly](index.md#stable-or-nightly).

## Before you start

Catbox and Litterbox are **public file hosts you don't control**. Anyone with a link can open the file. Neither has private uploads, albums or encrypted links.

| | Catbox | Litterbox |
| --- | --- | --- |
| Keeps files | Anonymous: until they go 2 years without views. With your userhash: for good | 1, 12, 24 (default) or 72 hours, then deletes them |
| Delete from History | Only files uploaded with your userhash | Never; files expire on their own |
| Largest file | 200 MB (20 MB for a GIF) | 1 GB |
| Account | Optional userhash | None |

Both refuse program files (such as `.exe` and `.jar`) and Word documents.

## Add Catbox

1. Open **Destinations**, click **Add destination** and choose **Public file hosts → Catbox**.
2. Under **Uploads**, choose:
    - **Anonymous**: no account. put.gd can't delete these files later.
    - **With your Catbox userhash**: files are tied to your Catbox account and kept for good, and you can delete them from History. Copy the userhash from your Catbox account page, paste it into **Userhash** under **Credentials**, and click **Save to keychain** (**Use for this session** with **This session only**).
3. Click **Test connection**.

## Add Litterbox

1. Click **Add destination** and choose **Public file hosts → Litterbox (temporary)**.
2. Under **Expiry**, set **Delete after** to **1 hour**, **12 hours**, **24 hours** or **72 hours**.
3. Click **Test connection**.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/litterbox-light.avif 1368w, /_site/shots/litterbox-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/litterbox-dark.avif 1368w, /_site/shots/litterbox-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/litterbox-light.webp 1368w, /_site/shots/litterbox-light@2x.webp 2736w">
  <img src="/_site/shots/litterbox-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/litterbox-dark.webp 1368w, /_site/shots/litterbox-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a new Litterbox destination: Expiry with Delete after set to 24 hours, and Test connection.">
</picture>

History shows when each Litterbox link expires and stops offering it after that.

## What Test connection checks

**Test connection** uploads nothing, because an anonymous Catbox file can't be taken back. It only checks that the host answers. Your first real upload confirms the rest, including a Catbox userhash.

## Files that don't fit

put.gd checks each file against the host's limits before it sends anything. A file that's too large, or of a type the host refuses, isn't sent. The message gives the size and the limit, and names a saved destination that would take it. When you upload files you chose, the notice says **Upload didn't start**. The editor and the recording review warn you above **Upload** and offer **Upload to … instead**.

## Links

The links open the file itself, so **Copy as Markdown** shows a picture inline.

If the reply is lost after the whole file was sent, the upload's status is unknown: the file may already be on the host. **Retry upload** sends it again and may leave a second copy.
