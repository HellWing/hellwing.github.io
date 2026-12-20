"""Check project figures, supporting evidence and collaboration links."""

import unittest
from urllib.parse import parse_qs, unquote, urlsplit

from browser_test_case import BrowserTestCase


class ProjectTests(BrowserTestCase):
    def test_collaboration_invitation(self):
        page = self.page(java_script_enabled=False)
        page.goto(self.root + "projects.html")
        # All prospective and current projects come before the completed awards.
        active = page.locator("section.award:not(#completed-projects section)")
        self.assertIn("lucid", active.evaluate_all("items => items.map(item => item.id)"))
        for project in active.all():
            invitation = project.locator(".award-invitation")
            self.assertTrue(invitation.is_visible())
            href = urlsplit(invitation.locator("a").get_attribute("href"))
            self.assertEqual((href.scheme, href.path), ("mailto", "hellwing@cft.edu.pl"))
            if project.get_attribute("id") == "lucid":
                self.assertEqual(parse_qs(href.query)["subject"], ["LUCID collaboration"])
        self.assertEqual(page.locator("#completed-projects .award-invitation").count(), 0)

    def test_clump_counts(self):
        # COLOR, Fig. 2(b). Approximate readings from the vector markers, per 100 hosts.
        expected = [
            ("0.8%", 83.8, 79.6, 73.2), ("1.2%", 61.4, 61.3, 55.9),
            ("1.8%", 40.2, 41.6, 36.7), ("2.8%", 25.3, 26.9, 23.3),
            ("4.2%", 14.9, 16.8, 14.4), ("6.4%", 8.15, 9.34, 5.75),
            ("9.7%", 4.45, 4.33, 2.24), ("14.8%", 1.48, 1.20, 0.96),
        ]
        for width in (320, 390, 1366):
            with self.subTest(width=width):
                page = self.page(viewport={"width": width, "height": 844}, reduced_motion="reduce")
                page.goto(self.root + "projects.html#lucid")
                figure = page.locator("#lucid .lucid-haloes")
                slider = figure.get_by_role("slider")
                self.assertEqual(slider.input_value(), "6")
                slider.press("Home")
                for i, (cut, *means) in enumerate(expected):
                    if i:
                        slider.press("ArrowRight")
                    self.assertEqual(slider.get_attribute("aria-valuetext"), cut + " of the host mass")
                    self.assertEqual(figure.locator("label strong").inner_text(), cut)
                    values = figure.locator(".clump-bars strong").all_text_contents()
                    self.assertEqual([float(v.split()[0]) for v in values], means)
                    limit = float(figure.locator(".clump-limit").inner_text())
                    self.assertGreaterEqual(limit, max(means))
                    tracks = figure.locator(".clump-bars > div > div")
                    for j, value in enumerate(values):
                        self.assertIn(value, figure.locator("[role=status]").text_content())
                        self.assertIn("±", value)
                        ratio = tracks.nth(j).evaluate(
                            "el => parseFloat(getComputedStyle(el, '::before').width) / el.getBoundingClientRect().width")
                        self.assertAlmostEqual(ratio, means[j] / limit, delta=0.001)
                    self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))

    def test_halo_evidence_without_scripts(self):
        page = self.page(java_script_enabled=False, viewport={"width": 320, "height": 800})
        page.goto(self.root + "projects.html#lucid")
        figure = page.locator("#lucid .lucid-haloes")
        img = figure.locator("img")
        img.scroll_into_view_if_needed()
        img.evaluate("el => el.decode()")
        self.assertEqual(img.evaluate("el => [el.naturalWidth, el.naturalHeight]"), [2379, 1937])
        self.assertTrue(img.get_attribute("alt").strip())
        self.assertFalse(figure.locator(".clump-chart").is_visible())
        figure.locator("summary").click()
        self.assertEqual(figure.locator("tbody tr:visible").count(), 8)
        self.assertTrue(figure.locator('a[href$="licenses/by/4.0/"]').is_visible())
        self.assertTrue(figure.locator('a[href$="2409.09226v2#page=5"]').is_visible())
        self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))

    def test_lucid_background(self):
        page = self.page(java_script_enabled=False)
        page.goto(self.root + "projects.html#lucid")
        lucid = page.locator("#lucid")
        self.assertTrue(lucid.locator('a[href="https://doi.org/10.1051/0004-6361/202452246"]').is_visible())
        lucid.get_by_role("link", name="COCO simulations").click()
        self.assertEqual(urlsplit(page.url).path, "/research.html")
        self.assertTrue(page.locator("#copernicus-complexio:target").is_visible())
        self.assertTrue(page.locator('a[href="https://doi.org/10.1093/mnras/stw2686"]').is_visible())

    def test_colab_galaxy_map(self):
        for width in (320, 390, 768, 1366):
            with self.subTest(width=width):
                page = self.page(java_script_enabled=False, viewport={"width": width, "height": 900})
                page.goto(self.root + "projects.html#colab-cosmic-laboratory-for-baryons-and-dark-matter")
                award = page.locator("section.award:target")
                figure = award.locator(".colab-hestia")
                image = figure.locator("img")
                image.scroll_into_view_if_needed()
                self.assertEqual(image.evaluate("el => [el.naturalWidth, el.naturalHeight]"), [1000, 1000])
                self.assertTrue(image.get_attribute("alt").strip())
                self.assertEqual(figure.locator("svg").bounding_box(), image.bounding_box())
                markers = figure.locator("circle")
                self.assertEqual(markers.count(), 15)
                toggle = figure.get_by_role("checkbox", name="Mark the 15", exact=False)
                self.assertFalse(markers.first.is_visible())
                toggle.press("Space")
                self.assertEqual(figure.locator("circle:visible").count(), 15)
                toggle.click()
                self.assertFalse(markers.last.is_visible())
                self.assertTrue(figure.locator('a[href$="licenses/by/4.0/"]').is_visible())
                self.assertTrue(award.locator('a[href$="2212.05066v2#page=8"]').is_visible())
                for link in ("software.html#cows", "data.html#colab-release",
                             "2212.05066v2#page=3", "2304.14387v2#page=9"):
                    self.assertTrue(award.locator(f'a[href$="{link}"]').is_visible())
                self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                page.close()

    def test_gravity_parameters(self):
        page = self.page(java_script_enabled=False, viewport={"width": 320, "height": 900})
        page.goto(self.root + "projects.html#lustre-local-universe-testing-gravity-and-dark-energy")
        recap = page.locator("section:target .gravity-recap")
        recap.locator(":scope > summary").press("Enter")
        self.assertTrue(recap.locator(".gravity-models").is_visible())
        keys = page.locator(".gravity-models")
        self.assertEqual(keys.count(), 2)
        for key in keys.all():
            self.assertEqual(key.locator("dt").all_text_contents(), ["F6", "F5", "N5", "N1"])
            self.assertEqual(key.locator("dd").all_text_contents(),
                             ["10−6", "10−5", "5 Hubble lengths", "1 Hubble length"])
            key.locator("summary").press("Enter")
            self.assertIn("df/dR", key.locator("details").text_content())
            self.assertIn("rcH0/c", key.locator("details").text_content())
            for pdf in ("2103.14019v2#page=3", "2312.00472v2#page=3"):
                self.assertTrue(key.locator(f'a[href$="{pdf}"]').is_visible())
        self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
        recap.locator('a[href="#gravity-growth"]').click()
        self.assertTrue(page.locator("#gravity-growth:target").is_visible())

    def test_elephant_density_and_residuals(self):
        # Gupta (2023), Fig. 1.4. The residuals come directly from the thesis.
        maps = (("gr", "gr"), ("f5", "f5"), ("n1", "n1"),
                ("df", "f5-difference"), ("dn", "n1-difference"))
        for width in (320, 390, 768, 1366):
            with self.subTest(width=width):
                page = self.page(java_script_enabled=False, viewport={"width": width, "height": 920})
                page.goto(self.root + "projects.html#elephant-web")
                frame = page.locator("#elephant-web")
                self.assertTrue(frame.locator('a[href$=".pdf#page=61"]').is_visible())
                self.assertEqual(frame.locator("img").count(), 5)
                for key, name in maps:
                    if key != "gr":
                        frame.locator("input:checked").press("ArrowRight")
                    self.assertEqual(frame.locator("input:checked").input_value(), key)
                    panel = frame.locator("img:visible")
                    self.assertEqual(panel.count(), 1)
                    self.assertEqual(panel.get_attribute("src"), f"assets/science/elephant-{name}.webp")
                    panel.scroll_into_view_if_needed()
                    panel.evaluate("el => el.decode()")
                    self.assertEqual(panel.evaluate("el => [el.naturalWidth, el.naturalHeight]"), [1104, 1104])
                    self.assertTrue(panel.get_attribute("alt").strip())
                    position = panel.evaluate("""el => {
                        const r = el.getBoundingClientRect();
                        return [r.left, r.top + scrollY, r.width, r.height];
                    }""")
                    if key == "gr":
                        initial = position
                    for a, b in zip(position, initial):
                        self.assertAlmostEqual(a, b, delta=1)
                    self.assertEqual(frame.locator(".elephant-difference").is_visible(), key in ("df", "dn"))
                    self.assertEqual(frame.locator(".elephant-legend p:visible").count(), 1)
                    self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                for selector, value in ((".gravity-growth", "medium"), (".vertigo-infall", "now"),
                                        (".lustre-maps", "shared")):
                    self.assertEqual(page.locator(selector + " input:checked").input_value(), value)
                page.close()

    def test_growth_by_wavelength(self):
        # Hernández-Aguayo et al., Fig. 1 right. Solid curves, z = 0.
        samples = {
            "short": (6.3, 15.2, 1.8, 6.5),
            "medium": (1.0, 6.8, 1.8, 6.5),
            "long": (0.1, 0.9, 1.8, 6.5),
        }
        for width in (320, 390, 768, 1366):
            with self.subTest(width=width):
                page = self.page(java_script_enabled=False, viewport={"width": width, "height": 900})
                page.goto(self.root + "projects.html#gravity-growth")
                figure = page.locator("#gravity-growth")
                ticks = figure.locator(".growth-axis span")
                self.assertEqual(ticks.all_text_contents(), ["0%", "5%", "10%", "15%"])
                self.assertTrue(all(t.bounding_box()["height"] < 25 for t in ticks.all()))
                chosen = figure.locator("input:checked")
                self.assertEqual(chosen.input_value(), "medium")
                chosen.press("ArrowLeft")
                for scale, values in samples.items():
                    if scale != "short":
                        chosen.press("ArrowRight")
                    self.assertEqual(chosen.input_value(), scale)
                    rows = figure.locator(".growth-row:visible")
                    self.assertEqual(rows.locator("dt").all_text_contents(), ["F6", "F5", "N5", "N1"])
                    self.assertEqual(rows.locator("dd").all_text_contents(), [f"+{v:.1f}%" for v in values])
                    for bar, value in zip(rows.locator(".growth-bar").all(), values):
                        start, length, fill = bar.evaluate("""el => {
                            const r = el.getBoundingClientRect();
                            return [r.left, r.width, parseFloat(getComputedStyle(el, '::before').width)];
                        }""")
                        self.assertAlmostEqual(fill / length, value / 16, delta=.001)
                        for i, tick in enumerate(ticks.all()):
                            self.assertAlmostEqual(tick.bounding_box()["x"], start + length * i * 5 / 16, delta=.2)
                    self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                self.assertEqual(page.locator(".vertigo-infall input:checked").input_value(), "now")
                self.assertEqual(page.locator(".lustre-maps input:checked").input_value(), "shared")
                page.close()

    def test_vertigo_infall(self):
        # Fig. 4, upper panel. Approximate speed and standard deviation in km/s.
        epochs = {
            "now": [(328, 5), (332, 4), (375, 4), (340, 6), (381, 8)],
            "middle": [(304, 2), (308, 2), (341, 3), (313, 7), (343, 4)],
            "early": [(278, 1), (282, 2), (311, 3), (286, 1), (314, 5)],
        }
        for width in (320, 390, 768, 1366):
            with self.subTest(width=width):
                page = self.page(java_script_enabled=False, viewport={"width": width, "height": 900})
                page.goto(self.root + "projects.html#vertigo-velocities-testing-gravity-and-cosmology")
                figure = page.locator("section:target .vertigo-infall")
                for link in ("2312.00472v2#page=7", "2103.14019v2#page=12", "research.html#novel-statistics"):
                    self.assertTrue(page.locator(f'section:target a[href$="{link}"]').is_visible())
                labels = figure.locator(".infall-axis span")
                self.assertEqual(labels.all_text_contents(), ["250", "300", "350", "400"])
                for label in labels.all():
                    self.assertLess(label.bounding_box()["height"], 25)
                for epoch, values in epochs.items():
                    if epoch != "now":
                        figure.locator("input:checked").press("ArrowLeft")
                    self.assertEqual(figure.locator("input:checked").input_value(), epoch)
                    rows = figure.locator(".infall-row:visible")
                    self.assertEqual(rows.locator("dt").all_inner_texts(), ["GR", "F6", "F5", "N5", "N1"])
                    for i, (mean, scatter) in enumerate(values):
                        row = rows.nth(i)
                        self.assertEqual(row.locator("dd").inner_text(), f"{mean} ± {scatter}")
                        centre, span = row.locator(".infall-track").evaluate("""el => {
                            const line = getComputedStyle(el, '::before');
                            const w = el.getBoundingClientRect().width;
                            return [parseFloat(line.left) / w, parseFloat(line.width) / w];
                        }""")
                        self.assertAlmostEqual(centre, (mean - 250) / 150, delta=.001)
                        self.assertAlmostEqual(span, 2 * scatter / 150, delta=.001)
                    self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                page.close()

    def test_lustre_maps(self):
        # Fig. 5 of Naidoo et al. The two N1 panels use different initial conditions.
        panels = (("shared", "n1-shared"), ("reconstructed", "n1-reconstructed"),
                  ("reference", "reference"))
        for width in (320, 390, 768, 1366):
            with self.subTest(width=width):
                page = self.page(java_script_enabled=False, viewport={"width": width, "height": 920})
                page.goto(self.root + "projects.html#lustre-local-universe-testing-gravity-and-dark-energy")
                award = page.locator("section.award:target")
                figure = award.locator(".lustre-maps")
                selected = figure.locator("input:checked")
                for choice, name in panels:
                    if choice != "shared":
                        selected.press("ArrowDown")
                    self.assertEqual(selected.input_value(), choice)
                    image = figure.locator("img:visible")
                    self.assertEqual(image.count(), 1)
                    self.assertEqual(image.get_attribute("src"), f"assets/science/lustre-{name}.png")
                    image.scroll_into_view_if_needed()
                    image.evaluate("el => el.decode()")
                    self.assertEqual(image.evaluate("el => [el.naturalWidth, el.naturalHeight]"), [467, 467])
                    self.assertTrue(image.get_attribute("alt").strip())
                    frame = image.evaluate("el => [el.offsetLeft, el.offsetTop, el.offsetWidth, el.offsetHeight]")
                    if choice == "shared":
                        initial = frame
                    self.assertEqual(frame, initial)
                    self.assertEqual(frame[2], frame[3])
                    self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                for link in ("licenses/by/4.0/", "software.html#mimic", "projekt_id=427932",
                             "#vertigo-velocities-testing-gravity-and-cosmology"):
                    self.assertTrue(award.locator(f'a[href$="{link}"]').is_visible())
                page.close()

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
            "10.3847/2041-8213/acc2bb": "2212.05066v2#page=3",
            "10.1093/mnras/stad3347": "2304.14387v2#page=9",
            "10.1093/mnras/stz516": "1811.09197v1#page=3",
            "10.1103/PhysRevD.103.103524": "2103.14019v2#page=12",
            "10.1103/PhysRevD.109.123528": "2312.00472v2#page=7",
            "10.1103/PhysRevD.107.043533": "2209.14386v2#page=9",
            "10.1093/mnras/stad1851": "2305.05694v1#page=8",
            "10.1103/PhysRevD.97.103519": "1802.03391v1#page=11",
            "10.1103/PhysRevLett.112.221102": "1401.0706v3#page=2",
        }
        for doi, pdf in figures.items():
            with self.subTest(doi=doi):
                source = page.locator(f'a[href="https://doi.org/{doi}"]')
                award = page.locator("#completed-projects section.award").filter(has=source)
                self.assertTrue(source.is_visible())
                self.assertTrue(award.locator(f'a[href="https://arxiv.org/pdf/{pdf}"]').is_visible())

    def test_lucid_web_context(self):
        for width in (320, 390, 768, 1366):
            with self.subTest(width=width):
                page = self.page(java_script_enabled=False, viewport={"width": width, "height": 900})
                page.goto(self.root + "projects.html#lucid")
                intro = page.locator("#lucid .lucid-web")
                img = intro.locator("img")
                self.assertEqual(img.evaluate("async el => { await el.decode(); return [el.naturalWidth, el.naturalHeight] }"), [800, 800])
                self.assertTrue(img.get_attribute("alt").strip())
                self.assertEqual(intro.locator(".web-map").get_attribute("href"), img.get_attribute("src"))
                self.assertEqual(img.get_attribute("src"), "assets/science/clues-box64.png")
                caption = intro.locator("figcaption")
                self.assertTrue(caption.is_visible())
                for name in ("S. Gottlöber", "G. Yepes", "A. Klypin", "A. Khalatyan", "CLUES project"):
                    self.assertIn(name, caption.inner_text())
                self.assertTrue(caption.locator('a[href="https://www.clues-project.org/cms/images-and-movies/dark-matter/"]').is_visible())
                self.assertTrue(page.locator('#lucid a[href$="/slice_box64-medium-labels.png"]').is_visible())
                self.assertTrue(page.locator('#lucid a[href="https://arxiv.org/pdf/2008.04926#page=5"]').is_visible())
                self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                page.close()
