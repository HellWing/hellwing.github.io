"""Browser regression checks for recruitment links and deadlines."""

import unittest
from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

from browser_test_case import BrowserTestCase, SITE


WORK = "supervision.html#working-with-us"


class VacancyTests(BrowserTestCase):
    def test_deadline_and_search(self):
        for width in (1366, 390):
            with self.subTest(width=width):
                self.check_deadline(width)

    def check_deadline(self, width):
        page = self.page(viewport={"width": width, "height": 844},
                         reduced_motion="reduce", timezone_id="America/Los_Angeles")
        record = page.locator("#vacancy-record")
        if not record.count():
            self.assertNotIn("vacancy-record", (SITE / "supervision.html").read_text())
            self.skipTest("No featured vacancy")
        closing_day = date.fromisoformat(record.evaluate("t => t.content.querySelector('time').dateTime"))
        midnight = datetime.combine(closing_day + timedelta(days=1), time(), ZoneInfo("Europe/Warsaw"))
        page.clock.install(time=midnight - timedelta(minutes=2))
        page.clock.pause_at(midnight - timedelta(seconds=1))
        page.reload()
        notice = page.locator(".group-vacancy")
        self.assertTrue(notice.is_visible())
        url = notice.locator(":scope > a").get_attribute("href")
        documents = notice.locator(".notice-documents a")
        pdf = documents.get_attribute("href") if documents.count() else None
        if pdf:
            self.assertTrue(documents.is_visible())
            self.assertTrue(pdf.startswith("https://www.cft.edu.pl/"))
        self.assertTrue(url.startswith("https://www.cft.edu.pl/en/praca/"))
        self.assertEqual(notice.locator("time").inner_text(), f"{closing_day.day} {closing_day:%B %Y}")
        page.locator(".home-work-link").click()
        self.assertEqual(page.url, self.root + WORK)
        self.assertEqual(notice.locator(":scope > a").get_attribute("href"), url)
        if pdf:
            self.assertTrue(documents.is_visible())
            self.assertEqual(documents.get_attribute("href"), pdf)
            self.assertTrue(notice.locator(".notice-guidance").is_visible())
        index = (SITE / "search.json").read_text(encoding="utf-8")
        for selector in ("strong", ".notice-ref"):
            self.assertNotIn(notice.locator(selector).inner_text(), index)
        page.clock.fast_forward(1000)
        self.assertEqual(notice.count(), 0)
        for path in ("", WORK):
            page.goto(self.root + path)
            self.assertEqual(notice.count(), 0)
        self.assertTrue(page.locator("#lucid").is_visible())
        self.assertTrue(page.locator('#working-with-us a[href$="/en/praca-w-cft/"]').is_visible())
        self.assertTrue(page.locator('#working-with-us a[href^="mailto:"]').is_visible())

    def test_mobile_routes(self):
        page = self.page(viewport={"width": 320, "height": 720}, reduced_motion="reduce")
        page.locator(".home-work-link").click()
        self.assertEqual(page.url, self.root + WORK)
        self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
        page.goto(self.root + "supervision.html")
        page.locator("button.navbar-toggler").click()
        page.locator("#navbarCollapse a.dropdown-toggle").click()
        page.locator('#navbarCollapse a[href$="#working-with-us"]').click()
        page.locator("#navbarCollapse").wait_for(state="hidden")
        self.assertEqual(page.url, self.root + WORK)
        heading = page.locator("#working-with-us h2")
        self.assertGreaterEqual(
            heading.bounding_box()["y"], page.locator("#quarto-header").bounding_box()["height"]
        )
        for section in ("msc-projects", "phd-supervision", "postdoctoral-research", "collaborations"):
            page.locator(f'.work-links a[href$="#{section}"]').click()
            self.assertEqual(page.url, self.root + "supervision.html#" + section)
            box = page.locator(f"#{section} h3").bounding_box()
            self.assertGreaterEqual(box["y"], page.locator("#quarto-header").bounding_box()["height"])
            self.assertLessEqual(box["y"] + box["height"], page.viewport_size["height"])
            page.goto(self.root + WORK)

    def test_without_javascript(self):
        page = self.page(java_script_enabled=False)
        page.locator(".home-work-link").click()
        self.assertEqual(page.url, self.root + WORK)
        work = page.locator("#working-with-us")
        self.assertTrue(work.locator('a[href^="mailto:"]').is_visible())
        self.assertTrue(work.locator('p a[href="https://www.cft.edu.pl/en/praca-w-cft/"]').is_visible())
        self.assertEqual(page.locator(".group-vacancy").count(), 0)


if __name__ == "__main__":
    unittest.main()
