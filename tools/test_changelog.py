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

    def test_stable_changes_layout_permalinks_and_compare_links(self):
        listing = [
            stable("v26.1030.3203", "2026-10-30T19:45:03Z"),
            stable("v26.1031.3384", "2026-10-31T06:43:58Z"),
            release("v26.1031.3400-nightly", "2026-10-31T08:00:00Z"),
        ]
        page = changelog.build(listing)
        self.assertIn('data-default="stable"', page)
        self.assertIn('id="stable" class="channel-anchor"', page)
        self.assertIn('id="nightly" class="channel-anchor"', page)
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
        self.assertEqual([g.title for g in parsed.groups], ["Features", "Other changes", "Development"])
        other = next(g for g in parsed.groups if g.title == "Other changes")
        dev = next(g for g in parsed.groups if g.title == "Development")
        self.assertEqual(other.count, 10)
        self.assertIsNone(dev.count)
        rendered = changelog.render_groups(parsed.groups)
        self.assertIn("<summary>Other changes (10)</summary>", rendered)
        self.assertIn("<summary>Development</summary>", rendered)
        self.assertIn("Also 51 documentation and test changes:", rendered)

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

        with patch.object(changelog, "whats_new_version", return_value="26.1201"):
            matching = changelog.build([stable("v26.1201.7501", "2026-12-01T06:23:01Z")])
            self.assertIn(f'href="{changelog.WHATS_NEW_URL}">What’s new in 26.1201 →</a>', matching)

            newer = changelog.build([stable("v26.1215.9000", "2026-12-15T06:23:01Z")])
            self.assertNotIn("whats-new.html", newer)

            nightly_only = changelog.build([release("v26.1201.7501-nightly", "2026-12-01T06:23:01Z")])
            self.assertNotIn("whats-new.html", nightly_only)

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
        self.assertIn('href="https://github.com/patrick-hudson/put.gd-desktop/issues/1"', rendered)

    def test_untrusted_compare_url_is_ignored(self):
        rel = stable(
            "v26.1201.7501",
            "2026-12-01T06:23:01Z",
            body="## What's changed\n\n- Ok.\n\n## Downloads and sources\n\nFull comparison: https://evil.example/compare/v26.1124.6926...v26.1201.7501",
        )
        self.assertIsNone(changelog.compare_base(rel))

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


if __name__ == "__main__":
    unittest.main()
