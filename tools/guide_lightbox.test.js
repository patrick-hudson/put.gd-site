// Offline behavioral tests for public/_site/guide-lightbox.js on a lightweight fake DOM.
// tools/test_userguide.py runs this via `node --test`.
"use strict";

const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const { test } = require("node:test");
const vm = require("node:vm");

const SOURCE = fs.readFileSync(path.join(__dirname, "../public/_site/guide-lightbox.js"), "utf8");

function matchesSingle(el, sel) {
  if (!el || el.nodeType !== 1) return false;
  let rest = sel.trim();
  if (!rest) return false;

  // Attribute selector [attr] or [attr="val"]
  const attrMatches = [];
  rest = rest.replace(/\[([^\]=]+)(?:="([^"]*)")?\]/g, (_, name, val) => {
    attrMatches.push([name.trim(), val]);
    return "";
  });

  const parts = rest.split(".");
  const tagPart = parts[0];
  const classParts = parts.slice(1).filter(Boolean);

  if (tagPart && el.tagName !== tagPart.toUpperCase()) return false;
  for (const cls of classParts) {
    if (!el.classList.contains(cls)) return false;
  }
  for (const [name, val] of attrMatches) {
    if (val === undefined) {
      if (el.getAttribute(name) === null) return false;
    } else if (el.getAttribute(name) !== val) {
      return false;
    }
  }
  return true;
}

function matchesSelector(el, selectorList) {
  for (const raw of selectorList.split(",")) {
    const chain = raw.trim().split(/\s+/).filter(Boolean);
    if (!chain.length) continue;
    if (!matchesSingle(el, chain[chain.length - 1])) continue;
    if (chain.length === 1) return true;
    let cur = el.parentNode;
    let idx = chain.length - 2;
    while (cur && idx >= 0) {
      if (matchesSingle(cur, chain[idx])) idx--;
      cur = cur.parentNode;
    }
    if (idx < 0) return true;
  }
  return false;
}

class FakeNode {
  constructor(nodeType) {
    this.nodeType = nodeType;
    this.parentNode = null;
    this.childNodes = [];
  }
  get isConnected() {
    let cur = this;
    while (cur) {
      if (cur._isRoot) return true;
      cur = cur.parentNode;
    }
    return false;
  }
}

class FakeText extends FakeNode {
  constructor(data) {
    super(3);
    this.data = String(data);
  }
  get textContent() {
    return this.data;
  }
  set textContent(v) {
    this.data = String(v);
  }
}

class FakeFragment extends FakeNode {
  constructor() {
    super(11);
  }
  appendChild(node) {
    if (node.parentNode) node.parentNode.removeChild(node);
    node.parentNode = this;
    this.childNodes.push(node);
    return node;
  }
  removeChild(node) {
    const i = this.childNodes.indexOf(node);
    if (i >= 0) {
      this.childNodes.splice(i, 1);
      node.parentNode = null;
    }
    return node;
  }
}

class FakeElement extends FakeNode {
  constructor(tagName, ownerDoc) {
    super(1);
    this.tagName = tagName.toUpperCase();
    this.ownerDocument = ownerDoc;
    this.attrs = Object.create(null);
    this.listeners = Object.create(null);
    this.dataset = Object.create(null);
    this._classes = new Set();
    this.hidden = false;
    this.disabled = false;
    this.tabIndex = -1;
    this.title = "";
    this.type = "";
    this.open = false;
    this.complete = false;
    this.naturalWidth = 0;
    this.naturalHeight = 0;
    this.clientWidth = 0;
    this.clientHeight = 0;
    this.clientLeft = 0;
    this.clientTop = 0;
    this.scrollWidth = 0;
    this.scrollHeight = 0;
    this.scrollLeft = 0;
    this.scrollTop = 0;
    this.rect = { left: 0, top: 0, width: 0, height: 0 };
    this.capturedPointers = new Set();
    this.classList = {
      add: (...names) => names.forEach((n) => n && this._classes.add(n)),
      remove: (...names) => names.forEach((n) => this._classes.delete(n)),
      contains: (n) => this._classes.has(n),
    };
  }

  get className() {
    return [...this._classes].join(" ");
  }
  set className(val) {
    this._classes = new Set(String(val || "").split(/\s+/).filter(Boolean));
  }
  get id() {
    return this.attrs.id || "";
  }
  set id(val) {
    this.attrs.id = String(val);
  }
  get src() {
    return this.attrs.src || "";
  }
  set src(val) {
    this.attrs.src = String(val);
  }
  get alt() {
    return this.attrs.alt || "";
  }
  set alt(val) {
    this.attrs.alt = String(val);
  }
  get textContent() {
    return this.childNodes.map((c) => c.textContent).join("");
  }
  set textContent(val) {
    this.childNodes.forEach((c) => { c.parentNode = null; });
    this.childNodes = val === "" || val == null ? [] : [new FakeText(val)];
    this.childNodes.forEach((c) => { c.parentNode = this; });
  }

  getAttribute(name) {
    if (name === "class") return this.className || null;
    return name in this.attrs ? this.attrs[name] : null;
  }
  setAttribute(name, value) {
    if (name === "class") {
      this.className = value;
      return;
    }
    this.attrs[name] = String(value);
  }
  removeAttribute(name) {
    if (name === "class") {
      this.className = "";
      return;
    }
    delete this.attrs[name];
  }

  removeChild(node) {
    const i = this.childNodes.indexOf(node);
    if (i >= 0) {
      this.childNodes.splice(i, 1);
      node.parentNode = null;
    }
    return node;
  }

  insertBefore(node, ref) {
    if (node.nodeType === 11) {
      for (const child of [...node.childNodes]) {
        this.insertBefore(child, ref);
      }
      return node;
    }
    if (node.parentNode) node.parentNode.removeChild(node);
    node.parentNode = this;
    const idx = ref ? this.childNodes.indexOf(ref) : -1;
    if (idx >= 0) this.childNodes.splice(idx, 0, node);
    else this.childNodes.push(node);
    return node;
  }

  appendChild(node) {
    return this.insertBefore(node, null);
  }

  append(...nodes) {
    for (const node of nodes) {
      this.appendChild(typeof node === "string" ? new FakeText(node) : node);
    }
  }

  replaceChildren(...nodes) {
    for (const c of [...this.childNodes]) this.removeChild(c);
    this.append(...nodes);
  }

  querySelectorAll(selector) {
    const out = [];
    const walk = (node) => {
      for (const child of node.childNodes) {
        if (child.nodeType === 1) {
          if (matchesSelector(child, selector)) out.push(child);
          walk(child);
        }
      }
    };
    walk(this);
    return out;
  }

  querySelector(selector) {
    return this.querySelectorAll(selector)[0] || null;
  }

  closest(selector) {
    let cur = this;
    while (cur && cur.nodeType === 1) {
      if (matchesSelector(cur, selector)) return cur;
      cur = cur.parentNode;
    }
    return null;
  }

  getBoundingClientRect() {
    return { ...this.rect };
  }

  focus() {
    this.ownerDocument.activeElement = this;
  }

  showModal() {
    this.open = true;
  }

  close() {
    if (!this.open) return;
    this.open = false;
    this.dispatchEvent({ type: "close", bubbles: false });
  }

  setPointerCapture(id) {
    this.capturedPointers.add(id);
  }

  releasePointerCapture(id) {
    this.capturedPointers.delete(id);
  }

  addEventListener(type, fn, opts) {
    (this.listeners[type] ||= []).push({ fn, once: Boolean(opts && opts.once) });
  }

  dispatchEvent(event) {
    const evt = {
      bubbles: true,
      defaultPrevented: false,
      propagationStopped: false,
      preventDefault() { this.defaultPrevented = true; },
      stopPropagation() { this.propagationStopped = true; },
      ...event,
      target: event.target || this,
    };
    let cur = this;
    while (cur) {
      evt.currentTarget = cur;
      const list = [...(cur.listeners && cur.listeners[evt.type] || [])];
      for (const entry of list) {
        if (entry.once) {
          const arr = cur.listeners[evt.type];
          const idx = arr.indexOf(entry);
          if (idx >= 0) arr.splice(idx, 1);
        }
        entry.fn.call(cur, evt);
      }
      if (!evt.bubbles || evt.propagationStopped) break;
      cur = cur.parentNode;
    }
    return !evt.defaultPrevented;
  }
}

function createEnv({ hasDialog = true, withInstantNav = false } = {}) {
  const docListeners = Object.create(null);
  const winListeners = Object.create(null);
  const rafQueue = [];
  const timeouts = [];
  const docSubscribers = [];

  const document = {
    readyState: "complete",
    activeElement: null,
    createElement(tag) {
      return new FakeElement(tag, document);
    },
    createElementNS(_ns, tag) {
      return new FakeElement(tag, document);
    },
    createTextNode(text) {
      return new FakeText(text);
    },
    createDocumentFragment() {
      return new FakeFragment();
    },
    addEventListener(type, fn, opts) {
      (docListeners[type] ||= []).push({ fn, once: Boolean(opts && opts.once) });
    },
    querySelector(sel) {
      return html.querySelector(sel);
    },
    querySelectorAll(sel) {
      return html.querySelectorAll(sel);
    },
  };

  const html = new FakeElement("html", document);
  html._isRoot = true;
  const body = new FakeElement("body", document);
  html.appendChild(body);
  document.documentElement = html;
  document.body = body;

  const header = document.createElement("header");
  header.className = "top";
  const brand = document.createElement("a");
  brand.className = "brand";
  const logo = document.createElement("img");
  logo.src = "/_site/logo.svg";
  brand.appendChild(logo);
  header.appendChild(brand);

  const main = document.createElement("main");
  const mdContent = document.createElement("div");
  mdContent.className = "md-content";
  const article = document.createElement("article");
  article.className = "md-content__inner md-typeset";
  mdContent.appendChild(article);
  main.appendChild(mdContent);
  body.append(header, main);

  const schemeListeners = [];
  const window = {
    document,
    HTMLDialogElement: hasDialog ? { prototype: { showModal() {} } } : undefined,
    addEventListener(type, fn) {
      (winListeners[type] ||= []).push(fn);
    },
    dispatchEvent(evt) {
      for (const fn of [...(winListeners[evt.type] || [])]) fn(evt);
    },
    matchMedia() {
      return {
        matches: false,
        addEventListener(_type, fn) { schemeListeners.push(fn); },
      };
    },
  };

  if (withInstantNav) {
    window.document$ = {
      subscribe(fn) {
        docSubscribers.push(fn);
      },
      emit(doc) {
        for (const fn of docSubscribers) fn(doc);
      },
    };
  }

  const sandbox = {
    window,
    document,
    HTMLDialogElement: window.HTMLDialogElement,
    getComputedStyle(el) {
      return el._computedStyle || { paddingLeft: "24px", paddingRight: "24px", paddingTop: "16px", paddingBottom: "16px" };
    },
    requestAnimationFrame(fn) {
      rafQueue.push(fn);
      return rafQueue.length;
    },
    setTimeout(fn) {
      timeouts.push(fn);
      return timeouts.length;
    },
  };

  return {
    window,
    document,
    html,
    body,
    article,
    header,
    logo,
    run() {
      vm.runInNewContext(SOURCE, sandbox, { filename: "guide-lightbox.js" });
    },
    flushRaf() {
      while (rafQueue.length) rafQueue.shift()();
    },
    flushTimeouts() {
      while (timeouts.length) timeouts.shift()();
    },
    triggerSchemeChange() {
      for (const fn of schemeListeners) fn({ matches: true });
    },
  };
}

function makeShotPicture(document, name, { alt = "Settings window", stamp = "" } = {}) {
  const pic = document.createElement("picture");
  pic.className = "shot";
  const s1 = document.createElement("source");
  s1.setAttribute("media", "(prefers-color-scheme: light)");
  s1.setAttribute("type", "image/avif");
  s1.setAttribute("sizes", "(max-width: 760px) calc(100vw - 32px), 720px");
  s1.setAttribute("srcset", `/_site/shots/${name}-light.avif${stamp} 1368w, /_site/shots/${name}-light@2x.avif${stamp} 2736w`);

  const s2 = document.createElement("source");
  s2.setAttribute("type", "image/avif");
  s2.setAttribute("srcset", `/_site/shots/${name}-dark@2x.avif${stamp} 2736w, /_site/shots/${name}-dark.avif${stamp} 1368w`);

  const s3 = document.createElement("source");
  s3.setAttribute("media", "(prefers-color-scheme: light)");
  s3.setAttribute("type", "image/webp");
  s3.setAttribute("srcset", `/_site/shots/${name}-light.webp${stamp}, /_site/shots/${name}-light@2x.webp${stamp} 2x`);

  const img = document.createElement("img");
  img.setAttribute("src", `/_site/shots/${name}-dark.webp${stamp}`);
  img.setAttribute("srcset", `/_site/shots/${name}-dark.webp${stamp} 1368w, /_site/shots/${name}-dark@2x.webp${stamp} 2736w`);
  img.setAttribute("alt", alt);

  pic.append(s1, s2, s3, img);
  return pic;
}

test("strictly scopes enhancement to .shot images inside .md-content .md-typeset", () => {
  const env = createEnv();
  const { document, article, body } = env;

  const p = document.createElement("p");
  const pic = makeShotPicture(document, "general");
  p.appendChild(pic);

  const standaloneShot = document.createElement("img");
  standaloneShot.className = "shot";
  standaloneShot.setAttribute("src", "/_site/shots/tray-dark.webp");
  standaloneShot.setAttribute("alt", "Tray");

  // Unmarked <picture> containing an explicitly marked <img class="shot"> MUST be enhanced.
  const unmarkedPicWithShotImg = document.createElement("picture");
  const markedImg = document.createElement("img");
  markedImg.className = "shot";
  markedImg.setAttribute("src", "/_site/shots/about-dark.webp");
  markedImg.setAttribute("alt", "About");
  unmarkedPicWithShotImg.appendChild(markedImg);

  // Unmarked <picture> without .shot on either element must NOT be enhanced.
  const unmarkedPic = document.createElement("picture");
  const plainPicImg = document.createElement("img");
  plainPicImg.setAttribute("src", "/_site/decorative.png");
  unmarkedPic.appendChild(plainPicImg);

  // Non-screenshot 16x16 PNG icon without explicit width attribute must NOT be enhanced.
  const tinyIcon = document.createElement("img");
  tinyIcon.setAttribute("src", "/_site/icon.png");
  tinyIcon.setAttribute("alt", "Inline icon");

  // Linked .shot image must NOT be enhanced.
  const link = document.createElement("a");
  link.setAttribute("href", "/other");
  link.appendChild(makeShotPicture(document, "linked"));

  // Opt-out .shot image must NOT be enhanced.
  const optOut = makeShotPicture(document, "optout");
  optOut.setAttribute("data-no-lightbox", "");

  // Outside .md-content .md-typeset (e.g. a sibling .md-typeset in footer/dialog) must NOT be enhanced.
  const outsideTypeset = document.createElement("div");
  outsideTypeset.className = "md-typeset";
  outsideTypeset.appendChild(makeShotPicture(document, "outside"));
  body.appendChild(outsideTypeset);

  article.append(p, standaloneShot, unmarkedPicWithShotImg, unmarkedPic, tinyIcon, link, optOut);
  env.run();

  const triggers = document.querySelectorAll(".guide-shot-trigger");
  assert.equal(triggers.length, 3);
  assert.ok(pic.closest(".guide-shot-trigger"));
  assert.ok(standaloneShot.closest(".guide-shot-trigger"));
  assert.ok(unmarkedPicWithShotImg.closest(".guide-shot-trigger"));
  assert.equal(unmarkedPic.closest(".guide-shot-trigger"), null);
  assert.equal(tinyIcon.closest(".guide-shot-trigger"), null);
  assert.equal(link.querySelector(".guide-shot-trigger"), null);
  assert.equal(optOut.closest(".guide-shot-trigger"), null);
  assert.equal(env.logo.closest(".guide-shot-trigger"), null);
  assert.equal(outsideTypeset.querySelector(".guide-shot-trigger"), null);
});

test("clones highest-res @2x sources with stamps intact and prefers figcaption over alt", () => {
  const env = createEnv();
  const { document, article } = env;

  const fig = document.createElement("figure");
  const pic = makeShotPicture(document, "general", { alt: "Alt fallback", stamp: "?v=deadbeef" });
  const cap = document.createElement("figcaption");
  cap.textContent = "  Explicit figure caption  ";
  fig.append(pic, cap);
  article.appendChild(fig);
  env.run();

  const trigger = article.querySelector(".guide-shot-trigger");
  assert.equal(trigger.getAttribute("aria-haspopup"), "dialog");
  assert.equal(trigger.getAttribute("aria-label"), "Expand image: Explicit figure caption");

  trigger.dispatchEvent({ type: "click" });

  const dlg = document.querySelector(".guide-lightbox");
  assert.equal(dlg.open, true);
  assert.equal(dlg.getAttribute("aria-labelledby"), "guide-lightbox-caption");
  assert.equal(dlg.querySelector(".guide-lightbox__caption").textContent, "Explicit figure caption");

  const sources = dlg.querySelectorAll(".guide-lightbox__picture source");
  assert.equal(sources.length, 3);
  assert.equal(sources[0].getAttribute("media"), "(prefers-color-scheme: light)");
  assert.equal(sources[0].getAttribute("type"), "image/avif");
  assert.equal(sources[0].getAttribute("srcset"), "/_site/shots/general-light@2x.avif?v=deadbeef");
  assert.equal(sources[1].getAttribute("srcset"), "/_site/shots/general-dark@2x.avif?v=deadbeef");
  assert.equal(sources[2].getAttribute("srcset"), "/_site/shots/general-light@2x.webp?v=deadbeef");

  const modalImg = dlg.querySelector(".guide-lightbox__img");
  assert.equal(modalImg.getAttribute("src"), "/_site/shots/general-dark@2x.webp?v=deadbeef");
});

test("gates zoom until image loads, disables on error, and centers focal point excluding stage padding", () => {
  const env = createEnv();
  const { document, article } = env;
  article.appendChild(makeShotPicture(document, "edit", { alt: "" }));
  env.run();

  const trigger = article.querySelector(".guide-shot-trigger");
  trigger.dispatchEvent({ type: "click" });

  const dlg = document.querySelector(".guide-lightbox");
  const stage = dlg.querySelector(".guide-lightbox__stage");
  const zoomBtn = dlg.querySelector(".guide-lightbox__zoom");
  const modalImg = dlg.querySelector(".guide-lightbox__img");

  // Empty caption hides footer and uses aria-label fallback.
  assert.equal(dlg.querySelector(".guide-lightbox__footer").hidden, true);
  assert.equal(dlg.getAttribute("aria-label"), "Expanded screenshot");

  // Before load: zoom MUST be disabled; clicking image or pressing 'z' does nothing.
  assert.equal(dlg.dataset.canZoom, "false");
  assert.equal(zoomBtn.disabled, true);
  modalImg.dispatchEvent({ type: "click", clientX: 500, clientY: 300 });
  assert.equal(dlg.dataset.zoom, "fit");
  dlg.dispatchEvent({ type: "keydown", key: "z" });
  assert.equal(dlg.dataset.zoom, "fit");

  // Configure stage (1000x600 with padding 24px X, 16px Y => avail 952x568).
  stage.clientWidth = 1000;
  stage.clientHeight = 600;
  stage.rect = { left: 0, top: 52, width: 1000, height: 600 };

  // Image error keeps zoom disabled.
  modalImg.dispatchEvent({ type: "error" });
  assert.equal(dlg.dataset.canZoom, "false");
  assert.equal(zoomBtn.disabled, true);

  // Successful load of 2000x1200 image enables zoom.
  modalImg.naturalWidth = 2000;
  modalImg.naturalHeight = 1200;
  modalImg.clientLeft = 1;
  modalImg.clientTop = 1;
  modalImg.clientWidth = 950;
  modalImg.clientHeight = 570;
  modalImg.rect = { left: 24, top: 67, width: 952, height: 572 };
  modalImg.dispatchEvent({ type: "load" });
  assert.equal(dlg.dataset.canZoom, "true");
  assert.equal(zoomBtn.disabled, false);

  // Click at 25% X, 75% Y of the content box in fit mode:
  // contentLeft = 24 + 1 = 25; contentTop = 67 + 1 = 68
  const clickX = 25 + 950 * 0.25;
  const clickY = 68 + 570 * 0.75;
  modalImg.dispatchEvent({ type: "click", clientX: clickX, clientY: clickY });
  assert.equal(dlg.dataset.zoom, "actual");

  // Now simulate 100% layout in stage with 20px padding (total scrollWidth = 2042, scrollHeight = 1242).
  // Image border-box sits at (left: 20, top: 72) relative to viewport (stageRect.left=0, top=52),
  // so imgLeft = 20 + 1 = 21, imgTop = 20 + 1 = 21 in stage scroll coords!
  stage.scrollWidth = 2042;
  stage.scrollHeight = 1242;
  stage.scrollLeft = 0;
  stage.scrollTop = 0;
  modalImg.clientWidth = 2000;
  modalImg.clientHeight = 1200;
  modalImg.rect = { left: 20, top: 72, width: 2002, height: 1202 };
  env.flushRaf();

  // Expected scroll: targetX = 21 + 2000*0.25 = 521 -> 521 - 500 = 21
  //                  targetY = 21 + 1200*0.75 = 921 -> 921 - 300 = 621
  assert.equal(stage.scrollLeft, 21);
  assert.equal(stage.scrollTop, 621);

  // Ctrl+z must NOT toggle zoom; plain 'z' toggles back to fit.
  dlg.dispatchEvent({ type: "keydown", key: "z", ctrlKey: true });
  assert.equal(dlg.dataset.zoom, "actual");
  dlg.dispatchEvent({ type: "keydown", key: "z" });
  assert.equal(dlg.dataset.zoom, "fit");
});

test("pans on drag and cancels drag state on outside release, buttons=0, lostpointercapture, and blur", () => {
  const env = createEnv();
  const { document, window, article } = env;
  article.appendChild(makeShotPicture(document, "general"));
  env.run();

  const trigger = article.querySelector(".guide-shot-trigger");
  trigger.dispatchEvent({ type: "click" });
  const dlg = document.querySelector(".guide-lightbox");
  const stage = dlg.querySelector(".guide-lightbox__stage");
  const modalImg = dlg.querySelector(".guide-lightbox__img");

  stage.clientWidth = 1000;
  stage.clientHeight = 600;
  stage.scrollWidth = 2800;
  stage.scrollHeight = 1900;
  modalImg.naturalWidth = 2736;
  modalImg.naturalHeight = 1856;
  modalImg.clientWidth = 900;
  modalImg.clientHeight = 610;
  modalImg.dispatchEvent({ type: "load" });
  dlg.querySelector(".guide-lightbox__zoom").dispatchEvent({ type: "click" });
  env.flushRaf();
  assert.equal(dlg.dataset.zoom, "actual");

  // 1. Normal drag pans and suppresses synthetic click.
  stage.scrollLeft = 500;
  stage.scrollTop = 400;
  modalImg.dispatchEvent({ type: "pointerdown", button: 0, pointerType: "mouse", pointerId: 1, clientX: 300, clientY: 300 });
  stage.dispatchEvent({ type: "pointermove", pointerId: 1, buttons: 1, clientX: 250, clientY: 220 });
  assert.equal(dlg.dataset.dragging, "true");
  assert.equal(stage.scrollLeft, 550);
  assert.equal(stage.scrollTop, 480);
  window.dispatchEvent({ type: "pointerup", pointerId: 1 });
  assert.equal(dlg.dataset.dragging, undefined);
  // Synthetic click right after drag must not exit actual zoom.
  modalImg.dispatchEvent({ type: "click", clientX: 250, clientY: 220 });
  assert.equal(dlg.dataset.zoom, "actual");
  env.flushTimeouts();

  // 2. Release outside stage before movement threshold: subsequent move must NOT pan.
  modalImg.dispatchEvent({ type: "pointerdown", button: 0, pointerType: "mouse", pointerId: 2, clientX: 300, clientY: 300 });
  window.dispatchEvent({ type: "pointerup", pointerId: 2 });
  stage.dispatchEvent({ type: "pointermove", pointerId: 2, buttons: 0, clientX: 100, clientY: 100 });
  assert.equal(stage.scrollLeft, 550);
  assert.equal(dlg.dataset.dragging, undefined);

  // 3. pointermove with buttons === 0 cancels active drag.
  modalImg.dispatchEvent({ type: "pointerdown", button: 0, pointerType: "mouse", pointerId: 3, clientX: 300, clientY: 300 });
  stage.dispatchEvent({ type: "pointermove", pointerId: 3, buttons: 0, clientX: 100, clientY: 100 });
  assert.equal(stage.scrollLeft, 550);

  // 4. lostpointercapture and window blur cancel drag cleanly.
  modalImg.dispatchEvent({ type: "pointerdown", button: 0, pointerType: "mouse", pointerId: 4, clientX: 300, clientY: 300 });
  stage.dispatchEvent({ type: "pointermove", pointerId: 4, buttons: 1, clientX: 200, clientY: 200 });
  assert.equal(dlg.dataset.dragging, "true");
  stage.dispatchEvent({ type: "lostpointercapture", pointerId: 4 });
  assert.equal(dlg.dataset.dragging, undefined);

  modalImg.dispatchEvent({ type: "pointerdown", button: 0, pointerType: "mouse", pointerId: 5, clientX: 300, clientY: 300 });
  stage.dispatchEvent({ type: "pointermove", pointerId: 5, buttons: 1, clientX: 200, clientY: 200 });
  window.dispatchEvent({ type: "blur" });
  assert.equal(dlg.dataset.dragging, undefined);
});

test("restores focus on close, Escape, and backdrop click (ignoring scrollbar clicks)", () => {
  const env = createEnv();
  const { document, html, article } = env;
  article.appendChild(makeShotPicture(document, "general"));
  env.run();

  const trigger = article.querySelector(".guide-shot-trigger");
  trigger.dispatchEvent({ type: "click" });
  const dlg = document.querySelector(".guide-lightbox");
  const stage = dlg.querySelector(".guide-lightbox__stage");
  stage.clientWidth = 980;
  stage.clientHeight = 600;
  stage.rect = { left: 0, top: 52, width: 1000, height: 600 };

  assert.equal(html.classList.contains("guide-lightbox-open"), true);

  // Clicking on the scrollbar area (clientX >= stage.clientWidth) must NOT close.
  stage.dispatchEvent({ type: "pointerdown", button: 0, clientX: 990, clientY: 200 });
  stage.dispatchEvent({ type: "click", clientX: 990, clientY: 200 });
  assert.equal(dlg.open, true);

  // Clicking genuine backdrop closes and restores focus.
  stage.dispatchEvent({ type: "pointerdown", button: 0, clientX: 10, clientY: 200 });
  stage.dispatchEvent({ type: "click", clientX: 10, clientY: 200 });
  assert.equal(dlg.open, false);
  assert.equal(html.classList.contains("guide-lightbox-open"), false);
  assert.equal(document.activeElement, trigger);

  // Reopen and simulate Escape (cancel + close).
  trigger.dispatchEvent({ type: "click" });
  assert.equal(html.classList.contains("guide-lightbox-open"), true);
  dlg.dispatchEvent({ type: "cancel", bubbles: false });
  assert.equal(html.classList.contains("guide-lightbox-open"), false);
  dlg.close();
  assert.equal(document.activeElement, trigger);
});

test("handles repeated enhancement and Zensical document$ instant navigation safely", () => {
  const env = createEnv({ withInstantNav: true });
  const { document, window, article } = env;
  const firstPic = makeShotPicture(document, "general");
  article.appendChild(firstPic);
  env.run();

  // Re-emitting document$ must not double-wrap.
  window.document$.emit(document);
  assert.equal(article.querySelectorAll(".guide-shot-trigger").length, 1);

  // Open lightbox, then simulate instant navigation replacing article contents.
  const firstTrigger = article.querySelector(".guide-shot-trigger");
  firstTrigger.dispatchEvent({ type: "click" });
  const dlg = document.querySelector(".guide-lightbox");
  assert.equal(dlg.open, true);

  const nextPic = makeShotPicture(document, "edit");
  article.replaceChildren(nextPic);
  window.document$.emit(document);

  assert.equal(dlg.open, false);
  assert.equal(article.querySelectorAll(".guide-shot-trigger").length, 1);
  assert.ok(nextPic.closest(".guide-shot-trigger"));
});

test("ignores stale image events across successive opens and resets zoom on error while zoomed", () => {
  const env = createEnv();
  const { document, article } = env;
  article.append(makeShotPicture(document, "general", { alt: "Shot A" }), makeShotPicture(document, "edit", { alt: "Shot B" }));
  env.run();

  const [triggerA, triggerB] = article.querySelectorAll(".guide-shot-trigger");
  triggerA.dispatchEvent({ type: "click" });

  const dlg = document.querySelector(".guide-lightbox");
  const stage = dlg.querySelector(".guide-lightbox__stage");
  const zoomBtn = dlg.querySelector(".guide-lightbox__zoom");
  const imgA = dlg.querySelector(".guide-lightbox__img");

  stage.clientWidth = 1000;
  stage.clientHeight = 600;
  imgA.naturalWidth = 2736;
  imgA.naturalHeight = 1856;
  imgA.clientWidth = 900;
  imgA.clientHeight = 610;
  imgA.dispatchEvent({ type: "load" });
  assert.equal(dlg.dataset.canZoom, "true");

  // Zoom into Shot A, then simulate an image error while zoomed (e.g. failed live theme swap):
  // mode MUST reset back to fit and zoom MUST disable.
  zoomBtn.dispatchEvent({ type: "click" });
  assert.equal(dlg.dataset.zoom, "actual");
  imgA.dispatchEvent({ type: "error" });
  assert.equal(dlg.dataset.zoom, "fit");
  assert.equal(dlg.dataset.canZoom, "false");
  assert.equal(zoomBtn.disabled, true);

  // Reload A cleanly and close.
  imgA.dispatchEvent({ type: "load" });
  assert.equal(dlg.dataset.canZoom, "true");
  dlg.querySelector(".guide-lightbox__close").dispatchEvent({ type: "click" });
  assert.equal(dlg.open, false);

  // Open Shot B: fresh <img> is created and zoom starts disabled until B loads.
  triggerB.dispatchEvent({ type: "click" });
  const imgB = dlg.querySelector(".guide-lightbox__img");
  assert.notEqual(imgB, imgA);
  assert.equal(dlg.dataset.canZoom, "false");
  assert.equal(zoomBtn.disabled, true);

  // Delayed load/error events from A's old <img> MUST be ignored.
  imgA.dispatchEvent({ type: "load" });
  assert.equal(dlg.dataset.canZoom, "false");
  assert.equal(zoomBtn.disabled, true);
  imgA.dispatchEvent({ type: "error" });
  assert.equal(dlg.dataset.canZoom, "false");
  assert.equal(zoomBtn.disabled, true);

  // Once B itself loads, zoom enables.
  imgB.naturalWidth = 3218;
  imgB.naturalHeight = 2040;
  imgB.clientWidth = 920;
  imgB.clientHeight = 583;
  imgB.dispatchEvent({ type: "load" });
  assert.equal(dlg.dataset.canZoom, "true");
  assert.equal(zoomBtn.disabled, false);
});

test("gracefully skips enhancement when HTMLDialogElement.showModal is unavailable", () => {
  const env = createEnv({ hasDialog: false });
  const { document, article } = env;
  article.appendChild(makeShotPicture(document, "general"));
  env.run();

  assert.equal(document.querySelectorAll(".guide-shot-trigger").length, 0);
  assert.equal(document.querySelector(".guide-lightbox"), null);
});
