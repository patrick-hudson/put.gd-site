# Backblaze B2

Connect a Backblaze bucket so that put.gd uploads to it and gives you a link for each file. You will create the bucket and a key in Backblaze, then enter them in put.gd.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/b2-light.avif 1368w, /_site/shots/b2-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/b2-dark.avif 1368w, /_site/shots/b2-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/b2-light.webp 1368w, /_site/shots/b2-light@2x.webp 2736w">
  <img src="/_site/shots/b2-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/b2-dark.webp 1368w, /_site/shots/b2-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a Backblaze B2 destination: bucket, folder, who can open files, link domain and the application key fields.">
</picture>

## In the Backblaze console

1. Create the bucket. Its name needs 6 to 63 letters, digits or hyphens, and can't start with `b2-`.
    - Make it **public** for links that never expire. Backblaze allows this only once your account has payment history.
    - Leave it **private** for links that expire.
2. Create an **application key** for that bucket with these capabilities: `listBuckets`, `listFiles`, `readFiles`, `writeFiles` and `deleteFiles`. For a private bucket, add `shareFiles`.

!!! tip "Use a key for just this bucket"
    Your account's master key also works, but it can do everything on the account.

## In put.gd

1. In **Destinations**, click **Add destination** and choose **Backblaze B2**.
2. Under **Where files go**, enter the **Bucket**, and a **Folder in bucket** if you want one. Left empty, files go to the bucket root.
3. Under **Links**, set **Who can open files** to match your bucket:
    - **Public bucket: links that never expire**
    - **Private bucket: links that expire**, then choose how long in **Links last**, from 1 to 7 days.
4. For a public bucket, enter a **Link domain** if you have one. An example link shows below the field. A private bucket doesn't have this row.
5. Scroll to **Credentials** and enter the **Application key ID** and **Application key**.
6. Choose **Credential storage**, then click **Save to keychain** or **Use for this session**.
7. Click **Test upload and link**.

**System keychain** saves the key for next time. **This session only** keeps it until put.gd closes. **Current key** shows what is saved, such as **Locked in the system keychain**. The steps for [unlocking saved credentials](destinations-s3.md#unlocking-saved-credentials) are the same as for S3.

**Advanced connection settings** holds the connect timeout and the request timeout. They start at 10 seconds and 600 seconds, and most people can leave them alone.

## What the test does

The test checks your key and tells you if a capability is missing or the key is limited to another bucket. It then uploads a small made-up text file, opens it through the same kind of link you will get, removes that file, and starts and cancels a large upload.

If you chose public links for a private bucket, the test fails and says what to change.

## What your links look like

- **Public bucket:** `https://fNNN.backblazeb2.com/file/<bucket>/<name>`, or your link domain followed by the file name. These never expire.
- **Private bucket:** the same address with a token on the end. Without the token, Backblaze refuses the file.

When a private link expires, the file stays in the bucket until you delete it from [History](history.md). To get a fresh link without uploading again, [renew it from History](history.md#when-a-link-expires).

## Good to know

- Backblaze has to be set up as its own destination. Uploads through the S3 form fail.
- put.gd never uploads over a file you can see. When a name exists, choose **Add a unique suffix** or **Skip duplicate names** in **Settings → Save & share → File names**. **Replace the checked object** isn't available on Backblaze.
- A file can be up to 10 TB.
