"""Align Quarto's social cards and sitemap with the rendered page metadata."""

import os
import re
from html import escape, unescape
from pathlib import Path


def finish_page(path):
    html = path.read_text(encoding="utf-8")
    head, end, body = html.partition("</head>")
    canonical = re.search(r'<link rel="canonical" href="([^"]+)"', head)
    if not end or not canonical:
        return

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


if __name__ == "__main__":
    site = Path(os.environ.get("QUARTO_PROJECT_OUTPUT_DIR", "_site"))
    for page in site.rglob("*.html"):
        finish_page(page)

    # Keep index.html available, but advertise the canonical root in the sitemap.
    sitemap = site / "sitemap.xml"
    if sitemap.exists():
        xml = sitemap.read_text(encoding="utf-8")
        sitemap.write_text(xml.replace("/index.html</loc>", "/</loc>"), encoding="utf-8")
