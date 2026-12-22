from playwright.sync_api import sync_playwright
L = "/workspace/work/a4/dg-run/livrable/"
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    pg.goto("file://" + L + "ecran-accueil.html")
    pg.screenshot(path=L + "capture-390-premier-ecran.png")
    h=pg.evaluate("document.documentElement.scrollHeight"); pg.set_viewport_size({"width":390,"height":h}); pg.screenshot(path=L + "capture-390-page-entiere.png", full_page=True)
    print("scrollW", pg.evaluate("document.documentElement.scrollWidth"), "H", pg.evaluate("document.documentElement.scrollHeight"))
    b.close()
