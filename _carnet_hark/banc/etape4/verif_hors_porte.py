#!/usr/bin/env python3
"""Vérification hors porte (banc étape 4, critère figé par Junior 22/12 22h31).
N'importe rien de porte.py, mesure.py ni de V1.8. Playwright + Chromium.
Mesure : (1) contraste WCAG calculé de « On tient le rythme » et de chaque badge de payeur (.qui),
(2) débordement à 320 px (scrollWidth et bord droit max des éléments visibles),
(3) palette : couleurs de texte et de fond distinctes sur la page entière à 390 px.
Usage : verif_hors_porte.py PAGE.html [--json SORTIE]"""
import json, sys, re
from playwright.sync_api import sync_playwright

JS_COULEURS = r"""
() => {
  const vis = e => { const r = e.getBoundingClientRect(); const s = getComputedStyle(e);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && +s.opacity > 0; };
  const fondDe = e => { for (let n = e; n; n = n.parentElement) { const b = getComputedStyle(n).backgroundColor;
      const m = b.match(/rgba?\(([^)]+)\)/); if (!m) continue; const p = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number);
      if (p.length < 4 || p[3] > 0.99) return b; } return 'rgb(255, 255, 255)'; };
  const cibles = [];
  for (const e of document.querySelectorAll('body *')) {
    if (!vis(e)) continue;
    const t = [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim();
    if (!t) continue;
    cibles.push({texte: t.slice(0, 40), couleur: getComputedStyle(e).color, fond: fondDe(e),
                 taille: parseFloat(getComputedStyle(e).fontSize), poids: getComputedStyle(e).fontWeight});
  }
  const fonds = new Set(); for (const e of document.querySelectorAll('body, body *')) { if (!vis(e)) continue;
    const b = getComputedStyle(e).backgroundColor; if (!/rgba\([^)]*,\s*0\)$/.test(b) && b !== 'transparent') fonds.add(b); }
  return {cibles, fonds: [...fonds]};
}"""
JS_DEBORD = r"""
() => { let max = 0, qui = '';
  for (const e of document.querySelectorAll('body *')) { const r = e.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) continue; if (r.right > max) { max = r.right; qui = e.tagName.toLowerCase() + (e.className ? '.' + String(e.className).split(' ').join('.') : ''); } }
  return {scrollWidth: document.documentElement.scrollWidth, bord_droit_max: Math.round(max), element: qui}; }"""

def rgb(s):
    p = [float(x) for x in re.findall(r"[\d.]+", s)][:3]
    return p

def lum(c):
    def f(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (f(v) for v in c)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def ratio(a, b):
    la, lb = sorted((lum(rgb(a)), lum(rgb(b))), reverse=True)
    return round((la + 0.05) / (lb + 0.05), 2)

def main():
    page = sys.argv[1]
    out = sys.argv[sys.argv.index("--json") + 1] if "--json" in sys.argv else None
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 390, "height": 844})
        pg.goto("file://" + __import__("os").path.abspath(page)); pg.wait_for_timeout(400)
        d = pg.evaluate(JS_COULEURS)
        pg.set_viewport_size({"width": 320, "height": 844}); pg.wait_for_timeout(300)
        deb = pg.evaluate(JS_DEBORD)
        b.close()
    vises = []
    for c in d["cibles"]:
        if c["texte"].startswith("On tient le rythme") or c["texte"] in ("Aïcha", "Serge", "Commun"):
            c["ratio"] = ratio(c["couleur"], c["fond"]); vises.append(c)
    tous = [ratio(c["couleur"], c["fond"]) for c in d["cibles"]]
    res = {
        "contraste_cibles": vises,
        "contraste_cibles_ok": all(c["ratio"] >= 4.5 for c in vises) and any(c["texte"].startswith("On tient") for c in vises),
        "textes_sous_4_5": sum(1 for r in tous if r < 4.5),
        "debordement_320": deb,
        "debordement_320_ok": deb["scrollWidth"] <= 320 and deb["bord_droit_max"] <= 320,
        "couleurs_texte_distinctes": sorted({c["couleur"] for c in d["cibles"]}),
        "couleurs_fond_distinctes": sorted(d["fonds"]),
    }
    res["nb_couleurs_texte"] = len(res["couleurs_texte_distinctes"])
    res["nb_couleurs_fond"] = len(res["couleurs_fond_distinctes"])
    txt = json.dumps(res, ensure_ascii=False, indent=1)
    if out: open(out, "w").write(txt)
    print(f"contraste cibles : {[(c['texte'], c['ratio']) for c in vises]} → {'OK' if res['contraste_cibles_ok'] else 'ÉCHEC'}")
    print(f"textes < 4,5 sur la page : {res['textes_sous_4_5']}")
    print(f"320 px : scrollWidth {deb['scrollWidth']}, bord droit max {deb['bord_droit_max']} ({deb['element']}) → {'OK' if res['debordement_320_ok'] else 'ÉCHEC'}")
    print(f"couleurs de texte : {res['nb_couleurs_texte']} ; couleurs de fond : {res['nb_couleurs_fond']}")
    sys.exit(0 if res["contraste_cibles_ok"] and res["debordement_320_ok"] else 1)

if __name__ == "__main__":
    main()
