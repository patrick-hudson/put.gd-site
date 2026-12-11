// Offline tests for public/_site/versions.js against the selectors in public/versions.html.
"use strict";
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const { test } = require("node:test");
const { render } = require("../public/_site/versions.js");

const HTML = fs.readFileSync(path.join(__dirname, "../public/versions.html"), "utf8");

class Node {
  constructor(tag, text = "") {
    this.tagName = tag;
    this.className = "";
    this.hidden = false;
    this.style = {};
    this.children = [];
    this._text = text;
  }
  get textContent() {
    if (this.children.length) {
      return this._text + this.children.map((c) => c.textContent).join("");
    }
    return this._text;
  }
  set textContent(v) {
    this._text = String(v);
    this.children = [];
  }
  appendChild(child) {
    this.children.push(child);
    return child;
  }
}

function makeDocument() {
  const bySelector = {
    "[data-state]": new Node("P"),
    "[data-today-label]": new Node("SPAN", "Today"),
    "[data-today]": new Node("SPAN"),
    "[data-today-progress]": Object.assign(new Node("SPAN", "in progress"), { hidden: true }),
    '[data-stat="active"]': new Node("DD", "0"),
    '[data-stat="updated"]': new Node("DD", "0"),
    '[data-stat="new"]': new Node("DD", "0"),
    '[data-table="stable"] tbody': new Node("TBODY"),
    '[data-table="nightly"] tbody': new Node("TBODY"),
    '[data-latest="stable"]': new Node("SPAN"),
    '[data-stat="fresh-stable"]': new Node("DD", "–"),
    '[data-stat="fresh-nightly"]': new Node("DD", "–"),
    "[data-week-label]": new Node("SPAN", "Installs this week"),
    "[data-week]": new Node("SPAN"),
    "[data-week-progress]": Object.assign(new Node("SPAN", "in progress"), { hidden: true }),
    "[data-month-label]": new Node("SPAN", "Installs this month"),
    "[data-month]": new Node("SPAN"),
    "[data-month-progress]": Object.assign(new Node("SPAN", "in progress"), { hidden: true }),
    "[data-kept-label]": new Node("TH", "… of them also counted last month"),
    "[data-new-label]": new Node("TH", "… of them new this month"),
    '[data-period="week-stable"]': new Node("TD", "0"),
    '[data-period="week-nightly"]': new Node("TD", "0"),
    '[data-period="month-stable"]': new Node("TD", "0"),
    '[data-period="month-nightly"]': new Node("TD", "0"),
    '[data-period="kept-stable"]': new Node("TD", "0"),
    '[data-period="kept-nightly"]': new Node("TD", "0"),
    '[data-period="new-stable"]': new Node("TD", "0"),
    '[data-period="new-nightly"]': new Node("TD", "0"),
    "[data-days] tbody": new Node("TBODY"),
  };
  const sections = [0, 1, 2, 3].map(() => Object.assign(new Node("SECTION"), { hidden: true }));
  const doc = {
    createElement: (tag) => new Node(tag.toUpperCase()),
    createTextNode: (text) => new Node("#text", String(text)),
    querySelector: (sel) => bySelector[sel] || null,
    querySelectorAll: (sel) => (sel === "[data-section]" ? sections : []),
  };
  return { doc, bySelector, sections };
}

function withDoc(fn) {
  const previous = global.document;
  const env = makeDocument();
  global.document = env.doc;
  try {
    fn(env);
  } finally {
    if (previous === undefined) delete global.document;
    else global.document = previous;
  }
}

test("versions.html has all expected data hooks and updated status text", () => {
  assert.match(HTML, /Includes today \(UTC\), this week and this month in progress · refreshed every 15 minutes/);
  for (const attr of [
    "data-today-label",
    "data-today",
    "data-today-progress",
    "data-week-label",
    "data-week",
    "data-week-progress",
    "data-month-label",
    "data-month",
    "data-month-progress",
    "data-kept-label",
    "data-new-label",
    "data-days",
  ]) {
    assert.ok(HTML.includes(attr), `missing ${attr} in public/versions.html`);
  }
});

test("empty state renders zero counts and empty-channel messages cleanly", () => {
  withDoc(({ bySelector, sections }) => {
    render({
      generatedAt: "2026-12-10T02:30:00Z",
      latest: { stable: "26.1201.7501", nightly: "26.1209.8533-nightly" },
      days: [
        { day: "2026-12-10", inProgress: true, versions: {} },
        { day: "2026-12-09", inProgress: false, versions: {} },
      ],
      weeks: [{ week: "2026-W50", inProgress: true, channels: {} }],
      months: [{ month: "2026-12", inProgress: true, channels: {} }],
    });
    assert.equal(bySelector["[data-today-label]"].textContent, "Today");
    assert.equal(bySelector["[data-today]"].textContent, "(2026-12-10 UTC)");
    assert.equal(bySelector["[data-today-progress]"].hidden, false);
    assert.equal(bySelector["[data-week-progress]"].hidden, false);
    assert.equal(bySelector["[data-month-progress]"].hidden, false);
    assert.equal(bySelector['[data-stat="active"]'].textContent, "0");
    assert.equal(bySelector['[data-stat="fresh-stable"]'].textContent, "–");
    assert.equal(bySelector['[data-stat="fresh-nightly"]'].textContent, "–");
    assert.equal(bySelector['[data-table="stable"] tbody'].children.length, 1);
    assert.equal(bySelector['[data-table="stable"] tbody'].children[0].children[0].className, "versions-empty");
    assert.equal(bySelector['[data-table="nightly"] tbody'].children.length, 1);
    assert.equal(bySelector["[data-days] tbody"].children.length, 2);
    assert.equal(bySelector["[data-days] tbody"].children[0].children[0].textContent, "2026-12-10 in progress");
    assert.equal(bySelector["[data-days] tbody"].children[1].children[0].textContent, "2026-12-09");
    assert.equal(bySelector["[data-state]"].hidden, true);
    assert.ok(sections.every((s) => s.hidden === false));
  });
});

test("single-count in-progress state renders cleanly and ignores zero-active rows", () => {
  withDoc(({ bySelector }) => {
    render({
      generatedAt: "2026-12-10T02:30:00Z",
      latest: { stable: "26.1201.7501", nightly: "26.1209.8533-nightly" },
      days: [
        {
          day: "2026-12-10",
          inProgress: true,
          versions: {
            "26.1209.8533-nightly": { active: 1, new: 1 },
            "26.1201.7501": { active: 0 },
          },
        },
        { day: "2026-12-09", inProgress: false, versions: {} },
      ],
      weeks: [{ week: "2026-W50", inProgress: true, channels: { nightly: { active: 1, new: 1 } } }],
      months: [{ month: "2026-12", inProgress: true, channels: { nightly: { active: 1, new: 1 } } }],
    });
    assert.equal(bySelector['[data-stat="active"]'].textContent, "1");
    assert.equal(bySelector['[data-stat="new"]'].textContent, "1");
    assert.equal(bySelector['[data-table="stable"] tbody'].children[0].children[0].className, "versions-empty");
    const nightlyRows = bySelector['[data-table="nightly"] tbody'].children;
    assert.equal(nightlyRows.length, 1);
    assert.equal(nightlyRows[0].children[0].textContent, "26.1209.8533-nightly");
    assert.equal(nightlyRows[0].children[1].textContent, "1");
    assert.equal(nightlyRows[0].children[2].children[0].children[0].style.width, "100%");
    assert.equal(bySelector['[data-stat="fresh-stable"]'].textContent, "–");
    assert.equal(bySelector['[data-stat="fresh-nightly"]'].textContent, "100%");
    assert.equal(bySelector['[data-period="week-nightly"]'].textContent, "1");
    assert.equal(bySelector['[data-period="month-nightly"]'].textContent, "1");
    assert.equal(bySelector['[data-period="new-nightly"]'].textContent, "1");
  });
});

test("multi-count state sorts versions newest-first and scales bars", () => {
  withDoc(({ bySelector }) => {
    render({
      generatedAt: "2026-12-10T18:00:00Z",
      latest: { stable: "26.1201.7501", nightly: "26.1209.8533-nightly" },
      days: [
        {
          day: "2026-12-10",
          inProgress: true,
          versions: {
            "26.1124.6000": { active: 1 },
            "26.1201.7501": { active: 3, updated: 1 },
            "26.1209.8533-nightly": { active: 2, new: 1 },
            "26.1101.4000-nightly": { active: 2 },
          },
        },
        {
          day: "2026-12-09",
          inProgress: false,
          versions: {
            "26.1201.7501": { active: 10 },
            "26.1209.8533-nightly": { active: 6 },
          },
        },
      ],
      weeks: [{ week: "2026-W50", inProgress: true, channels: { stable: { active: 12 }, nightly: { active: 8 } } }],
      months: [{ month: "2026-12", inProgress: true, channels: { stable: { active: 20, kept: 15, new: 3 }, nightly: { active: 10, kept: 5, new: 2 } } }],
    });
    const stableRows = bySelector['[data-table="stable"] tbody'].children;
    assert.deepEqual(stableRows.map((r) => r.children[0].textContent), ["26.1201.7501", "26.1124.6000"]);
    assert.equal(stableRows[0].children[2].children[0].children[0].style.width, "75%");
    assert.equal(bySelector['[data-stat="fresh-stable"]'].textContent, "75%");
    assert.equal(bySelector['[data-stat="fresh-nightly"]'].textContent, "50%");
    const dayRows = bySelector["[data-days] tbody"].children;
    assert.equal(dayRows[0].children[3].children[0].children[0].style.width, "50%");
    assert.equal(dayRows[1].children[3].children[0].children[0].style.width, "100%");
  });
});

test("legacy completed-only payload falls back cleanly with badges hidden", () => {
  withDoc(({ bySelector }) => {
    render({
      generatedAt: "2026-12-10T02:30:00Z",
      latest: { stable: "26.1201.7501", nightly: "26.1209.8533-nightly" },
      days: [{ day: "2026-12-09", versions: {} }],
      weeks: [{ week: "2026-W49", channels: {} }],
      months: [{ month: "2026-11", channels: {} }],
    });
    assert.equal(bySelector["[data-today-label]"].textContent, "Yesterday");
    assert.equal(bySelector["[data-today-progress]"].hidden, true);
    assert.equal(bySelector["[data-week-label]"].textContent, "Installs in the last full week");
    assert.equal(bySelector["[data-week-progress]"].hidden, true);
    assert.equal(bySelector["[data-month-label]"].textContent, "Installs in the last full month");
    assert.equal(bySelector["[data-month-progress]"].hidden, true);
    assert.equal(bySelector["[data-kept-label]"].textContent, "… of them also counted the month before");
    assert.equal(bySelector["[data-new-label]"].textContent, "… of them new that month");
    assert.equal(bySelector["[data-days] tbody"].children[0].children[0].textContent, "2026-12-09");
  });
});

test("invalid payload throws so caller shows the error message", () => {
  withDoc(() => {
    assert.throws(() => render({ days: [], weeks: [], months: [] }));
  });
});
