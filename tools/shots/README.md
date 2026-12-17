# Site screenshots

The current pictures show the Fedora 44 RPM from the v26.1216.8709 draft
(commit `add9e4bf13bf939bb4ac9e459903829c4d44a755`, SHA-256
`afad9b0a050935339e86efdbd39c3dbe99a70f1efb68a044368bcaf474ff692c`).
We ran the story in fresh Fedora 44 QEMU guests on GNOME 50.0 Wayland at
3840 × 2160 and 200% scale. A lab controller verified the installed build and
drove each guest through SSH and its live display on the wall. The builder cropped
and encoded the frames with the same tools used for physical captures.

The recording bar and review show a 33-second source clip starting six seconds
into the trailer. For History, we used the 20-second excerpt in `shots.json`
so the recording thumbnail shows a scene. Check the thumbnail in Gallery
before keeping the History pictures. Playback timing can vary between runs.

## Physical capture

The command below targets a physical lab desktop. Check the installed desktop
against the app's supported GNOME version before running it. Review package
transactions and arrange lab access with the coordinator first.

```sh
python3 tools/shots/capture.py                      # f44, latest nightly
python3 tools/shots/capture.py --host f44 --release v26.1216.8709
```

Rerun it whenever the app's UI changes, then run `python3 tools/guide_pictures.py`
so the user guide's picture blocks pick up any new sizes, and `python3 tools/og.py` so the
link preview (`public/_site/og.png`, cut from `desktop-dark@2x`) shows the same build. It takes about 20 minutes
(12 on the desktop, the rest encoding) and is safe to
rerun: it restores the host at the end, and a rerun first repairs anything an
interrupted run left behind.

At start it prints the wall tile to watch (for f44: **Fedora 44 GNOME - build
server** on <http://127.0.0.1:8765/>, VNC `127.0.0.1:5970`). It refuses to run
unless that tile's RFB handshake succeeds through the wall and the VNC port
answers. The tile stays view-only: input goes over the script's own VNC
connection.

## Prerequisites (workstation)

- The display wall and the host's VNC tunnel (`putgd-fedora-vnc.service`) running.
- Pinned SSH to the host (`docs/remote-builders.md` in the app repo). The pin is
  read from `$PUTGD_REPO/work/remote-builders/<host>/known_hosts`; `PUTGD_REPO`
  defaults to `~/work/put.gd`, whose `tools/lab/rfb.py` and
  `tools/lab/desktop_lock.py` are also used.
- `gh` logged in (the release package is downloaded and checked against the
  release's `SHA256SUMS`).
- `~/.config/putgd-site/demo-uploader.json`, mode 0600: the demo.put.gd uploader key.
  It goes to the host's keychain over SSH stdin only.
- Python 3 with Pillow.

Downloads are cached in `~/.cache/putgd-site-shots/`; each run's raw frames are
kept in `~/.cache/putgd-site-shots/runs/<time>/`.

## What it does to the host

Under the host's desktop lock (`desktop_lock.py`, heartbeated, released only after
its cleanup check passes):

1. Installs the release package (refusing a transaction that touches desktop
   packages, or a put.gd it didn't install).
2. Logs the GNOME session out and lets GDM log back in on a 3840x2160 display at
   200%, so Shell loads the put.gd extension and every shot has twice the detail.
   The lab desktops have no monitor, so the mode is a runtime EDID override
   (`edid.py`, written to debugfs; no reboot, no boot config) plus a saved GNOME
   layout. It stops instead if the session has apps of yours open. Frames still
   come over VNC, but pointer and keys go through the lab's kernel input agent
   (`tools/lab/host_input.py`), because VNC drops pointer positions past the logical
   1920x1080.
3. Turns on the Shell extensions the story needs: put.gd's own and the host's
   `extensions` in `hosts.json` (AppIndicator, for the tray). The lab keeps them in
   `disabled-extensions` between runs, and put.gd respects that switch instead of
   undoing it. Both extension lists are saved first and put back at the end.
4. Writes the demo key to the default keyring in put.gd's keychain format under a
   fresh `putgd-lab-<uuid>` reference. The blank lab keyring is unlocked only if
   that needs no prompt.
5. Covers the screen with its own backdrop window. The backdrop is magenta while
   a window is located, then dark `#101012` or light `#E5E5E8`. Your windows stay
   behind it, untouched.
6. Runs put.gd with private config, data, cache, state and runtime dirs, plus
   Loupe and Showtime with private dirs and in-memory settings. The recording uses neither microphone nor system audio. It turns
   notification banners off and switches GNOME's colour scheme for each theme.
7. Runs the story: region captures of NASA photos, an edit with step numbers and a
   redaction, a region recording of the Sintel trailer (its floating bar first, with
   audio off), a clipboard file upload, then History in List, Gallery and Filmstrip,
   the capture menu, Destinations, Settings and About. The sensitive-text example runs last so its local thumbnail stays out of History pictures.
8. For `desktop`, moves the History window to the last (empty) workspace with
   Super+Shift+End, sets the stock wallpaper and grabs the whole screen, then
   switches back with Super+Home.
9. Restores everything: stops exactly the PIDs it started, deletes the keychain
   entry and the run directory, restores the GNOME settings it changed
   (colour scheme, banners, wallpaper, the two extension lists), removes the package, clears the override
   and logs in afresh at 1080p to unload the extension.

What it records is kept in `~/.local/state/site-shots/state.json` on the host.
After a crash, run `capture.py --cleanup-only`.

The uploads stay in the `putgd-demo` bucket, so the links shown in the shots
work; the bucket expires them after 30 days.

## If VNC stops answering after a display change

The VNC server's permission to share the screen is a portal token in
`~/.local/state/tigervnc/restoretoken`, and it names the monitor as
`LNX:Linux FHD:Linux #0`. So:

- Stop the server before changing the display; if it sees the output vanish it
  saves the permission with no screens (`Failed to get streams` in its log).
- Never write `detect` to the connector's `status`, only `off` then `on`.
- The EDID must keep that identity, or GNOME shows a consent dialog nobody can reach.

To recover without a monitor: move the token aside and restart the server, take a
frame with Mutter's ScreenCast API, and approve with `tools/lab/host_input.py`
(allow remote interaction). A token from that dialog isn't a UUID, and the portal
refuses it on the next start (`Invalid restore token`); store the same permission
under a UUID key with `PermissionStore.Set` and write that UUID to the token file.

## Changing shots

- `shots.json`: `story` (the steps, run in order) and `shots` (which step's frame
  each shot uses, and its crop). Shots on the site show the complete window, so
  each one is the window grown by a little backdrop. Crops are relative to a
  rectangle the step records:
  - `window`: the app window.
  - `viewer`/`selection`: the photo viewer and the dragged region.
  - `screen`: the whole screen.

  Step options worth knowing:
  - `edit`: `annotate` takes the editor's shapes (arrow, line, rectangle, ellipse,
    highlight, blur, text, step, pen) with positions as fractions of the image, and
    `tool` is the tool left selected.
  - `record`: `"bar": "NAME"` also keeps a frame of the floating bar, ready to record,
    as a step called NAME (anchors `viewer`, the player window, and `area`). The review shows an arrow drawn in the app.
  - `history`: `"view": "gallery"` or `"view": "filmstrip"` for those views, or
    `"captureMenu": true` to open the main capture button’s menu in List.
  - `settings`: `page` picks a Settings page by its key (`General`, `Capture`,
    `Output` for Save & share, `Text` for Text & redaction, `Shortcuts`, `Advanced`,
    `Errors`) through `ui.settingsPage`; `row` instead clicks that rail row. `scroll`
    then drags the page's scrollbar down that many pixels, or to the bottom with
    `"end"`. `archiveRoot` shows a made-up **Save to** folder instead of the run's
    private one, and the run's folder comes back after the frame.
  - `encrypted-links`: the demo destination's **Encrypted links** card, opened as
    put.gd opens it (`ui.encryptedLinks show`). With `"mode": "on"` the card is
    switched on for the frame (running the card's own test first if its check hasn't
    passed) and back off afterwards, so later uploads aren't encrypted.
  - `destination`: a `provider`'s form with made-up values and no credentials
    (`proton-drive`, `backblaze-b2`, `custom-http`).

  A crop is one of:
  - `{"pad": N}`: grow the anchor by N. With `"clamp"`, the result is clipped to
    that anchor instead of failing when it leaves the screen (the tray menu hangs
    from the top bar).
  - `{"rect": [x, y, w, h]}`: relative to the anchor's top-left.
  - `{"center": [fx, fy], "size": [w, h]}`: a box centred on a fraction of the anchor.

  Add `"clamp": "screen"` to let a crop leave the anchor. Fixed crop sizes must be
  even. A `mobile` crop is optional.
- `media.json`: each demo file with its pinned URL, sha256, credit and license.
  A changed upstream file stops the run; pin a new one.
- `hosts.json`: the physical desktops (only GNOME is implemented).

To try a crop change without the desktop, re-crop an earlier run. This encodes
on the host over SSH and needs no lock:

```sh
python3 tools/shots/capture.py --from-frames ~/.cache/putgd-site-shots/runs/<time>
```

For debugging, `--steps a,b` runs only some story steps and writes no outputs.
`--keep-host` leaves the package, run directory and lock in place for the next try.

Outputs are `<shot>-<theme>[-mobile][@2x].{avif,webp}` and `shots.json`
(provenance, pixel sizes and media credits). The host renders at 200%, so `@2x`
is the native capture and 1x is a half-size downscale.

## Tests

```sh
python3 -m unittest discover -s tools
```

The tests cover crops, locating, the privacy checks, config validation, the
manifest and metadata stripping. One test checks that the app's internal design
codename appears nowhere in `tools/shots` or `public/_site/shots`. Set
`PUTGD_FORBIDDEN_WORD` to check a different word.
