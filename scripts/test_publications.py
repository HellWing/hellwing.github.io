"""Optional Chromium checks for the rendered bibliography and Research routes."""

import unittest

from browser_test_case import BrowserTestCase
from validate_site import EXPECTED_BIBLIOGRAPHY_ENTRIES


class PublicationTests(BrowserTestCase):
    def bibliography(self, **options):
        page = self.page(**options)
        page.goto(self.root + "publications.html#bibliography")
        return page

    def test_search_and_clear(self):
        page = self.bibliography()
        query = page.locator("#paper-query")
        rows = page.locator("#refs .csl-entry:visible")
        query.fill("hellwing")
        self.assertEqual(rows.count(), EXPECTED_BIBLIOGRAPHY_ENTRIES)
        query.fill("Drozda 2025")
        page.locator("#paper-type").select_option("Article")
        self.assertEqual(rows.count(), 2)
        for doi in ("10.1103/71cc-223l", "10.1103/4sxk-z8z4"):
            self.assertTrue(rows.locator(f'a[href="https://doi.org/{doi}"]').is_visible())
        query.fill("10.1103/b7hg-cpmf")
        self.assertEqual(rows.count(), 1)
        self.assertTrue(rows.locator('a[href$="/2604.26072"]').is_visible())
        query.fill("no-such-title")
        self.assertIn("No matches", page.locator("#paper-count").inner_text())
        page.locator("#paper-reset").click()
        self.assertTrue(query.evaluate("el => el === document.activeElement"))
        self.assertEqual(rows.count(), EXPECTED_BIBLIOGRAPHY_ENTRIES)

    def test_type_and_legacy_link(self):
        page = self.bibliography()
        for kind, link in (("Data", "10.26093/cds/vizier/bc-nt/lchg"), ("Software", "2201.011")):
            page.locator("#paper-type").select_option(kind)
            self.assertTrue(page.locator(f'#refs a[href$="{link}"]').is_visible())
        page.evaluate("location.hash = 'ref-2014arXiv1412.8738H'")
        row = page.locator('[id="ref-2016IAUS..308..322H"]')
        row.wait_for(state="visible")
        self.assertTrue(row.locator('a[href$="1412.8738"]').is_visible())
        self.assertEqual(page.locator("#paper-type").input_value(), "")

    def test_mobile_routes(self):
        page = self.bibliography(viewport={"width": 320, "height": 720}, reduced_motion="reduce")
        for heading in ("galaxy-velocities-as-tests-of-gravity", "copernicus-complexio",
                        "caught-in-the-cosmic-web"):
            self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
            page.locator(f'.papers-guide a[href$="#{heading}"]').click()
            self.assertEqual(page.url, self.root + "research.html#" + heading)
            box = page.locator(f"#{heading} h3").bounding_box()
            self.assertGreaterEqual(box["y"], page.locator("#quarto-header").bounding_box()["height"])
            self.assertLessEqual(box["y"] + box["height"], page.viewport_size["height"])
            page.locator(f'#{heading} a[href*="publications.html#ref-"]').click()
            self.assertTrue(page.locator("#refs .csl-entry:target").is_visible())

    def test_static_bibliography(self):
        page = self.bibliography(java_script_enabled=False)
        self.assertFalse(page.locator(".paper-tools").is_visible())
        self.assertEqual(page.locator("#refs .csl-entry:visible").count(),
                         EXPECTED_BIBLIOGRAPHY_ENTRIES)
        self.assertTrue(page.locator('#refs a[href$="10.1103/b7hg-cpmf"]').is_visible())


if __name__ == "__main__":
    unittest.main()
