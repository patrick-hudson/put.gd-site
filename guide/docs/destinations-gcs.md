# Google Cloud Storage

Connect a Google Cloud Storage bucket so put.gd uploads there and copies a link. Create the bucket and service account key in Google Cloud, then enter them in put.gd.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-light.avif 1368w, /_site/shots/storage-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-dark.avif 1368w, /_site/shots/storage-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-light.webp 1368w, /_site/shots/storage-light@2x.webp 2736w">
  <img src="/_site/shots/storage-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-dark.webp 1368w, /_site/shots/storage-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page in put.gd, showing an S3 bucket and the Add destination button below the list where you add Google Cloud Storage.">
</picture>

!!! note "In nightly builds for now"
    Google Cloud Storage arrives in the next stable release. See [stable or nightly](index.md#stable-or-nightly).

## In the Google Cloud Console

1. Create or choose a bucket. Names need 3–63 lowercase letters, digits, hyphens or underscores (up to 222 for domain-verified dotted names, labels ≤ 63), starting and ending with a letter or digit, with no `..`, `.-`, `-.`, IP address, leading `goog`, or `google`/`g00gle`/`g0ogle`/`go0gle`.
    - For direct public links, set a dedicated bucket's public access prevention to inherited (where organization policy allows) and grant `allUsers` **Storage Object Viewer**.
    - Otherwise—or when organization policy enforces public access prevention—keep the bucket private and use a CDN/load balancer **Link domain** or expiring links.
2. Create a **service account** with object-level access on that bucket, such as **Storage Object User** or **Storage Object Admin** (`storage.objects.create`, `storage.objects.get`, `storage.objects.delete`). `storage.buckets.get`, `storage.objects.list` and project-wide roles aren't needed.
3. Under the service account's **Keys** tab, create and download a **JSON** key.

!!! warning "Use a dedicated bucket for public links"
    Granting `allUsers` **Storage Object Viewer** lets anyone read and list every file in it. Never grant it on a bucket with private files.

## In put.gd

1. In **Destinations**, click **Add destination** → **Google Cloud Storage**.
2. Under **Where files go**, enter **Bucket** and an optional **Folder in bucket** (empty uses the root).
3. Under **Links**, set **Who can open files**:
    - **Public bucket: links that never expire** (default), for a public bucket or a private bucket behind a **Link domain**.
    - **Private bucket: links that expire**, then set **Links last** (1–7 days, default 7).
4. For non-expiring links, enter **Link domain** if used (e.g. `https://gcs.example.com`). Expiring links hide this row.
5. Under **Credentials**, paste the JSON into **Service account key** or click **Import key file…**.
6. Choose **Credential storage**, then click **Save to keychain** or **Use for this session**.
7. Click **Test upload and link**.

**System keychain** saves the key; **This session only** keeps it in memory until quit. **Service account** shows status (such as **Locked in the system keychain**), never key contents. [Unlocking saved credentials](destinations-s3.md#unlocking-saved-credentials) matches S3.

**Advanced connection settings** has **Storage class** (**Bucket default**, **Standard**, **Nearline**, **Coldline**, **Archive**), **Connect timeout** (10 seconds) and **Request timeout** (600 seconds).

## Links

- **Public bucket:** `https://storage.googleapis.com/<bucket>/<name>`, or `https://<domain>/<name>` with **Link domain**. Never expires.
- **Private bucket:** V4 signed link on `https://storage.googleapis.com/<bucket>/<name>`, ignoring **Link domain**, valid 1–7 days. Google's V4 format includes the service account's email in the query parameters.

put.gd never changes bucket IAM. Expiring links don't delete files; [renew them from History](history.md#when-a-link-expires).

## What the test does

**Test upload and link** uploads a small test file, opens its link, deletes it, and starts and cancels a resumable upload without sending large-file bytes. For expiring links, it also confirms unsigned access to that file is refused (not IAM for other objects).

## Good to know

- **Encrypted links and albums.** Both modes support [encrypted links](encrypted-links.md) (up to 2 GB public, 64 MB expiring) and albums once **Test upload and link** passes its HTML viewer check.
- **Deleting.** **Delete from destination…** in [History](history.md) checks the file hasn't changed and deletes only put.gd's uploaded version, without making it noncurrent on versioned buckets (earlier versions stay). Soft-delete, retention policies, object holds and caches can still affect purge or visibility.
- **Limits and privacy.** Files up to 5 TB. Service account JSON keys never enter settings, History, logs or diagnostics.
