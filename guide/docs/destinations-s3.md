# Amazon S3 and compatible storage

Connect your own Amazon S3 bucket—or an S3-compatible storage service—so that put.gd uploads files there and copies a link for each upload. By the end of this walkthrough you will have created a bucket, set up a least-privilege IAM user and tested an upload in put.gd.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-light.avif 1368w, /_site/shots/storage-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-dark.avif 1368w, /_site/shots/storage-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-light.webp 1368w, /_site/shots/storage-light@2x.webp 2736w">
  <img src="/_site/shots/storage-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-dark.webp 1368w, /_site/shots/storage-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with an S3 bucket: S3 service, bucket, region, folder, upload access request, who can open files and link domain.">
</picture>

!!! note "Before you start"
    - You need an [Amazon Web Services (AWS)](https://aws.amazon.com/) account. S3 is billed based on storage and bandwidth used; light personal screenshot usage typically costs a few cents per month.
    - If you want a **custom domain** (such as `https://i.example.com`), put.gd requires `https://`. Amazon S3 doesn't serve HTTPS on a bare custom-domain CNAME by itself, so plan to front the bucket with **Amazon CloudFront** (recommended) or another CDN with a verified HTTPS origin.
    - Using **Cloudflare R2**, **Backblaze B2** or **Google Cloud Storage**? Use their dedicated destinations instead: [Cloudflare R2](destinations-r2.md), [Backblaze B2](destinations-b2.md) or [Google Cloud Storage](destinations-gcs.md) (nightly).

## Step 1: Create an S3 bucket

1. Sign in to the AWS Management Console and open **Amazon S3**.
2. Click **Create bucket**.
3. Choose an **AWS Region** close to you and note its region code (for example `us-east-1` or `eu-central-1`).
4. Enter a globally unique **Bucket name** (lowercase letters, digits and hyphens; avoid dots so standard virtual-hosted S3 URLs work cleanly).
5. Under **Object Ownership**, leave **ACLs disabled (recommended)** selected. This matches put.gd's default **Use bucket policy** setting.
6. Under **Block Public Access settings for this bucket**:
    - For a **private bucket with expiring links** or a **private bucket behind CloudFront**: leave **Block all public access** checked.
    - For **direct public S3 links**: uncheck **Block all public access** (or leave the two ACL-blocking boxes checked and uncheck only the two bucket-policy boxes) and check the acknowledgement box below it. Account-level or AWS Organizations **Block Public Access** settings override bucket-level settings—if your organization enforces them, keep the bucket private and use expiring links or CloudFront instead.
7. Leave the remaining defaults as they are and click **Create bucket**.

## Step 2: Choose how people open your files

Pick the access setup that matches how you want links to work. put.gd never modifies your bucket policy, ownership or DNS settings.

=== "Private (expiring links)"

    No bucket policy is needed. Keep **Block all public access** turned on in S3.

    In put.gd you will choose **Private bucket: links that expire** and pick a lifetime from **1 to 7 days**. Anyone with a link can open the file until it expires, and you can [renew an expired link from History](history.md#when-a-link-expires) without uploading again.

=== "Public bucket"

    Use a **dedicated bucket** for public uploads—never turn on public reads on a bucket that holds private files.

    1. Open your bucket in the S3 console and go to the **Permissions** tab.
    2. Under **Block public access (bucket settings)**, make sure bucket policies can grant public access (if **Object Ownership** is **ACLs disabled**, you can keep the two ACL-blocking checkboxes checked and clear only the two bucket-policy checkboxes). Note that account-level or AWS Organizations Block Public Access overrides bucket settings; if AWS refuses the policy below, use private expiring links or CloudFront instead.
    3. Scroll to **Bucket policy** and click **Edit**.
    4. Paste the policy below, replacing `YOUR-BUCKET` with your exact bucket name:

        ```json
        {
          "Version": "2012-10-17",
          "Statement": [
            {
              "Sid": "PublicReadGetObject",
              "Effect": "Allow",
              "Principal": "*",
              "Action": "s3:GetObject",
              "Resource": "arn:aws:s3:::YOUR-BUCKET/*"
            }
          ]
        }
        ```

    5. Click **Save changes**.

    This lets anyone read a file if they know its exact address, without allowing them to list the bucket.

=== "Custom domain (HTTPS)"

    put.gd's **Link domain** must be an `https://` base URL with no embedded credentials, query string or fragment. **Amazon CloudFront** with Origin Access Control is the recommended setup on AWS because it keeps direct S3 origin access private while delivering end-to-end HTTPS (still use a dedicated bucket, since anyone with an object's CloudFront URL can open it):

    1. Keep your S3 bucket **private** (**Block all public access** stays checked).
    2. In AWS, open **CloudFront** → **Create distribution**.
    3. Under **Origin domain**, choose your S3 bucket. Under **Origin access**, choose **Origin access control settings (recommended)**, create a new OAC, and apply the bucket policy CloudFront offers after creation.
    4. Under **Alternate domain name (CNAME)**, add your domain (for example `i.example.com`) and attach an **ACM** TLS certificate (issued in `us-east-1`).
    5. Point your DNS record (`CNAME` or `ALIAS`) for `i.example.com` to the CloudFront distribution domain name.
    6. In put.gd, set **Who can open files** to **Public bucket: links that never expire** and enter `https://i.example.com` in **Link domain** (put.gd appends your **Folder in bucket** and file name to this base address).

    !!! warning "Keep the origin connection encrypted"
        Don't put Cloudflare in **Flexible** SSL mode in front of an S3 CNAME bucket: Flexible mode leaves traffic between Cloudflare and S3 unencrypted, which weakens link integrity—especially for [encrypted links](encrypted-links.md). If you proxy through another CDN such as Cloudflare, point it at a verified HTTPS origin (for example CloudFront) with **Full (strict)** TLS validation.

## Step 3: Create a least-privilege IAM user and access key

Create a dedicated IAM user that can access **only this bucket** instead of using your AWS root account or an admin key.

1. In the AWS Management Console, open **IAM**.
2. In the left sidebar, choose **Policies**, then click **Create policy**.
3. Switch to the **JSON** tab and paste this policy, replacing `YOUR-BUCKET` in both places with your exact bucket name:

    ```json
    {
      "Version": "2012-10-17",
      "Statement": [
        {
          "Sid": "PutGdBucketChecks",
          "Effect": "Allow",
          "Action": [
            "s3:ListBucket",
            "s3:GetBucketVersioning"
          ],
          "Resource": "arn:aws:s3:::YOUR-BUCKET"
        },
        {
          "Sid": "PutGdObjectAccess",
          "Effect": "Allow",
          "Action": [
            "s3:GetObject",
            "s3:PutObject",
            "s3:DeleteObject",
            "s3:AbortMultipartUpload",
            "s3:ListMultipartUploadParts"
          ],
          "Resource": "arn:aws:s3:::YOUR-BUCKET/*"
        }
      ]
    }
    ```

4. Click **Next**, enter a **Policy name** such as `putgd-bucket-access`, and click **Create policy**.
5. In the left sidebar, choose **Users**, then click **Create user**.
6. Enter a **User name** such as `putgd-uploader`. Leave **Provide user access to the AWS Management Console** unchecked, then click **Next**.
7. Choose **Attach policies directly**, search for `putgd-bucket-access`, check its box, and click **Next** → **Create user**.
8. Open the new user, switch to the **Security credentials** tab, scroll to **Access keys**, and click **Create access key**.
9. Choose **Third-party service** (or **Application running outside AWS**), check the confirmation box, click **Next** → **Create access key**.
10. Copy both the **Access key** and **Secret access key** now. AWS shows the secret access key only once.

??? note "Extra permissions for ACLs or versioned buckets"
    - **If you select Request public read** in put.gd (only when bucket ACLs are turned on): add `"s3:PutObjectAcl"` to the `PutGdObjectAccess` statement.
    - **If your bucket has Versioning enabled**: add `"s3:ListBucketVersions"` to the bucket statement and `"s3:GetObjectVersion"`, `"s3:DeleteObjectVersion"` to the object statement so **Delete from destination…** in History can remove the exact uploaded version.
    - **`s3:ListBucket` is strongly recommended**: without it, S3 can answer a check for a missing file with HTTP 403, making a missing file look the same as a permission error.

## Step 4: Configure put.gd

1. Open put.gd, go to **Destinations**, click **Add destination**, and choose **Amazon S3 / S3-compatible**.
2. Fill in the form using the values from AWS:

    | AWS Console value | put.gd field | What to enter |
    | --- | --- | --- |
    | — | **S3 service** | **Amazon S3** |
    | Bucket name | **Bucket** | Only the bucket name (for example `my-screenshots`), with no URL or folder path |
    | AWS Region code | **Region** | Pick from the list (for example `us-east-1`) or type another region code |
    | Optional subfolder | **Folder in bucket** | Optional prefix such as `screenshots`; leave empty to upload to the bucket root |
    | Bucket access choice | **Who can open files** | **Public bucket: links that never expire** or **Private bucket: links that expire** |
    | Bucket policy vs. ACL | **Upload access request** | Leave on **Use bucket policy** (public buckets only) |
    | CloudFront / CDN URL | **Link domain** | Optional `https://` base URL such as `https://i.example.com`—no user name/password, query string or fragment; put.gd appends your folder and file name (public buckets only) |
    | Expiry window | **Links last** | **1 to 7 days** (private buckets only) |
    | IAM **Access key** | **Access key ID** | Paste from Step 3 (under **Credentials**) |
    | IAM **Secret access key** | **Secret access key** | Paste from Step 3 (under **Credentials**) |
    | Temporary STS token | **Session token** | Leave empty for standard IAM user keys |

3. Under **Credentials**, choose **Credential storage** (**System keychain** to remember the key across restarts, or **This session only** to keep it in memory until put.gd closes), then click **Save to keychain** (or **Use for this session**).
4. Click **Test upload and link**.
5. Once the test passes, click **Make default** to send your captures there.

## Links

**Who can open files** decides what kind of link put.gd copies:

- **Public bucket: links that never expire** is the default. Anyone can open the file at its address for as long as it exists.
    - **Upload access request** is **Use bucket policy** (default, sends no ACL so your bucket policy controls access) or **Request public read** (asks S3 to make each uploaded file public; the bucket must have ACLs enabled and your IAM policy must allow `s3:PutObjectAcl`).
    - **Link domain** sets the start of each link, such as `https://i.example.com`, with a live example shown below the field. Left empty, links use S3's own HTTPS address.
- **Private bucket: links that expire** signs each link locally so it works for **1 to 7 days** (set in **Links last**). The bucket stays private, and expiring links always use the S3 endpoint address (ignoring **Link domain**) and never send a public ACL.

Temporary STS credentials can stop a signed link from working earlier than the duration you chose. When a link expires, the file stays in your bucket and you can [renew the link from History](history.md#when-a-link-expires).

Both public and expiring S3 destinations also support [encrypted links](encrypted-links.md) (up to 2 GB with public links, up to 64 MB with expiring links) once **Test upload and link** passes.

## Credentials

- **System keychain** saves your access keys in your desktop's keychain for next time.
- **This session only** keeps them in memory until put.gd closes.

Keys never enter your settings file, History, logs or diagnostics.

## What the test does

**Test upload and link** runs only when you click it, using a small synthetic text file:

1. Uploads the test file and verifies it can be opened anonymously through the kind of link you chose.
2. With **Private bucket: links that expire**, confirms that opening the same file *without* the signature is refused.
3. Deletes the test file cleanly and probes starting and cancelling a multipart upload (for files over 64 MiB).
4. Checks whether your destination can open [encrypted links](encrypted-links.md).

If any step fails, the message names the permission or setting to check next.

## S3-compatible services

To connect MinIO, DigitalOcean Spaces, Wasabi, Scaleway, Ceph RGW, Garage or another S3-compatible host:

1. Set **S3 service** to **Other S3-compatible**.
2. Open **Advanced connection settings** and turn on **Use a custom endpoint**.
3. Enter the service's own HTTPS **Endpoint** (without a bucket name, folder path, or redirecting URL), and set **Region** to the region code your provider expects (for example `nyc3` or `us-east-1`).
4. Adjust **Addressing** if your provider requires **Bucket in URL path** instead of **Automatic** or **Bucket in hostname** (bucket names containing dots can't use hostname addressing).
5. Optionally set **Storage class** and timeout limits.

| Provider | What to use in put.gd |
| --- | --- |
| **Cloudflare R2** | Use the dedicated [Cloudflare R2](destinations-r2.md) destination. Existing S3 profiles pointing at R2 keep working and offer **Move to Cloudflare R2**. |
| **Backblaze B2** | Use the dedicated [Backblaze B2](destinations-b2.md) destination. In nightly builds B2's S3 API works too: choose **Other S3-compatible**, enter the bucket's S3 endpoint (such as `https://s3.us-west-001.backblazeb2.com`) and its region (`us-west-001`), and use an application key, not the master key. B2's S3 API refuses the conditional-write headers put.gd uses against overwrites, so put.gd checks each name itself just before it uploads; see the note below. |
| **Google Cloud Storage** | Use the dedicated [Google Cloud Storage](destinations-gcs.md) destination (nightly). |
| **Other S3-compatible hosts** | Choose **Other S3-compatible**. The service must support conditional writes (`If-None-Match`), which stop an upload from silently overwriting another file. |

!!! note "Backblaze B2 through its S3 API (nightly)"
    B2 refuses the conditional-write headers, so put.gd checks each name right before it uploads or deletes. If another app writes the same name in that moment, the file put.gd replaced stays in the bucket as an older version for as long as the bucket's lifecycle rules keep older versions. The [Backblaze B2](destinations-b2.md) destination doesn't have this gap. See [stable or nightly](index.md#stable-or-nightly).

!!! note "Garage and Zenko CloudServer"
    Garage and Zenko CloudServer accept conditional-write headers but ignore them. put.gd still checks each name before uploading, but if two apps upload the exact same name at the same moment, one can overwrite the other. If multiple apps upload to the same folder there, choose **Random names** (UUID style) under **Settings → Save & share → File names**. Also avoid `$ & , : = @` in file names or **Folder in bucket** on Garage.

## Common mistakes

- **Access denied when using Request public read:** New AWS S3 buckets disable ACLs by default. Switch **Upload access request** back to **Use bucket policy** and apply the bucket policy from Step 2 (or keep the bucket private with expiring links).
- **Test fails with public access allowed in Private bucket mode:** Turn on **Block all public access** on the bucket in AWS S3 and remove any public `allUsers` / `"Principal": "*"` bucket policy.
- **Wrong region:** Make sure **Region** in put.gd matches the exact AWS region code where you created the bucket (for example `eu-central-1`, not `us-east-1`).
- **Link domain rejected:** **Link domain** must be an `https://` base URL with no embedded user name or password, query string or fragment. put.gd appends your **Folder in bucket** (if set) and file name to it. If you don't have HTTPS on your custom domain yet, leave **Link domain** empty until CloudFront is active.
- **Extra slashes or dots in Folder in bucket:** Enter a plain prefix such as `screenshots` or `2026/shots`—don't include `.` or `..` path segments.

## Unlocking saved credentials

put.gd reads saved keys once when it starts. If your keyring is locked, your desktop asks you to unlock it then. To stop that, turn off **Unlock saved credentials when put.gd starts** in **Settings → General**.

If the keys aren't loaded, click **Unlock saved credentials** on the destination. Uploads and hotkeys never unlock the keyring themselves.

**Current key** shows only the first four characters of a saved access key ID. **Show** reveals the saved secret key after unlocking, and **Hide** clears it from the form.
