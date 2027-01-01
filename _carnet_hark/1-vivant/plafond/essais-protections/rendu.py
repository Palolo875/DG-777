import sys
from playwright.sync_api import sync_playwright
page=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch()
    for nom, css in [("normal", None), ("graisse-normale", "h1,h2,h3{font-weight:400 !important}"), ("serif-texte", "h1,h2,h3{font-family:'Noto Serif' !important}")]:
        pg=b.new_page(viewport={"width":1440,"height":900})
        pg.goto("file://"+page); pg.wait_for_timeout(800)
        if css: pg.add_style_tag(content=css); pg.wait_for_timeout(300)
        pg.locator("h1").screenshot(path=f"h1-{nom}.png")
        s=pg.locator("h1").evaluate("e=>{const c=getComputedStyle(e);return [c.fontFamily,c.fontWeight,c.fontVariationSettings]}")
        print(nom, s)
        pg.close()
    b.close()
