# Cloudflare R2

Upload to a Cloudflare R2 bucket and get a link for each file. You will create a bucket, make an API token for only that bucket, and test an upload.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/r2-light.avif 1368w, /_site/shots/r2-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/r2-dark.avif 1368w, /_site/shots/r2-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/r2-light.webp 1368w, /_site/shots/r2-light@2x.webp 2736w">
  <img src="/_site/shots/r2-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/r2-dark.webp 1368w, /_site/shots/r2-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a new Cloudflare R2 destination: Account ID, Jurisdiction, Bucket, Folder in bucket, who can open files and the access key fields.">
</picture>

!!! note "Before you start"
    - You need a [Cloudflare](https://dash.cloudflare.com/) account with **R2 Object Storage** turned on. Cloudflare asks for a payment method, has a free tier and charges nothing for bandwidth.
    - Links that expire need nothing else. For links that never expire, you need a domain on Cloudflare or Cloudflare's own `r2.dev` address.

## Step 1: Create an R2 bucket

1. Sign in to the Cloudflare dashboard and open **R2 Object Storage**.
2. Click **Create bucket**.
3. Enter a **Bucket name**: 3 to 63 lowercase letters, digits and hyphens.
4. Leave **Location** on **Automatic** and **Default Storage Class** on **Standard**. If the bucket must stay in one jurisdiction, choose **European Union (EU)** or **FedRAMP**.
5. Click **Create bucket**.

## Step 2: Choose how people open your files

=== "Private (expiring links)"

    Leave public access off in the bucket's **Settings** tab. In put.gd, keep **Private bucket: links that expire**, the default.

=== "Custom domain"

    Your domain must already be on Cloudflare DNS.

    1. Open the bucket and click the **Settings** tab.
    2. Under **Public Access → Custom Domains**, click **Add**.
    3. Enter the hostname for links, such as `i.example.com`, click **Continue**, then **Connect Domain**.
    4. Wait until the status shows **Active**. Cloudflare makes the DNS record and certificate for you.

    You will enter `https://i.example.com` in put.gd's **Link domain**.

=== "r2.dev public URL"

    1. Open the bucket and click the **Settings** tab.
    2. Under **Public Access → Public Development URL**, click **Enable** and confirm.
    3. Copy the address Cloudflare gives you, such as `https://pub-….r2.dev`, for put.gd's **Link domain**.

    Cloudflare rate-limits `r2.dev` addresses and recommends a custom domain for regular sharing.

## Step 3: Create an R2 API token

1. Go back to **R2 Object Storage → Overview**.
2. Click **Manage R2 API Tokens**, then **Create API token**.
3. Enter a **Token name** such as `put.gd screenshots`.
4. Under **Permissions**, select **Object Read & Write**.
5. Under **Specify bucket(s)**, select **Apply to specific buckets only** and choose your bucket.
6. Leave **TTL** on **Forever**.
7. Click **Create API Token**.
8. Copy the **Access Key ID**, the **Secret Access Key** and the bucket's **S3 API** address from its **Settings** tab. Cloudflare shows the secret only once.

## Step 4: Configure put.gd

1. In put.gd, open **Destinations**, click **Add destination** and choose **Object storage → Cloudflare R2**.
2. Paste the bucket's **S3 API** address into **Account ID**. put.gd fills **Account ID**, **Jurisdiction** and **Bucket** from it.
3. Check the rest of the form:

    | Cloudflare value | put.gd field | What to enter |
    | --- | --- | --- |
    | | **Folder in bucket** | Optional, such as `screenshots`. Empty means the bucket root |
    | Your choice in Step 2 | **Who can open files** | **Private bucket: links that expire** or **Public bucket: links that never expire** |
    | | **Links last** | **1 to 7 days** (private buckets only) |
    | Custom domain or `r2.dev` address | **Link domain** | Public links only, such as `https://i.example.com` |
    | **Access Key ID** | **Access key ID** | Under **Credentials** |
    | **Secret Access Key** | **Secret access key** | Under **Credentials** |

4. Click **Save to keychain**. To keep the keys only until put.gd closes, set **Credential storage** to **This session only** first; the button then reads **Use for this session**.
5. Click **Test upload and link**. It uploads a small file, checks its link and deletes it.
6. When the test passes, click **Make default**.

R2 has no regions. You don't need the location Cloudflare shows, such as "Western North America", anywhere in put.gd.

## Links

- **Private bucket: links that expire** (default): each link works for **1 to 7 days**. After it expires, [renew it from History](history.md#when-a-link-expires) without uploading again.
- **Public bucket: links that never expire**: needs your bucket's public address in **Link domain**. It must start with `https://` and have no user name, password, `?` or `#`. put.gd adds your folder and the file name. Without a **Link domain**, put.gd won't upload and says why.

put.gd never changes your bucket's public access in Cloudflare. Both kinds support [encrypted links](encrypted-links.md) once **Test upload and link** passes.

## Already using R2 through the S3 destination?

It keeps working. When an S3 destination points at an R2 address, put.gd offers **Move to Cloudflare R2**. It converts the destination in place, keeping its name, keys, default, exceptions and History, and changes nothing until you click it.

## Common mistakes

- **S3 API address in Link domain.** That address can't serve public links. Paste it into **Account ID**, and put your custom domain or `r2.dev` address in **Link domain**.
- **Public links with no Link domain.** Turn on a custom domain or **Public Development URL** in the bucket's **Settings**, or switch to **Private bucket: links that expire**.
- **A public domain left on in private mode.** A custom domain or `r2.dev` address you connected earlier stays open until you turn it off in Cloudflare.
- **Token revoked or expired.** Links that expire stop working at once when the token that made them is revoked or expires.

## Good to know

- **Token scope.** **Object Read & Write** on one bucket covers everything put.gd does: uploads, tests, deleting from History and renewing links.
- **Saved keys.** See [unlocking saved credentials](destinations-s3.md#unlocking-saved-credentials).
- **Deleting.** R2 keeps no older versions, so **Delete from destination…** in [History](history.md) removes the file for good, after checking it is still the file put.gd uploaded.

## Advanced

??? note "Account ID and jurisdiction by hand"
    Instead of the **S3 API** address, you can type the 32-character **Account ID** from **R2 Overview → Account details**, then choose **Jurisdiction** (**Default**, **EU** or **FedRAMP**) and type the **Bucket** name. FedRAMP depends on your Cloudflare account. The three fields save together once all three are valid; until then, the field that needs attention says why.
