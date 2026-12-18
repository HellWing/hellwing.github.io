"""Simulated visitor routes in Chromium. External links are checked separately."""

import unittest
from urllib.parse import urljoin

from browser_test_case import BrowserTestCase
from validate_site import REQUIRED_PAGES


class VisitorTests(BrowserTestCase):
    def home(self, width):
        return self.page(viewport={"width": width, "height": 844}, reduced_motion="reduce")

    def navigate(self, page, destination):
        menu = page.locator("#navbarCollapse")
        toggle = page.locator(".navbar-toggler")
        if toggle.is_visible() and not menu.is_visible():
            toggle.click()
        link = menu.locator(f'a[href$="/{destination}"]')
        if not link.is_visible():
            menu.locator("a.dropdown-toggle").click()
        link.click()
        self.assertEqual(page.url, self.root + destination)

    def visit(self, page, destination):
        page.locator(f'main a[href$="{destination}"]').first.click()
        self.assertEqual(page.url, urljoin(self.root, destination))

    def test_portrait_and_zoom(self):
        for width in (320, 390, 480, 768, 992, 1024, 1200, 1366):
            with self.subTest(width=width):
                page = self.home(width)
                for name in (".navbar-brand-container", ".navbar-brand", ".navbar-title"):
                    self.assertTrue(page.locator(name).evaluate(
                        "el => el.scrollWidth <= el.clientWidth && el.scrollHeight <= el.clientHeight"
                    ), name)
                portrait = page.locator(".home-hero .home-portrait")
                portrait.evaluate("img => img.decode()")
                self.assertEqual(portrait.evaluate("img => img.naturalWidth"), 488)
                self.assertTrue(portrait.get_attribute("alt").strip())
                box = portrait.bounding_box()
                title = page.locator(".home-hero h1").bounding_box()
                self.assertLessEqual(title["x"] + title["width"], box["x"])
                self.assertLessEqual(box["x"] + box["width"], width)
                self.assertLessEqual(box["y"] + box["height"], page.viewport_size["height"])
                self.assertAlmostEqual(box["height"], box["width"] * 529 / 488, delta=1)
                self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                self.visit(page, "research.html#copernicus-complexio")
                page.locator(".coco-method summary").click()
                diagram = page.locator("#coco-resolution img")
                diagram.scroll_into_view_if_needed()
                diagram.evaluate("img => img.decode()")
                self.assertTrue(diagram.is_visible())
                self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                self.assertTrue(page.locator('#coco-resolution a[href$="/COCO/"]').is_visible())

    def test_coco_comparison_without_scripts(self):
        for width in (320, 390, 1366):
            with self.subTest(width=width):
                page = self.browser.new_page(
                    viewport={"width": width, "height": 844}, java_script_enabled=False
                )
                self.addCleanup(page.close)
                page.goto(self.root + "research.html#copernicus-complexio")
                figure = page.locator("#coco-maps")
                panels = figure.locator("img:visible")
                self.assertEqual(panels.count(), 2)
                for image in panels.all():
                    image.scroll_into_view_if_needed()
                    image.evaluate("el => el.decode()")
                    self.assertEqual(image.evaluate("el => [el.naturalWidth, el.naturalHeight]"), [1080, 1080])
                    self.assertTrue(image.get_attribute("alt").strip())
                figure.get_by_label("Cold", exact=True).check()
                self.assertEqual(panels.count(), 1)
                self.assertTrue(figure.locator(".coco-cold").is_visible())
                cold = panels.bounding_box()
                page.keyboard.press("ArrowRight")
                self.assertTrue(figure.locator(".coco-warm").is_visible())
                self.assertEqual(panels.bounding_box(), cold)
                figure.get_by_label("Both", exact=True).check()
                self.assertEqual(panels.count(), 2)
                self.assertTrue(figure.locator('a[href$="licenses/by/4.0/"]').is_visible())
                page.wait_for_load_state("networkidle")
                self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))

    def test_evaluator(self):
        for width in (1366, 390):
            with self.subTest(width=width):
                page = self.home(width)
                self.assertIn("Professor of Astronomy", page.locator(".home-hero").inner_text())
                self.navigate(page, "about.html")
                self.assertIn("Computational Cosmology Group", page.locator("main").inner_text())
                self.assertTrue(page.locator('main a[href$="PhysRevLett.112.221102"]').is_visible())
                self.visit(page, "cv.html")
                with page.expect_download() as download:
                    page.locator("main a[download]").click()
                self.assertEqual(download.value.suggested_filename, "W_Hellwing_CV.pdf")
                self.assertTrue(download.value.path().read_bytes().startswith(b"%PDF"))
                self.visit(page, "projects.html#lucid")
                self.assertIn("Principal investigator", page.locator("#lucid").inner_text())

    def test_result_to_funding(self):
        for width in (1366, 390):
            with self.subTest(width=width):
                page = self.home(width)
                self.visit(page, "#research")
                self.visit(page, "research.html#novel-statistics")
                paper = 'a[href$="PhysRevLett.112.221102"]'
                self.assertTrue(page.locator("#novel-statistics " + paper).is_visible())
                self.visit(page, "publications.html#ref-2014PhRvL.112v1102H")
                self.assertTrue(page.locator("#refs .csl-entry:target " + paper).is_visible())
                self.navigate(page, "projects.html")
                sonata = page.locator("#cosmic-web-as-a-probe-of-dark-energy-and-dark-matter")
                self.assertTrue(sonata.locator(paper).is_visible())
                self.assertTrue(sonata.locator('a[href$="projekt_id=146893"]').is_visible())
                self.assertTrue(page.locator('#lucid a[href$="#page=4"]').is_visible())

    def test_stacked_link_targets(self):
        for width in (320, 390, 1366):
            with self.subTest(width=width):
                page = self.home(width)
                self.navigate(page, "cv.html")
                targets = page.locator(".nav-footer-right a:visible")
                self.assertGreater(targets.count(), 0)
                if width < 500:
                    extra = page.locator('.cv-intro p:has(a[href*="orcid.org"]) a')
                else:
                    extra = page.locator("#TOC .toc-action:visible")
                self.assertGreater(extra.count(), 0)
                for link in targets.all() + extra.all():
                    box = link.bounding_box()
                    self.assertGreaterEqual(min(box["width"], box["height"]), 24, link.inner_text())

    def test_student(self):
        for width in (1366, 390):
            with self.subTest(width=width):
                page = self.home(width)
                self.navigate(page, "supervision.html")
                self.visit(page, "teaching.html")
                self.assertGreaterEqual(page.locator('#assignments-and-materials a[href$=".pdf"]').count(), 2)
                self.visit(page, "supervision.html#msc-projects")
                self.assertTrue(page.locator('#msc-projects a[href$="example.ipynb"]').is_visible())
                self.assertTrue(page.locator('#phd-supervision a[href*="feven-markos-hunde"]').is_visible())
                self.visit(page, "contact.html")
                self.assertTrue(page.locator('main a[href^="mailto:"]').is_visible())

    def test_collaborator(self):
        for width in (1366, 390):
            with self.subTest(width=width):
                page = self.home(width)
                self.visit(page, "research.html#cosmic-web")
                self.visit(page, "software.html#cows")
                cows = page.locator("#cows")
                for text in ("Simon Pfeifer", "BSD 3-Clause"):
                    self.assertIn(text, cows.inner_text())
                for target in ("stac1382", "example.ipynb"):
                    self.assertTrue(cows.locator(f'a[href$="{target}"]').is_visible())
                self.navigate(page, "research.html")
                self.visit(page, "data.html#coco-color")
                self.visit(page, "contact.html")

    def test_press_and_seminars(self):
        for width in (1366, 390):
            with self.subTest(width=width):
                page = self.home(width)
                self.navigate(page, "contact.html")
                self.assertTrue(page.locator(".contact-email").is_visible())
                self.visit(page, "outreach.html#watch-and-listen")
                self.assertTrue(page.locator('#watch-and-listen a[href*="youtube.com"]').is_visible())
                self.visit(page, "contact.html")
                self.assertTrue(page.locator("main a[href^='mailto:']").is_visible())

    def test_narrow_layout_and_archive(self):
        page = self.home(320)
        for path in REQUIRED_PAGES:
            with self.subTest(path=path):
                page.goto(self.root + path)
                self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                self.assertTrue(page.locator(".navbar-title").evaluate(
                    "el => el.scrollWidth <= el.clientWidth && el.scrollHeight <= el.clientHeight"))
                self.assertTrue(page.locator('footer a[href$="/news.html"]').is_visible())
                self.assertFalse(page.locator('#navbarCollapse a[href$="/news.html"]').count())
        page.locator('footer a[href$="/news.html"]').click()
        self.visit(page, "posts/2025-09-26-site-refresh.html")
        self.visit(page, "publications.html")

    def test_site_search(self):
        page = self.home(390)
        page.locator("#quarto-search button").first.click()
        query = page.locator(".aa-Input:visible").first
        for term, path in (
            ("Wojciech A. Hellwing", "index.html"), ("Wojciech Hellwing", "contact.html"),
            ("Wojciech Hellwing CFT PAN", "contact.html"), ("press", "contact.html"),
            ("COCO", "data.html"), ("Teaching", "teaching.html"),
        ):
            with self.subTest(term=term):
                query.fill(term)
                page.wait_for_function(
                    """([path, term]) => [...document.querySelectorAll('.aa-Panel a')].some(a =>
                        a.pathname.endsWith('/' + path) && new URL(a.href).searchParams.get('q') === term)""",
                    arg=[path, term], timeout=4000,
                )
        page.locator('.aa-Panel a[href*="teaching.html?q="]').first.click()
        self.assertIn("teaching.html", page.url)


if __name__ == "__main__":
    unittest.main()
