"""Render the Quarto website and check its generated output offline."""

import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote, unquote, urljoin, urlsplit
from urllib.robotparser import RobotFileParser


ROOT = Path(__file__).resolve().parents[1]
SITE_URL = "https://hellwing.github.io/"
SITE_HOST = urlsplit(SITE_URL).hostname
REQUIRED_PAGES = (
    "index.html", "about.html", "contact.html", "cv.html", "data.html",
    "news.html", "posts/2025-09-26-site-refresh.html", "publications.html",
    "research.html", "software.html", "supervision.html", "teaching.html",
    "projects.html", "outreach.html",
)
RESEARCH_FIGURES = (
    "assets/science/coco-cdm.jpg",
    "assets/science/coco-wdm.jpg",
    "assets/science/coco-resolution.svg",
    "assets/science/cows-v-web.png",
    "assets/science/cows-filament-spines.png",
)
REQUIRED_ASSETS = (
    "assets/W_Hellwing_CV.pdf",
    "assets/Hellwing_CV_04_2024.pdf",
    "assets/portrait.jpg",
    "assets/share-card.png",
    "robots.txt",
    "sitemap.xml",
    "search.json",
    "assets/logo.svg",
    "assets/hero-stars.svg",
    "assets/papers/drozda2025_aniso_skew.png",
    "assets/papers/hellwing2021_cw_conc.png",
    "assets/papers/jaber2024_pv.png",
    *RESEARCH_FIGURES,
    "assets/science/cows-license.txt",
)
SELECTED_PAPERS = (
    "ref-2025arXiv250601762D",
    "ref-2016MNRAS.457.3492H",
    "ref-2021PhRvD.103f3517H",
    "ref-2024PhRvD.109l3528J",
)
RESEARCH_PILLARS = ("novel-statistics", "simulation-campaigns", "cosmic-web")
RESEARCH_SECTIONS = (*RESEARCH_PILLARS, "computational-foundation")
RESEARCH_PAPERS = {
    "10.1103/PhysRevLett.112.221102": "2014PhRvL.112v1102H",
    "10.1103/PhysRevD.109.123528": "2024PhRvD.109l3528J",
    "10.1103/PhysRevD.107.083525": "2023PhRvD.107h3525G",
    "10.1103/PhysRevD.105.043538": "2022PhRvD.105d3538G",
    "10.1103/PhysRevD.103.103524": "2021PhRvD.103j3524G",
    "10.1103/4sxk-z8z4": "2025arXiv250412820D",
    "10.1103/71cc-223l": "2025arXiv250601762D",
    "10.1103/PhysRevD.107.043533": "2023PhRvD.107d3533N",
    "10.1103/PhysRevD.109.083511": "2024PhRvD.109h3511N",
    "10.1093/mnrasl/slw081": "2016MNRAS.461L..11H",
    "10.1093/mnras/stw214": "2016MNRAS.457.3492H",
    "10.1093/mnras/stw2686": "2017MNRAS.464.4520B",
    "10.1093/mnras/stw1046": "2016MNRAS.460.1214L",
    "10.3847/1538-4357/ad011d": "2023ApJ...958..166W",
    "10.1093/mnras/stab2452": "2021MNRAS.507.4826L",
    "10.1093/mnras/staa2525": "2020MNRAS.498..702L",
    "10.1093/mnras/stab3524": "2022MNRAS.511.4044D",
    "10.1051/0004-6361/202453376": "2025A&A...696A.142O",
    "10.1093/mnras/stac1382": "2022MNRAS.514..470P",
    "10.1103/b7hg-cpmf": "MarkosHunde2026Boost",
    "10.1103/PhysRevD.103.063517": "2021PhRvD.103f3517H",
    "10.1051/0004-6361/202452246": "2025A&A...700A..65H",
    "10.1093/mnras/stad3347": "2024MNRAS.527.4087J",
    "10.1103/PhysRevD.106.023521": "2022PhRvD.106b3521C",
    "10.1103/PhysRevD.110.083520": "2024PhRvD.110h3520G",
}
EXPECTED_BIBLIOGRAPHY_KEYS = 105
EXPECTED_BIBLIOGRAPHY_ENTRIES = 102

ORCID_ID = r"\d{4}-\d{4}-\d{4}-\d{3}[\dX]"
CONTACT_URLS = {
    "GitHub": r"https://github\.com/[A-Za-z0-9-]+/?",
    "ADS": rf"https://ui\.adsabs\.harvard\.edu/search/q=orcid:{ORCID_ID}",
    "ORCID": rf"https://orcid\.org/{ORCID_ID}",
    "Scholar": r"https://scholar\.google\.com/citations\?user=[\w-]+",
}
MAILTO = re.compile(r"mailto:[^@\s/?#]+@(?:[\w-]+\.)+[\w-]+")
VAR_WARNING = re.compile(r"unknown var\b[^\n]*\bvar shortcode\b", re.I)
VAR_PLACEHOLDER = re.compile(r"\?var:[\w.-]+|\{\{\s*<\s*var\b", re.I)
CSS_REFERENCE = re.compile(
    r"""url\(\s*["']?([^"')]+)["']?\s*\)|@import\s+["']([^"']+)["']""",
    re.I,
)


def css_references(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    return [url.strip() for match in CSS_REFERENCE.findall(css) for url in match if url]


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.title = ""
        self.in_title = False
        self.canonicals = []
        self.metadata = {}
        self.home_links = []
        self.json_ld = []
        self.in_json_ld = False
        self.noindex = False
        self.anchors = set()
        self.sections = set()
        self.citations = set()
        self.citation_links = {}
        self.citation_depth = 0
        self.references = set()
        self.images = {}
        self.links = []
        self.link = None
        self.in_style = False
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = {name: value for name, value in attrs if value is not None}
        if tag == "title":
            self.in_title = True
        if tag == "meta":
            key = attrs.get("name") or attrs.get("property")
            if key:
                self.metadata[key] = attrs.get("content", "")
                if key.lower() in ("robots", "googlebot"):
                    self.noindex |= bool(re.search(r"\b(noindex|none)\b", self.metadata[key], re.I))
        if tag == "script" and attrs.get("type") == "application/ld+json":
            self.in_json_ld = True
            self.json_ld.append("")
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonicals.append(attrs.get("href"))
        identifier = attrs.get("id", "")
        if identifier:
            self.anchors.add(identifier)
            if tag == "section":
                self.sections.add(identifier)
        if identifier.startswith("ref-") and "csl-entry" in attrs.get("class", "").split():
            self.citations.add(identifier)
            self.citation_links[identifier] = set()
            self.current_citation = identifier
            self.citation_depth = 1
        elif tag == "div" and self.citation_depth:
            self.citation_depth += 1
        if tag == "a":
            if "navbar-brand" in attrs.get("class", "").split():
                self.home_links.append(attrs.get("href", ""))
            if attrs.get("name"):
                self.anchors.add(attrs["name"])
            if "href" in attrs:
                self.link = (attrs["href"], [])
                if self.citation_depth:
                    self.citation_links[self.current_citation].add(attrs["href"])
        if tag == "style":
            self.in_style = True
        if tag == "img" and "src" in attrs:
            self.images[attrs["src"]] = attrs.get("alt", "")

        fields = ["href", "src", "poster", "xlink:href"]
        if tag == "object":
            fields.append("data")
        self.references.update(attrs[field] for field in fields if attrs.get(field))
        if "srcset" in attrs:
            self.references.update(
                re.findall(r"(?:^|,)\s*(data:[^\s]+|[^,\s]+)", attrs["srcset"])
            )
        self.references.update(css_references(attrs.get("style", "")))

    def handle_endtag(self, tag):
        if tag == "script":
            self.in_json_ld = False
        if tag == "title":
            self.in_title = False
        if tag == "div" and self.citation_depth:
            self.citation_depth -= 1
        if tag == "a" and self.link is not None:
            href, text = self.link
            self.links.append(("".join(text).strip(), href))
            self.link = None
        if tag == "style":
            self.in_style = False

    def handle_data(self, data):
        if self.in_json_ld:
            self.json_ld[-1] += data
        if self.in_title:
            self.title += data
        if self.link is not None:
            self.link[1].append(data)
        if self.in_style:
            self.references.update(css_references(data))


def check_reference(site, pages, source, reference):
    try:
        url = urlsplit(urljoin(SITE_URL + quote(source.as_posix()), reference.strip()))
    except ValueError:
        return f"{source}: invalid URL {reference!r}"
    if url.scheme not in ("http", "https") or url.hostname != SITE_HOST:
        return None

    path = (site / unquote(url.path).lstrip("/")).resolve()
    if not path.is_relative_to(site):
        return f"{source}: URL escapes the output directory {reference!r}"
    if path.is_dir():
        path /= "index.html"
    if not path.is_file():
        return f"{source}: missing local target {reference!r}"

    fragment = unquote(url.fragment).split(":~:", 1)[0]
    page = pages.get(path.relative_to(site))
    if page and fragment and fragment.lower() != "top" and fragment not in page.anchors:
        return f"{source}: missing fragment #{fragment} in {path.relative_to(site)}"
    return None


def check_contact(page):
    errors = []
    mail_links = [(label, href) for label, href in page.links if href.startswith("mailto:")]
    if len(mail_links) != 1 or not (
        MAILTO.fullmatch(mail_links[0][1]) and f"mailto:{mail_links[0][0]}" == mail_links[0][1]
    ):
        errors.append("contact.html: expected an email link matching its displayed address")

    valid_urls = {}
    for label, pattern in CONTACT_URLS.items():
        urls = [unquote(href) for text, href in page.links if text == label]
        if len(urls) == 1 and re.fullmatch(pattern, urls[0]):
            valid_urls[label] = urls[0]
        else:
            errors.append(f"contact.html: missing or malformed {label} destination")
    if {"ORCID", "ADS"} <= valid_urls.keys():
        if valid_urls["ORCID"].rsplit("/", 1)[1] != valid_urls["ADS"].rsplit(":", 1)[1]:
            errors.append("contact.html: ADS and ORCID use different ORCID identifiers")
    return errors


def check_research(research, home):
    errors = []
    links = {href for _, href in research.links}
    for identifier in RESEARCH_SECTIONS:
        if identifier not in research.sections:
            errors.append(f"research.html: missing research section #{identifier}")
        if f"#{identifier}" not in links:
            errors.append(f"research.html: missing in-page link to #{identifier}")
    for doi in RESEARCH_PAPERS:
        if f"https://doi.org/{doi}" not in links:
            errors.append(f"research.html: missing published DOI {doi}")
    for figure in RESEARCH_FIGURES:
        if not research.images.get(figure, "").strip():
            errors.append(f"research.html: missing image or alt text for {figure}")
    if home:
        if not home.images.get("assets/portrait.jpg", "").strip():
            errors.append("index.html: missing portrait or alt text")
        if "research" not in home.anchors:
            errors.append("index.html: missing research section #research")
        home_links = {(label, href.removeprefix("./")) for label, href in home.links}
        if ("Research", "research.html") not in home_links:
            errors.append("index.html: Research navigation must link to research.html")
        destinations = {url for _, url in home_links}
        for identifier in RESEARCH_PILLARS:
            if f"research.html#{identifier}" not in destinations:
                errors.append(f"index.html: missing pillar link to research.html#{identifier}")
    return errors


def cv_main(html):
    match = re.search(r"<main\b.*?</main>", html, re.DOTALL)
    return match.group() if match else ""


def cv_digest(html, pdf):
    # Ignore changes to navigation, scripts and the rest of the site.
    content = " ".join(cv_main(html).split()).encode("utf-8")
    css = Path(__file__).with_name("cv-print.css").read_text(encoding="utf-8")
    return hashlib.sha256(content + b"\0" + css.encode("utf-8") + b"\0" + pdf).hexdigest()


def check_cv(site):
    cv = site / "cv.html"
    current = site / "assets/W_Hellwing_CV.pdf"
    archive = site / "assets/Hellwing_CV_04_2024.pdf"
    if not all(path.is_file() for path in (cv, current, archive)):
        return []  # Already covered by the required page and asset checks.
    pdf = current.read_bytes()
    if pdf == archive.read_bytes():
        return ["cv.html: current PDF duplicates the archived CV"]
    expected = Path(__file__).with_name("cv.sha256")
    if not expected.exists() or cv_digest(cv.read_text(encoding="utf-8"), pdf) != expected.read_text().strip():
        return ["cv.html: CV and PDF are out of sync. Run scripts/build_cv.py after rendering."]
    return []


def check_bibliography(publications, root):
    errors = []
    source = (root / "pubs.bib").read_bytes()
    copy = root / "pub.bib"
    if not copy.exists() or copy.read_bytes() != source:
        errors.append("pub.bib must be an identical copy of pubs.bib")
    # Match the entry headers, leaving BibTeX field parsing to Pandoc.
    keys = re.findall(r"^@\w+\s*\{\s*([^,\s]+),", source.decode("utf-8"), re.M)
    if len(set(keys)) != EXPECTED_BIBLIOGRAPHY_KEYS or len(keys) != len(set(keys)):
        errors.append(f"pubs.bib: expected {EXPECTED_BIBLIOGRAPHY_KEYS} unique keys")
    for key in keys:
        if f"ref-{key}" not in publications.anchors:
            errors.append(f"publications.html: missing bibliography link #ref-{key}")
    count = len(publications.citations)
    if count != EXPECTED_BIBLIOGRAPHY_ENTRIES:
        errors.append(
            f"publications.html: expected {EXPECTED_BIBLIOGRAPHY_ENTRIES} "
            f"bibliography entries, found {count}"
        )
    for identifier in SELECTED_PAPERS:
        if identifier not in publications.citations:
            errors.append(f"publications.html: missing selected-paper anchor #{identifier}")
    for doi, key in RESEARCH_PAPERS.items():
        if f"ref-{key}" not in publications.citations:
            errors.append(f"publications.html: missing research-paper anchor #ref-{key}")
        elif f"https://doi.org/{doi}" not in publications.citation_links[f"ref-{key}"]:
            errors.append(f"publications.html: expected DOI {doi} for #ref-{key}")
    return errors


def check_identity(path, page, url):
    home = path == Path("index.html")
    name = "Wojciech A. Hellwing"
    if home and not page.metadata.get("google-site-verification"):
        return ["index.html: missing Search Console verification"]
    if home and not page.title.startswith(name + " – "):
        return ["index.html: expected a name-first homepage title"]
    try:
        record, = (json.loads(script) for script in page.json_ld)
        if not isinstance(record, dict):
            raise ValueError
    except ValueError:
        return [f"{path}: expected one valid JSON-LD object"]

    kind, relation = ("WebSite", "author") if home else ("ProfilePage", "mainEntity")
    person = record.get(relation)
    if (record.get("@context") != "https://schema.org" or record.get("@type") != kind
            or record.get("url") != url or not isinstance(person, dict)
            or person.get("@type") != "Person" or person.get("name") != name
            or person.get("@id") != SITE_URL + "about.html#person"
            or person.get("url") != SITE_URL + "about.html"):
        return [f"{path}: check {kind} and person identity"]
    if home:
        if (record.get("@id") != SITE_URL + "#website" or record.get("name") != name
                or page.metadata.get("og:site_name") != name):
            return ["index.html: inconsistent site name or identifier"]
    else:
        links = person.get("sameAs")
        if (record.get("isPartOf") != {"@id": SITE_URL + "#website"}
                or person.get("image") != SITE_URL + "assets/portrait.jpg"
                or not isinstance(links, list) or len(links) < 2
                or not all(isinstance(link, str) and link in page.references for link in links)
                or not any(link.startswith("https://orcid.org/") for link in links)
                or not any(link.startswith("https://www.cft.edu.pl/pracownik/") for link in links)):
            return ["about.html: check profile links and portrait"]
    return []


def check_discovery(site, pages):
    errors = []
    expected = set()
    for path, page in pages.items():
        url = SITE_URL if path == Path("index.html") else SITE_URL + path.as_posix()
        expected.add(url)
        if page.noindex:
            errors.append(f"{path}: indexing disabled on a public page")
        if not page.home_links or any(not link or urljoin(url, link) != SITE_URL for link in page.home_links):
            errors.append(f"{path}: navigation should link to the canonical homepage")
        if path in (Path("index.html"), Path("about.html")):
            errors.extend(check_identity(path, page, url))
        if page.canonicals != [url] or page.metadata.get("og:url") != url:
            errors.append(f"{path}: expected canonical and sharing URL {url}")
        if not page.title or page.title.count("Wojciech A. Hellwing") > 1:
            errors.append(f"{path}: missing or repeated page title")
        description = page.metadata.get("description", "").strip()
        if not description:
            errors.append(f"{path}: missing description")
        for prefix in ("og", "twitter"):
            if (page.metadata.get(f"{prefix}:title") != page.title
                    or page.metadata.get(f"{prefix}:description") != description
                    or not page.metadata.get(f"{prefix}:image:alt")
                    or page.metadata.get(f"{prefix}:image") != SITE_URL + "assets/share-card.png"):
                errors.append(f"{path}: check {prefix} preview title, description and image")

    try:
        sitemap = ET.parse(site / "sitemap.xml")
        locations = sitemap.findall("{http://www.sitemaps.org/schemas/sitemap/0.9}url/{*}loc")
        if sitemap.findall(".//{*}lastmod"):
            errors.append("sitemap.xml: omit unverified checkout dates")
        if len(locations) != len(expected) or {e.text for e in locations} != expected:
            errors.append("sitemap.xml: expected one canonical URL per page")
        robots = (site / "robots.txt").read_text(encoding="utf-8")
        if f"Sitemap: {SITE_URL}sitemap.xml" not in robots.splitlines():
            errors.append("robots.txt: missing sitemap URL")
        rules = RobotFileParser()
        rules.parse(robots.splitlines())
        for url in sorted(expected | {SITE_URL + "sitemap.xml"}):
            if not rules.can_fetch("Googlebot", url):
                errors.append(f"robots.txt: blocked {url}")
    except (OSError, ET.ParseError) as error:
        errors.append(f"Could not read the sitemap or robots.txt: {error}")
    return errors


def validate_output(site):
    site = site.resolve()
    pages = {}
    errors = []
    files = sorted(site.rglob("*.html"))
    for file in files:
        source = file.relative_to(site)
        html = file.read_text(encoding="utf-8")
        if VAR_PLACEHOLDER.search(unescape(unquote(html))):
            errors.append(f"{source}: unresolved Quarto variable placeholder")
        pages[source] = Page(html)

    for name in REQUIRED_PAGES:
        if Path(name) not in pages:
            errors.append(f"Missing generated page {name}")
    for name in REQUIRED_ASSETS:
        asset = site / name
        if not asset.is_file() or asset.stat().st_size == 0:
            errors.append(f"Missing or empty generated asset {name}")

    references = {path: page.references for path, page in pages.items()}
    for file in sorted(site.rglob("*.css")):
        references[file.relative_to(site)] = set(css_references(file.read_text(encoding="utf-8")))
    for source, urls in references.items():
        for url in sorted(urls):
            error = check_reference(site, pages, source, url)
            if error:
                errors.append(error)

    errors.extend(check_discovery(site, pages))
    errors.extend(check_cv(site))
    contact = pages.get(Path("contact.html"))
    if contact:
        errors.extend(check_contact(contact))
    research = pages.get(Path("research.html"))
    if research:
        errors.extend(check_research(research, pages.get(Path("index.html"))))
    publications = pages.get(Path("publications.html"))
    if publications:
        errors.extend(check_bibliography(publications, ROOT))
    return errors


def main():
    try:
        render = subprocess.run(
            ["quarto", "render"], cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            encoding="utf-8", errors="replace", check=False,
        )
    except OSError as error:
        print(f"Could not run Quarto: {error}", file=sys.stderr)
        return 1
    print(render.stdout, end="", flush=True)
    if render.returncode:
        print(f"Quarto render failed with exit code {render.returncode}.", file=sys.stderr)
        return 1

    errors = validate_output(ROOT / "_site")
    if VAR_WARNING.search(render.stdout):
        errors.insert(0, "Quarto reported unresolved variable warnings.")
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print("Site validation passed (render, local links and assets, Contact URLs, CV, Research, bibliography, discovery).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
