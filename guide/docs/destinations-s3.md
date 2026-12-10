# Amazon S3 and compatible storage

Upload to your own Amazon S3 bucket, or another S3-compatible service, and get a link for each file. You will create a bucket, give put.gd a key that can reach only that bucket, and test an upload.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-light.avif 1368w, /_site/shots/storage-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-dark.avif 1368w, /_site/shots/storage-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-light.webp 1368w, /_site/shots/storage-light@2x.webp 2736w">
  <img src="/_site/shots/storage-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/storage-dark.webp 1368w, /_site/shots/storage-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with an S3 bucket: S3 service, bucket, region, folder, upload access request, who can open files and link domain.">
</picture>

!!! note "Before you start"
    - You need an [Amazon Web Services (AWS)](https://aws.amazon.com/) account. S3 bills for storage and bandwidth; light screenshot use costs a few cents a month.
    - For a custom domain such as `https://i.example.com`, plan to put **Amazon CloudFront** in front of the bucket. S3 alone doesn't serve HTTPS on your own domain, and put.gd needs `https://`.
    - On Cloudflare R2, Backblaze B2 or Google Cloud Storage, use their own destinations: [Cloudflare R2](destinations-r2.md), [Backblaze B2](destinations-b2.md) or [Google Cloud Storage](destinations-gcs.md) (nightly).
    - On MinIO, Wasabi or another S3-compatible service, skip the AWS steps: follow [S3-compatible services](#s3-compatible-services), then [Step 4: Configure put.gd](#step-4-configure-putgd).

## Step 1: Create an S3 bucket

1. Sign in to the AWS Management Console and open **Amazon S3**.
2. Click **Create bucket**.
3. Choose an **AWS Region** close to you and note its region code (for example `us-east-1` or `eu-central-1`).
4. Enter a globally unique **Bucket name**: lowercase letters, digits and hyphens. Avoid dots.
5. Under **Object Ownership**, leave **ACLs disabled (recommended)** selected. This matches put.gd's default **Use bucket policy** setting.
6. Under **Block Public Access settings for this bucket**:
    - For a **private bucket with expiring links** or a **private bucket behind CloudFront**: leave **Block all public access** checked.
    - For **direct public S3 links**: uncheck **Block all public access** and check the acknowledgement box below it. If your AWS account or organization blocks public access for every bucket, keep this bucket private and use expiring links or CloudFront.
7. Leave the remaining defaults as they are and click **Create bucket**.

## Step 2: Choose how people open your files

Pick how links should work. put.gd never changes your bucket policy, ownership or DNS.

=== "Private (expiring links)"

    No bucket policy is needed. Keep **Block all public access** turned on in S3.

    In put.gd you will choose **Private bucket: links that expire** and pick a lifetime from **1 to 7 days**. Anyone with a link can open the file until it expires, and you can [renew an expired link from History](history.md#when-a-link-expires) without uploading again.

=== "Public bucket"

    Use a **dedicated bucket** for public uploads. Never make a bucket that holds private files public.

    1. Open your bucket in the S3 console and go to the **Permissions** tab.
    2. Under **Block public access (bucket settings)**, make sure bucket policies can grant public access. You can keep the two ACL boxes checked and clear only the two bucket-policy boxes. If AWS refuses the policy below, your account blocks public access: use expiring links or CloudFront.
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

    **Amazon CloudFront** with Origin Access Control keeps the bucket private and serves your domain over HTTPS. Still use a dedicated bucket: anyone with a file's CloudFront address can open it.

    1. Keep your S3 bucket **private** (**Block all public access** stays checked).
    2. In AWS, open **CloudFront** → **Create distribution**.
    3. Under **Origin domain**, choose your S3 bucket. Under **Origin access**, choose **Origin access control settings (recommended)**, create a new OAC, and apply the bucket policy CloudFront offers after creation.
    4. Under **Alternate domain name (CNAME)**, add your domain (for example `i.example.com`) and attach an **ACM** TLS certificate (issued in `us-east-1`).
    5. Point your DNS record (`CNAME` or `ALIAS`) for `i.example.com` to the CloudFront distribution domain name.
    6. In put.gd, set **Who can open files** to **Public bucket: links that never expire** and enter `https://i.example.com` in **Link domain**.

    !!! warning "Keep the origin connection encrypted"
        Don't put Cloudflare in **Flexible** SSL mode in front of an S3 bucket. Flexible mode leaves the traffic between Cloudflare and S3 unencrypted, which matters most for [encrypted links](encrypted-links.md). If you use another CDN, point it at an HTTPS origin such as CloudFront with **Full (strict)** TLS.

## Step 3: Create a least-privilege IAM user and access key

Create an IAM user that can reach **only this bucket**. Don't use your root account or an admin key.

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
    - **Keep `s3:ListBucket`.** Without it, S3 can report a missing file as a permission error.

## Step 4: Configure put.gd

1. Open put.gd, go to **Destinations**, click **Add destination**, and choose **Object storage → Amazon S3 / S3-compatible**.
2. Fill in the form with the values from AWS:

    | AWS Console value | put.gd field | What to enter |
    | --- | --- | --- |
    | | **S3 service** | **Amazon S3** |
    | Bucket name | **Bucket** | Only the bucket name (for example `my-screenshots`), with no URL or folder path |
    | AWS Region code | **Region** | Pick from the list (for example `us-east-1`) or type another region code |
    | Optional subfolder | **Folder in bucket** | Optional prefix such as `screenshots`; leave empty to upload to the bucket root |
    | Bucket access choice | **Who can open files** | **Public bucket: links that never expire** or **Private bucket: links that expire** |
    | Bucket policy vs. ACL | **Upload access request** | Leave on **Use bucket policy** (public buckets only) |
    | CloudFront / CDN URL | **Link domain** | Optional, public buckets only. See [Links](#links) |
    | Expiry window | **Links last** | **1 to 7 days** (private buckets only) |
    | IAM **Access key** | **Access key ID** | Paste from Step 3 (under **Credentials**) |
    | IAM **Secret access key** | **Secret access key** | Paste from Step 3 (under **Credentials**) |
    | Temporary STS token | **Session token** | Leave empty for standard IAM user keys |

3. Under **Credentials**, click **Save to keychain**. To keep the keys only until put.gd closes, set **Credential storage** to **This session only** first; the button then reads **Use for this session**.
4. Click **Test upload and link**.
5. When the test passes, click **Make default**.

## Links

**Who can open files** decides what kind of link put.gd copies:

- **Public bucket: links that never expire** is the default. Anyone can open the file at its address for as long as it exists.
    - **Upload access request** is **Use bucket policy** (default: your bucket policy controls access) or **Request public read** (makes each file public; needs bucket ACLs turned on and `s3:PutObjectAcl`).
    - **Link domain** sets the start of each link, such as `https://i.example.com`. It must start with `https://` and have no user name, password, `?` or `#`. put.gd adds your **Folder in bucket** and the file name, and shows an example below the field. Left empty, links use S3's own address.
- **Private bucket: links that expire** makes links that work for **1 to 7 days** (set in **Links last**). The bucket stays private, and these links always use S3's own address.

Temporary STS keys can end a link sooner than you chose. When a link expires, the file stays in your bucket and you can [renew the link from History](history.md#when-a-link-expires).

Both kinds also support [encrypted links](encrypted-links.md) once **Test upload and link** passes.

## Credentials

- **System keychain** saves your access keys in your desktop's keychain for next time.
- **This session only** keeps them in memory until put.gd closes.

Keys never enter your settings file, History, logs or diagnostics.

## What the test does

**Test upload and link** uploads a small text file, opens it through the kind of link you chose and deletes it. With expiring links it also checks that the file can't be opened without the link. It checks that large uploads can start, and whether the destination can open [encrypted links](encrypted-links.md). If a step fails, the message names the permission or setting to check.

## Common mistakes

- **Access denied with Request public read.** New S3 buckets have ACLs turned off. Switch **Upload access request** back to **Use bucket policy** and add the bucket policy from Step 2.
- **Private test fails because the bucket is public.** Turn on **Block all public access** and remove any public `"Principal": "*"` bucket policy.
- **Wrong region.** **Region** must match the bucket's region exactly, for example `eu-central-1`.
- **Link domain rejected.** See the rule under [Links](#links). Leave the field empty until your domain serves HTTPS.
- **Dots in Folder in bucket.** Enter a plain prefix such as `screenshots` or `2026/shots`, with no `.` or `..` segments.

## Unlocking saved credentials

put.gd reads saved keys once when it starts. If your keyring is locked, your desktop asks you to unlock it then. To stop that, turn off **Unlock saved credentials when put.gd starts** in **Settings → General**.

If the keys aren't loaded, click **Unlock saved credentials** on the destination. Uploads and hotkeys never unlock the keyring themselves.

**Current key** shows only the first four characters of a saved access key ID. The eye button in **Secret access key** shows the key you typed, or the saved key once it's unlocked. Hiding it clears a saved key from the form.

## S3-compatible services

For MinIO, DigitalOcean Spaces, Wasabi, Scaleway, Ceph RGW, Garage or another S3-compatible host:

1. Set **S3 service** to **Other S3-compatible**. put.gd opens **Advanced connection settings** and turns on **Use a custom endpoint** for you.
2. Enter the service's HTTPS **Endpoint**, with no bucket name or folder, and the **Region** your provider uses (for example `nyc3`).
3. If your provider needs it, set **Addressing** to **Bucket in URL path**. Bucket names with dots need it too.
4. Set **Storage class** and timeouts if you need to.

| Provider | What to use in put.gd |
| --- | --- |
| **Cloudflare R2** | Use the dedicated [Cloudflare R2](destinations-r2.md) destination. Existing S3 profiles pointing at R2 keep working and offer **Move to Cloudflare R2**. |
| **Backblaze B2** | Use the dedicated [Backblaze B2](destinations-b2.md) destination. In nightly builds B2's S3 API works too: choose **Other S3-compatible**, enter the bucket's S3 endpoint (such as `https://s3.us-west-001.backblazeb2.com`) and its region (`us-west-001`), and use an application key, not the master key. See the note below. |
| **Google Cloud Storage** | Use the dedicated [Google Cloud Storage](destinations-gcs.md) destination (nightly). |
| **Other S3-compatible hosts** | Choose **Other S3-compatible**. The service must support conditional writes (`If-None-Match`), which stop an upload from silently overwriting another file. |

??? note "Backblaze B2 through its S3 API (nightly)"
    B2 refuses the conditional-write headers, so put.gd checks each name right before it uploads or deletes. If another app writes the same name in that moment, the file put.gd replaced stays in the bucket as an older version for as long as the bucket's lifecycle rules keep older versions. The [Backblaze B2](destinations-b2.md) destination doesn't have this gap. See [stable or nightly](index.md#stable-or-nightly).

??? note "Garage and Zenko CloudServer"
    Garage and Zenko CloudServer accept conditional-write headers but ignore them. put.gd still checks each name before uploading, but if two apps upload the exact same name at the same moment, one can overwrite the other. If multiple apps upload to the same folder there, choose **Random names** (UUID style) under **Settings → Save & share → File names**. Also avoid `$ & , : = @` in file names or **Folder in bucket** on Garage.
