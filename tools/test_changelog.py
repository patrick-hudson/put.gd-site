"""Changelog selection, category parsing, Markdown security and offline draft regression tests."""
from html.parser import HTMLParser
import os
import pathlib
import tempfile
import unittest
from unittest.mock import patch

import changelog
from test_releases import release


def stable(tag="v26.1031.3384", published="2026-10-31T06:43:58Z", body="## Fixed\n\n- **Capture** works."):
    return dict(release(tag, published, prerelease=False), body=body)


def bullets(n, prefix="Item"):
    return "\n".join(f"- {prefix} {i}" for i in range(1, n + 1))


class Elements(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.elements = []
        self.depth = []
        self.nested_details = False
        self.article_inside_details = False
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attr_map = dict(attrs)
        if tag == "details" and "details" in self.depth:
            self.nested_details = True
        if tag == "article" and "details" in self.depth:
            self.article_inside_details = True
        self.elements.append((tag, attr_map))
        if tag not in {"meta", "link", "img", "br", "hr", "input", "source"}:
            self.depth.append(tag)

    def handle_endtag(self, tag):
        if tag in self.depth:
            while self.depth and self.depth[-1] != tag:
                self.depth.pop()
            if self.depth:
                self.depth.pop()


class Changelog(unittest.TestCase):
    def test_selection_excludes_sources_drafts_and_other_prereleases_and_caps_at_ten(self):
        listing = [
            stable(),
            stable("sources-v26.1031.3384-files"),
            stable("proton-sources-0.22.2"),
            stable("v26.1031.3385-rc.1"),
            dict(stable("v26.1031.3386"), draft=True),
            dict(stable("v26.1031.3387"), prerelease=True),
        ]
        for n in range(14):
            listing.append(release(f"v26.1031.{n}-nightly", f"2026-10-31T{n:02d}:00:00Z"))
        all_stable, all_nightly = changelog.published_channels(listing)
        releases, nightly = changelog.select(listing)
        self.assertEqual([r["tag_name"] for r in all_stable], ["v26.1031.3384"])
        self.assertEqual(len(all_nightly), 14)
        self.assertEqual([r["tag_name"] for r in releases], ["v26.1031.3384"])
        self.assertEqual(
            [r["tag_name"] for r in nightly],
            [f"v26.1031.{n}-nightly" for n in range(13, 3, -1)],
        )

    def test_equal_timestamp_tie_ordering_matches_releases_pick(self):
        import releases as releases_mod
        tied = [
            stable("v26.1201.7501", "2026-12-01T06:23:01Z"),
            stable("v26.1201.7502", "2026-12-01T06:23:01Z"),
        ]
        picked_stable, _ = releases_mod.pick(tied)
        all_stable, _ = changelog.published_channels(tied)
        self.assertEqual(all_stable[0]["tag_name"], picked_stable["tag_name"])

    def test_stable_changes_layout_permalinks_and_compare_links(self):
        listing = [
            stable("v26.1030.3203", "2026-10-30T19:45:03Z"),
            stable("v26.1031.3384", "2026-10-31T06:43:58Z"),
            release("v26.1031.3400-nightly", "2026-10-31T08:00:00Z"),
        ]
        page = changelog.build(listing)
        self.assertIn('data-default="stable"', page)
        self.assertIn('id="stable" class="channel-anchor"', page)
        self.assertIn('id="nightly" class="channel-anchor channel-anchor-nightly"', page)
        self.assertIn('id="all" class="channel-anchor"', page)
        self.assertLess(page.index('id="v26.1031.3384"'), page.index('id="v26.1030.3203"'))
        self.assertLess(page.index('id="v26.1030.3203"'), page.index('id="nightly-builds"'))
        self.assertIn('<h4>Fixed</h4>', page)
        self.assertIn('<strong>Capture</strong>', page)
        self.assertIn('href="/changelog#v26.1031.3384"', page)
        self.assertIn('Download Stable AppImage', page)
        self.assertIn('Download Nightly AppImage', page)
        self.assertIn('DEB, RPM &amp; Arch →', page)
        for tag in ("v26.1030.3203", "v26.1031.3384"):
            self.assertIn(f'href="{changelog.RELEASES_URL}/tag/{tag}">Downloads &amp; checksums →', page)
        self.assertIn(
            f'href="https://github.com/{changelog.REPO}/compare/v26.1030.3203...v26.1031.3384"',
            page,
        )
        self.assertIn('<time datetime="2026-10-31">31 Oct 2026</time>', page)
        parsed = Elements(page)
        self.assertFalse(parsed.nested_details)
        self.assertFalse(parsed.article_inside_details)
        # Release articles no longer use .pkg (which global :has() rules hide).
        articles = [attrs for tag, attrs in parsed.elements if tag == "article"]
        for attrs in articles:
            self.assertNotIn("pkg", attrs.get("class", "").split())

    def test_default_channel_fallback_and_empty_channel_states(self):
        r = dict(
            release("v26.1031.3384-nightly", "2026-10-31T06:43:58Z"),
            body="## What's changed\n\n- Better capture.\n\n## Downloads and sources\n\nDebug symbols boilerplate",
        )
        page = changelog.build([r])
        self.assertIn('data-default="nightly"', page)
        self.assertIn("No Stable releases published yet.", page)
        self.assertIn('href="#nightly">View Nightly builds →</a>', page)
        self.assertNotIn("/dl/stable/appimage", page)
        self.assertIn("/dl/nightly/appimage", page)
        self.assertIn("Better capture.", page)
        self.assertNotIn("Debug symbols boilerplate", page)
        self.assertIn('id="v26.1031.3384-nightly"', page)

        empty_page = changelog.build([])
        self.assertIn('data-default="nightly"', empty_page)
        self.assertIn("No Stable releases published yet.", empty_page)
        self.assertIn("No Nightly builds published yet.", empty_page)
        self.assertNotIn("/dl/stable/appimage", empty_page)
        self.assertNotIn("/dl/nightly/appimage", empty_page)

        stable_only = changelog.build([stable()])
        self.assertIn('data-default="stable"', stable_only)
        self.assertIn("/dl/stable/appimage", stable_only)
        self.assertNotIn("/dl/nightly/appimage", stable_only)
        self.assertIn("No Nightly builds published yet.", stable_only)
        self.assertIn('href="#stable">View Stable releases →</a>', stable_only)

    def test_ten_nightlies_rendered_and_full_listing_since_stable_count(self):
        listing = [stable("v26.1101.100", "2026-11-01T00:00:00Z")]
        # 2 older nightlies before stable + 12 newer nightlies after stable = 14 total nightlies.
        for n in range(1, 3):
            listing.append(dict(
                release(f"v26.1030.{n}-nightly", f"2026-10-30T{n:02d}:00:00Z"),
                body=f"## What's changed\n\n- **Old nightly {n}**.",
            ))
        for n in range(1, 13):
            listing.append(dict(
                release(f"v26.1102.{n}-nightly", f"2026-11-02T{n:02d}:00:00Z"),
                body=f"## What's changed\n\n- **Nightly change {n}**.\n\n## Downloads and sources\n\nDownloads: packages",
            ))
        page = changelog.build(listing)
        cards = [attrs for tag, attrs in Elements(page).elements if tag == "article"]
        self.assertEqual(
            [card["id"] for card in cards],
            ["v26.1101.100"] + [f"v26.1102.{n}-nightly" for n in range(12, 2, -1)],
        )
        # Full listing has 12 nightlies published after Stable even though only 10 are displayed.
        self.assertIn("12 Nightly builds published since Stable 26.1101.100. Showing the 10 most recent.", page)
        self.assertIn(
            f'href="https://github.com/{changelog.REPO}/compare/v26.1101.100...v26.1102.12-nightly"',
            page,
        )
        self.assertIn("Browse older releases on GitHub →", page)
        for n in range(3, 13):
            self.assertIn(f"<strong>Nightly change {n}</strong>", page)
        self.assertNotIn("Nightly change 2", page)
        self.assertNotIn("Old nightly 1", page)
        self.assertNotIn("Downloads: packages", page)

    def test_canonical_category_order_and_merging_repeated_headings(self):
        body = "\n\n".join([
            "## What's changed",
            "Lead intro sentence.",
            "### Tests and CI\n\n- CI check 1",
            "### Other changes\n\n- Misc 1",
            "### Custom heading\n\n- Custom 1",
            "### Packaging and releases\n\n- RPM fix",
            "### Fixes\n\n- Fix 1",
            "### Changed\n\n- Change 1",
            "### Uploads\n\n- S3 tweak",
            "### Recording\n\n- 60 fps",
            "### Features\n\n- Feature 1",
            "### Breaking changes\n\n- CLI flag renamed",
            "### Security\n\n- Sanitizer tightened",
            "### Known limitations\n\n- Wayland note",
            "### Documentation\n\n- Docs update",
            "### Lab\n\n- Lab harness",
            "### Fixes\n\n- Fix 2",
        ])
        parsed = changelog.parse_notes(body)
        self.assertEqual(parsed.state, "listed")
        self.assertEqual(
            [g.title for g in parsed.groups],
            [
                "",
                "Known limitations",
                "Security",
                "Breaking changes",
                "Features",
                "Recording",
                "Uploads",
                "Changed",
                "Fixes",
                "Packaging and releases",
                "Other changes",
                "Custom heading",
                "Development",
            ],
        )
        fixes = next(g for g in parsed.groups if g.title == "Fixes")
        self.assertEqual(fixes.count, 2)
        self.assertIn("Fix 1", fixes.html)
        self.assertIn("Fix 2", fixes.html)
        rendered = changelog.render_groups(parsed.groups)
        self.assertIn("<h5>Tests and CI</h5>", rendered)
        self.assertIn("<h5>Documentation</h5>", rendered)
        self.assertIn("<h5>Lab</h5>", rendered)
        self.assertIn("<summary>Development (3)</summary>", rendered)
        self.assertFalse(Elements(rendered).nested_details)

    def test_disclosure_threshold_eight_open_nine_closed_across_product_categories(self):
        categories = [
            "Features",
            "Recording",
            "Uploads",
            "Changed",
            "Fixes",
            "Packaging and releases",
            "Other changes",
            "Unrecognized list",
        ]
        for heading in categories:
            with self.subTest(heading=heading, count=8):
                rendered = changelog.notes(f"### {heading}\n\n{bullets(8)}")
                self.assertIn(f"<h4>{heading}</h4>", rendered)
                self.assertNotIn("<details", rendered)
            with self.subTest(heading=heading, count=9):
                rendered = changelog.notes(f"### {heading}\n\n{bullets(9)}")
                self.assertIn(f"<summary>{heading} (9)</summary>", rendered)
                self.assertIn("<details", rendered)
                self.assertNotIn(f"<h4>{heading}</h4>", rendered)

    def test_nested_list_items_are_not_counted_towards_threshold(self):
        items = "\n".join(f"- Top {i}\n  - Sub {i}a\n  - Sub {i}b" for i in range(1, 6))
        parsed = changelog.parse_notes(f"### Fixes\n\n{items}")
        self.assertEqual(parsed.count, 5)
        self.assertEqual(parsed.groups[0].count, 5)
        rendered = changelog.render_groups(parsed.groups)
        self.assertIn("<h4>Fixes</h4>", rendered)
        self.assertNotIn("<details", rendered)

    def test_critical_and_prose_mixed_sections_always_stay_open(self):
        for heading in ("Known limitations", "Security", "Breaking changes"):
            with self.subTest(heading=heading):
                rendered = changelog.notes(f"### {heading}\n\n{bullets(12)}")
                self.assertIn('class="changelog-group changelog-group-critical"', rendered)
                self.assertIn(f"<h4>{heading}</h4>", rendered)
                self.assertNotIn("<details", rendered)

        # Critical heading nested deeper than top-level still promotes to an always-open warning callout,
        # and successive sibling headings at that depth stay partitioned (never swallowed into each other).
        varied = (
            "## Features\n\n- Main feature.\n\n"
            "### Security\n\n- Tightened sanitizer.\n\n"
            "### Fixes\n\n- Bug fixed.\n\n"
            "### Documentation\n\n- Internal documentation.\n\n"
            "## Other changes\n\n### Nested detail\n\n- Detail item."
        )
        parsed_varied = changelog.parse_notes(varied)
        self.assertEqual(
            [g.title for g in parsed_varied.groups],
            ["Security", "Features", "Fixes", "Other changes", "Development"],
        )
        sec = parsed_varied.groups[0]
        self.assertEqual(sec.kind, "critical")
        self.assertIn("Tightened sanitizer.", sec.html)
        self.assertNotIn("Bug fixed.", sec.html)
        fixes = next(g for g in parsed_varied.groups if g.title == "Fixes")
        self.assertIn("Bug fixed.", fixes.html)
        self.assertNotIn("Internal documentation.", fixes.html)
        other = next(g for g in parsed_varied.groups if g.title == "Other changes")
        self.assertIn("<h5>Nested detail</h5>", other.html)
        dev = next(g for g in parsed_varied.groups if g.title == "Development")
        self.assertEqual(dev.kind, "development")
        self.assertIn("Internal documentation.", dev.html)

        # Unwinding intermediate promoted critical depths keeps deeper non-critical headings nested,
        # and merging categories from different depths preserves equivalent child heading levels.
        deep_unwind = (
            "## Features\n\n- Feature.\n\n"
            "### Security\n\n- Sec fix.\n\n"
            "#### Breaking changes\n\n- Break.\n\n"
            "### Fixes\n\n#### Nested detail\n\n- Detail under h3 Fixes.\n\n"
            "## Fixes\n\n### Top detail\n\n- Detail under h2 Fixes."
        )
        parsed_deep = changelog.parse_notes(deep_unwind)
        self.assertEqual([g.title for g in parsed_deep.groups], ["Security", "Breaking changes", "Features", "Fixes"])
        merged_fixes = next(g for g in parsed_deep.groups if g.title == "Fixes")
        self.assertIn("<h5>Nested detail</h5>", merged_fixes.html)
        self.assertIn("<h5>Top detail</h5>", merged_fixes.html)
        self.assertNotIn("<h6>Nested detail</h6>", merged_fixes.html)
        self.assertNotIn("<h6>Top detail</h6>", merged_fixes.html)

        mixed_body = f"### Changed\n\nFor anyone moving from nightly:\n\n{bullets(12)}"
        parsed = changelog.parse_notes(mixed_body)
        self.assertIsNone(parsed.groups[0].count)
        self.assertIsNone(parsed.count)
        rendered = changelog.render_groups(parsed.groups)
        self.assertIn("<h4>Changed</h4>", rendered)
        self.assertNotIn("<details", rendered)

    def test_development_always_collapsed_even_with_one_item_and_no_nested_details(self):
        body = "### Documentation\n\n- One doc tweak.\n\n### Lab\n\n- One lab note.\n\n### Tests and CI\n\n- One CI fix."
        rendered = changelog.notes(body)
        self.assertIn('<details class="changelog-disclosure changelog-disclosure-dev">', rendered)
        self.assertIn("<summary>Development (3)</summary>", rendered)
        self.assertIn("<h5>Documentation</h5>", rendered)
        self.assertIn("<h5>Lab</h5>", rendered)
        self.assertIn("<h5>Tests and CI</h5>", rendered)
        self.assertEqual(rendered.count("<details"), 1)
        self.assertFalse(Elements(rendered).nested_details)

    def test_trailing_dev_summary_paragraph_splits_out_of_other_changes(self):
        body = (
            "## What's changed\n\n"
            f"### Features\n\n{bullets(3, 'Feat')}\n\n"
            f"### Other changes\n\n{bullets(10, 'Other')}\n\n"
            "Also 51 documentation and test changes: [#2012](https://github.com/patrick-hudson/put.gd-desktop/pull/2012).\n"
        )
        parsed = changelog.parse_notes(body)
        self.assertEqual(parsed.count, 13)
        self.assertTrue(parsed.partial_count)
        self.assertEqual([g.title for g in parsed.groups], ["Features", "Other changes", "Development"])
        other = next(g for g in parsed.groups if g.title == "Other changes")
        dev = next(g for g in parsed.groups if g.title == "Development")
        self.assertEqual(other.count, 10)
        self.assertIsNone(dev.count)
        rendered = changelog.render_groups(parsed.groups)
        self.assertIn("<summary>Other changes (10)</summary>", rendered)
        self.assertIn("<summary>Development</summary>", rendered)
        self.assertIn("Also 51 documentation and test changes:", rendered)
        entry_html = changelog.release_entry(stable("v26.1201.7501", body=body), True, parsed)
        self.assertIn("13 non-development entries", entry_html)

        # Unheaded intro lists also split trailing producer dev summaries into Development.
        unheaded = (
            "## What's changed\n\n"
            "- First unheaded item.\n- Second unheaded item.\n\n"
            "Also 4 lab and test changes: [#99](https://github.com/patrick-hudson/put.gd-desktop/pull/99).\n"
        )
        parsed_unheaded = changelog.parse_notes(unheaded)
        self.assertEqual([g.title for g in parsed_unheaded.groups], ["", "Development"])
        self.assertEqual(parsed_unheaded.count, 2)
        self.assertTrue(parsed_unheaded.partial_count)
        self.assertIn("First unheaded item.", parsed_unheaded.groups[0].html)
        self.assertIn("Also 4 lab and test changes:", parsed_unheaded.groups[1].html)

        # Unrecognized list categories also split trailing dev summaries and collapse at >= 9 items.
        custom = (
            f"### Custom list\n\n{bullets(9, 'Custom')}\n\n"
            "Also 4 lab and test changes: [#99](https://github.com/patrick-hudson/put.gd-desktop/pull/99).\n"
        )
        parsed_custom = changelog.parse_notes(custom)
        self.assertEqual([g.title for g in parsed_custom.groups], ["Custom list", "Development"])
        self.assertEqual(parsed_custom.groups[0].count, 9)
        rendered_custom = changelog.render_groups(parsed_custom.groups)
        self.assertIn("<summary>Custom list (9)</summary>", rendered_custom)
        self.assertIn("<summary>Development</summary>", rendered_custom)

    def test_explicit_no_pr_rebuild_distinct_from_missing_and_empty_notes(self):
        rebuild_body = (
            "Nightly 26.1206.8135-nightly from commit abcdef.\n\n"
            "## What's changed\n\n"
            "No pull requests were merged since then.\n\n"
            "## Downloads and sources\n\n"
            f"Full comparison: https://github.com/{changelog.REPO}/compare/v26.1206.8133-nightly...v26.1206.8135-nightly\n"
        )
        substantive_body = "## What's changed\n\n### Fixes\n\n- Fixed capture."
        empty_body = "## What's changed\n\n\n## Downloads and sources\n\nDownloads: packages"
        non_exact_body = "## What's changed\n\nNo pull requests were merged since then.\n\n### Fixes\n\n- Hotfix."

        self.assertEqual(changelog.parse_notes(rebuild_body).state, "no_pr")
        self.assertEqual(changelog.parse_notes(None).state, "missing")
        self.assertEqual(changelog.parse_notes("   ").state, "missing")
        self.assertEqual(changelog.parse_notes(empty_body).state, "empty")
        self.assertEqual(changelog.parse_notes(non_exact_body).state, "listed")

        listing = [
            stable("v26.1201.7501", "2026-12-01T06:23:01Z"),
            dict(release("v26.1206.8135-nightly", "2026-12-06T18:55:17Z"), body=rebuild_body),
            dict(release("v26.1205.8122-nightly", "2026-12-05T18:51:38Z"), body=None),
            dict(release("v26.1204.8118-nightly", "2026-12-04T07:37:51Z"), body=substantive_body),
            dict(release("v26.1203.8061-nightly", "2026-12-03T07:37:51Z"), body=empty_body),
        ]
        page = changelog.build(listing)
        self.assertIn('class="changelog-release changelog-release-rebuild" id="v26.1206.8135-nightly"', page)
        self.assertIn("No pull requests merged.", page)
        self.assertIn("View build →", page)
        self.assertIn('href="#v26.1204.8118-nightly">Latest build with listed changes →</a>', page)
        self.assertIn("No release notes provided.", page)
        self.assertIn("No changes listed.", page)
        self.assertIn(
            f'href="https://github.com/{changelog.REPO}/compare/v26.1206.8133-nightly...v26.1206.8135-nightly"',
            page,
        )

    def test_whats_new_link_shown_only_when_guide_matches_latest_stable(self):
        with tempfile.TemporaryDirectory() as tmp:
            guide = pathlib.Path(tmp) / "whats-new.md"
            guide.write_text("# What's new in 26.1201\n\nDetails.\n")
            self.assertEqual(changelog.whats_new_version(guide), "26.1201")

            ambiguous = pathlib.Path(tmp) / "ambiguous.md"
            ambiguous.write_text("# What's new in 26.1201\n\n# What's new in 26.1124\n")
            self.assertIsNone(changelog.whats_new_version(ambiguous))

        with patch.object(changelog, "whats_new_version", return_value="26.1201"):
            matching = changelog.build([stable("v26.1201.7501", "2026-12-01T06:23:01Z")])
            self.assertIn(f'href="{changelog.WHATS_NEW_URL}">What’s new in 26.1201 →</a>', matching)

            newer = changelog.build([stable("v26.1215.9000", "2026-12-15T06:23:01Z")])
            self.assertNotIn("whats-new.html", newer)

            # Two Stable releases in the same YY.MDD family make a family-only guide title ambiguous.
            same_family = changelog.build([
                stable("v26.1201.7600", "2026-12-01T12:00:00Z"),
                stable("v26.1201.7501", "2026-12-01T06:23:01Z"),
            ])
            self.assertNotIn("whats-new.html", same_family)

            nightly_only = changelog.build([release("v26.1201.7501-nightly", "2026-12-01T06:23:01Z")])
            self.assertNotIn("whats-new.html", nightly_only)

        # An exact full version in the guide resolves the same-family ambiguity cleanly.
        with patch.object(changelog, "whats_new_version", return_value="26.1201.7600"):
            exact = changelog.build([
                stable("v26.1201.7600", "2026-12-01T12:00:00Z"),
                stable("v26.1201.7501", "2026-12-01T06:23:01Z"),
            ])
            self.assertIn(f'href="{changelog.WHATS_NEW_URL}">What’s new in 26.1201.7600 →</a>', exact)

    def test_unpublished_release_without_published_at_does_not_break_build(self):
        unpublished = dict(stable("v26.1202.9000", "2026-12-02T00:00:00Z"), published_at=None)
        page = changelog.build([unpublished, stable("v26.1201.7501", "2026-12-01T06:23:01Z")])
        self.assertIn('id="v26.1201.7501"', page)
        self.assertNotIn('id="v26.1202.9000"', page)

    def test_markdown_prose_features_and_heading_shifting(self):
        rendered = changelog.notes(
            "# News\n\n"
            "## Subtopic\n\n"
            "A [link](https://example.com) and `code`.\n\n"
            "> Quote\n\n"
            "1. One\n2. Two\n\n"
            "```sh\necho safe\n```\n\n"
            "| A | B |\n| - | - |\n| 1 | 2 |\n\n"
            "~~Removed~~"
        )
        tags = {tag for tag, _ in Elements(rendered).elements}
        self.assertTrue({"h4", "h5", "a", "code", "blockquote", "ol", "li", "pre", "table", "s"} <= tags)
        self.assertNotIn("h1", tags)
        self.assertNotIn("h2", tags)
        self.assertNotIn("h3", tags)
        self.assertIn('href="https://example.com"', rendered)

    def test_hostile_markdown_has_no_active_content_across_all_groups(self):
        payload = (
            '<script>alert(1)</script><img src=x onerror=alert(2)>'
            '<svg onload=alert(3)><a href="javascript:alert(4)">bad</a></svg>'
            '<iframe src="https://example.com"></iframe><style>body{display:none}</style>\n\n'
            '[a](javascript:alert%281%29) [b](data:text/html,boom) [c](vbscript:boom)\n'
            '[d](java&#x73;cript:boom) [e](file:///etc/passwd)\n'
            '![secret](https://example.com/tracker.png)\n'
            '[relative](/patrick-hudson/put.gd-desktop/issues/1)\n\n'
            '```html\n<script>alert(5)</script>\n```'
        )
        body = (
            f"{payload}\n\n"
            f"### Known limitations\n\n{payload}\n\n"
            f"### <script>alert(6)</script>Custom\n\n" + "\n".join(f"- [x](javascript:alert(7)) {i}" for i in range(9)) + "\n\n"
            f"### Documentation\n\n{payload}\n"
        )
        rendered = changelog.notes(body)
        for tag, attrs in Elements(rendered).elements:
            self.assertNotIn(tag, {"script", "style", "svg", "img", "iframe", "object", "form", "input"})
            self.assertFalse(any(k.startswith("on") or k in {"style", "id", "src"} for k in attrs))
            if "href" in attrs:
                self.assertTrue(attrs["href"].startswith(("https://", "http://", "mailto:")))
        self.assertIn("&lt;script&gt;", rendered)
        self.assertIn("secret", rendered)
        self.assertNotIn("tracker.png", rendered)
        self.assertIn('href="https://github.com/putgd/put.gd-desktop/issues/1"', rendered)

    def test_notes_from_before_the_move_link_the_current_repository(self):
        rendered = changelog.notes(
            "## Fixed\n\n- See [#12](https://github.com/patrick-hudson/put.gd-desktop/pull/12), "
            "[the repo](https://github.com/patrick-hudson/put.gd-desktop) and "
            "[another](https://github.com/patrick-hudson/put.gd-desktop-other/pull/1).\n"
        )
        self.assertIn('href="https://github.com/putgd/put.gd-desktop/pull/12"', rendered)
        self.assertIn('href="https://github.com/putgd/put.gd-desktop"', rendered)
        self.assertIn('href="https://github.com/patrick-hudson/put.gd-desktop-other/pull/1"', rendered)
        old = stable(
            "v26.1201.7501",
            "2026-12-01T06:23:01Z",
            body="## Downloads and sources\n\nFull comparison: "
                 f"https://github.com/{changelog.LEGACY_REPO}/compare/v26.1124.6926...v26.1201.7501\n",
        )
        self.assertEqual(changelog.compare_base(old), "v26.1124.6926")

    def test_untrusted_and_fenced_compare_urls_are_ignored(self):
        evil = stable(
            "v26.1201.7501",
            "2026-12-01T06:23:01Z",
            body="## What's changed\n\n- Ok.\n\n## Downloads and sources\n\nFull comparison: https://evil.example/compare/v26.1124.6926...v26.1201.7501",
        )
        self.assertIsNone(changelog.compare_base(evil))

        fenced = stable(
            "v26.1201.7501",
            "2026-12-01T06:23:01Z",
            body=(
                "## What's changed\n\n"
                "```md\n"
                f"Full comparison: https://github.com/{changelog.REPO}/compare/v26.1001.1000...v26.1201.7501\n"
                "## Changes since v26.1002.2000\n"
                "```\n\n"
                "## Downloads and sources\n\n"
                f"Full comparison: https://github.com/{changelog.REPO}/compare/v26.1124.6926...v26.1201.7501\n"
            ),
        )
        self.assertEqual(changelog.compare_base(fenced), "v26.1124.6926")

        fenced_only = stable(
            "v26.1201.7501",
            "2026-12-01T06:23:01Z",
            body=(
                "## What's changed\n\n"
                "```md\n"
                f"Full comparison: https://github.com/{changelog.REPO}/compare/v26.1001.1000...v26.1201.7501\n"
                "```\n"
            ),
        )
        self.assertIsNone(changelog.compare_base(fenced_only))

        # Multiline inline-code spans are ignored so examples never override the fallback base.
        inline_code = stable(
            "v26.1201.7501",
            "2026-12-01T06:23:01Z",
            body=(
                "## What's changed\n\n"
                "Example: `header\n"
                f"Full comparison: https://github.com/{changelog.REPO}/compare/v26.1001.1000...v26.1201.7501`\n"
            ),
        )
        self.assertEqual(changelog.compare_base(inline_code, fallback_tag="v26.1124.6926"), "v26.1124.6926")
        self.assertIsNone(changelog.compare_base(inline_code))

        # Struck-through and spoofed-href comparison metadata are ignored so they never override the fallback.
        struck = stable(
            "v26.1201.7501",
            "2026-12-01T06:23:01Z",
            body=(
                "## Downloads and sources\n\n"
                f"~~Full comparison: https://github.com/{changelog.REPO}/compare/v26.1001.1000...v26.1201.7501~~\n"
            ),
        )
        self.assertEqual(changelog.compare_base(struck, fallback_tag="v26.1124.6926"), "v26.1124.6926")
        self.assertIsNone(changelog.compare_base(struck))

        spoofed_link = stable(
            "v26.1201.7501",
            "2026-12-01T06:23:01Z",
            body=(
                "## Downloads and sources\n\n"
                f"Full comparison: [https://github.com/{changelog.REPO}/compare/v26.1001.1000...v26.1201.7501](https://evil.example)\n"
            ),
        )
        self.assertEqual(changelog.compare_base(spoofed_link, fallback_tag="v26.1124.6926"), "v26.1124.6926")
        self.assertIsNone(changelog.compare_base(spoofed_link))

        # Subsequent line inside a multi-line top-level paragraph is recognized.
        multiline = stable(
            "v26.1201.7501",
            "2026-12-01T06:23:01Z",
            body=(
                "## What's changed\n\n- Ok.\n\n"
                "## Downloads and sources\n\n"
                "Downloads: packages\n"
                f"Full comparison: https://github.com/{changelog.REPO}/compare/v26.1124.6926...v26.1201.7501\n"
            ),
        )
        self.assertEqual(changelog.compare_base(multiline), "v26.1124.6926")

        # Downloads-section preference stops at the next h2 so a later section cannot override earlier metadata.
        bounded = stable(
            "v26.1201.7501",
            "2026-12-01T06:23:01Z",
            body=(
                f"Full comparison: https://github.com/{changelog.REPO}/compare/v26.1124.6926...v26.1201.7501\n\n"
                "## Downloads and sources\n\nDownloads: packages\n\n"
                "## Examples\n\n"
                f"Full comparison: https://github.com/{changelog.REPO}/compare/v26.1001.1000...v26.1201.7501\n"
            ),
        )
        self.assertEqual(changelog.compare_base(bounded), "v26.1124.6926")

    def test_missing_notes_and_deterministic_output(self):
        self.assertIn("No release notes provided.", changelog.build([stable(body=None)]))
        self.assertEqual(changelog.build([stable()]), changelog.build([stable()]))

    def test_historical_titles_respect_existing_site_wording_guard(self):
        with patch.dict(os.environ, {"CODENAME": "internal-theme-name"}):
            page = changelog.build([dict(
                release("v26.1031.3384-nightly", "2026-10-31T06:43:58Z"),
                body="## What's changed\n\n### INTERNAL-THEME-NAME cleanup\n\n- Retire INTERNAL-THEME-NAME names.",
            )])
        self.assertIn("app theme cleanup", page)
        self.assertIn("Retire app theme names.", page)
        self.assertNotIn("INTERNAL-THEME-NAME", page)

    def test_explicit_split_only_renders_changes(self):
        body = (
            "Nightly 26.1031.3384 from commit abcdef.\n\n## What's changed\n\n"
            "### Fixes\n\n- Better capture.\n\n## Downloads and sources\n\n"
            "Full comparison: https://example.com/compare\n\nDownloads: packages\n\n"
            "AppImage bundles Qt.\n\nDebug symbols are retained."
        )
        page = changelog.build([stable(body=body)])
        self.assertIn("Better capture.", page)
        for text in ("from commit", "Full comparison:", "Downloads: packages", "AppImage bundles Qt", "Debug symbols"):
            self.assertNotIn(text, page)
        self.assertEqual(page.count("Downloads &amp; checksums →"), 1)

    def test_legacy_notes_drop_commit_compare_and_known_boilerplate(self):
        prefixes = (
            "Full comparison:", "Downloads:", "AppImage bundles dynamically linked Qt",
            "DEB/RPM use distro Qt", "Unchanged Proton dependency sources",
            "Proton corresponding source", "Debug symbols", "The debug tar.zst",
            "Individual DEBs", "Automated coverage:", "Built and packaged by",
        )
        for prefix in prefixes:
            with self.subTest(prefix=prefix):
                body = (
                    "Nightly 26.1031.3384 from commit abcdef.\n\n"
                    "## Changes since v26.1031.3343-nightly\n\n### Fixed\n\n- Better capture.\n\n"
                    + prefix + " boilerplate\n\nMore boilerplate."
                )
                self.assertEqual(changelog.changes(body), "### Fixed\n\n- Better capture.")
        self.assertEqual(changelog.changes("- Changed capture.\n\nDownloads: packages"), "- Changed capture.")

    def test_markdown_fences_and_nested_prose_are_not_boundaries(self):
        body = (
            "## What's changed\n\nDownloads: the chooser is now faster.\n\n```md\n## Downloads and sources\n"
            "Downloads: example\n```\n\n"
            "- Downloads: improved the chooser.\n\nMore changes.\n\n## Downloads and sources\n\nboilerplate"
        )
        extracted = changelog.changes(body)
        self.assertIn("Downloads: example", extracted)
        self.assertIn("Downloads: the chooser is now faster.", extracted)
        self.assertIn("More changes.", extracted)
        self.assertNotIn("boilerplate", extracted)

    def test_uses_homepage_chrome_and_shared_styles(self):
        page = changelog.build([])
        self.assertIn('<link rel="stylesheet" href="/_site/tokens.css">', page)
        self.assertIn('<link rel="stylesheet" href="/_site/site.css">', page)
        self.assertNotIn("changelog.css", page)
        self.assertIn('<footer class="foot">', page)
        self.assertIn('<nav aria-label="Footer">', page)
        self.assertIn("User guide", page)
        self.assertIn('<a href="https://app.put.gd/privacy">Privacy Policy</a>', page)
        self.assertIn('<a href="https://app.put.gd/terms">Terms of Service</a>', page)

    def test_standalone_has_no_external_asset_dependencies_or_scripts(self):
        page = changelog.standalone(changelog.build([stable()]))
        for tag, attrs in Elements(page).elements:
            self.assertNotEqual(tag, "script")
            if tag == "img":
                self.assertTrue(attrs["src"].startswith("data:"))
            if tag == "link":
                self.assertNotEqual(attrs.get("rel"), "stylesheet")
        self.assertNotIn("/_site/", page)
        self.assertNotIn('href="/privacy"', page)
        self.assertIn('href="https://app.put.gd/privacy"', page)
        self.assertIn('href="https://app.put.gd/terms"', page)
        self.assertIn('href="#v26.1031.3384"', page)
        self.assertIn('href="#stable"', page)
        self.assertIn('href="#nightly"', page)
        self.assertIn('href="#all"', page)
        self.assertIn("data:font/woff2;base64,", page)

    def test_css_contract_and_committed_changelog_artifact(self):
        css = (changelog.PUBLIC / "_site/site.css").read_text()
        before_seasons = css.split("/* Seasons:")[0]
        self.assertIn("@supports selector(:has(*))", before_seasons)
        self.assertIn(".channel-switch .picker.channel-pill", before_seasons)
        self.assertIn("@media print", before_seasons)
        # Compact rebuild note overrides must follow general .changelog-notes rules.
        self.assertLess(
            before_seasons.index(".changelog-notes p,"),
            before_seasons.index(".changelog-notes.changelog-rebuild-note p {"),
        )
        # Committed public/changelog.html uses the redesigned layout and keeps published Stable + Nightly history.
        committed = (changelog.PUBLIC / "changelog.html").read_text()
        self.assertIn('class="picker channel-pill"', committed)
        self.assertIn('data-default="stable"', committed)
        parsed = Elements(committed)
        articles = [attrs for tag, attrs in parsed.elements if tag == "article"]
        ids = [attrs["id"] for attrs in articles]
        stable_ids = [i for i in ids if not i.endswith("-nightly")]
        nightly_ids = [i for i in ids if i.endswith("-nightly")]
        self.assertGreaterEqual(len(stable_ids), 3)
        self.assertGreaterEqual(len(nightly_ids), 5)
        self.assertIn(f"<!--r:version-->put.gd {stable_ids[0][1:]}<!--/r:version-->", committed)
        for attrs in articles:
            self.assertNotIn("pkg", attrs.get("class", "").split())
        self.assertFalse(parsed.nested_details)
        self.assertFalse(parsed.article_inside_details)


class ChangelogBrowser(unittest.TestCase):
    def test_fragment_routing_rebuild_typography_fallback_and_print_in_chromium(self):
        require_browser = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            if require_browser:
                self.fail("playwright must be installed when REQUIRE_BROWSER_TESTS=1")
            self.skipTest("playwright is not installed")

        rebuild_body = (
            "## What's changed\n\nNo pull requests were merged since then.\n\n"
            "## Downloads and sources\n\n"
            f"Full comparison: https://github.com/{changelog.REPO}/compare/v26.1204.8118-nightly...v26.1206.8135-nightly\n"
        )
        long_stable_body = (
            "## What's changed\n\n### Features\n\n"
            + "\n".join(
                f"- Long feature description {i} with link ([#{2100 + i}](https://github.com/{changelog.REPO}/pull/{2100 + i}))"
                for i in range(1, 9)
            )
            + "\n\n### Fixes\n\n"
            + bullets(10, "Closed disclosure fix")
        )
        listing = [
            stable("v26.1201.7501", "2026-12-01T06:23:01Z", body=long_stable_body),
            stable("v26.1124.6926", "2026-11-24T06:23:01Z", body=long_stable_body),
            dict(release("v26.1206.8135-nightly", "2026-12-06T18:55:17Z"), body=rebuild_body),
            dict(release("v26.1204.8118-nightly", "2026-12-04T07:37:51Z"), body="## What's changed\n\n### Fixes\n\n- Fix B."),
        ]
        html_both = changelog.standalone(changelog.build(listing))
        html_nightly_only = changelog.standalone(changelog.build(listing[2:]))
        # Simulate a browser without CSS :has() support by disabling the @supports block.
        html_no_has = html_both.replace("@supports selector(:has(*))", "@supports selector(:not-a-real-selector(*))")

        state_js = """() => {
          const s = document.querySelector('.stable-panel');
          const n = document.querySelector('.nightly-panel');
          const fw = (sel) => Number(getComputedStyle(document.querySelector(sel)).fontWeight);
          const sr = (sel) => getComputedStyle(document.querySelector(sel + ' .channel-state')).display !== 'none';
          return {
            stable: getComputedStyle(s).display !== 'none',
            nightly: getComputedStyle(n).display !== 'none',
            tabStable: fw('.channel-switch a[href="#stable"]') >= 600,
            tabNightly: fw('.channel-switch a[href="#nightly"]') >= 600,
            tabAll: fw('.channel-switch a[href="#all"]') >= 600,
            srStable: sr('.channel-switch a[href="#stable"]'),
            srNightly: sr('.channel-switch a[href="#nightly"]'),
            srAll: sr('.channel-switch a[href="#all"]'),
          };
        }"""

        with tempfile.TemporaryDirectory() as tmp:
            both_path = pathlib.Path(tmp) / "both.html"
            nightly_path = pathlib.Path(tmp) / "nightly.html"
            no_has_path = pathlib.Path(tmp) / "no-has.html"
            both_path.write_text(html_both)
            nightly_path.write_text(html_nightly_only)
            no_has_path.write_text(html_no_has)

            with sync_playwright() as p:
                try:
                    browser = p.chromium.launch(channel="chrome")
                except Exception as exc:
                    if require_browser:
                        self.fail(f"chrome must be available when REQUIRE_BROWSER_TESTS=1: {exc}")
                    self.skipTest(f"chrome unavailable: {exc}")
                try:
                    page = browser.new_page(viewport={"width": 1280, "height": 720})
                    cases = [
                        ("", True, False, True, False, False),
                        ("#stable", True, False, True, False, False),
                        ("#nightly", False, True, False, True, False),
                        ("#nightly-builds", False, True, False, True, False),
                        ("#all", True, True, False, False, True),
                        ("#v26.1201.7501", True, False, True, False, False),
                        ("#v26.1204.8118-nightly", False, True, False, True, False),
                        ("#unknown-hash", True, False, True, False, False),
                    ]
                    for frag, s_vis, n_vis, t_s, t_n, t_a in cases:
                        with self.subTest(fragment=frag):
                            page.goto(both_path.as_uri() + frag, wait_until="load")
                            st = page.evaluate(state_js)
                            self.assertEqual(
                                (st["stable"], st["nightly"], st["tabStable"], st["tabNightly"], st["tabAll"]),
                                (s_vis, n_vis, t_s, t_n, t_a),
                            )
                            self.assertEqual(
                                (st["srStable"], st["srNightly"], st["srAll"]),
                                (t_s, t_n, t_a),
                            )

                    # Clicking Nightly with :has() keeps the sticky switcher visible and shows Nightly right below it.
                    page.goto(both_path.as_uri(), wait_until="load")
                    page.click('.channel-switch a[href="#nightly"]')
                    geom = page.evaluate("""() => {
                      const nav = document.querySelector('.channel-switch').getBoundingClientRect();
                      const panel = document.querySelector('.nightly-panel').getBoundingClientRect();
                      return { navTop: nav.top, navBottom: nav.bottom, panelTop: panel.top };
                    }""")
                    self.assertGreaterEqual(geom["navTop"], 0)
                    self.assertGreaterEqual(geom["panelTop"], geom["navBottom"] - 1)

                    # Verify compact rebuild note keeps 14px/22px, muted color, and 0px vertical paragraph margins.
                    rebuild_css = page.evaluate("""() => {
                      const box = document.querySelector('.changelog-rebuild-note');
                      const p = box.querySelector('p');
                      const regular = document.querySelector('#v26\\\\.1204\\\\.8118-nightly .changelog-notes');
                      const probe = document.createElement('span');
                      probe.style.color = 'var(--text-muted)';
                      document.body.appendChild(probe);
                      const muted = getComputedStyle(probe).color;
                      probe.remove();
                      return {
                        fontSize: getComputedStyle(box).fontSize,
                        lineHeight: getComputedStyle(box).lineHeight,
                        color: getComputedStyle(box).color,
                        mutedColor: muted,
                        regularColor: getComputedStyle(regular).color,
                        marginTop: getComputedStyle(p).marginTop,
                        marginBottom: getComputedStyle(p).marginBottom,
                      };
                    }""")
                    self.assertEqual(rebuild_css["fontSize"], "14px")
                    self.assertEqual(rebuild_css["lineHeight"], "22px")
                    self.assertEqual(rebuild_css["marginTop"], "0px")
                    self.assertEqual(rebuild_css["marginBottom"], "0px")
                    self.assertEqual(rebuild_css["color"], rebuild_css["mutedColor"])
                    self.assertNotEqual(rebuild_css["color"], rebuild_css["regularColor"])

                    # Without :has(), both channels stay visible and clicking Nightly navigates to the Nightly panel.
                    page.emulate_media(reduced_motion="reduce")
                    page.goto(no_has_path.as_uri(), wait_until="load")
                    before_y = page.evaluate("() => window.scrollY")
                    both_vis = page.evaluate("""() => ({
                      stable: getComputedStyle(document.querySelector('.stable-panel')).display !== 'none',
                      nightly: getComputedStyle(document.querySelector('.nightly-panel')).display !== 'none',
                    })""")
                    self.assertEqual(both_vis, {"stable": True, "nightly": True})
                    page.click('.channel-switch a[href="#nightly"]')
                    after = page.evaluate("""() => {
                      const nav = document.querySelector('.channel-switch').getBoundingClientRect();
                      const panel = document.querySelector('.nightly-panel').getBoundingClientRect();
                      return { y: window.scrollY, navBottom: nav.bottom, panelTop: panel.top, vh: window.innerHeight };
                    }""")
                    self.assertGreater(after["y"], before_y)
                    self.assertGreaterEqual(after["panelTop"], after["navBottom"] - 1)
                    self.assertLess(after["panelTop"], after["vh"])
                    page.emulate_media(reduced_motion="no-preference")

                    # Print media shows both panels, keeps consistent separation, and prints closed disclosure bodies.
                    for print_frag in ("", "#stable", "#all"):
                        with self.subTest(print_fragment=print_frag):
                            page.emulate_media(media="screen")
                            page.goto(both_path.as_uri() + print_frag, wait_until="load")
                            screen_det = page.evaluate("""() => {
                              const d = document.querySelector('#v26\\\\.1201\\\\.7501 details');
                              const s = d.querySelector('summary');
                              return {
                                open: d.open,
                                dh: d.getBoundingClientRect().height,
                                sh: s.getBoundingClientRect().height,
                                cv: getComputedStyle(d, '::details-content').contentVisibility,
                              };
                            }""")
                            self.assertFalse(screen_det["open"])
                            self.assertLessEqual(screen_det["dh"], screen_det["sh"] + 4)
                            self.assertEqual(screen_det["cv"], "hidden")
                            page.emulate_media(media="print")
                            pr = page.evaluate("""() => {
                              const n = getComputedStyle(document.querySelector('.nightly-panel'));
                              const d = document.querySelector('#v26\\\\.1201\\\\.7501 details');
                              const s = d.querySelector('summary');
                              return {
                                stable: getComputedStyle(document.querySelector('.stable-panel')).display !== 'none',
                                nightly: n.display !== 'none',
                                navHidden: getComputedStyle(document.querySelector('.channel-switch')).display === 'none',
                                marginTop: n.marginTop,
                                paddingTop: n.paddingTop,
                                borderTopWidth: n.borderTopWidth,
                                closedDisclosurePrinted: (
                                  d.getBoundingClientRect().height > s.getBoundingClientRect().height + 50
                                  && getComputedStyle(d, '::details-content').contentVisibility === 'visible'
                                ),
                              };
                            }""")
                            self.assertEqual(pr, {
                                "stable": True,
                                "nightly": True,
                                "navHidden": True,
                                "marginTop": "32px",
                                "paddingTop": "24px",
                                "borderTopWidth": "1px",
                                "closedDisclosurePrinted": True,
                            })
                    page.emulate_media(media="screen")

                    # Nightly-only fallback (data-default="nightly").
                    page.goto(nightly_path.as_uri(), wait_until="load")
                    st_n = page.evaluate(state_js)
                    self.assertEqual((st_n["stable"], st_n["nightly"], st_n["tabNightly"]), (False, True, True))
                    page.goto(nightly_path.as_uri() + "#unknown", wait_until="load")
                    st_u = page.evaluate(state_js)
                    self.assertEqual((st_u["stable"], st_u["nightly"], st_u["tabNightly"]), (False, True, True))

                    # Reverse keyboard navigation (Shift+Tab) at 390x660 keeps focused links clear of the sticky bar.
                    page.set_viewport_size({"width": 390, "height": 660})
                    page.goto(both_path.as_uri(), wait_until="load")
                    page.evaluate("() => window.scrollTo(0, document.body.scrollHeight)")
                    footer_link = page.locator("footer a").first
                    footer_link.focus()
                    checked = 0
                    for _ in range(12):
                        page.keyboard.press("Shift+Tab")
                        info = page.evaluate("""() => {
                          const el = document.activeElement;
                          const nav = document.querySelector('.channel-switch');
                          if (!el || !el.closest('.changelog-release')) return null;
                          const r = el.getBoundingClientRect();
                          const nr = nav.getBoundingClientRect();
                          const cx = r.left + Math.min(r.width / 2, 10);
                          const cy = r.top + r.height / 2;
                          const hit = document.elementFromPoint(cx, cy);
                          return {
                            top: r.top,
                            navBottom: nr.bottom,
                            obscured: Boolean(hit && nav.contains(hit)),
                          };
                        }""")
                        if info is not None:
                            checked += 1
                            self.assertGreaterEqual(info["top"], info["navBottom"] - 1)
                            self.assertFalse(info["obscured"])
                    self.assertGreater(checked, 0)

                    # No horizontal overflow at 320px viewport width and mobile header preserves 16px horizontal gutters.
                    page.set_viewport_size({"width": 320, "height": 640})
                    page.goto(both_path.as_uri(), wait_until="load")
                    dims = page.evaluate("""() => {
                      const cs = getComputedStyle(document.querySelector('.top-row'));
                      return {
                        sw: document.documentElement.scrollWidth,
                        iw: window.innerWidth,
                        pl: cs.paddingLeft,
                        pr: cs.paddingRight,
                      };
                    }""")
                    self.assertLessEqual(dims["sw"], dims["iw"])
                    self.assertEqual((dims["pl"], dims["pr"]), ("16px", "16px"))
                finally:
                    browser.close()


if __name__ == "__main__":
    unittest.main()
