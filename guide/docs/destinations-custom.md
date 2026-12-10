# Custom uploader

Send uploads to your own HTTP server, or to any service that gives you a ShareX `.sxcu` file. put.gd is tested with Zipline, Chibisafe and XBackBone.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/custom-light.avif 1368w, /_site/shots/custom-light@2x.avif 2736w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/custom-dark.avif 1368w, /_site/shots/custom-dark@2x.avif 2736w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/custom-light.webp 1368w, /_site/shots/custom-light@2x.webp 2736w">
  <img src="/_site/shots/custom-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/custom-dark.webp 1368w, /_site/shots/custom-dark@2x.webp 2736w" width="1368" height="928" loading="lazy" alt="The Destinations page with a custom uploader: Import .sxcu, Method, Request URL, Body, File form name and a secret Authorization header.">
</picture>

## Import a ShareX `.sxcu` file

Zipline, Chibisafe and XBackBone offer a ShareX config download in your account settings.

1. Download the `.sxcu` file from your service, or copy its text.
2. In put.gd, open **Destinations**, click **Add destination** and choose **Custom uploader (HTTP)**.
3. Click **Import .sxcu…**, then **Choose file…**, or paste the text and click **Import**. put.gd fills in the **Request** and **Response** cards.
4. Scroll to **Credentials** and click **Save to keychain**. To keep secrets only until put.gd closes, set **Credential storage** to **This session only** first; the button then reads **Use for this session**.
5. Click **Test upload and link**.
6. When the test passes, click **Make default**.

!!! warning "Save your token before you close Settings"
    An imported token lives only in the Settings window until you click **Save to keychain** (or **Use for this session**).

The test uploads a small text file, or a tiny image if the destination takes only images, opens the link your server returns and calls the **Deletion URL** to clean up. Without a deletion URL, the test file stays on your server.

## Set it up by hand

If your service has no `.sxcu` file, fill in the **Request** and **Response** cards. Pick the recipe closest to your server, then scroll to **Credentials**, click **Save to keychain** (**Use for this session** if **Credential storage** is **This session only**) and click **Test upload and link**. [Advanced](#advanced) lists every field.

=== "Multipart JSON API"

    For an API that takes a multipart `POST` with a `file` field and answers with a link and a deletion link:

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
    | **Response** | **Deletion URL** | `{json:files[0].deleteUrl}` (optional) |
    | **Response** | **Error message** | `{json:error}` |

=== "Raw binary PUT"

    For a simple Nginx or Caddy `PUT` endpoint, a Cloudflare Worker, or anything that takes the file's bytes as the request body:

    | Card | Field | Value |
    | --- | --- | --- |
    | **Request** | **Method** | `PUT` |
    | **Request** | **Request URL** | `https://files.example.com/uploads/{filename}` |
    | **Request** | **Body** | **Binary (the file itself)** |
    | **Request** | **Headers** | Name: `Authorization` · Value: `Bearer YOUR_API_TOKEN` · **Secret**: checked |
    | **Request** | **Uploads** | **Images**, **Text**, **Files** |
    | **Response** | **URL** | Empty if the server answers with the link as plain text. Use `https://files.example.com/uploads/{filename}` only when the server always keeps the name you sent |

    !!! warning "Preventing accidental overwrites"
        put.gd doesn't check names before a custom upload. A `PUT` to a fixed `{filename}` path can overwrite a file when two uploads share a name. Make your server refuse overwrites or pick unique names, or turn on **Random names** under **Settings → Save & share → File names**.

=== "Plain-text JSON paste"

    For a text paste API that takes a JSON body and answers `{"url": "https://paste.example.com/p/xyz"}`:

    | Card | Field | Value |
    | --- | --- | --- |
    | **Request** | **Method** | `POST` |
    | **Request** | **Request URL** | `https://paste.example.com/api/pastes` |
    | **Request** | **Body** | **JSON** |
    | **Request** | **Headers** | Name: `X-Api-Key` · Value: `YOUR_API_KEY` · **Secret**: checked |
    | **Request** | **Body text** | `{"title": "{filename}", "content": "{input}"}`, with **Secret** unchecked |
    | **Request** | **Uploads** | **Text** only |
    | **Response** | **URL** | `{json:url}` |
    | **Response** | **Error message** | `{json:message}` |

## Your token stays secret

Every value under **Headers**, **URL parameters** and **Form fields** is **Secret** when you add or import it, except empty values and plain `{filename}` or `{input}`. Secret values live only in your system keychain or in memory, never in your settings file, History, logs or diagnostics.

put.gd won't copy or record a returned link that repeats a value that looks like a credential: a row named like a token, key or password, anything under **Other secret values**, or a long run of mixed letters and digits. Ordinary words and short settings such as a folder name aren't checked. Clear **Secret** on a row that isn't sensitive, such as a format switch.

## Plain HTTP

An `http://` address works without asking only for a server on this computer. For any other server, turn on **Allow plain HTTP for this destination**, beside **Request URL**. Your file and token then travel unencrypted, so use it only on a network you trust.

## Common mistakes

- **Token didn't save after import.** Click **Save to keychain** (**Use for this session** if **Credential storage** is **This session only**) under **Credentials** right after importing.
- **Reply can't be read.** If your server compresses the upload reply, turn compression off for that route.
- **Link refused for repeating a secret.** A long ID such as an album ID can look like a key. If your server's links repeat it, clear **Secret** on its row.
- **ShareX features put.gd doesn't have.** Prompts (`{select}`, `{prompt}`, `{inputbox}`, `{outputbox}`), URL shorteners and sharing services are refused on import, with a reason. Date and random codes such as `%y` are kept as plain text, with a note.

## Good to know

- **Lost replies.** Your server names each upload, so put.gd can't look it up later. If a reply is lost, [History](history.md) shows the upload as unknown, and **Retry upload** may leave a second copy.
- **Deleting.** **Delete from destination…** opens the **Deletion URL** with a `GET` request, confirms a same-server form if one appears (as on XBackBone), then checks the link stops working. Servers that need an HTTP `DELETE` don't work. Zipline and Chibisafe give no deletion URL, so delete those files on the server.
- **Encrypted links** work for files up to 64 MB when **Test upload and link** confirms your server opens `.html` pages over HTTPS.
- **Saved tokens.** See [unlocking saved credentials](destinations-s3.md#unlocking-saved-credentials).

## Advanced

### Request fields

| Field | What to enter |
| --- | --- |
| **Method** | `POST` (most common), `PUT`, `PATCH` or `GET`. `GET` carries no body. |
| **Request URL** | The `https://` address uploads go to, with no `?`, `#` or user name. `{filename}` and `{secret:…}` may appear in the path. |
| **Body** | **Form data (multipart)**, **Binary (the file itself)**, **Form URL encoded**, **JSON**, **XML** or **No body**. Only the first two carry files; the others send text through `{input}`. |
| **File form name** | For **Form data (multipart)**: the field name the server expects for the file, usually `file`. |
| **Headers** | Click **Add header**, for example for `Authorization`. `Content-Type` can be set only for a **Binary** body; `Host` and `Content-Length` can't be set. |
| **URL parameters** | Click **Add parameter** to add pairs to the address, such as `format` = `json`. |
| **Form fields** | Click **Add field** for extra form fields, such as an expiry option. |
| **Other secret values** | Click **Add secret value** for a named secret to use in **Request URL** or **Deletion URL** as `{secret:secrets/name}`. |
| **Body text** | For **JSON** and **XML**. Only `{filename}` and `{input}` are filled in. Check **Secret** below the box if the body holds a key. |
| **Uploads** | Which kinds of upload this destination takes: **Images**, **Text**, **Files**. **Files** covers everything, recordings included. |
| **Connect timeout** / **Request timeout** | Whole seconds: 1–120 s (default 10 s) and 1–3600 s (default 600 s). |

### Response fields

| Field | What to enter |
| --- | --- |
| **URL** | How to build the link, such as `{json:url}` or `https://i.example.com/{json:id}`. Empty if the whole reply is the link. |
| **Thumbnail URL** | Optional. Kept in History. |
| **Deletion URL** | Optional. Without one, **Delete from destination…** in [History](history.md) is unavailable for uploads to this destination. |
| **Error message** | Optional. Where to find the server's error message, such as `{json:error}`. |

### Placeholders

Use these in **Request URL** (path only), **Headers**, **URL parameters** and **Form fields**:

| Placeholder | Replaced with | Example |
| --- | --- | --- |
| `{filename}` | The file's name (for example `shot.png`) | `https://files.example.com/up/{filename}` |
| `{input}` | The text being uploaded | Form field `content` = `{input}` |
| <code>{random:a&#124;b&#124;c}</code> | One randomly chosen item from the list | <code>https://files.example.com/{random:a&#124;b}/upload</code> |
| `{base64:text}` | Base64-encoded text | Header `Authorization` = `Basic {base64:user:pass}` |
| `{secret:key}` | A stored secret of this destination: `headers/<name>`, `parameters/<name>`, `arguments/<name>`, `secrets/<name>` or `data` | `https://up.example.com/{secret:secrets/key}/{filename}` |

!!! tip "Send tokens in a header"
    Servers and proxies often log request addresses. Put a token in **Request URL** only when your service needs it there; otherwise use a header such as `Authorization`.

These read the server's reply, in **URL**, **Thumbnail URL**, **Deletion URL** and **Error message**:

| Placeholder | Reads from the server reply | Example |
| --- | --- | --- |
| `{json:path}` | A value from a JSON reply | `{json:files[0].url}`, `{json:data.link}` |
| `{xml:xpath}` | A value from an XML reply | `{xml:/response/url}` |
| <code>{regex:pattern&#124;group}</code> | A regular expression match and its group. Escape `{`, `}`, <code>&#124;</code> and `\` with `\` | <code>{regex:id=(&#92;&#92;d+)&#124;1}</code> |
| `{header:name}` | Value of a response HTTP header | `{header:location}` |
| `{response}` | The entire response body | `https://i.example.com/{response}` |
| `{responseurl}` | The address after a redirect | `{responseurl}` |
| `{secret:key}` | A stored secret, in **Deletion URL** only and on its own | `https://up.example.com/del/{json:id}/{secret:arguments/token}` |

To use a literal `{`, `}`, `|` or `\` in any template, put `\` before it.
