"""Runs the season tests in Node under several time zones, and checks the site's seasonal wiring."""
import importlib.util
import os
import pathlib
import re
import subprocess
import unittest
import xml.etree.ElementTree as ET

HERE = pathlib.Path(__file__).resolve().parent
PUBLIC = HERE.parent / "public"
ZONES = ["UTC", "America/New_York", "America/Los_Angeles", "America/Havana", "Asia/Kolkata",
         "Pacific/Apia", "Pacific/Kiritimati"]
ARTWORK = ["logo-november", "logo-december", "favicon-november", "favicon-december", "art-november", "art-december"]

spec = importlib.util.spec_from_file_location("render", HERE / "render.py")
render = importlib.util.module_from_spec(spec)
spec.loader.exec_module(render)


class Season(unittest.TestCase):
    def test_behaviour_in_every_zone(self):
        for zone in ZONES:
            with self.subTest(zone=zone):
                run = subprocess.run(["node", "--test", str(HERE / "season.test.js")], capture_output=True, text=True,
                                     env={**os.environ, "TZ": zone})
                self.assertEqual(run.returncode, 0, run.stdout + run.stderr)

    def test_every_page_loads_it_after_the_styles_and_before_the_body(self):
        for name in [PUBLIC / page for page in render.PAGES] + [HERE / "changelog.html"]:
            with self.subTest(page=name.name):
                text = name.read_text()
                script = text.index('<script src="/_site/season.js"></script>')
                self.assertLess(text.index('href="/_site/site.css"'), script)
                self.assertLess(script, text.index("<body"))

    def test_artwork_is_referenced_only_through_the_stamped_stylesheet(self):
        css = (PUBLIC / "_site/site.css").read_text()
        refs = render.references(css, css=True)
        for name in ARTWORK:
            if name.startswith(("logo", "favicon", "art")):
                self.assertIn(f"/_site/{name}.svg", refs)
        for ref in refs:
            self.assertTrue((PUBLIC / ref.lstrip("/")).exists(), ref)
        self.assertNotIn("/_site/", (PUBLIC / "_site/season.js").read_text())
        self.assertIn('url("/_site/logo-november.svg?v=abc")', render.stamp(css, "abc"))
        self.assertEqual(render.missing(), [])

    def test_artwork_keeps_the_folded_p_and_parses(self):
        logo = ET.parse(PUBLIC / "_site/logo.svg")
        mark = [(el.get("d"), el.get("fill")) for el in logo.findall(".//{*}path") if el.get("class") != "tiny"]
        self.assertEqual(len(mark), 3)
        tiny = logo.find(".//{*}path[@class='tiny']")
        self.assertIsNotNone(tiny)
        self.assertNotIn(tiny.get("d"), [d for d, _ in mark])
        for name in ARTWORK:
            with self.subTest(artwork=name):
                text = (PUBLIC / f"_site/{name}.svg").read_text()
                root = ET.fromstring(text)
                group = root.find("./{*}g[@class='folded-p']") if name.startswith("art-") else root
                self.assertIsNotNone(group, "the mark stays outside the animated groups")
                paths = [(el.get("d"), el.get("fill")) for el in group.findall(".//{*}path")]
                for path in mark:
                    self.assertEqual(paths.count(path), 1)
                if name.startswith("favicon-"):
                    self.assertIn((tiny.get("d"), tiny.get("fill")), paths)
                self.assertNotRegex(text, r'(?:href|src)="|url\("?http')

    def test_no_hard_coded_year_or_outbound_request(self):
        source = (PUBLIC / "_site/season.js").read_text()
        self.assertNotRegex(source, r"\b20\d\d\b")
        self.assertNotRegex(source, r"https?:|XMLHttpRequest|sendBeacon")
        self.assertIn('mode: "same-origin"', source)

    def test_seasonal_css_leaves_tokens_alone_until_a_season_is_set(self):
        css = (PUBLIC / "_site/site.css").read_text()
        section = css[css.index("/* Seasons:"):]
        for block in re.findall(r"^(?!\s)([^{}@\n/][^{}\n]*)\{[^}]*--(?:accent|link|selected)\b", section, re.M):
            self.assertIn("data-season", block)


if __name__ == "__main__":
    unittest.main()
