#!/usr/bin/env python3
"""Amplitude d'un bras entre ses pages (banc 7, 2026-12-24). Mesure hors run, après les verdicts ou à l'aveugle (aucun nom de bras lu).
Pour chaque paire de pages du même bras, trois distances dans [0, 1], à 390 px, premier écran :
  palette    : couleurs de texte et de fond pondérées par surface (6 au plus, en Lab) ; distance de Chamfer moyenne ΔE76 / 100, plafonnée à 1 ;
  typo       : familles déclarées (première de chaque pile) ; distance de Jaccard ;
  charpente  : vignette 24 × 52 en niveaux de gris, floutée ; 1 − corrélation, ramenée dans [0, 1].
Amplitude du bras = moyenne des trois distances sur toutes les paires. 0 = mêmes pages, 1 = tout diffère.
N'est PAS l'échelle du Design Creativity Bench (0,581 / 0,902) : seulement une comparaison entre bras du même banc.
Usage : amplitude.py PAGE1.html PAGE2.html [PAGE3.html ...] [--json] [--ecrans]
--ecrans (pièce 5, D82) : avant le choix, signale en ALERTE deux écrans TROP PROCHES quand leur charpente
(premier écran en gris) est < 0,10, quelles que soient palette et police : un changement de couleur ou de
police seul ne fait pas un autre écran. Seuil tiré de la recette (RECETTE-AMPLITUDE.md), non prouvé ailleurs.
Valable pour des écrans au même contenu : un texte qui passe à la ligne autrement déplace la charpente.
"""
import io, itertools, json, math, sys
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); import horloge  # noqa: F401  D93 : heure figée pour tout rendu
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter

SEUIL_CHARPENTE = 0.10

JS = r"""() => { const aire = {}, fam = new Set();
  for (const e of document.querySelectorAll('body, body *')) { const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    if (r.width < 1 || r.height < 1 || r.bottom < 0 || r.top > innerHeight || s.visibility === 'hidden' || s.display === 'none') continue;
    const a = Math.min(r.width, innerWidth) * Math.min(r.height, innerHeight);
    const bg = s.backgroundColor; if (bg && !/rgba\([^)]*,\s*0\)/.test(bg) && bg !== 'transparent') aire[bg] = (aire[bg] || 0) + a;
    if ([...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) { aire[s.color] = (aire[s.color] || 0) + a * 0.15;
      fam.add(s.fontFamily.split(',')[0].replace(/["']/g, '').trim().toLowerCase()); } }
  return {couleurs: Object.entries(aire).sort((x, y) => y[1] - x[1]).slice(0, 6).map(x => x[0]), familles: [...fam]}; }"""


def lab(rgb):
    def lin(c):
        c /= 255; return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(x) for x in rgb)
    X, Y, Z = (r * .4124 + g * .3576 + b * .1805) / .95047, r * .2126 + g * .7152 + b * .0722, (r * .0193 + g * .1192 + b * .9505) / 1.08883
    f = lambda t: t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
    return (116 * f(Y) - 16, 500 * (f(X) - f(Y)), 200 * (f(Y) - f(Z)))


def rgb_de(c):
    v = [float(x) for x in c[c.index("(") + 1:c.index(")")].replace("/", ",").split(",")[:3]]
    return lab(v)


def lire(pages):
    from playwright.sync_api import sync_playwright
    out = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for pg_ in pages:
            pg = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=1)
            pg.goto(Path(pg_).resolve().as_uri(), wait_until="load"); pg.wait_for_timeout(600)
            d = pg.evaluate(JS)
            im = Image.open(io.BytesIO(pg.screenshot())).convert("L").filter(ImageFilter.GaussianBlur(6)).resize((24, 52))
            d["vignette"] = np.asarray(im, float).ravel()
            d["lab"] = [rgb_de(c) for c in d["couleurs"] if c.startswith("rgb")]
            out.append(d); pg.close()
        b.close()
    return out


def distances(x, y):
    ch = lambda A, B: np.mean([min(math.dist(a, b) for b in B) for a in A]) if A and B else 100
    pal = min(1.0, (ch(x["lab"], y["lab"]) + ch(y["lab"], x["lab"])) / 2 / 100)
    fx, fy = set(x["familles"]), set(y["familles"])
    typo = 1 - len(fx & fy) / len(fx | fy) if fx | fy else 0.0
    a, b = x["vignette"] - x["vignette"].mean(), y["vignette"] - y["vignette"].mean()
    den = np.linalg.norm(a) * np.linalg.norm(b)
    charp = (1 - (a @ b / den if den else 1)) / 2
    return {"palette": round(pal, 3), "typo": round(typo, 3), "charpente": round(float(charp), 3)}


def main():
    pages = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(pages) < 2:
        print(__doc__); return 2
    d = lire(pages)
    paires = {f"{pages[i]} ↔ {pages[j]}": distances(d[i], d[j]) for i, j in itertools.combinations(range(len(pages)), 2)}
    moy = {k: round(float(np.mean([v[k] for v in paires.values()])), 3) for k in ("palette", "typo", "charpente")}
    res = {"paires": paires, "moyennes": moy, "amplitude": round(float(np.mean(list(moy.values()))), 3)}
    proches = [k for k, v in paires.items() if v["charpente"] < SEUIL_CHARPENTE]
    res["trop_proches"] = proches
    if "--json" in sys.argv:
        print(json.dumps(res, ensure_ascii=False, indent=1)); return 0
    for k, v in paires.items():
        print(f"{k} : palette {v['palette']}, typo {v['typo']}, charpente {v['charpente']}")
    if "--ecrans" in sys.argv:
        for k in proches: print(f"ALERTE TROP PROCHES (charpente < {SEUIL_CHARPENTE}) : {k} ; reprendre un écran une fois")
        if not proches: print("ÉCRANS DISTINCTS : aucune paire sous le seuil de charpente")
    print(f"AMPLITUDE {res['amplitude']} (palette {moy['palette']}, typo {moy['typo']}, charpente {moy['charpente']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
