# Custom uploader

Send your uploads to your own HTTP server, or to any service that exports a ShareX custom uploader file (`.sxcu`). put.gd is tested against Zipline, Chibisafe and XBackBone, and you can also configure any custom HTTP endpoint by hand.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/custom-light.avif 1368w, /_site/shots/custom-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/custom-dark.avif 1368w, /_site/shots/custom-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/custom-light.webp 1368w, /_site/shots/custom-light@2x.webp 2736w">
  <img src="/_site/shots/custom-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/custom-dark.webp 1368w, /_site/shots/custom-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a custom uploader: Import .sxcu, Method, Request URL, Body, File form name and a secret Authorization header.">
</picture>

## Option 1: Import a ShareX `.sxcu` file (fastest)

Most self-hosted image hosts (such as Zipline, Chibisafe and XBackBone) include a **Download ShareX config (`.sxcu`)** button in your account settings.

1. Download the `.sxcu` file from your upload service (or copy its JSON text).
2. In put.gd, open **Destinations**, click **Add destination**, and choose **Custom uploader (HTTP)**.
3. Click **Import .sxcu…**, then either click **Choose file…** to pick the `.sxcu` file or paste its text into the box and click **Import**.
4. put.gd fills in the **Request** and **Response** cards and marks imported header, parameter, form-field and body values as **Secret** automatically (except empty values and values consisting only of `{filename}` or `{input}`).
5. Scroll to **Credentials**, choose **System keychain** or **This session only**, and click **Save to keychain** (or **Use for this session**).
6. Click **Test upload and link**.
7. Once the test passes, click **Make default**.

!!! warning "Store your token before closing Settings"
    After importing a `.sxcu` file, its token exists only in the Settings window until you click **Save to keychain** or **Use for this session** in step 5.

## Option 2: Configure a custom uploader by hand

If your server doesn't provide a `.sxcu` file, fill in the **Request** and **Response** cards directly.

### Request fields

| Field | What to enter |
| --- | --- |
| **Method** | `POST` (most common), `PUT`, `PATCH` or `GET`. `GET` carries no body. |
| **Request URL** | The `https://` endpoint uploads are sent to, without a query string, user name or fragment. `{filename}` and `{secret:…}` may appear in the path; scheme and host must be plain text. |
| **Plain HTTP** | Appears when **Request URL** uses `http://` on another computer. Turn on **Allow plain HTTP for this destination** only on a network you trust. |
| **Body** | How the upload is sent: **Form data (multipart)** (standard file upload), **Binary (the file itself)** (raw bytes), **Form URL encoded**, **JSON**, **XML**, or **No body**. Only **Form data (multipart)** (with a **File form name**) and **Binary (the file itself)** carry binary files; the other modes send text uploads via `{input}`. |
| **File form name** | Shown for **Form data (multipart)**. The multipart form field name the server expects for the file (usually `file`, matching `<input type="file" name="file">`). |
| **Headers** | Click **Add header** for request headers such as `Authorization` or `x-api-key`. `Content-Type` can only be overridden for a **Binary** body; managed headers like `Host` and `Content-Length` cannot be set. |
| **URL parameters** | Click **Add parameter** for query string pairs appended to **Request URL** (for example `format` = `json`). |
| **Form fields** | Shown for **Form data (multipart)** and **Form URL encoded**. Click **Add field** for extra form fields (such as a token or expiry option). |
| **Other secret values** | Click **Add secret value** for named secrets you want to insert into **Request URL** or **Deletion URL** as `{secret:secrets/name}` without sending them as a header or form field. |
| **Body text** | Shown for **JSON** and **XML** bodies. Only `{filename}` and `{input}` are substituted (automatically escaped for JSON or XML). Check **Secret** below the box if the body embeds an API key. |
| **Uploads** | Check **Images**, **Text** and/or **Files** to control which upload kinds this destination accepts. **Files** covers everything, including recordings. |
| **Connect timeout** / **Request timeout** | Whole seconds: 1–120 s (default 10 s) and 1–3600 s (default 600 s). |

### Response fields

Tell put.gd how to extract the shareable link from your server's reply.

| Field | What to enter |
| --- | --- |
| **URL** | Template that builds the final link, such as `{json:url}` or `https://i.example.com/{json:id}`. Leave empty if the server's entire response body is already the URL. |
| **Thumbnail URL** | Optional. Recorded in History if your server returns a thumbnail link. |
| **Deletion URL** | Optional. Without one, **Delete from destination…** in [History](history.md) is unavailable for uploads to this destination. |
| **Error message** | Optional. Extracts a human-readable error message from the reply when the server rejects an upload (for example `{json:error}`). |

## Placeholder syntax

### Request placeholders

Use these in **Request URL** (path only), **Headers**, **URL parameters** and **Form fields**:

| Placeholder | Replaced with | Example |
| --- | --- | --- |
| `{filename}` | The file's name (for example `shot.png`) | `https://files.example.com/up/{filename}` |
| `{input}` | The text being uploaded (up to 16 MB; empty for non-text uploads when a file is also sent) | Form field `content` = `{input}` |
| <code>{random:a&#124;b&#124;c}</code> | One randomly chosen item from the list | <code>https://files.example.com/{random:a&#124;b}/upload</code> |
| `{base64:text}` | Base64-encoded text | Header `Authorization` = `Basic {base64:user:pass}` |
| `{secret:key}` | A stored secret of this destination: `headers/<name>`, `parameters/<name>`, `arguments/<name>`, `secrets/<name>` or `data` | `https://up.example.com/{secret:secrets/key}/{filename}` |

!!! tip "Prefer headers over URL paths for tokens"
    Web servers and proxies often log request URL paths and query strings in access logs. Use `{secret:…}` in **Request URL** only when your service requires the token in the path; whenever possible, send credentials in a **Header** (such as `Authorization`) instead.

### Response placeholders

Use these in **URL**, **Thumbnail URL**, **Deletion URL** and **Error message** (alongside `{filename}`, `{random:…}` and `{base64:…}`):

| Placeholder | Reads from the server reply | Example |
| --- | --- | --- |
| `{json:path}` | Value at a JSON path (optional leading `$`, `.name`, `['name']`, `["name"]`, `[index]`). Use <code>{json:text&#124;path}</code> to parse another expression. | `{json:files[0].url}`, `{json:data.link}` |
| `{xml:xpath}` | Value at a simple XPath (`/a/b`, `//a`, `*`, `a[2]`, `a[last()]`, `a[@k='v']`, `@attr`, `text()`). Use <code>{xml:text&#124;xpath}</code> to parse another expression. | `{xml:/response/url}` |
| <code>{regex:pattern&#124;group}</code> | Regex match and capture group (index or name). Escape `{`, `}`, <code>&#124;</code> and `\` with `\`, so regex backslashes are doubled. | <code>{regex:id=(&#92;&#92;d+)&#124;1}</code> |
| `{header:name}` | Value of a response HTTP header | `{header:location}` |
| `{response}` | The entire response body | `https://i.example.com/{response}` |
| `{responseurl}` | Final URL after an HTTP redirect (empty if no redirect occurred) | `{responseurl}` |
| `{secret:key}` | Stored secret—allowed in **Deletion URL** only, and never inside another placeholder | `https://up.example.com/del/{json:id}/{secret:arguments/token}` |

To insert a literal `{`, `}`, `|` or `\` inside any template field, precede it with `\`.

## Copy-paste recipes

=== "Multipart JSON API"

    An example for a hypothetical JSON upload API (such as your own server) that accepts a multipart `POST` with a `file` field and returns both a file link and a `GET`-based deletion link:

    ```json
    {
      "files": [
        {
          "url": "https://i.example.com/abc123.png",
          "deleteUrl": "https://i.example.com/api/delete/abc123"
        }
      ]
    }
    ```

    Enter in put.gd:

    | Card | Field | Value |
    | --- | --- | --- |
    | **Request** | **Method** | `POST` |
    | **Request** | **Request URL** | `https://i.example.com/api/upload` |
    | **Request** | **Body** | **Form data (multipart)** |
    | **Request** | **File form name** | `file` |
    | **Request** | **Headers** | Name: `Authorization` · Value: `Bearer YOUR_API_TOKEN` · **Secret**: checked |
    | **Request** | **Uploads** | **Images**, **Text**, **Files** |
    | **Response** | **URL** | `{json:files[0].url}` |
    | **Response** | **Deletion URL** | `{json:files[0].deleteUrl}` (optional; omit if your service returns none) |
    | **Response** | **Error message** | `{json:error}` |

    Scroll to **Credentials**, click **Save to keychain**, then click **Test upload and link**.

    !!! note "How Deletion URL works"
        put.gd deletes a file by sending an HTTP `GET` request to its recorded **Deletion URL** (and submitting a same-host confirmation form if the page returns one, as XBackBone does), then confirming the original link stops serving the file. A REST endpoint that requires an HTTP `DELETE` method won't work in **Deletion URL**. Zipline and Chibisafe return no deletion URL, so leave **Deletion URL** empty for them and delete uploads on the server.

=== "Raw binary PUT"

    Useful for simple Nginx/Caddy PUT endpoints, Cloudflare Workers, or object upload endpoints that take raw bytes in the request body:

    | Card | Field | Value |
    | --- | --- | --- |
    | **Request** | **Method** | `PUT` |
    | **Request** | **Request URL** | `https://files.example.com/uploads/{filename}` |
    | **Request** | **Body** | **Binary (the file itself)** |
    | **Request** | **Headers** | Name: `Authorization` · Value: `Bearer YOUR_API_TOKEN` · **Secret**: checked |
    | **Request** | **Uploads** | **Images**, **Text**, **Files** |
    | **Response** | **URL** | Leave empty if the server returns the final URL as plain text (or use `{json:…}` / `{header:location}` if the server assigns a different name); use `https://files.example.com/uploads/{filename}` only when the server always stores uploads under the exact requested name |

    Scroll to **Credentials**, click **Save to keychain**, then click **Test upload and link**.

    !!! warning "Preventing accidental overwrites"
        Unlike S3, R2, B2, GCS or SFTP, put.gd performs no name or collision check before sending a custom HTTP upload. A `PUT` to a fixed `{filename}` path can overwrite an existing file if two uploads share a name. Configure your server to refuse overwrites or assign unique names, and consider turning on **Random names** under **Settings → Save & share → File names**.

=== "Plain-text JSON paste"

    For a text-only paste API that accepts a JSON body and returns `{"url": "https://paste.example.com/p/xyz"}`:

    | Card | Field | Value |
    | --- | --- | --- |
    | **Request** | **Method** | `POST` |
    | **Request** | **Request URL** | `https://paste.example.com/api/pastes` |
    | **Request** | **Body** | **JSON** |
    | **Request** | **Headers** | Name: `X-Api-Key` · Value: `YOUR_API_KEY` · **Secret**: checked |
    | **Request** | **Body text** | `{"title": "{filename}", "content": "{input}"}` (uncheck **Secret** since the key is in the header) |
    | **Request** | **Uploads** | **Text** only |
    | **Response** | **URL** | `{json:url}` |
    | **Response** | **Error message** | `{json:message}` |

    Scroll to **Credentials**, click **Save to keychain**, then click **Test upload and link**.

## Your token stays secret

Every **Header**, **URL parameter** and **Form field** value is marked **Secret** by default (and automatically on `.sxcu` import, except empty values and values that are just `{filename}` or `{input}`). Secret values are stored only in your system keychain or session memory—they never enter your settings file, History, logs or diagnostics.

- Clear **Secret** only for non-sensitive values such as a folder name, format switch or album ID that also appears in returned links.
- put.gd refuses to copy or record a returned link that repeats one of your destination's secrets. If a server legitimately puts a non-secret value (such as a folder or album ID) inside returned links, clear **Secret** on that row.

## Plain HTTP

An `http://` address works without asking only for a server on this computer (`localhost`, `127.0.0.1`, `::1`). For any other host, turn on **Allow plain HTTP for this destination**, which appears beside **Request URL**. Plain HTTP sends your file and credentials unencrypted—use it only on a network you trust.

## What the test does

**Test upload and link** uploads a small synthetic text file (or a tiny PNG if **Uploads** allows **Images** only), fetches the link your server returns to verify it opens anonymously, and calls the **Deletion URL** to clean up the test file if your server returned one. If no deletion URL came back, the result notes that the test file remains on your server.

## Common mistakes

- **Token didn't save after `.sxcu` import:** Scroll to **Credentials** and click **Save to keychain** (or **Use for this session**) right after importing.
- **Reply could not be read / compressed response:** put.gd requests uncompressed responses so it can verify response length. If your server still forces gzip/brotli compression on the upload endpoint, turn off response compression for that API route.
- **Returned link rejected for repeating a secret:** Check whether an imported non-secret parameter (like an album ID or folder name) is still marked **Secret**; clear **Secret** on that row if it's meant to appear in public links.
- **Unsupported ShareX features:** Interactive prompts (`{select}`, `{prompt}`, `{inputbox}`, `{outputbox}`), URL shorteners, URL-sharing services and unsupported HTTP methods are **refused** on `.sxcu` import with an explanation. ShareX date/random tokens like `%y` or `%ra` are kept as literal text with a non-blocking import note.

## Good to know

- **Lost replies.** Because your server names each upload, put.gd can't look it up afterwards. If a reply is lost, [History](history.md) shows the upload status as unknown; **Retry upload** sends the file again and may leave a second copy on the server.
- **Deleting.** **Delete from destination…** sends a `GET` request to the recorded **Deletion URL** (submitting a same-host confirmation form if present) and verifies the link stops serving the file. Endpoints requiring HTTP `DELETE` aren't supported, and Zipline and Chibisafe return no deletion URL, so delete those files on the server.
- **Encrypted links.** Supported for files up to 64 MB when **Test upload and link** confirms your server opens uploaded `.html` pages in a browser over HTTPS.
- **Keychain unlocking.** See [unlocking saved credentials](destinations-s3.md#unlocking-saved-credentials).
