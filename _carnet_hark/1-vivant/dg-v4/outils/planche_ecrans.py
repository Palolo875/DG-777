#!/usr/bin/env python3
"""planche_ecrans.py DOSSIER — planche des trois écrans (phase 1). 0 jeton.
Lit esquisses/A.html, B.html, C.html ; écrit esquisses/planche.png (lettres X, Y, Z tirées au hasard)
et esquisses/cle.txt (X=B.html ...). La personne écrit X, Y ou Z dans choix.txt."""
import io, random, sys
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); import horloge  # noqa: F401  D93 : heure figée pour tout rendu
from pathlib import Path
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

E = Path(sys.argv[1]) / "esquisses"
pages = [E / f"{n}.html" for n in "ABC"]
manque = [p.name for p in pages if not p.is_file()]
if manque:
    print("PLANCHE : écrans absents :", ", ".join(manque)); sys.exit(2)
random.SystemRandom().shuffle(pages)
planche = Image.new("RGB", (990, 3 * 500), "#d0d0d0")
d = ImageDraw.Draw(planche)
with sync_playwright() as p:
    b = p.chromium.launch()
    for i, (lettre, page) in enumerate(zip("XYZ", pages)):
        y = i * 500
        d.text((20, y + 14), f"ECRAN {lettre}", fill="#000")
        for w, h, x, lw in ((1440, 900, 20, 720), (390, 844, 760, 208)):
            pg = b.new_page(viewport={"width": w, "height": h})
            pg.goto(page.resolve().as_uri(), wait_until="load"); pg.wait_for_timeout(700)
            planche.paste(Image.open(io.BytesIO(pg.screenshot())).convert("RGB").resize((lw, 450)), (x, y + 40))
            pg.close()
    b.close()
planche.save(E / "planche.png")
(E / "cle.txt").write_text("".join(f"{l}={p.name}\n" for l, p in zip("XYZ", pages)), encoding="utf-8")
print("PLANCHE :", E / "planche.png")
