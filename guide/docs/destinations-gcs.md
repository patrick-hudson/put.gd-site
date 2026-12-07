# Google Cloud Storage

Connect a Google Cloud Storage bucket so that put.gd uploads files there and copies a link for each upload. By the end of this walkthrough you will have created a bucket, set up a least-privilege service account key and tested an upload in put.gd.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-light.avif 1368w, /_site/shots/storage-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-dark.avif 1368w, /_site/shots/storage-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-light.webp 1368w, /_site/shots/storage-light@2x.webp 2736w">
  <img src="/_site/shots/storage-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-dark.webp 1368w, /_site/shots/storage-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page in put.gd, showing an S3 bucket and the Add destination button below the list where you add Google Cloud Storage.">
</picture>

!!! note "In nightly builds for now"
    Google Cloud Storage arrives in the next stable release. See [stable or nightly](index.md#stable-or-nightly).

## Before you start

- You need a [Google Cloud](https://console.cloud.google.com/) project with a billing account linked. Google Cloud Storage is usage-billed (Google Cloud's Always Free tier covers modest usage in select US regions; light personal screenshot usage typically costs a few cents per month).
- If you want a **custom domain** (such as `https://gcs.example.com`), put.gd requires `https://`. Google Cloud Storage doesn't serve HTTPS on a bare CNAME bucket by itself, so plan to front the bucket with **Cloud Load Balancing + Cloud CDN** (recommended for end-to-end HTTPS).

## Step 1: Create a project and bucket

1. Open the [Google Cloud Console](https://console.cloud.google.com/).
2. Click the project selector in the top bar, choose **New Project** (or select an existing project), name it (for example `put-gd-uploads`), and click **Create**.
3. Open **Billing** in the navigation menu and link a billing account to the project if you haven't already.
4. Open **Cloud Storage → Buckets** and click **Create**.
5. Enter a globally unique **Name** for the bucket:
    - 3 to 63 lowercase letters, digits, hyphens or underscores (up to 222 characters for domain-verified dotted names such as `i.example.com`, each label up to 63 characters).
    - Must start and end with a letter or digit, and cannot contain `..`, `.-`, `-.`, an IP address, a leading `goog`, or `google` / `g00gle` variants.
6. Under **Choose where to store your data**, pick **Region** (lowest cost, best behind a CDN or for one region) or **Multi-region**, then choose a location close to you.
7. Under **Choose a storage class for your data**, leave **Standard** selected.
8. Under **Choose how to control access to objects**:
    - Leave **Uniform** bucket-level access selected (recommended; put.gd never uses legacy object ACLs).
    - **Enforce public access prevention on this bucket**:
        - Keep **checked** for **Private bucket: links that expire** or a private bucket behind **Cloud Load Balancing / Cloud CDN**.
        - **Uncheck** only if you want direct public `storage.googleapis.com` links on a dedicated public bucket.
9. Click **Create** (confirm the public access dialog if you unchecked prevention).

## Step 2: Choose how people open your files

put.gd never changes your bucket's IAM permissions. Set up access in Google Cloud to match the link mode you want:

=== "Private (expiring links)"

    Keep **Enforce public access prevention** turned on. No public IAM binding is needed.

    In put.gd, choose **Private bucket: links that expire** and pick **1 to 7 days** under **Links last**. put.gd signs V4 links locally with your service account key, and you can [renew an expired link from History](history.md#when-a-link-expires) without uploading again.

=== "Public bucket"

    !!! warning "Use a dedicated bucket for public links"
        Granting `allUsers` **Storage Object Viewer** lets anyone on the internet read and list every file in that bucket. Never grant it on a bucket that holds private files.

    1. Open your bucket in **Cloud Storage → Buckets** and switch to the **Permissions** tab.
    2. Confirm **Public access prevention** is **Not enforced (inherited)** (organization policies on Workspace/company accounts may block public access; if so, use expiring links or a CDN instead).
    3. Click **Grant access**.
    4. Under **New principals**, enter `allUsers`.
    5. Under **Select a role**, choose **Cloud Storage → Storage Object Viewer**.
    6. Click **Save** and confirm **Allow public access**.

    Direct links look like `https://storage.googleapis.com/<bucket>/<name>`.

=== "Custom domain (HTTPS)"

    put.gd's **Link domain** must be an `https://` base URL with no embedded credentials, query string or fragment. **Cloud Load Balancing + Cloud CDN** is the recommended setup on Google Cloud because it keeps direct GCS origin access private while delivering end-to-end HTTPS:

    !!! warning "Use a dedicated bucket for custom-domain public links"
        Public access prevention blocks direct `storage.googleapis.com` reads, not reads through your load balancer. Anyone who knows an object's custom-domain URL can open it—use a dedicated bucket with no unrelated private files.

    1. Keep the bucket private with **Public access prevention** enforced.
    2. In Google Cloud Console, open **Network Services → Load balancing** and create an **External Application Load Balancer** with a **Backend bucket** pointing to your GCS bucket, attaching a **Google-managed SSL certificate** for your domain (for example `gcs.example.com`).
    3. Grant **Cloud Storage → Storage Object Viewer** on your bucket to your project's load-balancer / Cloud CDN service account (following Google Cloud's [private backend bucket guide](https://cloud.google.com/cdn/docs/configure-private-bucket-access)) so the load balancer can read objects privately without exposing the bucket publicly.
    4. Point your DNS `A` record for `gcs.example.com` to the load balancer's IP address.
    5. In put.gd, choose **Public bucket: links that never expire** and enter `https://gcs.example.com` in **Link domain** (put.gd appends your **Folder in bucket** and file name to this base address).

    !!! warning "Keep the origin connection encrypted"
        Google Cloud Storage's `c.storage.googleapis.com` CNAME endpoint does not serve HTTPS with a custom certificate. Don't put Cloudflare in **Flexible** SSL mode in front of `c.storage.googleapis.com`, because Flexible mode leaves the origin hop unencrypted and weakens link integrity—especially for [encrypted links](encrypted-links.md). Use Cloud Load Balancing + Cloud CDN for end-to-end HTTPS (or proxy Cloudflare to a verified HTTPS origin such as Cloud Load Balancing with **Full (strict)** TLS).

## Step 3: Create a least-privilege service account and JSON key

Grant object-level access **only on this one bucket**, not across the entire project.

!!! note "Organization policies on service account keys"
    Newer Google Cloud organizations disable service-account key creation by default (`iam.disableServiceAccountKeyCreation`). If **Create new key** is blocked in your organization, ask your Google Cloud administrator about your organization's policy or choose another destination such as [Google Drive](destinations-gdrive.md) or [Cloudflare R2](destinations-r2.md).

1. In the Google Cloud Console, open **IAM & Admin → Service Accounts**.
2. Click **Create service account**.
3. Enter a **Service account name** (for example `putgd-uploader`) and click **Create and continue**.
4. Skip project-wide permissions: click **Continue**, then click **Done**.
5. Copy the new service account's email address from the list (for example `putgd-uploader@your-project.iam.gserviceaccount.com`).
6. Open **Cloud Storage → Buckets**, click your bucket, and switch to the **Permissions** tab.
7. Click **Grant access**:
    - Under **New principals**, paste the service account's email address.
    - Under **Select a role**, choose **Cloud Storage → Storage Object User** (grants `storage.objects.create`, `storage.objects.get` and `storage.objects.delete` on this bucket only; **Storage Object Admin** also works). `storage.buckets.get`, `storage.objects.list` and project-wide roles are not needed.
    - Click **Save**.
8. Go back to **IAM & Admin → Service Accounts**, click your service account, and open the **Keys** tab.
9. Click **Add key → Create new key**, select **JSON**, and click **Create**.
10. Save the downloaded `.json` key file temporarily—you'll import it into put.gd in the next step, then you can delete the downloaded copy once it is stored in your keychain.

## Step 4: Configure put.gd

1. Open put.gd, go to **Destinations**, click **Add destination**, and choose **Google Cloud Storage**.
2. Fill in the form using your Google Cloud values:

    | Google Cloud Console value | put.gd field | What to enter |
    | --- | --- | --- |
    | Bucket name | **Bucket** | Exact bucket name (under **Where files go**) |
    | Optional subfolder | **Folder in bucket** | Optional prefix such as `screenshots`; leave empty for the bucket root |
    | Access choice from Step 2 | **Who can open files** | **Public bucket: links that never expire** (default) or **Private bucket: links that expire** |
    | CDN / custom domain URL | **Link domain** | Optional `https://` base URL such as `https://gcs.example.com`—no user name/password, query string or fragment; put.gd appends your folder and file name (public mode only) |
    | Expiry window | **Links last** | **1 to 7 days**, default 7 (private mode only) |
    | Downloaded `.json` key | **Service account key** | Click **Import key file…** or paste the JSON text (under **Credentials**) |

3. Under **Credentials**, choose **Credential storage** (**System keychain** or **This session only**), then click **Save to keychain** (or **Use for this session**).
4. Optional: open **Advanced connection settings** if you want to override **Storage class** (**Bucket default**, **Standard**, **Nearline**, **Coldline**, **Archive**), **Connect timeout** (default 10 seconds) or **Request timeout** (default 600 seconds).
5. Click **Test upload and link**.
6. Once the test passes, click **Make default**.

**System keychain** saves the key for next time; **This session only** keeps it in memory until put.gd closes. **Service account** shows status (such as **Locked in the system keychain**), never the key contents. See [unlocking saved credentials](destinations-s3.md#unlocking-saved-credentials).

## Links

- **Public bucket: links that never expire** (default): links are `https://storage.googleapis.com/<bucket>/<name>`, or `https://<domain>/<name>` when **Link domain** is set. Works for a public bucket or a private bucket behind a CDN/load balancer **Link domain**.
- **Private bucket: links that expire**: put.gd signs V4 links locally on `https://storage.googleapis.com/<bucket>/<name>`, ignoring **Link domain**, valid for **1 to 7 days**. Google's V4 format includes the service account's email address in the query parameters.

Expiring links don't delete files when they expire; [renew them from History](history.md#when-a-link-expires) without uploading again.

## What the test does

**Test upload and link** uploads a small test file, opens its link anonymously, deletes it, and starts and cancels a resumable upload without sending large-file bytes. In **Private bucket: links that expire** mode, it also confirms that unsigned access to that test file is refused (HTTP 401/403), catching an accidentally public bucket.

## Common mistakes

- **Organization policy blocks public access:** Google Workspace or company organizations often enforce `iam.allowedPolicyMemberDomains` or Public Access Prevention. Keep the bucket private and use **Private bucket: links that expire** or a **Cloud Load Balancer + Cloud CDN** custom domain instead.
- **Importing the wrong JSON file:** Google Cloud Storage requires a **Service Account** JSON key (`"type": "service_account"`), not an OAuth Desktop client JSON.
- **Invalid Link domain:** **Link domain** must be an `https://` base URL with no embedded user name or password, query string or fragment. put.gd appends your **Folder in bucket** (if set) and file name to it. Use Cloud Load Balancing + Cloud CDN to serve HTTPS on your custom domain.
- **Granting permissions at the project level:** You don't need project-wide IAM roles. Grant **Storage Object User** directly on the bucket's **Permissions** tab so the key can only touch that one bucket.

## Good to know

- **Encrypted links and albums.** Both modes support [encrypted links](encrypted-links.md) (up to 2 GB public, up to 64 MB expiring) and albums once **Test upload and link** passes its HTML viewer check.
- **Deleting.** **Delete from destination…** in [History](history.md) verifies the file hasn't changed and deletes only put.gd's uploaded version, without making it noncurrent on versioned buckets (earlier versions stay). Soft-delete, retention policies, object holds and caches can still affect purge or visibility.
- **Limits and privacy.** Files up to 5 TiB. Service account JSON keys never enter your settings file, History, logs or diagnostics.
