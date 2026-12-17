"""One-off review of the public v1.0 baseline and the rendered draft. No writes to Pages."""
from urllib.request import urlopen
from hashlib import sha256
for name in ("cdm", "wdm"):
    print("PANEL HASH", name, sha256(open(f"assets/science/coco-{name}.jpg","rb").read()).hexdigest())
from playwright.sync_api import sync_playwright
from browser_test_case import QuietHandler, SITE
from functools import partial
from http.server import ThreadingHTTPServer
from threading import Thread
from validate_site import Page, SITE_URL, REQUIRED_PAGES
import os

for path in (*[p if p != "index.html" else "" for p in REQUIRED_PAGES], "assets/portrait.jpg"):
    try:
        with urlopen(SITE_URL + path, timeout=12) as res:
            data = res.read()
            if path.endswith(".jpg"):
                print("Published portrait:", res.status, len(data), "bytes, matches repository:",
                      data == (SITE / path).read_bytes())
            else:
                live = Page(data.decode())
                review = Page((SITE / (path or "index.html")).read_text())
                print("Published:", res.status, path or "/", live.title,
                      "canonical:", live.canonicals, "portrait:",
                      any(p.endswith("portrait.jpg") for p in live.images),
                      "lost anchors:", sorted(live.anchors - review.anchors),
                      "same metadata:", live.metadata == review.metadata,
                      "vacancy:", b"WH/34/2026" in data,
                      "COCO section:", "copernicus-complexio" in live.sections)
    except OSError as error:
        print("Could not verify published", path, error)

with ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(SITE))) as server:
    Thread(target=server.serve_forever, daemon=True).start()
    root = f"http://127.0.0.1:{server.server_port}/"
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.environ["CHROMIUM_PATH"])
        print("Browser", browser.version)
        for width in (320, 375, 390, 412, 480, 768, 992, 1024, 1100, 1200, 1366):
            page = browser.new_page(viewport={"width":width, "height":900}, reduced_motion="reduce")
            cdp = page.context.new_cdp_session(page)
            if width in (390,1366):
                page.goto(root + "research.html", wait_until="networkidle")
                print("INITIAL MAP TRANSFERS", width, page.evaluate("""() => performance.getEntriesByType('resource').filter(e=>e.name.includes('coco-')).map(e=>[e.name,e.transferSize])"""))
            for path, key in (("", "home"), ("research.html#copernicus-complexio", "zoom"), ("supervision.html", "people")):
                page.goto(root + path)
                page.evaluate("document.fonts.ready")
                if key == "home":
                    print("HEADER", width, page.evaluate("""() => [...document.querySelectorAll('.navbar-brand-container,.navbar-brand,.navbar-title,.navbar-collapse,.navbar-nav')].map(e=>[e.className,e.clientWidth,e.scrollWidth,e.clientHeight,e.scrollHeight,Math.round(e.getBoundingClientRect().right)])"""))
                print("LAYOUT", width, key, page.evaluate("""() => ({
                  overflow:document.documentElement.scrollWidth - innerWidth,
                  rects:[...document.querySelectorAll('.home-hero h1,.home-portrait,.home-opportunities,#coco-maps,.coco-panels img,#group h2')].map(e=>{
                  const r=e.getBoundingClientRect();
                  return [e.tagName,e.className,...[r.x,r.y,r.width,r.height].map(Math.round)]})})"""))
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
                if key == "zoom":
                    page.locator("#coco-maps").evaluate("el => el.scrollIntoView()")
                    page.locator("#coco-maps img").first.evaluate("img => img.decode()")
                    page.locator("#coco-maps img").last.evaluate("img => img.decode()")
                    if width == 390:
                        page.locator('#coco-maps input[value=warm]').check()
                        page.locator("#coco-maps").evaluate("el => el.scrollIntoView()")
                    if width == 1200:
                        page.locator(".coco-method summary").click()
                        page.locator(".coco-method").evaluate("el => el.scrollIntoView()")
                        page.locator("#coco-resolution img").evaluate("el => el.decode()")
                if ((key == 'home' and width in (320,390,992,1366)) or
                    (key == 'zoom' and width in (390,1200,1366)) or (key == 'people' and width in (390,1366))):
                    page.wait_for_load_state("networkidle")
                    picture = cdp.send("Page.captureScreenshot", {"format":"webp", "quality": 84})["data"]
                    print(f"::group::Review capture {key} {width} px (WebP)")
                    for i in range(0, len(picture), 4000):
                        print(f"PREVIEW_{key}_{width} " + picture[i:i+4000])
                    print("::endgroup::")
            page.close()
        browser.close()
    server.shutdown()
