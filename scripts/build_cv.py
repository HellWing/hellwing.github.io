"""Generate the public CV offline from Quarto's HTML, with live absolute links."""

import os
import re
from pathlib import Path

from playwright.sync_api import sync_playwright

from validate_site import ROOT, SITE_URL, cv_digest, cv_main


def main():
    html = (ROOT / "_site/cv.html").read_text(encoding="utf-8")
    main_content = cv_main(html)
    if not main_content or 'class="cv-edition"' not in main_content:
        raise SystemExit("Render cv.qmd with Quarto before generating the public CV.")
    css = Path(__file__).with_name("cv-print.css").read_text(encoding="utf-8")
    document = f"""<!doctype html><html lang="en"><head>
      <meta charset="utf-8"><base href="{SITE_URL}cv.html">
      <title>Wojciech A. Hellwing — Curriculum vitae</title>
      <style>{css}</style></head><body>{main_content}</body></html>"""
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH"))
        page = browser.new_page(java_script_enabled=False, offline=True)
        page.set_content(document)
        pdf = page.pdf(format="A4", tagged=True, outline=True, print_background=True)
        browser.close()
    if len(re.findall(rb"/Type\s*/Page\b", pdf)) != 2:
        raise SystemExit("Expected two A4 pages. Check font availability and pagination.")
    target = ROOT / "assets/W_Hellwing_CV.pdf"
    target.write_bytes(pdf)
    Path(__file__).with_name("cv.sha256").write_text(cv_digest(html, pdf) + "\n", encoding="ascii")
    print(f"Wrote {target.name}. Validate the site and inspect both pages before committing.")


if __name__ == "__main__":
    main()
