"""The user guide build: the shared chrome, root-absolute links, and (when Zensical is installed)
a real build whose pages, pictures and links all resolve."""
import importlib.util
import os
import pathlib
import re
import subprocess
import tempfile
import tomllib
import unittest

import render
import userguide as guide

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "guide/docs"
HAS_ZENSICAL = importlib.util.find_spec("zensical") is not None

HOME = '''<header class="top">
  <div class="wrap top-row">
    <a class="brand" href="/">put.gd</a>
    <nav aria-label="Primary">
      <a href="#install">Install</a>
      <a href="https://app.put.gd/changelog">Changelog</a>
      <a href="https://app.put.gd/userguide">User guide</a>
    </nav>
  </div>
</header>
<main></main>
<footer class="foot"><p><!--r:version-->put.gd<!--/r:version--></p></footer>'''


def nav_pages(nav) -> list[str]:
    out = []
    for item in nav:
        for value in item.values():
            out += nav_pages(value) if isinstance(value, list) else [value]
    return out


class Chrome(unittest.TestCase):
    def test_header_marks_the_guide_current_and_adds_search_and_menu(self):
        header, footer = guide.chrome(HOME, "nightly", {"version": "put.gd 1.2 nightly"})
        self.assertIn('<a href="https://app.put.gd/userguide" aria-current="page">User guide</a>', header)
        self.assertIn('href="https://app.put.gd/#install"', header)
        self.assertIn('for="__search"', header)
        self.assertIn('{% include "partials/search.html" %}', header)
        self.assertIn('for="__drawer"', header)
        self.assertIn('data-md-component="header"', header)
        self.assertIn("put.gd 1.2 nightly", footer)

    def test_homepage_without_the_link_is_refused(self):
        with self.assertRaises(ValueError):
            guide.chrome(HOME.replace(guide.GUIDE_LINK, ""), None, {})


class Links(unittest.TestCase):
    def test_relative_urls_become_root_absolute(self):
        html = ('<a href="capture.html">x</a> <a href="./edit.html#tools">y</a> <a href="#top">z</a> '
                '<link href="assets/a.css"> <script src="./assets/b.js"></script> '
                '<img src="img/a.webp" srcset="img/a.webp 1x, ./img/a@2x.webp 2x"> '
                '<a href="https://app.put.gd/">home</a> <img src="/_site/logo.svg"> '
                '<script>{"base":".","features":[],"search":"./assets/javascripts/workers/search.1.min.js"}</script>')
        out = guide.absolute(html, "/userguide/capture.html")
        self.assertIn('href="/userguide/capture.html"', out)
        self.assertIn('href="/userguide/edit.html#tools"', out)
        self.assertIn('href="#top"', out)
        self.assertIn('href="/userguide/assets/a.css"', out)
        self.assertIn('src="/userguide/assets/b.js"', out)
        self.assertIn('srcset="/userguide/img/a.webp 1x, /userguide/img/a@2x.webp 2x"', out)
        self.assertIn('href="https://app.put.gd/"', out)
        self.assertIn('src="/_site/logo.svg"', out)
        self.assertIn('"base":"/userguide/"', out)
        self.assertIn('"search":"/userguide/assets/javascripts/workers/search.1.min.js"', out)

    def test_base_from_a_nested_page(self):
        self.assertIn('"base":"/userguide/"', guide.absolute('{"base":".."}', "/userguide/sub/page.html"))


class Source(unittest.TestCase):
    """Checks on the Markdown that need no build."""

    def setUp(self):
        self.config = tomllib.loads((ROOT / "guide/zensical.toml").read_text())
        self.pages = nav_pages(self.config["project"]["nav"])

    def test_every_nav_page_exists_and_every_page_is_in_the_nav(self):
        for page in self.pages:
            self.assertTrue((DOCS / page).is_file(), f"nav page missing: {page}")
        for path in DOCS.glob("*.md"):
            self.assertIn(path.name, self.pages, f"page not in nav: {path.name}")

    def test_nightly_list_matches_the_pages_notes(self):
        # A page is nightly-only when its introduction, before the first ## heading, carries the
        # "In nightly builds for now" note. The sidebar marks exactly those pages from extra.nightly.
        note = '!!! note "In nightly builds for now"'
        noted = {p.name for p in DOCS.glob("*.md") if note in p.read_text().split("\n## ")[0]}
        listed = set(self.config["project"]["extra"]["nightly"])
        self.assertEqual(listed, noted, "extra.nightly in guide/zensical.toml disagrees with the pages' notes")

    def test_links_and_pictures_resolve(self):
        link = re.compile(r"\]\(([^)\s]+)\)")
        attr = re.compile(r'(?:src|srcset)="([^"]+)"')
        for path in DOCS.glob("*.md"):
            text = path.read_text()
            for target in link.findall(text):
                target = target.split("#")[0]
                if not target or "://" in target or target.startswith("/"):
                    continue
                self.assertTrue((DOCS / target).is_file(), f"{path.name}: broken link {target}")
            for value in attr.findall(text):
                for part in value.split(","):
                    url = part.strip().split(" ")[0]
                    if url.startswith("/_site/"):
                        self.assertTrue((ROOT / "public" / url.lstrip("/")).is_file(), f"{path.name}: missing {url}")
                    elif not url.startswith(("http", "/")):
                        self.assertTrue((DOCS / url).is_file(), f"{path.name}: missing {url}")

    def test_each_page_has_one_title_and_a_picture(self):
        for page in self.pages:
            text = (DOCS / page).read_text()
            self.assertEqual(len(re.findall(r"^# ", text, re.M)), 1, f"{page}: needs exactly one # title")
            self.assertTrue(re.search(r'<picture class="shot"|!\[[^\]]*\]\(img/', text), f"{page}: has no picture")

    def test_pictures_match_the_manifest(self):
        import guide_pictures
        import json
        known = guide_pictures.sizes(json.loads(guide_pictures.MANIFEST.read_text()))
        for path in guide_pictures.PAGES:
            text = path.read_text()
            self.assertEqual(guide_pictures.rewrite(text, known, path.name), text,
                             f"{path.name}: pictures out of date; run tools/guide_pictures.py")

    def test_codename_absent(self):
        word = os.environ.get("PUTGD_FORBIDDEN_WORD") or "".join(["gra", "ph", "ite"])
        lightbox_assets = [ROOT / "public/_site/guide-lightbox.css", ROOT / "public/_site/guide-lightbox.js"]
        for path in list(DOCS.rglob("*")) + list((ROOT / "guide").glob("*")) + lightbox_assets:
            if path.is_file() and path.suffix in (".md", ".toml", ".css", ".html", ".js"):
                self.assertNotIn(word, path.read_text().lower(), f"{path}: names the codename")

    def test_lightbox_assets_are_self_hosted_and_valid(self):
        css_path = ROOT / "public/_site/guide-lightbox.css"
        js_path = ROOT / "public/_site/guide-lightbox.js"
        self.assertTrue(css_path.is_file())
        self.assertTrue(js_path.is_file())

        css = css_path.read_text()
        js = js_path.read_text()
        # Zero external CDNs or outbound requests in the lightbox CSS/JS.
        self.assertNotRegex(css, r'url\(["\']?https?://|@import\b')
        self.assertNotRegex(js, r"https://|fetch\s*\(|XMLHttpRequest|sendBeacon")
        # Uses shared design tokens and respects prefers-reduced-motion.
        self.assertIn("var(--well)", css)
        self.assertIn("var(--surface)", css)
        self.assertIn("var(--accent)", css)
        self.assertIn("prefers-reduced-motion", css)
        # Supports Zensical's instant navigation hook and progressive enhancement.
        self.assertIn("document$", js)
        self.assertIn("prefers-color-scheme", js)
        self.assertIn("showModal", js)

        run = subprocess.run(["node", "--check", str(js_path)], capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)

        behavior = subprocess.run(["node", "--test", str(ROOT / "tools/guide_lightbox.test.js")],
                                  capture_output=True, text=True)
        self.assertEqual(behavior.returncode, 0, behavior.stdout + behavior.stderr)


@unittest.skipUnless(HAS_ZENSICAL, "zensical is not installed")
class Build(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.out = pathlib.Path(cls.tmp.name) / "userguide"
        shots = ROOT / "public/_site/shots/shots.json"
        import json
        cls.pages = guide.build(cls.out, None, json.loads(shots.read_text()) if shots.exists() else None)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_pages_are_flat_and_share_the_chrome(self):
        names = {p.relative_to(self.out).as_posix() for p in self.pages}
        self.assertIn("index.html", names)
        self.assertIn("capture.html", names)
        self.assertNotIn("404.html", names)
        html = (self.out / "capture.html").read_text()
        self.assertIn('<header class="top" data-md-component="header">', html)
        self.assertIn('<footer class="foot">', html)
        self.assertIn('<a href="https://app.put.gd/privacy">Privacy Policy</a>', html)
        self.assertIn('<a href="https://app.put.gd/terms">Terms of Service</a>', html)
        self.assertIn('href="/_site/tokens.css"', html)
        self.assertIn('href="/_site/guide-lightbox.css"', html)
        self.assertIn('<script src="/_site/guide-lightbox.js" defer></script>', html)
        self.assertLess(html.index('href="/userguide/stylesheets/guide.css"'),
                        html.index('href="/_site/guide-lightbox.css"'))
        self.assertLess(html.index('/userguide/assets/javascripts/bundle.'),
                        html.index('<script src="/_site/guide-lightbox.js" defer></script>'))
        self.assertNotIn("fonts.googleapis.com", html)
        self.assertNotRegex(html, r'<(?:script|img)\b[^>]*\bsrc="https?://')
        self.assertNotRegex(html, r'<link\b[^>]*rel="(?:stylesheet|preload)"[^>]*href="https?://')
        self.assertIn('"base":"/userguide/"', html)
        self.assertIn('"search":"/userguide/assets/javascripts/workers/search.', html)
        self.assertTrue((self.out / "search.json").is_file())

    def test_only_the_site_favicon_is_declared(self):
        for path in self.pages:
            with self.subTest(page=path.name):
                icons = re.findall(r'<link\b[^>]*\brel="icon"[^>]*>', path.read_text())
                self.assertEqual(len(icons), 1)
                self.assertIn('href="/_site/logo.svg"', icons[0])

    def test_lightbox_and_site_assets_exist_and_stamp_cleanly(self):
        settings = (self.out / "settings.html").read_text()
        refs = render.references(settings, css=False)
        self.assertIn("/_site/guide-lightbox.css", refs)
        self.assertIn("/_site/guide-lightbox.js", refs)
        self.assertIn("/_site/shots/general-dark@2x.avif", refs)
        self.assertIn("/_site/shots/general-light@2x.avif", refs)
        for ref in refs:
            self.assertTrue((ROOT / "public" / ref.lstrip("/")).is_file(), f"missing {ref}")

        stamped = render.stamp(settings, "abc123")
        self.assertIn('href="/_site/guide-lightbox.css?v=abc123"', stamped)
        self.assertIn('<script src="/_site/guide-lightbox.js?v=abc123" defer></script>', stamped)
        self.assertIn("/_site/shots/general-dark@2x.avif?v=abc123 2736w", stamped)
        self.assertEqual(render.stamp(stamped, "abc123"), stamped)

    def test_sidebar_is_open_groups_with_nightly_notes(self):
        html = (self.out / "capture.html").read_text()
        nav = html[html.index('class="md-nav md-nav--primary"'):html.index("md-sidebar--secondary")]
        groups = re.findall(r'class="guide-group__title"[^>]*>([^<]+)<', nav)
        self.assertEqual(groups, ["Get started", "Capture and record", "Edit and share", "Destinations", "Reference"])
        captions = re.findall(r'class="guide-caption__title"[^>]*>([^<]+)<', nav)
        self.assertEqual(captions, ["Object storage", "Cloud drives", "File servers", "Public hosts"])
        self.assertNotIn("md-nav__toggle", nav)  # nothing collapses or drills down
        nightly = tomllib.loads((ROOT / "guide/zensical.toml").read_text())["project"]["extra"]["nightly"]
        self.assertEqual(nav.count('class="guide-nightly"'), len(nightly))
        for page in nightly:
            href = page.removesuffix(".md") + ".html"
            link = re.search(rf'href="/userguide/{re.escape(href)}"[^>]*>(.*?)</a>', nav, re.S)
            self.assertIn("guide-nightly", link[1])
        self.assertRegex(nav, r'href="/userguide/capture.html" class="md-nav__link md-nav__link--active" aria-current="page"')

    def test_no_relative_urls_remain(self):
        for path in self.pages:
            for name, value in guide.URL_ATTR.findall(path.read_text()):
                for part in value.split(","):
                    url = part.strip().split(" ")[0]
                    self.assertTrue(url == "" or url.startswith(("/", "#", "http", "data:", "mailto:")),
                                    f"{path.name}: relative {name} {url}")

    def test_every_referenced_guide_file_exists(self):
        for path in self.pages:
            for _, value in guide.URL_ATTR.findall(path.read_text()):
                for part in value.split(","):
                    url = part.strip().split(" ")[0].split("#")[0].split("?")[0]
                    if url.startswith("/userguide/"):
                        self.assertTrue((self.out / url[len("/userguide/"):]).is_file(), f"{path.name}: missing {url}")


if __name__ == "__main__":
    unittest.main()
