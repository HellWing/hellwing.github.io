"""Check the photography sections in the rendered site, including the fallback links."""

import unittest
from browser_test_case import BrowserTestCase, SITE


class PhotographTests(BrowserTestCase):
    def test_gallery_navigation_and_focus(self):
        for width in (320, 390, 768, 1366):
            with self.subTest(width=width):
                page = self.page(viewport={"width": width, "height": 844}, reduced_motion="reduce")
                page.goto(self.root + "about.html")
                page.locator('main a[href="#mountaineering"]').first.click()
                gallery = page.locator("#mountaineering .wh-photo")
                self.assertEqual(gallery.count(), 6)
                gallery.first.focus()
                page.keyboard.press("Enter")
                viewer = page.locator(".wh-viewer[open]")
                viewer.wait_for()
                for key, index in (("ArrowLeft", 5), ("ArrowRight", 0), ("ArrowRight", 1)):
                    page.keyboard.press(key)
                    image = viewer.locator("img")
                    image.evaluate("el => el.decode()")
                    self.assertEqual(image.get_attribute("alt"), gallery.nth(index).locator("img").get_attribute("alt"))
                    self.assertTrue(viewer.evaluate(
                        "el => el.scrollWidth <= el.clientWidth && el.scrollHeight <= el.clientHeight"
                    ))
                page.keyboard.press("Escape")
                self.assertFalse(viewer.is_visible())
                self.assertTrue(gallery.first.evaluate("el => el === document.activeElement"))
                self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))

    def test_metadata_and_links_without_scripts(self):
        page = self.browser.new_page(java_script_enabled=False, viewport={"width": 390, "height": 844})
        self.addCleanup(page.close)
        expected = {"about": 6, "supervision": 3, "outreach": 1, "teaching": 1}
        used = set()
        for name, count in expected.items():
            page.goto(self.root + name + ".html")
            links = page.locator("main a.wh-photo")
            self.assertEqual(links.count(), count)
            for link in links.all():
                thumb = link.locator("img")
                self.assertTrue(thumb.get_attribute("alt").strip())
                self.assertEqual(thumb.get_attribute("loading"), "lazy")
                self.assertTrue(link.locator("..").locator("figcaption").inner_text())
                for path in (thumb.get_attribute("src"), link.get_attribute("href")):
                    used.add((SITE / path).resolve())
            self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
        self.assertEqual(used, set((SITE / "assets/photos").iterdir()))
        for path in used:
            data = path.read_bytes()
            self.assertEqual(data[8:12], b"WEBP")
            offset = 12
            while offset + 8 <= len(data):
                self.assertNotIn(data[offset:offset+4], (b"EXIF", b"XMP "))
                size = int.from_bytes(data[offset+4:offset+8], "little")
                offset += 8 + size + size % 2
            self.assertEqual(offset, len(data))


if __name__ == "__main__":
    unittest.main()
