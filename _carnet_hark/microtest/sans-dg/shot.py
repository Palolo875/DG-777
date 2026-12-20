import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
    pg.goto('file:///workspace/work/microtest/sans-dg/ecran-accueil.html'); pg.wait_for_timeout(2500)
    pg.screenshot(path=sys.argv[1],full_page=True); print(pg.evaluate('document.body.scrollHeight')); b.close()
