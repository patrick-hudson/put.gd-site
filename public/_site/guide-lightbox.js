// put.gd user guide: accessible click-to-expand image lightbox.
// Progressive enhancement: without JS, screenshots render normally inside the guide.
(() => {
  "use strict";

  const SVG_NS = "http://www.w3.org/2000/svg";
  const EXCLUDED_ANCESTORS = "a, button, header, footer, nav, .md-sidebar, .md-search, [data-no-lightbox]";
  const IGNORED_IMG_CLASSES = ["twemoji", "emojione", "md-icon"];

  // Inline Lucide-style stroke icons (no external icon CDN).
  function makeIcon(paths) {
    const svg = document.createElementNS(SVG_NS, "svg");
    svg.setAttribute("viewBox", "0 0 24 24");
    svg.setAttribute("fill", "none");
    svg.setAttribute("stroke", "currentColor");
    svg.setAttribute("stroke-width", "2");
    svg.setAttribute("stroke-linecap", "round");
    svg.setAttribute("stroke-linejoin", "round");
    svg.setAttribute("aria-hidden", "true");
    for (const d of paths) {
      const path = document.createElementNS(SVG_NS, "path");
      path.setAttribute("d", d);
      svg.appendChild(path);
    }
    return svg;
  }

  const ICONS = {
    expand: () => makeIcon(["M15 3h6v6", "M9 21H3v-6", "M21 3l-7 7", "M3 21l7-7"]),
    zoomIn: () => makeIcon(["M11 19a8 8 0 1 0 0-16 8 8 0 0 0 0 16z", "M21 21l-4.35-4.35", "M11 8v6", "M8 11h6"]),
    zoomOut: () => makeIcon(["M11 19a8 8 0 1 0 0-16 8 8 0 0 0 0 16z", "M21 21l-4.35-4.35", "M8 11h6"]),
    close: () => makeIcon(["M18 6L6 18", "M6 6l12 12"]),
  };

  // Pick the highest-resolution candidate URL from a srcset attribute, preserving query strings.
  function highestResUrl(srcset, fallback) {
    if (!srcset) return fallback || "";
    const widthCandidates = [];
    const densityCandidates = [];

    for (const raw of srcset.split(",")) {
      const entry = raw.trim();
      if (!entry) continue;
      const parts = entry.split(/\s+/);
      const url = parts[0];
      const descriptor = parts[1] || "";
      if (!url) continue;

      if (/^\d+(?:\.\d+)?w$/i.test(descriptor)) {
        widthCandidates.push({ url, value: parseFloat(descriptor) });
      } else if (/^\d+(?:\.\d+)?x$/i.test(descriptor)) {
        densityCandidates.push({ url, value: parseFloat(descriptor) });
      } else {
        densityCandidates.push({ url, value: 1 });
      }
    }

    if (widthCandidates.length) {
      widthCandidates.sort((a, b) => b.value - a.value);
      return widthCandidates[0].url;
    }
    if (densityCandidates.length) {
      densityCandidates.sort((a, b) => b.value - a.value);
      return densityCandidates[0].url;
    }
    return fallback || "";
  }

  function captionFor(target, img) {
    const figure = target.closest("figure");
    const figcaption = figure && figure.querySelector("figcaption");
    if (figcaption && figcaption.textContent.trim()) {
      return figcaption.textContent.trim();
    }
    return (img.getAttribute("alt") || "").trim();
  }

  function isEligibleImage(img) {
    if (!img || img.closest(EXCLUDED_ANCESTORS) || img.closest(".guide-shot-trigger")) return false;
    for (const cls of IGNORED_IMG_CLASSES) {
      if (img.classList.contains(cls)) return false;
    }
    const isShot = img.classList.contains("shot") || Boolean(img.closest("picture.shot"));
    if (isShot) return true;

    const src = (img.getAttribute("src") || "").split(/[?#]/)[0].toLowerCase();
    if (src.endsWith(".svg")) return false;
    if (img.closest("h1, h2, h3, h4, h5, h6, .admonition-title")) return false;
    const declaredWidth = parseInt(img.getAttribute("width") || "", 10);
    if (!Number.isNaN(declaredWidth) && declaredWidth > 0 && declaredWidth < 48) return false;
    return true;
  }

  let dialog = null;
  let stage = null;
  let picture = null;
  let modalImg = null;
  let zoomBtn = null;
  let closeBtn = null;
  let scaleBadge = null;
  let shortcutsEl = null;
  let footer = null;
  let captionEl = null;

  let activeTrigger = null;
  let zoomMode = "fit"; // "fit" | "actual"
  let dragState = null;
  let suppressNextClick = false;
  let backdropPointerDown = false;
  let colorSchemeQuery = null;

  function ensureDialog() {
    if (dialog) {
      if (!dialog.isConnected && document.body) {
        document.body.appendChild(dialog);
      }
      return dialog;
    }

    dialog = document.createElement("dialog");
    dialog.className = "guide-lightbox";
    dialog.setAttribute("aria-modal", "true");
    dialog.setAttribute("aria-label", "Expanded screenshot");
    dialog.dataset.zoom = "fit";
    dialog.dataset.canZoom = "true";

    const chrome = document.createElement("div");
    chrome.className = "guide-lightbox__chrome";

    const bar = document.createElement("div");
    bar.className = "guide-lightbox__bar";

    const meta = document.createElement("div");
    meta.className = "guide-lightbox__meta";

    scaleBadge = document.createElement("span");
    scaleBadge.className = "guide-lightbox__scale";
    scaleBadge.textContent = "Fit";

    shortcutsEl = document.createElement("span");
    shortcutsEl.className = "guide-lightbox__shortcuts";
    shortcutsEl.textContent = "Click image for 100% · Esc to close";

    meta.append(scaleBadge, shortcutsEl);

    const actions = document.createElement("div");
    actions.className = "guide-lightbox__actions";

    zoomBtn = document.createElement("button");
    zoomBtn.type = "button";
    zoomBtn.className = "guide-lightbox__btn guide-lightbox__zoom";
    zoomBtn.setAttribute("aria-pressed", "false");

    closeBtn = document.createElement("button");
    closeBtn.type = "button";
    closeBtn.className = "guide-lightbox__btn guide-lightbox__close";
    closeBtn.setAttribute("aria-label", "Close");
    closeBtn.title = "Close (Esc)";
    closeBtn.appendChild(ICONS.close());

    actions.append(zoomBtn, closeBtn);
    bar.append(meta, actions);

    stage = document.createElement("div");
    stage.className = "guide-lightbox__stage";
    stage.tabIndex = 0;
    stage.setAttribute("role", "region");
    stage.setAttribute("aria-label", "Expanded image");

    const canvas = document.createElement("div");
    canvas.className = "guide-lightbox__canvas";

    picture = document.createElement("picture");
    picture.className = "guide-lightbox__picture";

    modalImg = document.createElement("img");
    modalImg.className = "guide-lightbox__img";
    modalImg.decoding = "sync";
    picture.appendChild(modalImg);

    canvas.appendChild(picture);
    stage.appendChild(canvas);

    footer = document.createElement("div");
    footer.className = "guide-lightbox__footer";

    captionEl = document.createElement("p");
    captionEl.className = "guide-lightbox__caption";
    captionEl.id = "guide-lightbox-caption";
    footer.appendChild(captionEl);

    chrome.append(bar, stage, footer);
    dialog.appendChild(chrome);
    document.body.appendChild(dialog);

    wireDialogEvents();
    updateZoomButton();
    return dialog;
  }

  function updateZoomButton() {
    if (!zoomBtn || !scaleBadge) return;
    const isActual = zoomMode === "actual";
    const canZoom = dialog && dialog.dataset.canZoom !== "false";

    zoomBtn.replaceChildren(
      isActual ? ICONS.zoomOut() : ICONS.zoomIn(),
      document.createTextNode(isActual ? "Fit to screen" : "100% (1:1)")
    );
    zoomBtn.setAttribute("aria-pressed", String(isActual));
    zoomBtn.setAttribute("aria-label", isActual ? "Fit image to screen" : "Zoom image to 100% actual pixels");
    zoomBtn.disabled = !isActual && !canZoom;

    if (isActual) {
      scaleBadge.textContent = "100%";
      if (shortcutsEl) shortcutsEl.textContent = "Drag to pan · Click to fit · Esc to close";
    } else if (modalImg && modalImg.naturalWidth > 0 && modalImg.clientWidth > 0) {
      const pct = Math.min(100, Math.round((modalImg.clientWidth / modalImg.naturalWidth) * 100));
      scaleBadge.textContent = pct >= 100 ? "100%" : `Fit (${pct}%)`;
      if (shortcutsEl) {
        shortcutsEl.textContent = canZoom ? "Click image for 100% · Esc to close" : "Esc to close";
      }
    } else {
      scaleBadge.textContent = "Fit";
      if (shortcutsEl) shortcutsEl.textContent = "Click image for 100% · Esc to close";
    }
  }

  function syncZoomCapability() {
    if (!dialog || !dialog.open || !modalImg || !stage) return;
    if (!modalImg.naturalWidth || !modalImg.naturalHeight) {
      dialog.dataset.canZoom = "true";
      updateZoomButton();
      return;
    }

    const styles = getComputedStyle(stage);
    const padX = parseFloat(styles.paddingLeft) + parseFloat(styles.paddingRight);
    const padY = parseFloat(styles.paddingTop) + parseFloat(styles.paddingBottom);
    const availW = Math.max(1, stage.clientWidth - padX);
    const availH = Math.max(1, stage.clientHeight - padY);

    const canZoom = modalImg.naturalWidth > availW + 2 || modalImg.naturalHeight > availH + 2;
    dialog.dataset.canZoom = String(canZoom);
    if (!canZoom && zoomMode === "actual") {
      setZoom("fit");
      return;
    }
    updateZoomButton();
  }

  function setZoom(mode, focalPoint) {
    if (!dialog || !stage || !modalImg) return;
    if (mode === "actual" && dialog.dataset.canZoom === "false") return;

    zoomMode = mode;
    dialog.dataset.zoom = mode;
    delete dialog.dataset.dragging;
    dragState = null;

    if (mode === "actual") {
      // Scroll so the clicked point (or image center) lands in the center of the viewport.
      const rx = focalPoint ? focalPoint.rx : 0.5;
      const ry = focalPoint ? focalPoint.ry : 0.5;
      requestAnimationFrame(() => {
        if (!dialog || !dialog.open || zoomMode !== "actual") return;
        const maxX = Math.max(0, stage.scrollWidth - stage.clientWidth);
        const maxY = Math.max(0, stage.scrollHeight - stage.clientHeight);
        stage.scrollLeft = Math.round(Math.max(0, Math.min(maxX, stage.scrollWidth * rx - stage.clientWidth / 2)));
        stage.scrollTop = Math.round(Math.max(0, Math.min(maxY, stage.scrollHeight * ry - stage.clientHeight / 2)));
        updateZoomButton();
      });
    } else {
      stage.scrollLeft = 0;
      stage.scrollTop = 0;
      requestAnimationFrame(syncZoomCapability);
    }

    updateZoomButton();
  }

  function toggleZoom(focalPoint) {
    setZoom(zoomMode === "fit" ? "actual" : "fit", focalPoint);
  }

  function isScrollbarClick(e) {
    if (!stage || e.target !== stage) return false;
    const rect = stage.getBoundingClientRect();
    const x = e.clientX - rect.left;
    const y = e.clientY - rect.top;
    return x >= stage.clientWidth || y >= stage.clientHeight;
  }

  function isBackdropTarget(target) {
    if (!target || target === modalImg) return false;
    if (target.closest && target.closest(".guide-lightbox__bar, .guide-lightbox__footer")) return false;
    return true;
  }

  function wireDialogEvents() {
    closeBtn.addEventListener("click", () => closeLightbox());
    zoomBtn.addEventListener("click", () => toggleZoom());

    modalImg.addEventListener("load", () => {
      syncZoomCapability();
    });

    modalImg.addEventListener("click", (e) => {
      e.stopPropagation();
      backdropPointerDown = false;
      if (suppressNextClick) {
        suppressNextClick = false;
        return;
      }
      if (zoomMode === "fit") {
        if (dialog.dataset.canZoom === "false") return;
        const rect = modalImg.getBoundingClientRect();
        const rx = rect.width > 0 ? Math.max(0, Math.min(1, (e.clientX - rect.left) / rect.width)) : 0.5;
        const ry = rect.height > 0 ? Math.max(0, Math.min(1, (e.clientY - rect.top) / rect.height)) : 0.5;
        setZoom("actual", { rx, ry });
      } else {
        setZoom("fit");
      }
    });

    // Mouse drag-to-pan when zoomed to 100%; touch uses native momentum scrolling.
    stage.addEventListener("pointerdown", (e) => {
      if (e.button !== 0) return;
      suppressNextClick = false;
      backdropPointerDown = isBackdropTarget(e.target) && !isScrollbarClick(e);
      if (zoomMode === "actual" && e.pointerType === "mouse" && e.target === modalImg) {
        dragState = {
          pointerId: e.pointerId,
          startX: e.clientX,
          startY: e.clientY,
          scrollLeft: stage.scrollLeft,
          scrollTop: stage.scrollTop,
          moved: false,
        };
      }
    });

    stage.addEventListener("pointermove", (e) => {
      if (!dragState || e.pointerId !== dragState.pointerId) return;
      const dx = e.clientX - dragState.startX;
      const dy = e.clientY - dragState.startY;
      if (!dragState.moved && Math.hypot(dx, dy) > 6) {
        dragState.moved = true;
        dialog.dataset.dragging = "true";
        if (stage.setPointerCapture) {
          try {
            stage.setPointerCapture(e.pointerId);
          } catch {
            // Pointer capture can fail if pointer is already released.
          }
        }
      }
      if (dragState.moved) {
        stage.scrollLeft = dragState.scrollLeft - dx;
        stage.scrollTop = dragState.scrollTop - dy;
      }
    });

    const endDrag = (e) => {
      if (!dragState || e.pointerId !== dragState.pointerId) return;
      if (dragState.moved) {
        suppressNextClick = true;
        setTimeout(() => {
          suppressNextClick = false;
        }, 0);
      }
      delete dialog.dataset.dragging;
      dragState = null;
    };

    stage.addEventListener("pointerup", endDrag);
    stage.addEventListener("pointercancel", endDrag);

    dialog.addEventListener("click", (e) => {
      if (suppressNextClick) {
        suppressNextClick = false;
        return;
      }
      if (!backdropPointerDown) return;
      backdropPointerDown = false;
      if (isBackdropTarget(e.target) && !isScrollbarClick(e)) {
        closeLightbox();
      }
    });

    dialog.addEventListener("keydown", (e) => {
      if (e.ctrlKey || e.metaKey || e.altKey) return;
      if (e.key === "z" || e.key === "Z") {
        if (dialog.dataset.canZoom !== "false" || zoomMode === "actual") {
          e.preventDefault();
          toggleZoom();
        }
      }
    });

    const unlockPage = () => {
      document.documentElement.classList.remove("guide-lightbox-open");
      delete dialog.dataset.dragging;
      dragState = null;
      suppressNextClick = false;
      backdropPointerDown = false;
    };

    dialog.addEventListener("cancel", unlockPage);

    dialog.addEventListener("close", () => {
      unlockPage();
      const trigger = activeTrigger;
      activeTrigger = null;
      if (trigger && trigger.isConnected) {
        trigger.focus({ preventScroll: true });
      }
    });

    window.addEventListener("resize", () => {
      if (dialog && dialog.open) {
        syncZoomCapability();
      }
    });

    if (typeof window.matchMedia === "function") {
      colorSchemeQuery = window.matchMedia("(prefers-color-scheme: light)");
      const onSchemeChange = () => {
        if (dialog && dialog.open) {
          // <picture> <source media="(prefers-color-scheme: ...)"> automatically swaps to
          // the matching high-res image; refresh zoom metrics once the new image resolves.
          requestAnimationFrame(syncZoomCapability);
        }
      };
      if (typeof colorSchemeQuery.addEventListener === "function") {
        colorSchemeQuery.addEventListener("change", onSchemeChange);
      } else if (typeof colorSchemeQuery.addListener === "function") {
        colorSchemeQuery.addListener(onSchemeChange);
      }
    }
  }

  function populatePicture(sourceTarget, sourceImg) {
    const frag = document.createDocumentFragment();

    // Clone every <source> from the originating <picture>, keeping media/type intact
    // but collapsing srcset to its highest-resolution (@2x) URL so the lightbox never
    // settles for a 1x thumbnail.
    if (sourceTarget.tagName === "PICTURE") {
      for (const source of sourceTarget.querySelectorAll("source")) {
        const hiUrl = highestResUrl(source.getAttribute("srcset"), "");
        if (!hiUrl) continue;
        const clone = document.createElement("source");
        const media = source.getAttribute("media");
        const type = source.getAttribute("type");
        if (media) clone.setAttribute("media", media);
        if (type) clone.setAttribute("type", type);
        clone.setAttribute("srcset", hiUrl);
        frag.appendChild(clone);
      }
    }

    const fallbackHi = highestResUrl(
      sourceImg.getAttribute("srcset"),
      sourceImg.getAttribute("src") || sourceImg.currentSrc || ""
    );

    // Replace modalImg cleanly so browsers always re-evaluate <picture> sources immediately.
    const nextImg = modalImg;
    nextImg.removeAttribute("srcset");
    nextImg.removeAttribute("sizes");
    nextImg.removeAttribute("width");
    nextImg.removeAttribute("height");
    nextImg.alt = sourceImg.getAttribute("alt") || "";
    nextImg.src = fallbackHi;

    picture.replaceChildren(frag, nextImg);
  }

  function openLightbox(trigger, sourceTarget, sourceImg) {
    ensureDialog();
    activeTrigger = trigger;

    const caption = captionFor(sourceTarget, sourceImg);
    if (caption) {
      captionEl.textContent = caption;
      footer.hidden = false;
      dialog.removeAttribute("aria-label");
      dialog.setAttribute("aria-labelledby", captionEl.id);
    } else {
      captionEl.textContent = "";
      footer.hidden = true;
      dialog.removeAttribute("aria-labelledby");
      dialog.setAttribute("aria-label", "Expanded screenshot");
    }

    zoomMode = "fit";
    dialog.dataset.zoom = "fit";
    dialog.dataset.canZoom = "true";
    populatePicture(sourceTarget, sourceImg);
    updateZoomButton();

    document.documentElement.classList.add("guide-lightbox-open");
    if (!dialog.open) {
      dialog.showModal();
    }
    stage.scrollLeft = 0;
    stage.scrollTop = 0;
    closeBtn.focus({ preventScroll: true });

    if (modalImg.complete && modalImg.naturalWidth > 0) {
      requestAnimationFrame(syncZoomCapability);
    }
  }

  function closeLightbox() {
    if (dialog && dialog.open) {
      document.documentElement.classList.remove("guide-lightbox-open");
      dialog.close();
    }
  }

  function wrapTarget(target, img) {
    if (!target.parentNode || target.closest(".guide-shot-trigger")) return;

    const button = document.createElement("button");
    button.type = "button";
    button.className = "guide-shot-trigger";
    button.setAttribute("aria-haspopup", "dialog");
    const caption = captionFor(target, img);
    button.setAttribute("aria-label", caption ? `Expand image: ${caption}` : "Expand image");

    const hint = document.createElement("span");
    hint.className = "guide-shot-hint";
    hint.setAttribute("aria-hidden", "true");
    hint.append(ICONS.expand(), document.createTextNode("Expand"));

    target.parentNode.insertBefore(button, target);
    button.append(target, hint);

    button.addEventListener("click", () => {
      openLightbox(button, target, img);
    });
  }

  function enhance(root) {
    // If an instant navigation swapped out the active trigger, close the open modal.
    if (dialog && dialog.open && activeTrigger && !activeTrigger.isConnected) {
      closeLightbox();
    }

    const scope =
      (root && root.querySelector && root.querySelector(".md-content .md-typeset")) ||
      document.querySelector(".md-content .md-typeset") ||
      document.querySelector(".md-typeset");
    if (!scope) return;

    // 1. Enhance <picture> elements (primary path for all lab shots).
    for (const pic of scope.querySelectorAll("picture")) {
      const img = pic.querySelector("img");
      if (!img || !isEligibleImage(img)) continue;
      wrapTarget(pic, img);
    }

    // 2. Enhance standalone <img> elements (e.g. Markdown images or img.shot outside <picture>).
    for (const img of scope.querySelectorAll("img")) {
      if (img.closest("picture")) continue;
      if (!isEligibleImage(img)) continue;
      wrapTarget(img, img);
    }
  }

  function init() {
    if (typeof HTMLDialogElement === "undefined" || !("showModal" in HTMLDialogElement.prototype)) {
      return;
    }
    enhance(document);
    // Support Zensical / MkDocs Material instant navigation lifecycle when enabled.
    if (typeof window.document$ !== "undefined" && window.document$ && typeof window.document$.subscribe === "function") {
      window.document$.subscribe((doc) => enhance(doc || document));
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init, { once: true });
  } else {
    init();
  }
})();
