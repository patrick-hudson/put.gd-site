# Backblaze B2

Upload to a Backblaze B2 bucket and get a link for each file. You will create a bucket, make a key that can reach only that bucket, and test an upload.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/b2-light.avif 1368w, /_site/shots/b2-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/b2-dark.avif 1368w, /_site/shots/b2-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/b2-light.webp 1368w, /_site/shots/b2-light@2x.webp 2736w">
  <img src="/_site/shots/b2-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/b2-dark.webp 1368w, /_site/shots/b2-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a Backblaze B2 destination: bucket, folder, who can open files, link domain and the application key fields.">
</picture>

!!! note "Before you start"
    - You need a [Backblaze](https://www.backblaze.com/) account with **B2 Cloud Storage** turned on. Backblaze includes 10 GB of free storage.
    - Backblaze allows **Public** buckets only once your account has payment history. A new free account can still use a **Private** bucket with links that expire.

## Step 1: Create a B2 bucket

1. Sign in to the Backblaze web console and open **B2 Cloud Storage → Buckets**.
2. Click **Create a Bucket**.
3. Enter a **Bucket Unique Name**: 6 to 63 letters, digits or hyphens, not starting with `b2-`.
4. Under **Files in Bucket are**, choose **Public** for links that never expire, or **Private** for links that expire after 1 to 7 days.
5. Leave **Default Encryption** and **Object Lock** as they are. Object Lock stops you deleting locked files from History.
6. Click **Create a Bucket**.

## Step 2: Create an application key

Make a key for **only this bucket**, not your Master Application Key.

1. Open **Application Keys** and click **Add a New Application Key**.
2. Enter a **Name of Key** such as `putgd-uploads`.
3. Under **Allow access to Bucket(s)**, select only the bucket from Step 1.
4. Under **Type of Access**, choose **Read and Write**.
5. Leave **File name prefix** empty.
6. Click **Create New Key**.
7. Copy both **keyID** and **applicationKey** now. Backblaze shows **applicationKey** only once.

## Step 3: Configure put.gd

1. In put.gd, open **Destinations**, click **Add destination** and choose **Object storage → Backblaze B2**.
2. Fill in the form:

    | Backblaze value | put.gd field | What to enter |
    | --- | --- | --- |
    | Bucket Unique Name | **Bucket** | The exact bucket name |
    | | **Folder in bucket** | Optional, such as `screenshots`. Empty means the bucket root |
    | **Public** or **Private** | **Who can open files** | **Public bucket: links that never expire** or **Private bucket: links that expire** |
    | | **Links last** | **1 to 7 days** (private buckets only) |
    | **keyID** | **Application key ID** | Under **Credentials** |
    | **applicationKey** | **Application key** | Under **Credentials** |

3. Click **Save to keychain**. To keep the key only until put.gd closes, set **Credential storage** to **This session only** first; the button then reads **Use for this session**.
4. Click **Test upload and link**.
5. When the test passes, click **Make default**.

The test checks your key, uploads a small file, opens its link and deletes it. If the key lacks a permission, is limited to another bucket, or the bucket is private while you chose public links, the message says what to change.

To unlock a saved key, see [unlocking saved credentials](destinations-s3.md#unlocking-saved-credentials).

## Links

- **Public bucket:** `https://fNNN.backblazeb2.com/file/<bucket>/<name>`, or your **Link domain** and the file name. These links never expire.
- **Private bucket:** the same address with a token on the end. Without the token, Backblaze refuses access.

When a private link expires, the file stays in your bucket. [Renew it from History](history.md#when-a-link-expires) to get a fresh link without uploading again.

Both kinds support [encrypted links](encrypted-links.md) once **Test upload and link** passes.

## Common mistakes

- **Public bucket refused on a free account.** Backblaze needs payment history first. Keep the bucket **Private** and choose **Private bucket: links that expire**.
- **Link type doesn't match the bucket.** A **Private** bucket needs **Private bucket: links that expire**, and a **Public** one needs **Public bucket: links that never expire**.
- **Using the S3 destination on the stable release.** Choose **Backblaze B2**. Only nightly builds can upload through B2's S3 address.

## Good to know

- **File names.** put.gd never uploads over a file. When a name is taken, choose **Add a unique suffix** or **Skip duplicate names** in **Settings → Save & share → File names**. **Replace the checked object** isn't available on Backblaze.
- **Deleting.** **Delete from destination…** in [History](history.md) removes the uploaded file itself.
- **File size.** Up to 10 TB per file.

## Advanced

??? note "Serve links from your own domain"
    For a **Public** bucket you can serve links from your own HTTPS domain, such as `https://i.example.com`, through Cloudflare. Backblaze and Cloudflare don't charge for traffic between them.

    1. Find your bucket's download host, `fNNN.backblazeb2.com`, in the link of any file in the bucket.
    2. In Cloudflare, add a proxied **CNAME** record for your domain pointing to that host.
    3. Set Cloudflare's **SSL/TLS** mode to **Full (strict)**. Backblaze doesn't serve plain HTTP, so **Flexible** fails.
    4. Add a Cloudflare rule that puts `/file/<bucket>` in front of each path, so links read `https://i.example.com/shot.png`. [Backblaze's Cloudflare guide](https://www.backblaze.com/docs/cloud-storage-deliver-public-backblaze-b2-content-through-cloudflare-cdn) has the details.
    5. In put.gd, enter `https://i.example.com` in **Link domain** and test again. It must start with `https://` and have no user name, password, `?` or `#`.

??? note "Key permissions and timeouts"
    - The **Read and Write** preset has every permission put.gd needs: `listBuckets`, `listFiles`, `readFiles`, `writeFiles` and `deleteFiles`, plus `shareFiles` for private buckets. A key you made from the command line needs the same list.
    - A **File name prefix** on the key works only if it matches put.gd's **Folder in bucket** exactly.
    - The Master Application Key also works, but it controls every bucket on your account.
    - **Advanced connection settings** holds **Connect timeout** (default 10 seconds) and **Request timeout** (default 600 seconds).
    - In nightly builds, B2's S3 API also works as an [S3-compatible service](destinations-s3.md#s3-compatible-services), with one small gap that page explains.
