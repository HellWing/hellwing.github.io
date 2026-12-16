"""Optional local browser checks after the full Quarto render."""

import os
import unittest
from datetime import date, datetime, time, timedelta
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from zoneinfo import ZoneInfo

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None


SITE = Path(__file__).resolve().parents[1] / "_site"
WORK = "supervision.html#working-with-us"


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@unittest.skipUnless(sync_playwright, "Install Playwright for browser tests")
class VacancyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(SITE)))
        Thread(target=server.serve_forever, daemon=True).start()
        cls.addClassCleanup(server.server_close)
        cls.addClassCleanup(server.shutdown)
        cls.root = f"http://127.0.0.1:{server.server_port}/"
        playwright = sync_playwright().start()
        cls.addClassCleanup(playwright.stop)
        cls.browser = playwright.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
        cls.addClassCleanup(cls.browser.close)

    def page(self, **options):
        page = self.browser.new_page(**options)
        self.addCleanup(page.close)
        page.goto(self.root)
        return page

    def test_deadline_and_search(self):
        page = self.page(timezone_id="America/Los_Angeles")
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
        url = notice.locator("a").get_attribute("href")
        self.assertTrue(url.startswith("https://www.cft.edu.pl/en/praca/"))
        self.assertEqual(notice.locator("time").inner_text(), f"{closing_day.day} {closing_day:%B %Y}")
        page.locator(".home-work-link").click()
        self.assertEqual(page.url, self.root + WORK)
        self.assertEqual(notice.locator("a").get_attribute("href"), url)
        index = (SITE / "search.json").read_text(encoding="utf-8")
        for selector in ("strong", ".notice-ref"):
            self.assertNotIn(notice.locator(selector).inner_text(), index)
        page.clock.fast_forward(1000)
        self.assertEqual(notice.count(), 0)
        for path in ("", WORK):
            page.goto(self.root + path)
            self.assertEqual(notice.count(), 0)
        self.assertTrue(page.locator("#lucid").is_visible())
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
