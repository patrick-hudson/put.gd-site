#!/usr/bin/env python3
"""Build the static changelog from GitHub Releases (no browser-side API calls).

Install tools/requirements-changelog.txt, then run tools/changelog.py. In CI, pass
--releases the snapshot written by releases.py --listing-out so the page and KVS
use the same listing. --standalone writes a single-file, offline review draft.
Deploy public/changelog.html to the S3 key `changelog` as text/html: the existing
app.put.gd default behavior already serves that key without a routing change.
"""
import argparse
import base64
from dataclasses import dataclass
import datetime as dt
import html
import json
import os
import pathlib
import re
from string import Template
from typing import Literal
from urllib.parse import urljoin

from markdown_it import MarkdownIt
import nh3

from releases import LEGACY_REPO, REPO, channel, fetch_releases
import render

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
CALVER = re.compile(r"v\d{2}\.\d{3,4}\.\d+")
NIGHTLY = re.compile(r"v\d{2}\.\d{3,4}\.\d+-nightly")
TAG_RE = r"v\d{2}\.\d{3,4}\.\d+(?:-nightly)?"
NIGHTLY_LIMIT = 10
DISCLOSURE_THRESHOLD = 9
NO_PR_MARKER = "No pull requests were merged since then."
RELEASES_URL = f"https://github.com/{REPO}/releases"
WHATS_NEW_URL = "https://app.put.gd/userguide/whats-new.html"
MARKDOWN = MarkdownIt("js-default").enable(["table", "strikethrough"])
ALLOWED_TAGS = {
    "p", "a", "h3", "h4", "h5", "h6", "ul", "ol", "li", "strong",
    "em", "s", "blockquote", "pre", "code", "hr", "br", "table",
    "thead", "tbody", "tr", "th", "td",
}
ALLOWED_ATTRIBUTES = {"a": {"href", "title"}, "ol": {"start"}}
ALLOWED_URL_SCHEMES = {"https", "http", "mailto"}
LIST_CONTAINER_TYPES = {
    "bullet_list_open", "bullet_list_close",
    "ordered_list_open", "ordered_list_close",
}
BOILERPLATE = re.compile(
    r"^(?:Downloads:|Full comparison:|This is the first release of its kind|"
    r"AppImage (?:bundles|dynamically)|DEB/RPM use distro Qt|"
    r"(?:Unchanged )?Proton (?:dependency|corresponding) source|Debug symbols|The debug tar|"
    r"Individual DEBs|Automated coverage:|Built(?:, tested)? and packaged by|"
    r"Channel/source and automated producer evidence:)", re.I,
)
LEGACY_SINCE_RE = re.compile(rf"^Changes since ({TAG_RE})$")
WHATS_NEW_HEADING_RE = re.compile(r"^#\s+What['’]s new in (\d{2}\.\d{3,4}(?:\.\d+)?)\s*$")
DEV_SUMMARY_RE = re.compile(
    r"^Also \d+ (?:documentation|lab|test)(?:,\s*(?:documentation|lab|test))*"
    r"(?:\s+and\s+(?:documentation|lab|test))? changes?:",
    re.I,
)

# Canonical heading classification: normalized heading -> (key, sort_order, kind).
CATEGORY_MAP: dict[str, tuple[str, int, Literal["critical", "product", "development"]]] = {
    "known limitations": ("known_limitations", 1, "critical"),
    "known limits": ("known_limitations", 1, "critical"),
    "limitations": ("known_limitations", 1, "critical"),
    "security": ("security", 2, "critical"),
    "security fixes": ("security", 2, "critical"),
    "security advisories": ("security", 2, "critical"),
    "breaking changes": ("breaking", 3, "critical"),
    "breaking": ("breaking", 3, "critical"),
    "features": ("features", 4, "product"),
    "added": ("features", 4, "product"),
    "new features": ("features", 4, "product"),
    "recording": ("recording", 5, "product"),
    "uploads": ("uploads", 6, "product"),
    "destinations": ("uploads", 6, "product"),
    "storage": ("uploads", 6, "product"),
    "changed": ("changed", 7, "product"),
    "changes": ("changed", 7, "product"),
    "improvements": ("changed", 7, "product"),
    "fixes": ("fixes", 8, "product"),
    "fixed": ("fixes", 8, "product"),
    "bug fixes": ("fixes", 8, "product"),
    "bugfixes": ("fixes", 8, "product"),
    "packaging and releases": ("packaging", 9, "product"),
    "packaging": ("packaging", 9, "product"),
    "releases": ("packaging", 9, "product"),
    "other changes": ("other", 10, "product"),
    "other": ("other", 10, "product"),
    "documentation": ("development", 12, "development"),
    "docs": ("development", 12, "development"),
    "lab": ("development", 12, "development"),
    "tests and ci": ("development", 12, "development"),
    "testing": ("development", 12, "development"),
    "ci": ("development", 12, "development"),
    "maintenance": ("development", 12, "development"),
    "development": ("development", 12, "development"),
    "internal": ("development", 12, "development"),
    "chore": ("development", 12, "development"),
    "chores": ("development", 12, "development"),
}


@dataclass(frozen=True)
class NoteGroup:
    title: str
    html: str
    count: int | None
    kind: Literal["intro", "critical", "product", "development"] = "product"


@dataclass(frozen=True)
class ReleaseNotes:
    state: Literal["listed", "no_pr", "missing", "empty"]
    groups: tuple[NoteGroup, ...]
    count: int | None
    partial_count: bool = False


def _published_dt(release: dict) -> dt.datetime:
    return dt.datetime.fromisoformat(release["published_at"].replace("Z", "+00:00"))


def _normalize_heading(title: str) -> str:
    return re.sub(r"\s+", " ", title.strip().lower().replace("&", " and "))


def _inline_text(token) -> str:
    """Extract plain visible text from a markdown-it inline token."""
    if not token.children:
        return token.content.strip()
    parts = []
    for child in token.children:
        if child.type in {"text", "code_inline"}:
            parts.append(child.content)
        elif child.type == "image":
            parts.append(child.content or "Image")
        elif child.type in {"softbreak", "hardbreak"}:
            parts.append(" ")
    return "".join(parts).strip() or token.content.strip()


def _apply_codename_guard(text: str) -> str:
    # Historical PR titles can contain a design codename forbidden by the site's
    # existing deploy guard. Keep the entry, using the public-facing term instead.
    guarded = os.environ.get("CODENAME", "")
    if guarded:
        return re.sub(re.escape(guarded), "app theme", text, flags=re.I)
    return text


def changes(body: str | None) -> str:
    """Read the explicit changes section, falling back to old boilerplate boundaries.

    Markdown block positions keep headings and paragraphs inside fenced code or
    nested lists from accidentally cutting off genuine release changes.
    """
    if not body or not body.strip():
        return ""
    lines = body.splitlines(keepends=True)
    tokens = MARKDOWN.parse(body)
    start = 0
    headings = [(t, tokens[i + 1].content) for i, t in enumerate(tokens)
                if t.type == "heading_open" and t.tag == "h2" and t.level == 0]
    explicit = next((t for t, title in headings if title.replace("’", "'").lower() == "what's changed"), None)
    legacy = next((t for t, title in headings if re.match(r"Changes (?:since|in)\b", title)), None)
    if explicit or legacy:
        start = (explicit or legacy).map[1]
    elif re.match(r"^(?:Nightly|Stable) .*(?:from commit|release of commit)", lines[0]):
        start = next((i for i, line in enumerate(lines) if not line.strip()), len(lines))
    text = "".join(lines[start:])
    tokens = MARKDOWN.parse(text)
    for i, token in enumerate(tokens):
        if token.level != 0:
            continue
        if token.type == "heading_open" and token.tag == "h2" and tokens[i + 1].content.lower() == "downloads and sources":
            return "".join(text.splitlines(keepends=True)[:token.map[0]]).strip()
        if explicit is None and token.type == "paragraph_open" and BOILERPLATE.match(tokens[i + 1].content):
            return "".join(text.splitlines(keepends=True)[:token.map[0]]).strip()
    return text.strip()


def _shift_headings(tokens, *, min_heading: int, base_heading: int | None) -> None:
    """Normalize heading levels inside one parsed slice before merging or rendering."""
    shift = (min_heading - base_heading) if base_heading is not None else 0
    for token in tokens:
        if token.type in {"heading_open", "heading_close"}:
            raw_level = int(token.tag[1:])
            level = min(6, max(raw_level + shift if base_heading is not None else raw_level, min_heading))
            token.tag = f"h{level}"


def sanitize_tokens(tokens, *, min_heading: int = 5, base_heading: int | None = None) -> str:
    """Render markdown-it tokens with raw HTML disabled, then sanitize with the strict allowlist.

    Images become their alt text; release notes cannot embed remote resources,
    scripts, styles, event handlers, arbitrary IDs, or executable URL schemes.
    """
    if not tokens:
        return ""
    _shift_headings(tokens, min_heading=min_heading, base_heading=base_heading)
    for token in tokens:
        for child in token.children or []:
            if child.type == "link_open":
                href = urljoin(f"https://github.com/{REPO}/", child.attrGet("href") or "")
                # Older notes link the repository under its old owner; show the current path.
                legacy = f"https://github.com/{LEGACY_REPO}"
                if href == legacy or href.startswith(legacy + "/"):
                    href = f"https://github.com/{REPO}" + href[len(legacy):]
                child.attrSet("href", href)
            if child.type == "image":
                child.type = "text"
                child.content = child.content or "Image"
    rendered = MARKDOWN.renderer.render(tokens, MARKDOWN.options, {})
    return nh3.clean(
        rendered,
        tags=ALLOWED_TAGS,
        attributes=ALLOWED_ATTRIBUTES,
        url_schemes=ALLOWED_URL_SCHEMES,
    ).strip()


def _list_item_count(tokens) -> int | None:
    """Return top-level list item count when tokens are exclusively list blocks, else None."""
    if not tokens:
        return 0
    for token in tokens:
        if token.level == 0 and token.type not in LIST_CONTAINER_TYPES:
            return None
    return sum(1 for token in tokens if token.type == "list_item_open" and token.level == 1)


def _split_dev_summary(sec_tokens: list) -> tuple[list, list]:
    """Detach trailing producer 'Also N documentation/lab/test changes:' summary paragraphs."""
    if len(sec_tokens) >= 3 and sec_tokens[-3].type == "paragraph_open" and sec_tokens[-3].level == 0:
        inline = sec_tokens[-2]
        if inline.type == "inline" and DEV_SUMMARY_RE.match(_inline_text(inline)):
            return sec_tokens[:-3], sec_tokens[-3:]
    return sec_tokens, []


def parse_notes(body: str | None) -> ReleaseNotes:
    """Partition extracted release notes into canonical NoteGroups before sanitization."""
    if body is None or not body.strip():
        return ReleaseNotes(state="missing", groups=(), count=None)
    extracted = changes(body)
    if not extracted:
        return ReleaseNotes(state="empty", groups=(), count=None)
    if extracted.strip() == NO_PR_MARKER:
        return ReleaseNotes(state="no_pr", groups=(), count=None)

    text = _apply_codename_guard(extracted)
    tokens = MARKDOWN.parse(text)
    top_level = min(
        (int(t.tag[1:]) for t in tokens if t.type == "heading_open" and t.level == 0),
        default=None,
    )

    raw_sections: list[tuple[str | None, int | None, list]] = []
    if top_level is None:
        raw_sections.append((None, None, list(tokens)))
    else:
        current_title: str | None = None
        current_level: int | None = None
        active_boundary_level = top_level
        current_tokens: list = []
        i = 0
        while i < len(tokens):
            tok = tokens[i]
            if tok.type == "heading_open" and tok.level == 0:
                h_level = int(tok.tag[1:])
                inline = tokens[i + 1] if i + 1 < len(tokens) else None
                h_title = _inline_text(inline) if inline else ""
                h_cls = CATEGORY_MAP.get(_normalize_heading(h_title))
                is_critical = h_cls is not None and h_cls[2] == "critical"
                starts_section = h_level <= active_boundary_level or is_critical
                if starts_section:
                    if current_title is not None or current_tokens:
                        raw_sections.append((current_title, current_level, current_tokens))
                    current_title = h_title
                    current_level = h_level
                    if h_level < active_boundary_level:
                        active_boundary_level = h_level
                    elif is_critical and h_level > active_boundary_level:
                        active_boundary_level = h_level
                    current_tokens = []
                    i += 1
                    while i < len(tokens) and not (tokens[i].type == "heading_close" and tokens[i].level == 0):
                        i += 1
                    i += 1
                    continue
            current_tokens.append(tok)
            i += 1
        if current_title is not None or current_tokens:
            raw_sections.append((current_title, current_level, current_tokens))

    merged: dict[str, dict] = {}
    dev_subs: dict[str, dict] = {}
    dev_order: list[str] = []
    dev_first_index: int | None = None

    def _add_dev_sub(sub_key: str, sub_title: str, sub_tokens: list, sub_level: int | None, idx: int) -> None:
        nonlocal dev_first_index
        if dev_first_index is None:
            dev_first_index = idx
        base_h = (sub_level + 1) if sub_level is not None else None
        _shift_headings(sub_tokens, min_heading=6, base_heading=base_h)
        if sub_key not in dev_subs:
            dev_subs[sub_key] = {"title": sub_title, "tokens": list(sub_tokens)}
            dev_order.append(sub_key)
        else:
            dev_subs[sub_key]["tokens"].extend(sub_tokens)

    for idx, (title, sec_level, sec_tokens) in enumerate(raw_sections):
        if title is None:
            main_tokens, dev_tail = _split_dev_summary(list(sec_tokens))
            if dev_tail:
                _add_dev_sub("development", "Development", list(dev_tail), None, idx)
            if not main_tokens:
                continue
            _shift_headings(main_tokens, min_heading=4, base_heading=None)
            merged["intro"] = {
                "order": 0,
                "index": idx,
                "title": "",
                "kind": "intro",
                "tokens": main_tokens,
            }
            continue

        norm = _normalize_heading(title)
        classified = CATEGORY_MAP.get(norm)
        if classified is not None and classified[2] == "development":
            _add_dev_sub(norm, title, list(sec_tokens), sec_level, idx)
            continue

        main_tokens, dev_tail = _split_dev_summary(list(sec_tokens))
        if dev_tail:
            _add_dev_sub("development", "Development", list(dev_tail), sec_level, idx)
        if not main_tokens:
            continue

        base_h = (sec_level + 1) if sec_level is not None else None
        _shift_headings(main_tokens, min_heading=5, base_heading=base_h)

        if classified is None:
            key = f"unknown:{idx}"
            merged[key] = {
                "order": 11,
                "index": idx,
                "title": title,
                "kind": "product",
                "tokens": main_tokens,
            }
        else:
            key, order, kind = classified
            if key not in merged:
                merged[key] = {
                    "order": order,
                    "index": idx,
                    "title": title,
                    "kind": kind,
                    "tokens": main_tokens,
                }
            else:
                merged[key]["tokens"].extend(main_tokens)

    groups_with_sort: list[tuple[int, int, NoteGroup]] = []

    for item in merged.values():
        min_h = 4 if item["kind"] == "intro" else 5
        rendered = sanitize_tokens(item["tokens"], min_heading=min_h)
        if not rendered:
            continue
        count = _list_item_count(item["tokens"])
        if count == 0:
            continue
        groups_with_sort.append((
            item["order"],
            item["index"],
            NoteGroup(title=item["title"], html=rendered, count=count, kind=item["kind"]),
        ))

    if dev_order:
        rendered_subs: list[tuple[str, str, int | None]] = []
        for sub_key in dev_order:
            sub = dev_subs[sub_key]
            sub_html = sanitize_tokens(sub["tokens"], min_heading=6)
            if not sub_html:
                continue
            sub_count = _list_item_count(sub["tokens"])
            if sub_count == 0:
                continue
            rendered_subs.append((sub["title"], sub_html, sub_count))
        if rendered_subs:
            if len(rendered_subs) == 1 and _normalize_heading(rendered_subs[0][0]) == "development":
                dev_html = rendered_subs[0][1]
            else:
                dev_html = "\n".join(
                    f"<h5>{html.escape(sub_title)}</h5>\n{sub_html}"
                    for sub_title, sub_html, _ in rendered_subs
                )
            dev_count = (
                sum(c for _, _, c in rendered_subs)
                if all(c is not None for _, _, c in rendered_subs)
                else None
            )
            groups_with_sort.append((
                12,
                dev_first_index if dev_first_index is not None else len(raw_sections),
                NoteGroup(title="Development", html=dev_html, count=dev_count, kind="development"),
            ))

    groups_with_sort.sort(key=lambda item: (item[0], item[1]))
    groups = tuple(group for _, _, group in groups_with_sort)
    if not groups:
        return ReleaseNotes(state="empty", groups=(), count=None)
    non_dev = [g for g in groups if g.kind != "development"]
    if all(g.count is not None for g in groups):
        total = sum(g.count for g in groups)
        partial = False
    elif non_dev and all(g.count is not None for g in non_dev):
        total = sum(g.count for g in non_dev)
        partial = True
    else:
        total = None
        partial = False
    return ReleaseNotes(state="listed", groups=groups, count=total, partial_count=partial)


def render_groups(groups: tuple[NoteGroup, ...]) -> str:
    """Render NoteGroups with trusted structural wrappers around sanitized HTML."""
    parts = []
    for group in groups:
        if group.kind == "intro":
            parts.append(f'<section class="changelog-group changelog-group-intro">\n{group.html}\n</section>')
            continue
        title = html.escape(group.title)
        if group.kind == "critical":
            parts.append(
                f'<section class="changelog-group changelog-group-critical">\n'
                f'<h4>{title}</h4>\n{group.html}\n</section>'
            )
        elif group.kind == "development":
            label = f"{title} ({group.count})" if group.count is not None else title
            parts.append(
                f'<details class="changelog-disclosure changelog-disclosure-dev">\n'
                f'<summary>{label}</summary>\n'
                f'<div class="changelog-disclosure-body">\n{group.html}\n</div>\n</details>'
            )
        elif group.count is not None and group.count >= DISCLOSURE_THRESHOLD:
            parts.append(
                f'<details class="changelog-disclosure">\n'
                f'<summary>{title} ({group.count})</summary>\n'
                f'<div class="changelog-disclosure-body">\n{group.html}\n</div>\n</details>'
            )
        else:
            parts.append(
                f'<section class="changelog-group">\n'
                f'<h4>{title}</h4>\n{group.html}\n</section>'
            )
    return "\n".join(parts)


def notes(body: str | None) -> str:
    """Parse and render release notes to sanitized HTML."""
    parsed = parse_notes(body)
    if parsed.state == "listed":
        return render_groups(parsed.groups)
    if parsed.state == "no_pr":
        return '<p class="changelog-empty-note">No pull requests merged.</p>'
    if parsed.state == "missing":
        return '<p class="changelog-empty-note">No release notes provided.</p>'
    return '<p class="changelog-empty-note">No changes listed.</p>'


def published_channels(listing) -> tuple[list[dict], list[dict]]:
    """Return full (stable, nightly) lists of valid published releases, newest first."""
    # Match releases.pick() tie ordering (stable sort by published_at descending) so
    # the banner's Latest release always matches the /dl/<channel>/ download target.
    published = sorted(
        (r for r in listing if not r.get("draft") and r.get("published_at")),
        key=_published_dt,
        reverse=True,
    )
    stable = [r for r in published if CALVER.fullmatch(r["tag_name"]) and not r["prerelease"]]
    nightly = [r for r in published if NIGHTLY.fullmatch(r["tag_name"]) and r["prerelease"]]
    return stable, nightly


def select(listing) -> tuple[list[dict], list[dict]]:
    """Return (all stable releases, newest NIGHTLY_LIMIT nightly releases)."""
    stable, nightly = published_channels(listing)
    return stable, nightly[:NIGHTLY_LIMIT]


def release_url(release: dict) -> str:
    # Construct from the validated tag, rather than interpolating an API URL.
    return f"{RELEASES_URL}/tag/{release['tag_name']}"


def compare_url(base_tag: str, head_tag: str) -> str:
    return f"https://github.com/{REPO}/compare/{base_tag}...{head_tag}"


def _paragraph_lines(inline) -> list[str]:
    """Split a Markdown inline token into logical lines while masking non-active/code spans."""
    if not inline.children:
        return inline.content.splitlines()
    lines: list[list[str]] = [[]]
    strike_depth = 0
    link_href: str | None = None
    for child in inline.children:
        if child.type in {"softbreak", "hardbreak"}:
            lines.append([])
        elif child.type == "s_open":
            strike_depth += 1
            lines[-1].append("\x00")
        elif child.type == "s_close":
            strike_depth = max(0, strike_depth - 1)
        elif child.type == "link_open":
            link_href = child.attrGet("href") or ""
        elif child.type == "link_close":
            link_href = None
        elif child.type in {"code_inline", "image", "html_inline"}:
            lines[-1].append("\x00")
        elif child.type == "text":
            if strike_depth > 0:
                continue
            if link_href is not None and child.content != link_href:
                lines[-1].append("\x00")
            else:
                lines[-1].append(child.content)
    return ["".join(parts) for parts in lines]


def compare_base(release: dict, fallback_tag: str | None = None) -> str | None:
    """Find the validated comparison base tag from top-level release metadata or the previous channel tag."""
    tag = release["tag_name"]
    body = release.get("body") or ""
    compare_re = re.compile(
        rf"^Full comparison:\s*https://github\.com/(?:{re.escape(REPO)}|{re.escape(LEGACY_REPO)})/compare/({TAG_RE})\.\.\.{re.escape(tag)}(?:\s|$)"
    )
    candidate = None
    if body.strip():
        tokens = MARKDOWN.parse(body)
        downloads_idx = next(
            (i for i, t in enumerate(tokens)
             if t.type == "heading_open" and t.tag == "h2" and t.level == 0
             and i + 1 < len(tokens) and tokens[i + 1].content.strip().lower() == "downloads and sources"),
            None,
        )
        # Prefer top-level paragraphs strictly inside Downloads and sources (bounded by the next h2);
        # otherwise scan earlier then later top-level paragraphs (fenced/indented code, blockquotes
        # and list items are never level-0 paragraphs).
        if downloads_idx is not None:
            downloads_end = next(
                (j for j in range(downloads_idx + 1, len(tokens))
                 if tokens[j].type == "heading_open" and tokens[j].tag == "h2" and tokens[j].level == 0),
                len(tokens),
            )
            search_ranges = [tokens[downloads_idx + 1:downloads_end], tokens[:downloads_idx], tokens[downloads_end:]]
        else:
            search_ranges = [tokens]
        for span in search_ranges:
            for i, tok in enumerate(span):
                if tok.type == "paragraph_open" and tok.level == 0 and i + 1 < len(span):
                    for line in _paragraph_lines(span[i + 1]):
                        match = compare_re.match(line.strip())
                        if match:
                            candidate = match.group(1)
                            break
                if candidate:
                    break
            if candidate:
                break
        if not candidate:
            for i, tok in enumerate(tokens):
                if tok.type == "heading_open" and tok.tag == "h2" and tok.level == 0 and i + 1 < len(tokens):
                    match = LEGACY_SINCE_RE.match(tokens[i + 1].content.strip())
                    if match:
                        candidate = match.group(1)
                        break
    if candidate and candidate != tag and (CALVER.fullmatch(candidate) or NIGHTLY.fullmatch(candidate)):
        return candidate
    if fallback_tag and fallback_tag != tag and (CALVER.fullmatch(fallback_tag) or NIGHTLY.fullmatch(fallback_tag)):
        return fallback_tag
    return None


def date(release: dict) -> str:
    value = _published_dt(release).date()
    return f'<time datetime="{value.isoformat()}">{value.day} {value:%b %Y}</time>'


def whats_new_version(path: pathlib.Path | None = None) -> str | None:
    """Read the version documented on guide/docs/whats-new.md, only when unambiguous."""
    target = path or (ROOT / "guide/docs/whats-new.md")
    if not target.exists():
        return None
    tokens = MARKDOWN.parse(target.read_text())
    h1_titles = [
        _inline_text(tokens[i + 1])
        for i, tok in enumerate(tokens)
        if tok.type == "heading_open" and tok.tag == "h1" and tok.level == 0 and i + 1 < len(tokens)
    ]
    if len(h1_titles) != 1:
        return None
    match = WHATS_NEW_HEADING_RE.match(f"# {h1_titles[0]}")
    return match.group(1) if match else None


def _matches_guide_version(releases: list[dict], guide_ver: str | None) -> bool:
    if not guide_ver or not releases:
        return False
    latest_ver = releases[0]["tag_name"][1:]
    if latest_ver == guide_ver:
        return True
    if latest_ver.rsplit(".", 1)[0] != guide_ver:
        return False
    family_matches = [r for r in releases if r["tag_name"][1:].rsplit(".", 1)[0] == guide_ver]
    return len(family_matches) == 1


def channel_summary(
    name: Literal["stable", "nightly"],
    releases: list[dict],
    *,
    latest_stable: dict | None = None,
    total_since_stable: int | None = None,
    total_in_channel: int | None = None,
    other_available: bool = False,
    latest_substantive_tag: str | None = None,
    guide_version: str | None = None,
) -> str:
    """Render the channel summary banner for Stable or Nightly."""
    if name == "stable":
        if not releases:
            action = (
                '\n  <p class="channel-banner-actions"><a class="btn-quiet" href="#nightly">View Nightly builds →</a></p>'
                if other_available else ""
            )
            return (
                '<div class="channel-banner channel-banner-stable channel-banner-empty">\n'
                '  <div class="channel-banner-head">\n'
                '    <h2 id="stable-title">Stable releases</h2>\n'
                '  </div>\n'
                '  <p class="channel-empty">No Stable releases published yet.</p>'
                f'{action}\n'
                '</div>'
            )
        latest = releases[0]
        tag = latest["tag_name"]
        ver = html.escape(tag[1:])
        guide_link = ""
        if _matches_guide_version(releases, guide_version):
            gv = html.escape(guide_version)
            guide_link = f'\n    <a class="btn-quiet" href="{WHATS_NEW_URL}">What’s new in {gv} →</a>'
        return (
            '<div class="channel-banner channel-banner-stable">\n'
            '  <div class="channel-banner-head">\n'
            '    <h2 id="stable-title">Stable releases</h2>\n'
            '    <span class="channel-badge channel-badge-stable">Recommended for daily use</span>\n'
            '  </div>\n'
            f'  <p class="channel-banner-meta">Latest Stable: <span class="channel-ver">{ver}</span> · {date(latest)}</p>\n'
            '  <p class="channel-banner-actions">\n'
            '    <a class="btn btn-primary" href="https://app.put.gd/dl/stable/appimage">Download Stable AppImage</a>\n'
            '    <a class="btn-quiet" href="https://app.put.gd/#install">DEB, RPM &amp; Arch →</a>'
            f'{guide_link}\n'
            '  </p>\n'
            '</div>'
        )

    if not releases:
        action = (
            '\n  <p class="channel-banner-actions"><a class="btn-quiet" href="#stable">View Stable releases →</a></p>'
            if other_available else ""
        )
        return (
            '<div class="channel-banner channel-banner-nightly channel-banner-empty">\n'
            '  <div class="channel-banner-head">\n'
            '    <h2 id="nightly-title">Nightly builds</h2>\n'
            '  </div>\n'
            '  <p class="channel-empty">No Nightly builds published yet.</p>'
            f'{action}\n'
            '</div>'
        )

    latest = releases[0]
    tag = latest["tag_name"]
    ver = html.escape(tag[1:])
    shown = len(releases)
    truncated = total_in_channel is not None and total_in_channel > shown

    delta_line = ""
    if latest_stable is not None and total_since_stable is not None:
        stable_ver = html.escape(latest_stable["tag_name"][1:])
        if total_since_stable == 0:
            delta_text = f"No Nightly builds published since Stable {stable_ver}."
        elif total_since_stable == 1:
            delta_text = f"1 Nightly build published since Stable {stable_ver}."
        else:
            delta_text = f"{total_since_stable} Nightly builds published since Stable {stable_ver}."
        if truncated:
            delta_text += f" Showing the {shown} most recent."
        delta_line = f'\n  <p class="channel-banner-delta">{delta_text}</p>'
    elif truncated:
        delta_line = f'\n  <p class="channel-banner-delta">Showing the {shown} most recent Nightly builds.</p>'

    actions = [
        '    <a class="btn" href="https://app.put.gd/dl/nightly/appimage">Download Nightly AppImage</a>',
    ]
    if latest_stable is not None:
        actions.append(
            f'    <a class="btn-quiet" href="{compare_url(latest_stable["tag_name"], tag)}">'
            'Compare Stable and Nightly on GitHub →</a>'
        )
    if latest_substantive_tag:
        actions.append(
            f'    <a class="btn-quiet" href="#{latest_substantive_tag}">Latest build with listed changes →</a>'
        )

    return (
        '<div class="channel-banner channel-banner-nightly">\n'
        '  <div class="channel-banner-head">\n'
        '    <h2 id="nightly-title">Nightly builds</h2>\n'
        '    <span class="channel-badge channel-badge-nightly">Early access · may have rough edges</span>\n'
        '  </div>\n'
        f'  <p class="channel-banner-meta">Latest Nightly: <span class="channel-ver">{ver}</span> · {date(latest)}</p>'
        f'{delta_line}\n'
        '  <p class="channel-banner-actions">\n'
        + "\n".join(actions) + "\n"
        '  </p>\n'
        '</div>'
    )


def release_entry(
    release: dict,
    latest: bool,
    parsed: ReleaseNotes | None = None,
    *,
    base_tag: str | None = None,
) -> str:
    """Render one release row (full editorial 2-column layout or compact no-PR rebuild row)."""
    tag = release["tag_name"]
    ver = html.escape(tag[1:])
    is_nightly = tag.endswith("-nightly")
    label = "Nightly" if is_nightly else "Stable"
    channel_cls = "nightly" if is_nightly else "stable"
    if parsed is None:
        parsed = parse_notes(release.get("body"))
    resolved_base = compare_base(release, fallback_tag=base_tag)

    if is_nightly and parsed.state == "no_pr":
        latest_suffix = ' · <span class="release-latest-inline">Latest</span>' if latest else ""
        compare_inline = ""
        if resolved_base:
            compare_inline = (
                f' <a href="{compare_url(resolved_base, tag)}" '
                f'aria-label="Compare {html.escape(resolved_base[1:])} and {ver} on GitHub">Compare →</a>'
            )
        return (
            f'<article class="changelog-release changelog-release-rebuild" id="{tag}" aria-labelledby="title-{tag}">\n'
            f'  <header class="release-meta">\n'
            f'    <h3 id="title-{tag}"><a href="/changelog#{tag}" aria-label="Permalink to {tag}">{ver}</a></h3>\n'
            f'    <p class="release-date">{date(release)}{latest_suffix}</p>\n'
            f'  </header>\n'
            f'  <div class="changelog-notes changelog-rebuild-note">\n'
            f'    <p>No pull requests merged. <a href="{release_url(release)}">View build →</a>{compare_inline}</p>\n'
            f'  </div>\n'
            f'</article>'
        )

    latest_badge = ' <span class="channel-badge channel-badge-latest">Latest</span>' if latest else ""
    count_suffix = ""
    if parsed.count is not None and parsed.count > 0:
        noun = "entry" if parsed.count == 1 else "entries"
        if parsed.partial_count:
            count_suffix = f" · {parsed.count} non-development {noun}"
        else:
            count_suffix = f" · {parsed.count} {noun}"

    links = [f'      <a href="{release_url(release)}">Downloads &amp; checksums →</a>']
    if resolved_base:
        links.append(
            f'      <a href="{compare_url(resolved_base, tag)}" '
            f'aria-label="Compare {html.escape(resolved_base[1:])} and {ver} on GitHub">Compare →</a>'
        )

    if parsed.state == "listed":
        body_html = render_groups(parsed.groups)
    elif parsed.state == "no_pr":
        body_html = '<p class="changelog-empty-note">No pull requests merged.</p>'
    elif parsed.state == "missing":
        body_html = '<p class="changelog-empty-note">No release notes provided.</p>'
    else:
        body_html = '<p class="changelog-empty-note">No changes listed.</p>'

    return (
        f'<article class="changelog-release" id="{tag}" aria-labelledby="title-{tag}">\n'
        f'  <header class="release-meta">\n'
        f'    <h3 id="title-{tag}"><a href="/changelog#{tag}" aria-label="Permalink to {tag}">{ver}</a></h3>\n'
        f'    <p class="release-badges"><span class="channel-badge channel-badge-{channel_cls}">{label}</span>{latest_badge}</p>\n'
        f'    <p class="release-date">{date(release)}{count_suffix}</p>\n'
        f'    <p class="release-links">\n' + "\n".join(links) + '\n    </p>\n'
        f'  </header>\n'
        f'  <div class="changelog-notes">\n{body_html}\n  </div>\n'
        f'</article>'
    )


def build(listing) -> str:
    all_stable, all_nightly = published_channels(listing)
    stable = all_stable
    nightly = all_nightly[:NIGHTLY_LIMIT]
    default_channel = "stable" if stable else "nightly"
    latest_stable = stable[0] if stable else None

    total_since_stable = None
    if latest_stable is not None:
        stable_dt = _published_dt(latest_stable)
        total_since_stable = sum(1 for r in all_nightly if _published_dt(r) > stable_dt)

    parsed_stable = [parse_notes(r.get("body")) for r in stable]
    parsed_nightly = [parse_notes(r.get("body")) for r in nightly]

    latest_substantive_tag = None
    if nightly and parsed_nightly[0].state == "no_pr":
        latest_substantive_tag = next(
            (r["tag_name"] for r, p in zip(nightly[1:], parsed_nightly[1:]) if p.state == "listed"),
            None,
        )

    stable_summary = channel_summary(
        "stable",
        stable,
        other_available=bool(nightly),
        guide_version=whats_new_version(),
    )
    nightly_summary = channel_summary(
        "nightly",
        nightly,
        latest_stable=latest_stable,
        total_since_stable=total_since_stable,
        total_in_channel=len(all_nightly),
        other_available=bool(stable),
        latest_substantive_tag=latest_substantive_tag,
    )

    stable_entries = "\n".join(
        release_entry(
            r,
            i == 0,
            parsed_stable[i],
            base_tag=stable[i + 1]["tag_name"] if i + 1 < len(stable) else None,
        )
        for i, r in enumerate(stable)
    )
    nightly_parts = [
        release_entry(
            r,
            i == 0,
            parsed_nightly[i],
            base_tag=all_nightly[i + 1]["tag_name"] if i + 1 < len(all_nightly) else None,
        )
        for i, r in enumerate(nightly)
    ]
    if len(all_nightly) > len(nightly):
        nightly_parts.append(
            f'<p class="changelog-archive"><a href="{RELEASES_URL}">Browse older releases on GitHub →</a></p>'
        )
    nightly_entries = "\n".join(nightly_parts)

    # Share the homepage chrome itself, so future navigation/footer edits carry over.
    home = (PUBLIC / "index.html").read_text()
    header = re.search(r'<header class="top">.*?</header>', home, re.S)[0]
    header = header.replace('href="#install"', 'href="https://app.put.gd/#install"')
    header = header.replace(
        '<a href="https://app.put.gd/changelog">Changelog</a>',
        '<a href="https://app.put.gd/changelog" aria-current="page">Changelog</a>',
    )
    footer = re.search(r'<footer class="foot">.*?</footer>', home, re.S)[0]
    stable_release = all_stable[0] if all_stable else None
    nightly_release = all_nightly[0] if all_nightly else None
    shots = json.loads((PUBLIC / "_site/shots/shots.json").read_text())
    name, values = render.values({"stable": channel(stable_release), "nightly": channel(nightly_release)}, shots)
    footer = render.render(footer, name, values)
    template = Template((ROOT / "tools/changelog.html").read_text())
    return template.substitute(
        header=header,
        footer=footer,
        default_channel=default_channel,
        stable_summary=stable_summary,
        stable=stable_entries,
        nightly_summary=nightly_summary,
        nightly=nightly_entries,
    )


def standalone(page: str) -> str:
    """Inline only our trusted local stylesheet, fonts and logo for file:// review."""
    def font(match):
        data = base64.b64encode((PUBLIC / match[1].lstrip("/")).read_bytes()).decode("ascii")
        return f'url("data:font/woff2;base64,{data}")'

    for name in ("tokens.css", "site.css"):
        css = (PUBLIC / "_site" / name).read_text().split("/* Seasons:")[0]  # A draft stays ordinary.
        css = re.sub(r'url\("(/_site/fonts/[^"?]+)(?:\?[^" ]*)?"\)', font, css)
        page = page.replace(f'<link rel="stylesheet" href="/_site/{name}">', f"<style>{css}</style>")
    page = page.replace('<script src="/_site/season.js"></script>\n', "")
    logo = base64.b64encode((PUBLIC / "_site/logo.svg").read_bytes()).decode("ascii")
    page = page.replace('/_site/logo.svg', f"data:image/svg+xml;base64,{logo}")
    return (page.replace('href="/changelog#', 'href="#')
                .replace('href="/"', 'href="https://app.put.gd/"'))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--releases", type=pathlib.Path, help="GitHub API listing JSON; otherwise fetch all pages")
    parser.add_argument("--out", type=pathlib.Path, default=PUBLIC / "changelog.html")
    parser.add_argument("--standalone", type=pathlib.Path, help="also write a self-contained local draft")
    args = parser.parse_args()
    listing = json.loads(args.releases.read_text()) if args.releases else fetch_releases()
    page = build(listing)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(page)
    if args.standalone:
        args.standalone.parent.mkdir(parents=True, exist_ok=True)
        args.standalone.write_text(standalone(page))
    stable, nightly = select(listing)
    print(f"changelog: {len(stable)} stable releases, {len(nightly)} nightlies -> {args.out}")


if __name__ == "__main__":
    main()
