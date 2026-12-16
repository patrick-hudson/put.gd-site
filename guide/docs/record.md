# Record the screen

Record an area of your screen, with your voice if you like, tidy up the clip, then choose what happens to it. Nothing is saved or uploaded until you choose.

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/record-bar-light.avif 1278w, /_site/shots/record-bar-light@2x.avif 2556w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/record-bar-dark.avif 1278w, /_site/shots/record-bar-dark@2x.avif 2556w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/record-bar-light.webp 1278w, /_site/shots/record-bar-light@2x.webp 2556w">
  <img src="/_site/shots/record-bar-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/record-bar-dark.webp 1278w, /_site/shots/record-bar-dark@2x.webp 2556w" width="1278" height="747" loading="lazy" alt="A selection over a video with the recording bar below it. Both audio inputs are off and Start recording is available.">
</picture>

1. Click **Record** in the header or **Record screen** in the tray menu. It has no key until you set one in [**Settings → Hotkeys**](settings.md#hotkeys).
2. Drag the area to record. ++esc++ cancels.
3. On the floating bar, choose a format, and tick **System audio** or **Microphone** if you want sound.
4. Click **Start recording**.
5. Click **Stop recording**. The **Review recording** window opens.
6. Trim or cover what you need, then click **Upload**, **Save a copy…** or **Discard…**.

GNOME needs the put.gd Shell extension to select the area; see [GNOME](desktops.md#gnome). On Budgie and Hyprland the area has to sit on one monitor.

## The floating bar

| Format | Good for |
| --- | --- |
| **Compatible video — MP4 (H.264)** | Sharing links. This is the default. |
| **Smaller video — MP4 (H.265)** | Smaller files, but Firefox and Chrome on Linux can't play these links. |
| **Browser video — WebM (VP9)** | Browsers, except older Safari. |
| **Animated GIF** | Short silent clips: at most 60 seconds, scaled to fit 1280 pixels. |
| **Animated WebP — silent** | The same limits as GIF, in a smaller file. |

**System audio** records the sound your computer plays. The format and sound lock when recording begins. While recording, the bar has **Pause** and **Resume**, and your hotkey also stops the recording. If the bar has no room outside the area, it shrinks to a small handle that appears in the clip.

## Record your voice

Tick **Microphone** on the bar. The meter beside it moves with your voice, so you can check it before you start. put.gd opens the microphone only while the box is ticked.

To use another microphone than your system's default, choose it in [**Settings → Capture**](settings.md#capture). If the box reads **No microphone**, see [Troubleshooting](troubleshooting.md#the-recording-bar-says-no-microphone). Unplugging it while recording leaves the rest of the clip silent.

## Show your clicks

Turn on **Draw a ring at each click** in [**Settings → Capture**](settings.md#capture). Each click then draws a ring at the pointer in the clip. Where a desktop can't report clicks, the switch says why.

## The review window

<picture class="shot">
  <source media="(prefers-color-scheme: light)" type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/record-light.avif 1488w, /_site/shots/record-light@2x.avif 2976w">
  <source type="image/avif" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/record-dark.avif 1488w, /_site/shots/record-dark@2x.avif 2976w">
  <source media="(prefers-color-scheme: light)" type="image/webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/record-light.webp 1488w, /_site/shots/record-light@2x.webp 2976w">
  <img src="/_site/shots/record-dark.webp" sizes="(max-width: 760px) calc(100vw - 32px), 720px" srcset="/_site/shots/record-dark.webp 1488w, /_site/shots/record-dark@2x.webp 2976w" width="1488" height="948" loading="lazy" alt="Review recording with an arrow over the video, trim handles on the timeline and the arrow’s timing controls above the timeline.">
</picture>

Stopping always opens this private review. A clip that needs no changes can go straight to **Upload**.

| To | Do this |
| --- | --- |
| Play or pause | ++space++. Click the timeline to move the playhead |
| Trim the ends | Drag the bracket at either end, or press ++i++ and ++o++ at the playhead |
| Cut out the middle | Drag across the timeline, then click **Cut** or press ++c++ |
| Cover part of the picture | Click **Redact** (++x++) or **Blur** (++b++), then drag a box on the picture |
| Draw on the video | Select a time range, open **Annotate** and drag an arrow or shape on the picture. With no range selected, the mark lasts for the whole recording |
| Change when a drawing appears | Drag either end of its bar below the filmstrip, or edit **Shows from** and **Until** |
| Undo | ++ctrl+z++ |

Click **Edits** above the timeline to list each trim, cut, cover and drawing. The preview is silent, but the sound stays in the file. **Format** switches between MP4, WebM, GIF and WebP, and GIF and WebP count only the time you keep.

??? note "More review keys and controls"
    | To | Do this |
    | --- | --- |
    | Step one frame | ++comma++ and ++period++, or the arrow keys |
    | Skim | Move the pointer along the timeline while paused. ++s++ turns skimming off |
    | Zoom the timeline | ++ctrl++ and the scroll wheel, or ++equal++ and ++minus++. ++shift+z++ fits the clip |
    | Stop snapping | ++n++, or hold ++ctrl++ while you drag |

    - Undo goes back up to 200 steps.
    - **Cuts** stay on the timeline, hatched, and playback skips them. Select one and choose **Restore** to put it back, or **Play across** to see the join.
    - **Covers** last the whole clip, or only the stretch you selected first. Click one to move it or drag its handles. To change when it appears, drag its bar on the timeline or set **Shows from** and **Until** above the timeline.
    - Turning off the sound in **Format** removes it from the file.

!!! warning "Blur can sometimes be undone"
    Use **Redact**, not blur, for passwords, names and anything else private. Before you upload sensitive footage, use **Save a copy…** and watch the saved file, especially around each cut and cover.

When you are done, **Upload** (++ctrl+enter++) uploads in the background and the result appears in [History](history.md). **Save a copy…** keeps the window open, so you can still upload.

## If recording will not start

Recording needs an H.264 encoder. When none works, put.gd tells you what to install.

=== "Ubuntu, Kubuntu, Mint and Debian"

    The packages bring an encoder with them.

=== "Fedora"

    Replace Fedora's placeholder library with Cisco's:

    ```bash
    sudo dnf install openh264 gstreamer1-plugin-openh264
    ```

    If the `fedora-cisco-openh264` repository was turned off, run this first:

    ```bash
    sudo dnf config-manager setopt fedora-cisco-openh264.enabled=1
    ```

=== "Arch"

    The package brings an encoder. Add `gst-plugin-va` to encode with your graphics card.

=== "AppImage"

    It carries its own recorder and needs no setup.
