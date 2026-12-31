#!/usr/bin/env python3
"""fidelite.py LIVRE.html ESQUISSE.html [--json] — fidélité du premier écran livré à l'écran choisi (pièce 6, D83).
ALERTE seulement, 0 jeton. À 390 et 1440 px :
  charpente : premier écran en gris, flouté, 24 × 52 ; 1 − corrélation ramenée dans [0, 1] (méthode d'amplitude.py) ;
              alerte au-delà de SEUIL_CHARPENTE (fixé par la recette, RECETTE-FIDELITE.md).
  image forte : chaque image de l'esquisse qui occupe ≥ 5 % du premier écran est retrouvée dans le livré par son nom
              de base (packshot.jpg = packshot-800.webp) ; alerte si absente du premier écran ou si son aire affichée
              tombe sous 60 % de celle de l'esquisse.
Limite : un texte qui passe à la ligne autrement déplace la charpente ; l'aire de l'image ne dépend pas du texte.
"""
import io, json, re, sys
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); import horloge  # noqa: F401  D93 : heure figée pour tout rendu
from urllib.parse import unquote
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter

SEUIL_CHARPENTE = 0.20
RATIO_IMAGE = 0.60
JS = r"""() => { const out = [];
  for (const el of document.querySelectorAll('body, body *')) {
    if (!el.checkVisibility({opacityProperty: true, visibilityProperty: true})) continue;
    const r = el.getBoundingClientRect();
    const h = Math.max(0, Math.min(r.bottom, innerHeight) - Math.max(r.top, 0)), w = Math.max(0, Math.min(r.right, innerWidth) - Math.max(r.left, 0));
    const a = w * h / (innerWidth * innerHeight);
    if (el.tagName === 'IMG') out.push([el.currentSrc || el.src, a]);
    for (const m of getComputedStyle(el).backgroundImage.matchAll(/url\([\"']?([^\"')]+)/g)) out.push([m[1], a]);
  }
  return out; }"""


def base(src):
    return unquote(Path(src.split("?")[0]).stem).lower()


def meme(a, b):
    """Même photo : noms égaux, ou l'un est l'autre avec un suffixe de taille (packshot / packshot-800)."""
    court, long_ = sorted((a, b), key=len)
    return a == b or re.fullmatch(re.escape(court) + r"([-_.@](\d{2,4}w?|\dx|min|opt))+", long_) is not None


def lire(b, page, w):
    pg = b.new_page(viewport={"width": w, "height": 844 if w == 390 else 900})
    pg.goto(Path(page).resolve().as_uri(), wait_until="load"); pg.wait_for_timeout(500)
    im = Image.open(io.BytesIO(pg.screenshot())).convert("L").filter(ImageFilter.GaussianBlur(6)).resize((24, 52))
    imgs = {}
    for src, a in pg.evaluate(JS):
        imgs[base(src)] = max(a, imgs.get(base(src), 0))
    pg.close()
    return np.asarray(im, float).ravel(), imgs


def mesurer(livre, esquisse):
    from playwright.sync_api import sync_playwright
    res = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for w in (390, 1440):
            vl, il = lire(b, livre, w); ve, ie = lire(b, esquisse, w)
            a, c = vl - vl.mean(), ve - ve.mean(); den = np.linalg.norm(a) * np.linalg.norm(c)
            ch = round(float((1 - (a @ c / den if den else 1)) / 2), 3)
            al = []
            if ch > SEUIL_CHARPENTE: al.append(f"charpente {ch} > {SEUIL_CHARPENTE} : le premier écran s'éloigne de l'esquisse")
            for n, ae in ie.items():
                if ae < 0.05: continue
                al_ = max([v for m, v in il.items() if meme(n, m)], default=0)
                if al_ < RATIO_IMAGE * ae:
                    al.append(f"image forte « {n} » : {round(100 * al_)} % du premier écran au lieu de {round(100 * ae)} %" if al_ else f"image forte « {n} » absente du premier écran")
            res[w] = {"charpente": ch, "alertes": al}
        b.close()
    return res


def main():
    pages = [x for x in sys.argv[1:] if not x.startswith("--")]
    if len(pages) != 2: print(__doc__); return 2
    r = mesurer(*pages)
    if "--json" in sys.argv: print(json.dumps(r, ensure_ascii=False, indent=1)); return 0
    n = 0
    for w, v in r.items():
        for x in v["alertes"]: print(f"ALERTE {w}px : {x}"); n += 1
        print(f"{w}px charpente {v['charpente']}")
    print("FIDÉLITÉ :", f"{n} alerte(s), jamais bloquant" if n else "fidèle à l'écran choisi")
    return 0


if __name__ == "__main__":
    sys.exit(main())
