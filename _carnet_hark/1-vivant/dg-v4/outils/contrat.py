#!/usr/bin/env python3
"""contrat.py PAGE.html [--json] — contrat de style (pièce 6, D83). ALERTE seulement, jamais bloquant, 0 jeton.
1. Statique : couleur, police ou durée écrite en dur hors de :root (dans <style> et style="").
2. Rendu à 390 et 1440 : chaque couleur calculée (texte, fond, bordure visible, fill/stroke SVG) est une valeur
   déclarée dans :root, la même avec un autre alpha, ou un color-mix() de deux valeurs déclarées (ΔE76 < 2).
   Conversion par canvas (formats color(srgb …), oklch… compris). Exemptés : [data-logo-tiers] et leur contenu.
3. Police réellement affichée (CDP CSS.getPlatformFontsForNode) : alerte si ce n'est pas la première famille
   déclarée de l'élément (police non chargée, repli silencieux). Familles génériques ignorées.
Ne couvre pas : survol, focus, pseudo-éléments, dégradés. Mesure la cohérence, pas le fini.
"""
import json, math, re, sys
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); import horloge  # noqa: F401  D93 : heure figée pour tout rendu
from pathlib import Path

COUL = re.compile(r"#[0-9a-fA-F]{3,8}\b|\b(?:rgba?|hsla?|oklch|oklab|lab|lch|hwb)\([^)]*\)|\bcolor\(srgb[^)]*\)")
GEN = {"serif", "sans-serif", "monospace", "system-ui", "cursive", "fantasy", "ui-serif", "ui-sans-serif",
       "ui-monospace", "-apple-system", "blinkmacsystemfont", "inherit", "initial", "emoji"}


def statique(html):
    css = "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", html, re.S | re.I))
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r":root\s*\{[^}]*\}", "", css)
    out, lignes = [], []
    for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", css):
        for d in m.group(2).split(";"):
            if ":" in d: lignes.append((m.group(1).strip()[-60:], d.strip()))
    for tag, st in re.findall(r'(<[^>]*?)style="([^"]*)"', html):
        if "data-logo-tiers" in tag: continue
        for d in st.split(";"):
            if ":" in d: lignes.append(("style=", d.strip()))
    for sel, d in lignes:
        prop, val = [x.strip() for x in d.split(":", 1)]
        if prop.startswith("--") or "@" in sel: continue
        v = re.sub(r"\b(?:rgba?|hsla?|oklch|oklab|lab|lch|hwb|color)\(\s*from\b[^;]*", "", val)
        v = re.sub(r"var\([^)]*\)", "", v)
        if COUL.search(v): out.append(f"couleur en dur : {sel} {{ {d} }}")
        if prop == "font-family" and v.strip(" ,") and v.strip() not in ("inherit", "initial"):
            out.append(f"police en dur : {sel} {{ {d} }}")
        if prop.startswith(("transition", "animation")) and re.search(r"\b\d*\.?\d+m?s\b", v):
            out.append(f"durée en dur : {sel} {{ {d} }}")
    return out


JS = r"""() => {
 const cv = document.createElement('canvas').getContext('2d', {willReadFrequently: true});
 const rgba = c => { cv.clearRect(0,0,1,1); cv.fillStyle = '#000'; cv.fillStyle = c; cv.fillRect(0,0,1,1);
   const d = cv.getImageData(0,0,1,1).data; return [d[0], d[1], d[2], d[3]/255]; };
 const ok = c => { const t = new Option().style; t.color = c; return t.color !== ''; };
 const decl = [], fam = new Set(), cs = getComputedStyle(document.documentElement);
 for (const sh of document.styleSheets) { let rs; try { rs = sh.cssRules; } catch (e) { continue; }
   for (const r of rs) if (r.selectorText === ':root') for (const p of r.style) if (p.startsWith('--')) {
     const v = cs.getPropertyValue(p).trim();
     if (ok(v)) decl.push(rgba(v)); else if (/[a-z]/i.test(v) && !/^[\d.]+(px|rem|em|ms|s|%)?$/.test(v)) fam.add(v); } }
 const vus = [];
 for (const e of document.querySelectorAll('body, body *')) {
   if (e.closest('[data-logo-tiers]')) continue;
   const r = e.getBoundingClientRect(), s = getComputedStyle(e);
   if (r.width < 1 || r.height < 1 || s.visibility === 'hidden' || s.display === 'none') continue;
   const lab = (e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (e.classList[0] ? '.' + e.classList[0] : ''));
   const t = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
   if (t) vus.push([lab, 'color', s.color]);
   vus.push([lab, 'fond', s.backgroundColor]);
   if (parseFloat(s.borderTopWidth) > 0 && s.borderTopStyle !== 'none') vus.push([lab, 'bordure', s.borderTopColor]);
   if (e instanceof SVGElement) { if (s.fill && s.fill !== 'none' && !s.fill.startsWith('url')) vus.push([lab, 'fill', s.fill]);
     if (s.stroke && s.stroke !== 'none' && !s.stroke.startsWith('url')) vus.push([lab, 'stroke', s.stroke]); } }
 return {decl, fam: [...fam], vus: vus.filter(v => ok(v[2])).map(v => [v[0], v[1], v[2], rgba(v[2])])}; }"""


def lab(c):
    def lin(x):
        x /= 255; return x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(x) for x in c[:3])
    X, Y, Z = (r * .4124 + g * .3576 + b * .1805) / .95047, r * .2126 + g * .7152 + b * .0722, (r * .0193 + g * .1192 + b * .9505) / 1.08883
    f = lambda t: t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
    return (116 * f(Y) - 16, 500 * (f(X) - f(Y)), 200 * (f(Y) - f(Z)))


def dans_charte(c, decl):
    if c[3] == 0: return True
    L = lab(c)
    for d in decl:
        if math.dist(L, lab(d)) < 2: return True
    for a in decl:
        for b in decl:
            for k in range(1, 20):
                t = k / 20
                if math.dist(L, lab([a[i] * (1 - t) + b[i] * t for i in range(3)])) < 2: return True
    return False


def polices(pg):
    cdp = pg.context.new_cdp_session(pg)
    cdp.send("DOM.enable"); cdp.send("CSS.enable")
    racine = cdp.send("DOM.getDocument", {"depth": -1, "pierce": False})["root"]
    ids = cdp.send("DOM.querySelectorAll", {"nodeId": racine["nodeId"], "selector": "h1,h2,h3,p,a,button,li,span,label"})["nodeIds"]
    out, vus = [], set()
    for n in ids[:200]:
        try:
            pf = cdp.send("CSS.getPlatformFontsForNode", {"nodeId": n})["fonts"]
            cs = {p["name"]: p["value"] for p in cdp.send("CSS.getComputedStyleForNode", {"nodeId": n})["computedStyle"]}
        except Exception:
            continue
        if not pf: continue
        prem = cs.get("font-family", "").split(",")[0].strip().strip("\"'")
        reel = max(pf, key=lambda f: f["glyphCount"])["familyName"]
        if prem.lower() in GEN or prem.lower() in reel.lower() or (prem, reel) in vus: continue
        vus.add((prem, reel)); out.append(f"police affichée « {reel} » au lieu de « {prem} » (non chargée ou absente)")
    return out


def rendu(page):
    from playwright.sync_api import sync_playwright
    al = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for w in (390, 1440):
            pg = b.new_page(viewport={"width": w, "height": 900})
            pg.goto(Path(page).resolve().as_uri(), wait_until="load"); pg.wait_for_timeout(400)
            d = pg.evaluate(JS)
            if not d["decl"]:
                al.append("aucune couleur déclarée dans :root"); pg.close(); break
            vu = set()
            for lab_, quoi, brut, c in d["vus"]:
                if not dans_charte(c, d["decl"]) and (quoi, brut) not in vu:
                    vu.add((quoi, brut)); al.append(f"{w}px : {quoi} {brut} hors charte ({lab_})")
            if w == 390: al += polices(pg)
            pg.close()
        b.close()
    return al


def main():
    pages = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not pages: print(__doc__); return 2
    html = Path(pages[0]).read_text(encoding="utf-8")
    res = {"statique": statique(html), "rendu": rendu(pages[0])}
    if "--json" in sys.argv: print(json.dumps(res, ensure_ascii=False, indent=1)); return 0
    for a in res["statique"] + res["rendu"]: print("ALERTE", a)
    n = len(res["statique"]) + len(res["rendu"])
    print(f"CONTRAT : {n} alerte(s), jamais bloquant" if n else "CONTRAT : conforme")
    return 0


if __name__ == "__main__":
    sys.exit(main())
