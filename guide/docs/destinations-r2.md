# Cloudflare R2

Connect a Cloudflare R2 bucket so that put.gd uploads files there and copies a link for each upload. By the end of this walkthrough you will have created an R2 bucket, scoped a single-bucket API token and tested an upload in put.gd.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/r2-light.avif 1368w, /_site/shots/r2-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/r2-dark.avif 1368w, /_site/shots/r2-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/r2-light.webp 1368w, /_site/shots/r2-light@2x.webp 2736w">
  <img src="/_site/shots/r2-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/r2-dark.webp 1368w, /_site/shots/r2-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a new Cloudflare R2 destination: Account ID, Jurisdiction, Bucket, Folder in bucket, who can open files and the access key fields.">
</picture>

!!! note "Before you start"
    - You need a [Cloudflare](https://dash.cloudflare.com/) account with **R2 Object Storage** enabled. Cloudflare requires a payment method on file to activate R2, though it includes a generous free tier and charges zero egress bandwidth fees.
    - If you want links on **your own custom domain** (such as `https://i.example.com`), add your domain to Cloudflare DNS and verify its nameservers at your registrar first.
    - Don't have a domain on Cloudflare? You can still use **Private bucket: links that expire** (no domain required) or Cloudflare's built-in `r2.dev` **Public Development URL**.

## Step 1: Create an R2 bucket

1. Sign in to the Cloudflare dashboard and open **R2 Object Storage** in the left sidebar.
2. Click **Create bucket**.
3. Enter a **Bucket name** (3 to 63 lowercase letters, digits and hyphens, starting and ending with a letter or digit).
4. Leave **Location** on **Automatic** (or pick a region hint) and **Default Storage Class** on **Standard**.
5. If your bucket must stay in a specific jurisdiction, choose **Default**, **European Union (EU)** or **FedRAMP**. put.gd supports those three jurisdictions (FedRAMP availability depends on your Cloudflare account's eligibility).
6. Click **Create bucket**.

## Step 2: Choose how people open your files

R2's S3 API endpoint never serves public files without a signature. Pick how you want links to work before moving on.

=== "Private (expiring links)"

    Leave public access disabled in the bucket's **Settings** tab.

    In put.gd, keep **Who can open files** set to **Private bucket: links that expire** (the default) and choose **1 to 7 days** under **Links last**. Anyone with a link can view the file until it expires, and you can [renew an expired link from History](history.md#when-a-link-expires) without uploading again.

=== "Custom domain (recommended)"

    Your domain must already be active in Cloudflare DNS.

    1. Open your new bucket in Cloudflare and click the **Settings** tab.
    2. Scroll to **Public Access → Custom Domains** and click **Add** (or **Connect Domain**).
    3. Enter the hostname you want for links (for example `i.example.com`), click **Continue**, and confirm **Connect Domain**.
    4. Wait a minute until the domain status shows **Active**. Cloudflare creates the DNS record and TLS certificate automatically.
    5. Note your full HTTPS address (`https://i.example.com`) for put.gd's **Link domain** field.

=== "r2.dev public URL"

    Use this if you want non-expiring public links without adding a custom domain to Cloudflare.

    1. Open your bucket in Cloudflare and click the **Settings** tab.
    2. Scroll to **Public Access → Public Development URL** and click **Enable**.
    3. Confirm the prompt. Cloudflare assigns an address such as `https://pub-xxxxxxxxxxxxxxxx.r2.dev`.
    4. Copy that `https://pub-….r2.dev` address for put.gd's **Link domain** field.

    !!! tip "Rate limits on r2.dev"
        Cloudflare rate-limits `r2.dev` URLs and recommends connecting a custom domain for regular sharing.

## Step 3: Create a bucket-scoped R2 API token

1. In the Cloudflare dashboard, go back to **R2 Object Storage → Overview**.
2. Click **Manage R2 API Tokens** (near the top right), then click **Create API token** (or **Create Account API token**).
3. Enter a **Token name** such as `put.gd screenshots`.
4. Under **Permissions**, select **Object Read & Write**.
5. Under **Specify bucket(s)**, select **Apply to specific buckets only** and choose only the bucket you created in Step 1.
6. Under **TTL**, leave **Forever** (or pick an expiry you plan to rotate—remember that expiring links stop working early if the token that signed them expires or is revoked).
7. Click **Create API Token**.
8. Copy these values before leaving the page (Cloudflare shows the secret key only once):
    - **Access Key ID**
    - **Secret Access Key**
    - Your **S3 API** address from the bucket's **Settings** tab (for example `https://<ACCOUNT_ID>.r2.cloudflarestorage.com/<bucket>`), or your 32-character **Account ID** from **R2 Overview → Account details**.

## Step 4: Configure put.gd

1. Open put.gd, go to **Destinations**, click **Add destination**, and choose **Cloudflare R2**.
2. **Shortcut:** Paste the bucket's **S3 API** address from Cloudflare into **Account ID** (such as `https://0123456789abcdef0123456789abcdef.r2.cloudflarestorage.com/my-bucket`). put.gd fills **Account ID**, **Jurisdiction** and **Bucket** all at once.
3. Verify each field against your Cloudflare values:

    | Cloudflare dashboard value | put.gd field | What to enter |
    | --- | --- | --- |
    | **Account ID** (32 hex chars) or **S3 API** URL | **Account ID** | Paste the bucket's **S3 API** URL (auto-fills all three fields) or type the 32-character Account ID |
    | Bucket jurisdiction | **Jurisdiction** | **Default**, **EU** or **FedRAMP** (there is no Region field for R2) |
    | Bucket name | **Bucket** | Your bucket's lowercase name |
    | Optional subfolder | **Folder in bucket** | Optional prefix such as `screenshots`; leave empty for the bucket root |
    | Access choice from Step 2 | **Who can open files** | **Private bucket: links that expire** (default) or **Public bucket: links that never expire** |
    | Expiry window | **Links last** | **1 to 7 days** (private buckets only) |
    | Custom domain or `r2.dev` URL | **Link domain** | Required for public links: an `https://` base URL such as `https://i.example.com` or `https://pub-….r2.dev` with no user name/password, query string or fragment; put.gd appends your folder and file name |
    | Token **Access Key ID** | **Access key ID** | Paste from Step 3 (under **Credentials**) |
    | Token **Secret Access Key** | **Secret access key** | Paste from Step 3 (under **Credentials**) |

4. Under **Credentials**, choose **System keychain** or **This session only**, then click **Save to keychain** (or **Use for this session**).
5. Click **Test upload and link**. It uploads a small test file, verifies its link and removes the file again.
6. Once the test passes, click **Make default**.

**Account ID**, **Jurisdiction** and **Bucket** save together as one group once all three are valid. Until then, the field that needs attention says why. R2 has no regions—the location hint Cloudflare shows (such as "Western North America") isn't needed anywhere in put.gd.

## Links

- **Private bucket: links that expire** is the default for a new R2 destination. Each link works for **1 to 7 days** using the R2 endpoint. After a link expires, copy it again from [History](history.md#when-a-link-expires) to generate a fresh link without uploading again. A link stops working early if the API token that signed it is revoked or expires.
- **Public bucket: links that never expire** requires your bucket's public HTTPS address in **Link domain** (a connected custom domain or `https://pub-….r2.dev`). Without a **Link domain**, put.gd refuses to upload and explains why.

put.gd never changes your bucket's public access settings in Cloudflare. Both modes support [encrypted links](encrypted-links.md) (up to 2 GB with public links, up to 64 MB with expiring links) once **Test upload and link** passes.

## Already using R2 through the S3 destination?

It keeps working as it is. When an S3 destination's endpoint is an R2 account address, put.gd offers **Move to Cloudflare R2** on that destination. Clicking it converts the destination in place—keeping its name, keys, default setting, exceptions and History items—and changes nothing until you click it.

## Common mistakes

- **Pasting the S3 API URL into Link domain:** `https://<ACCOUNT_ID>.r2.cloudflarestorage.com/…` only accepts signed requests and cannot serve public links. Paste the S3 API URL into **Account ID** instead, and put your custom domain or `r2.dev` address into **Link domain**.
- **Public bucket mode with no Link domain:** Turn on a custom domain or **Public Development URL** in Cloudflare's bucket **Settings**, then enter it in **Link domain**—or switch **Who can open files** to **Private bucket: links that expire**.
- **Public access still enabled in Private bucket mode:** If you turned on `r2.dev` or a custom domain earlier and switch to **Private bucket: links that expire**, remember that **Test upload and link** checks unsigned access on the R2 endpoint, while any public domain you left connected in Cloudflare stays open until you disable it there.
- **Revoking or expiring the API token:** Expiring links are signed with the API token's key, so revoking or letting the token expire breaks existing signed links immediately.

## Good to know

- **Least privilege:** An API token with **Object Read & Write** limited to one bucket covers everything put.gd does: uploads, **Test upload and link**, deleting from History and renewing expiring links.
- **Keychain unlocking:** **System keychain** and **This session only** work the same as on S3. See [unlocking saved credentials](destinations-s3.md#unlocking-saved-credentials).
- **Deleting:** R2 keeps no older file versions, so **Delete from destination…** in [History](history.md) removes the file for good after checking that it is still the file put.gd uploaded.
