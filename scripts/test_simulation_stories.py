"""Research figures, fitted parameters and film links. No third-party requests."""

import unittest
from browser_test_case import BrowserTestCase


class SimulationStories(BrowserTestCase):
    def research(self, width, scripts=True):
        page = self.browser.new_page(viewport={"width": width, "height": 844},
                                     java_script_enabled=scripts)
        self.addCleanup(page.close)
        page.set_default_timeout(4500)
        page.goto(self.root + "research.html")
        return page

    def test_fits_by_mass_and_environment(self):
        for width in (320, 390, 768, 1366):
            with self.subTest(width=width):
                page = self.research(width)
                page.locator('.simulation-jumps a[href$="#halo-environment"]').click()
                plot = page.locator("#halo-environment")
                mass = plot.locator('input[type="range"]')
                self.assertTrue(mass.is_visible())
                for view, unit, expected in (
                    ("concentration", "200", [("13.63", "11.75"), ("15.40", "12.65"), ("9.97", "9.72")]),
                    ("formation", "FoF", [("2.68", "1.70"), ("3.25", "1.85"), ("1.54", "1.37")]),
                ):
                    mass.fill("28")
                    plot.locator(f'input[value="{view}"]').evaluate("el => el.click()")
                    self.assertEqual(plot.locator(".halo-mass sub").first.inner_text(), unit)
                    self.assertEqual(plot.locator("polyline").count(), 2)
                    for key, values in zip((None, "Home", "End"), expected):
                        if key:
                            mass.press(key)
                        self.assertEqual(plot.locator('.halo-key b').all_inner_texts(), list(values))
                        self.assertIn("solar masses", mass.get_attribute("aria-valuetext"))
                    self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                page.close()

    def test_readable_without_script(self):
        page = self.research(390, False)
        text = page.locator(".halo-summary").inner_text()
        for value in ("13.63", "11.75", "2.68", "1.70"):
            self.assertIn(value, text)
        self.assertFalse(page.locator(".halo-controls").is_visible())
        films = page.locator("#simulation-films")
        self.assertEqual(films.locator('a[href$=".mp4"]').count(), 2)
        self.assertEqual(films.locator('a[href*="youtube.com/watch"]').count(), 1)
        self.assertEqual(page.locator("iframe, video").count(), 0)

    def test_map_navigation(self):
        for width in (320, 390, 801, 1366):
            page = self.research(width)
            links = page.locator(".atlas-views a")
            self.assertEqual(links.count(), 5)
            links.first.focus()
            for index in (1, 2, 3, 4, 0):
                page.keyboard.press("ArrowRight")
                active = links.nth(index)
                page.wait_for_function(
                    'i => document.querySelectorAll(".atlas-views a")[i].hasAttribute("aria-current")',
                    arg=index, timeout=3000)
                self.assertEqual(page.locator(".atlas-image").get_attribute("href").split("/")[-1],
                                 active.get_attribute("href").split("/")[-1])
                self.assertTrue(page.locator(".atlas-image img").evaluate("img => img.naturalWidth > 600 && !!img.alt"))
                self.assertEqual(page.locator('.atlas-stat').is_visible(), index == 4)
                self.assertEqual(page.locator('.atlas-note').inner_text(), active.get_attribute("data-note"))
                self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
            page.close()
        page = self.research(390, False)
        self.assertEqual(page.locator('.atlas-views a[href$=".png"]').count(), 5)
