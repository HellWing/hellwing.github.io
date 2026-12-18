"""Align Quarto's social cards and sitemap with the rendered page metadata."""

import os
import re
import xml.etree.ElementTree as ET
from html import escape, unescape
from pathlib import Path


def finish_page(path, *, home=False):
    html = path.read_text(encoding="utf-8")
    head, end, body = html.partition("</head>")
    canonical = re.search(r'<link rel="canonical" href="([^"]+)"', head)
    if not end or not canonical:
        return

    # Lead with the author's name on Home, retaining Quarto's topic-first
    # titles elsewhere. Do this before deriving both sharing previews.
    if home:
        head = re.sub(
            r"<title>([^<]+) – (Wojciech A\. Hellwing)</title>",
            r"<title>\2 – \1</title>", head,
        )

    # Quarto 1.11 uses the site summary for pages with description-meta
    # and can omit the site name from a custom pagetitle.
    title = re.search(r"<title>(.*?)</title>", head)
    description = re.search(r'<meta name="description" content="([^"]+)"', head)
    def set_tag(attribute, key, value):
        nonlocal head
        tag = f'<meta {attribute}="{key}" content="{escape(unescape(value))}">'
        pattern = rf'<meta {attribute}="{key}" [^>]*>'
        head, count = re.subn(pattern, lambda _: tag, head)
        if not count:
            head += tag + "\n"

    for key, match in (("title", title), ("description", description)):
        if match:
            set_tag("property", "og:" + key, match[1])
            set_tag("name", "twitter:" + key, match[1])
    set_tag("property", "og:url", canonical[1])
    set_tag("property", "og:type", "website")

    if head + end + body != html:
        path.write_text(head + end + body, encoding="utf-8")
    return unescape(canonical[1])


def write_sitemap(path, urls):
    # A fresh Actions checkout gives old pages today's modification time.
    # Omit optional lastmod values. Quarto 1.11 drops undated entries on
    # incremental renders, so use every rendered page's canonical URL.
    root = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for url in sorted(urls):
        ET.SubElement(ET.SubElement(root, "url"), "loc").text = url
    ET.indent(root)
    ET.ElementTree(root).write(path, encoding="utf-8", xml_declaration=True)


if __name__ == "__main__":
    site = Path(os.environ.get("QUARTO_PROJECT_OUTPUT_DIR", "_site"))
    urls = []
    for page in site.rglob("*.html"):
        url = finish_page(page, home=page == site / "index.html")
        if url:
            urls.append(url)

    write_sitemap(site / "sitemap.xml", urls)
