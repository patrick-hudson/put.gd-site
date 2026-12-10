# Google Cloud Storage

Upload to a Google Cloud Storage bucket and get a link for each file. You will create a bucket, give put.gd a key that can reach only that bucket, and test an upload.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gcs-light.avif 1368w, /_site/shots/gcs-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gcs-dark.avif 1368w, /_site/shots/gcs-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gcs-light.webp 1368w, /_site/shots/gcs-light@2x.webp 2736w">
  <img src="/_site/shots/gcs-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/gcs-dark.webp 1368w, /_site/shots/gcs-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a new Google Cloud Storage destination: Bucket, Folder in bucket, who can open files and the service account key.">
</picture>

!!! note "In nightly builds for now"
    Google Cloud Storage arrives in the next stable release. See [stable or nightly](index.md#stable-or-nightly).

## Before you start

- You need a [Google Cloud](https://console.cloud.google.com/) project with billing turned on. Light screenshot use costs a few cents a month, and Google's free tier covers some use in a few US regions.
- Some organizations block service account keys. If **Create new key** is blocked in Step 3, ask your Google Cloud administrator, or use [Google Drive](destinations-gdrive.md) or [Cloudflare R2](destinations-r2.md).

## Step 1: Create a bucket

1. Open the [Google Cloud Console](https://console.cloud.google.com/) and pick your project, or create one with **New Project**.
2. Open **Cloud Storage → Buckets** and click **Create**.
3. Enter a globally unique **Name**: lowercase letters, digits, hyphens or underscores.
4. Under **Choose where to store your data**, pick **Region** and a location close to you.
5. Leave the storage class on **Standard** and access control on **Uniform**.
6. **Enforce public access prevention on this bucket:** keep it checked for links that expire. Uncheck it only for a bucket you will make public.
7. Click **Create**.

## Step 2: Choose how people open your files

put.gd never changes your bucket's permissions.

=== "Private (expiring links)"

    Keep **Enforce public access prevention** on. Nothing else to do. In put.gd you will choose **Private bucket: links that expire**.

=== "Public bucket"

    !!! warning "Use a dedicated bucket for public links"
        `allUsers` with **Storage Object Viewer** lets anyone read and list every file in the bucket. Never grant it on a bucket that holds private files.

    1. Open the bucket and switch to the **Permissions** tab.
    2. Check that **Public access prevention** is **Not enforced (inherited)**. If your organization blocks public access, use expiring links instead.
    3. Click **Grant access**.
    4. Under **New principals**, enter `allUsers`.
    5. Under **Select a role**, choose **Cloud Storage → Storage Object Viewer**.
    6. Click **Save** and confirm **Allow public access**.

## Step 3: Create a service account and key

1. Open **IAM & Admin → Service Accounts** and click **Create service account**.
2. Enter a name such as `putgd-uploader` and click **Create and continue**.
3. Skip project permissions: click **Continue**, then **Done**.
4. Copy the service account's email address, such as `putgd-uploader@your-project.iam.gserviceaccount.com`.
5. Open **Cloud Storage → Buckets**, click your bucket and switch to **Permissions**.
6. Click **Grant access**, paste the email under **New principals**, choose **Cloud Storage → Storage Object User** and click **Save**.
7. Back in **IAM & Admin → Service Accounts**, open your service account's **Keys** tab.
8. Click **Add key → Create new key**, select **JSON** and click **Create**. Keep the downloaded file for the next step.

## Step 4: Configure put.gd

1. In put.gd, open **Destinations**, click **Add destination** and choose **Object storage → Google Cloud Storage**.
2. Fill in the form:

    | Google Cloud value | put.gd field | What to enter |
    | --- | --- | --- |
    | Bucket name | **Bucket** | The exact bucket name |
    | | **Folder in bucket** | Optional, such as `screenshots`. Empty means the bucket root |
    | Your choice in Step 2 | **Who can open files** | **Public bucket: links that never expire** (default) or **Private bucket: links that expire** |
    | | **Links last** | **1 to 7 days**, default 7 (private only) |
    | Downloaded `.json` key | **Service account key** | Click **Import key file…** or paste the JSON (under **Credentials**) |

3. Click **Save to keychain**. To keep the key only until put.gd closes, set **Credential storage** to **This session only** first; the button then reads **Use for this session**. With **System keychain**, you can then delete the downloaded file. With **This session only**, keep it: you need it again after put.gd closes.
4. Click **Test upload and link**.
5. When the test passes, click **Make default**.

The test uploads a small file, opens its link without signing in and deletes it. With expiring links it also checks that the file can't be opened without the link, which catches a bucket that is public by mistake. To unlock a saved key, see [unlocking saved credentials](destinations-s3.md#unlocking-saved-credentials).

## Links

- **Public bucket: links that never expire** (default): links look like `https://storage.googleapis.com/<bucket>/<name>`, or start with your **Link domain** when you set one.
- **Private bucket: links that expire**: links work for **1 to 7 days** and always use `storage.googleapis.com`. They include the service account's email address.

When a link expires, the file stays. [Renew it from History](history.md#when-a-link-expires) without uploading again.

Both kinds support [encrypted links](encrypted-links.md) and albums once **Test upload and link** passes.

## Common mistakes

- **Your organization blocks public access.** Keep the bucket private and use **Private bucket: links that expire**, or a custom domain through a load balancer (see Advanced).
- **Wrong JSON file.** put.gd needs a **service account** key, not an OAuth client file.
- **Project-wide roles.** You don't need them. Grant **Storage Object User** on the bucket only, so the key can touch only that bucket.

## Good to know

- **Deleting.** **Delete from destination…** in [History](history.md) deletes only the file put.gd uploaded, after checking it hasn't changed. Earlier versions on a versioned bucket stay. Soft delete, retention rules and caches can still keep a copy visible.
- **File size.** Up to 5 TiB per file.
- **Your key** never enters your settings file, History, logs or diagnostics.

## Advanced

??? note "Custom domain through a load balancer"
    Google Cloud Storage doesn't serve HTTPS on your own domain by itself, and put.gd needs `https://`. A load balancer with Cloud CDN keeps the bucket private and serves your domain over HTTPS. Use a dedicated bucket: anyone with a file's address on your domain can open it.

    1. Keep **Public access prevention** enforced on the bucket.
    2. In **Network Services → Load balancing**, create an **External Application Load Balancer** with a **Backend bucket** for your bucket and a **Google-managed SSL certificate** for your domain, such as `gcs.example.com`.
    3. Let the load balancer read the bucket privately, following Google's [private backend bucket guide](https://cloud.google.com/cdn/docs/configure-private-bucket-access).
    4. Point your domain's DNS `A` record at the load balancer's IP address.
    5. In put.gd, choose **Public bucket: links that never expire** and enter `https://gcs.example.com` in **Link domain**. It must start with `https://` and have no user name, password, `?` or `#`. put.gd adds your folder and the file name.

    Don't put Cloudflare in **Flexible** SSL mode in front of `c.storage.googleapis.com`: that leaves the last hop unencrypted, which matters most for encrypted links. Point Cloudflare at an HTTPS origin such as your load balancer, with **Full (strict)** TLS.

??? note "Bucket names, roles and connection settings"
    - Bucket names are 3 to 63 characters, start and end with a letter or digit, and can't contain an IP address or start with `goog`. Dotted names such as `i.example.com` need a verified domain.
    - **Storage Object User** covers what put.gd needs: create, read and delete files. **Storage Object Admin** also works. put.gd doesn't need to list the bucket.
    - **Advanced connection settings** holds **Storage class** (**Bucket default**, **Standard**, **Nearline**, **Coldline** or **Archive**), **Connect timeout** (default 10 seconds) and **Request timeout** (default 600 seconds).
