# Backblaze B2

Connect a Backblaze B2 bucket so that put.gd uploads files there and copies a link for each upload. By the end of this walkthrough you will have created a bucket, generated a bucket-restricted application key and tested an upload in put.gd.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/b2-light.avif 1368w, /_site/shots/b2-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/b2-dark.avif 1368w, /_site/shots/b2-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/b2-light.webp 1368w, /_site/shots/b2-light@2x.webp 2736w">
  <img src="/_site/shots/b2-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/b2-dark.webp 1368w, /_site/shots/b2-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a Backblaze B2 destination: bucket, folder, who can open files, link domain and the application key fields.">
</picture>

!!! note "Before you start"
    - You need a [Backblaze](https://www.backblaze.com/) account with **B2 Cloud Storage** enabled. Backblaze includes 10 GB of free storage.
    - **Public vs. Private buckets on new accounts:** Backblaze allows **Public** buckets only after your account has payment history. New free accounts without billing history can still create a **Private** bucket and use **Private bucket: links that expire** in put.gd.
    - Use put.gd's dedicated **Backblaze B2** destination (native B2 API). In nightly builds B2's S3 API also works as an [S3-compatible service](destinations-s3.md#s3-compatible-services), with one small gap the S3 page explains.

## Step 1: Create a B2 bucket

1. Sign in to the Backblaze web console and open **B2 Cloud Storage → Buckets** in the left sidebar.
2. Click **Create a Bucket**.
3. Enter a **Bucket Unique Name** (6 to 63 letters, digits or hyphens; cannot start with `b2-`).
4. Under **Files in Bucket are**:
    - Choose **Public** for links that never expire (requires payment history on your Backblaze account).
    - Choose **Private** for expiring links (1 to 7 days).
5. Leave **Default Encryption** and **Object Lock** at their defaults unless you specifically need them (Object Lock prevents deleting files from History while locked).
6. Click **Create a Bucket**.

## Step 2: Create a restricted application key

Create an application key scoped **only to this bucket** instead of using your account's Master Application Key.

1. In the left sidebar, open **Application Keys** and click **Add a New Application Key**.
2. Enter a **Name of Key** such as `putgd-uploads`.
3. Under **Allow access to Bucket(s)**, select **only** the bucket you created in Step 1.
4. Under **Type of Access**, choose **Read and Write**.
    - Backblaze's **Read and Write** preset includes all capabilities put.gd needs: `listBuckets`, `listFiles`, `readFiles`, `writeFiles`, `deleteFiles`, plus `shareFiles` for private buckets.
5. Leave **File name prefix** empty (unless you restrict the key to the exact same subfolder you enter in put.gd's **Folder in bucket**).
6. Click **Create New Key**.
7. Immediately copy both **keyID** and **applicationKey** from the blue confirmation box. Backblaze displays **applicationKey** only once.

!!! tip "Use a key for just this bucket"
    Your account's Master Application Key also works with B2's native API, but it grants full control over every bucket and key on your account. A single-bucket key is much safer.

## Step 3: Optional — Connect a custom domain (Bandwidth Alliance)

For a **Public** bucket, you can optionally serve links from your own HTTPS domain (for example `https://i.example.com`) instead of `https://fNNN.backblazeb2.com/file/<bucket>/…`:

- Backblaze partners with **Cloudflare** (Bandwidth Alliance) for zero egress fees on traffic proxied through Cloudflare.
- Upload one test file (or inspect any file in your bucket) to see your bucket's friendly download hostname (`fNNN.backblazeb2.com`), point a proxied Cloudflare **CNAME** record to `fNNN.backblazeb2.com`, set Cloudflare's **SSL/TLS** encryption mode to **Full (strict)** (Backblaze does not serve files over plain HTTP, so Flexible mode fails), and configure a Cloudflare Transform Rule / URL Rewrite to prepend `/file/<bucket>` to incoming paths so visitors see clean URLs like `https://i.example.com/shot.png`. See [Backblaze's Cloudflare CDN guide](https://www.backblaze.com/docs/cloud-storage-deliver-public-backblaze-b2-content-through-cloudflare-cdn) for the full rule details.
- Enter `https://i.example.com` in put.gd's **Link domain** field below.

## Step 4: Configure put.gd

1. Open put.gd, go to **Destinations**, click **Add destination**, and choose **Backblaze B2**.
2. Fill in the form using your Backblaze values:

    | Backblaze console value | put.gd field | What to enter |
    | --- | --- | --- |
    | Bucket Unique Name | **Bucket** | Exact bucket name (under **Where files go**) |
    | Optional subfolder | **Folder in bucket** | Optional prefix such as `screenshots`; leave empty for the bucket root |
    | **Public** or **Private** | **Who can open files** | **Public bucket: links that never expire** or **Private bucket: links that expire** |
    | Expiry window | **Links last** | **1 to 7 days** (private buckets only) |
    | Optional custom CDN URL | **Link domain** | Optional `https://` base URL such as `https://i.example.com`—no user name/password, query string or fragment; put.gd appends your folder and file name (public buckets only) |
    | Application key **keyID** | **Application key ID** | Paste from Step 2 (under **Credentials**) |
    | Application key **applicationKey** | **Application key** | Paste from Step 2 (under **Credentials**) |

3. Under **Credentials**, choose **Credential storage** (**System keychain** or **This session only**), then click **Save to keychain** (or **Use for this session**).
4. Click **Test upload and link**.
5. Once the test passes, click **Make default**.

**System keychain** saves the key for next time. **This session only** keeps it in memory until put.gd closes. **Current key** shows what is saved, such as **Locked in the system keychain**. The steps for [unlocking saved credentials](destinations-s3.md#unlocking-saved-credentials) are the same as for S3.

**Advanced connection settings** holds **Connect timeout** (default 10 seconds) and **Request timeout** (default 600 seconds); most people can leave them at their defaults.

## What the test does

**Test upload and link** checks your key and tells you right away if a capability is missing or if the key is restricted to a different bucket. It then uploads a small synthetic text file, opens it through the same kind of link put.gd will copy, removes that exact file version, and starts and cancels a large-file upload.

If you chose **Public bucket: links that never expire** for a **Private** bucket, the test fails and tells you what to change.

## What your links look like

- **Public bucket:** `https://fNNN.backblazeb2.com/file/<bucket>/<name>`, or your **Link domain** followed by the file name. These links never expire.
- **Private bucket:** the same address with an authorization token appended (`?Authorization=…`). Without the token, Backblaze refuses access.

When a private link expires, the file stays in your bucket until you delete it from [History](history.md). To get a fresh link without uploading again, [renew it from History](history.md#when-a-link-expires).

Both public and private B2 buckets support [encrypted links](encrypted-links.md) (up to 2 GB public, up to 64 MB expiring) once **Test upload and link** passes.

## Common mistakes

- **Using the S3 destination for B2 on the stable release:** pick **Backblaze B2** under **Add destination**. The stable release can't upload through B2's S3-compatible endpoint; nightly builds can (see [S3-compatible services](destinations-s3.md#s3-compatible-services)).
- **Public bucket refused on a free account:** Backblaze blocks making a bucket public until your account has payment history. Leave the bucket **Private** and select **Private bucket: links that expire** in put.gd.
- **Link mode doesn't match bucket type:** If your bucket is **Private** in Backblaze, pick **Private bucket: links that expire** in put.gd (and vice versa).
- **Missing `shareFiles` capability:** If you created a custom-capability key via CLI or API for a private bucket, make sure `shareFiles` is included alongside `listBuckets`, `listFiles`, `readFiles`, `writeFiles` and `deleteFiles`.

## Good to know

- **File names:** put.gd never uploads over a visible file. When a name already exists, choose **Add a unique suffix** or **Skip duplicate names** in **Settings → Save & share → File names**. **Replace the checked object** isn't available on Backblaze.
- **Deleting:** **Delete from destination…** in [History](history.md) removes the exact uploaded file version without adding a hide marker.
- **File size limit:** Up to 10 TB per file.
