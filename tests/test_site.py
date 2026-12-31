"""Offline checks for the project index. Run with python -m unittest discover -s tests."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
from xml.etree import ElementTree
import re
import unittest

SITE = Path(__file__).resolve().parents[1] / "site"
ROOT = "https://dev-yoshitani.github.io/"
PROJECTS = ["leo-flight", "gemini-video-analyzer", "agent-core"]


class Elements(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
        self.feed((SITE / "index.html").read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

    def get(self, name):
        return [attrs for tag, attrs in self.tags if tag == name]


class ProjectPage(unittest.TestCase):
    def setUp(self):
        self.page = Elements()

    def test_all_three_projects_are_direct_links(self):
        links = [a["href"] for a in self.page.get("a") if a.get("class") in {"project", "cta play"}]
        self.assertEqual(links, [ROOT + project + "/" for project in PROJECTS])

    def test_leo_introduction_follows_language_choice(self):
        links = [a["href"] for a in self.page.get("a") if "data-localized" in a]
        self.assertIn(ROOT + "leo-flight/about/", links)
        self.assertNotIn(ROOT + "leo-flight/", links)

    def test_language_links(self):
        choices = {a["hreflang"]: a["href"] for a in self.page.get("a") if "hreflang" in a}
        self.assertEqual(choices, {"ja": "?lang=ja", "en": "?lang=en"})

    def test_assets_are_local_and_present(self):
        assets = [a["src"] for _, a in self.page.tags if "src" in a]
        assets += [a["href"] for a in self.page.get("link") if a["rel"] != "canonical"]
        assets += re.findall(r'url\("([^"]+)"\)', (SITE / "style.css").read_text(encoding="utf-8"))
        for name in assets:
            with self.subTest(asset=name):
                self.assertFalse(urlparse(name).scheme)
                path = (SITE / name).resolve()
                self.assertTrue(path.is_relative_to(SITE) and path.is_file())
                if name.endswith(".svg"):
                    self.assertEqual(ElementTree.parse(path).getroot().tag, "{http://www.w3.org/2000/svg}svg")
        self.assertTrue((SITE / "fonts" / "OFL.txt").is_file())

    def test_share_card(self):
        meta = {m["property"]: m["content"] for m in self.page.get("meta") if "property" in m}
        self.assertEqual(meta["og:url"], ROOT)
        self.assertEqual(meta["og:image"], ROOT + "preview.png")
        png = (SITE / "preview.png").read_bytes()
        self.assertEqual(png[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(int.from_bytes(png[16:20], "big"), 1200)
        self.assertEqual(int.from_bytes(png[20:24], "big"), 630)
