"""Follow the homepage project links and check the two versions of each paper."""

import unittest
from urllib.parse import unquote, urlsplit

from browser_test_case import BrowserTestCase


class ProjectTests(BrowserTestCase):
    def test_lucid_background(self):
        page = self.page(java_script_enabled=False)
        page.goto(self.root + "projects.html#lucid")
        lucid = page.locator("#lucid")
        self.assertTrue(lucid.locator('a[href="https://doi.org/10.1051/0004-6361/202452246"]').is_visible())
        lucid.get_by_role("link", name="COCO simulations").click()
        self.assertEqual(urlsplit(page.url).path, "/research.html")
        self.assertTrue(page.locator("#copernicus-complexio:target").is_visible())
        self.assertTrue(page.locator('a[href="https://doi.org/10.1093/mnras/stw2686"]').is_visible())

    def test_homepage_project_links(self):
        for width in (390, 1366):
            with self.subTest(width=width):
                page = self.page(viewport={"width": width, "height": 844}, reduced_motion="reduce")
                for name in ("LUCID", "VErTIGO", "LUSTRE", "COLAB"):
                    page.goto(self.root)
                    page.locator("main").get_by_role("link", name=name, exact=True).click()
                    self.assertEqual(urlsplit(page.url).path, "/projects.html")
                    heading = page.locator("section.award:target h3")
                    self.assertTrue(heading.inner_text().startswith(name))
                    self.assertGreaterEqual(heading.bounding_box()["y"],
                                            page.locator("#quarto-header").bounding_box()["height"])
                    self.assertLess(heading.bounding_box()["y"], page.viewport_size["height"])
                for name in ("GalaxyDance", "LUSTRE"):
                    page.locator("#lucid").get_by_role("link", name=name, exact=True).click()
                    self.assertEqual(unquote(urlsplit(page.url).fragment),
                                     page.locator("section.award:target").get_attribute("id"))
                    self.assertTrue(page.locator("section.award:target h3").inner_text().startswith(name))

    def test_paper_and_figure_pairs(self):
        page = self.page(java_script_enabled=False)
        page.goto(self.root + "projects.html")
        figures = {
            "10.1093/mnras/stad3347": "2304.14387v2#page=9",
            "10.1103/PhysRevD.109.123528": "2312.00472v2#page=7",
            "10.1103/PhysRevD.107.043533": "2209.14386v2#page=9",
            "10.1103/PhysRevD.97.103519": "1802.03391v1#page=11",
            "10.1103/PhysRevLett.112.221102": "1401.0706v3#page=2",
        }
        for doi, pdf in figures.items():
            with self.subTest(doi=doi):
                source = page.locator(f'a[href="https://doi.org/{doi}"]')
                award = page.locator("#completed-projects section.award").filter(has=source)
                self.assertTrue(source.is_visible())
                self.assertTrue(award.locator(f'a[href="https://arxiv.org/pdf/{pdf}"]').is_visible())
