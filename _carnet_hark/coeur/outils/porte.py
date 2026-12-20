#!/usr/bin/env python3
"""Porte de fin du cœur DG amélioré (D10, D30, D33, D34). Brouillon 1, 2026-12-20.

Appelle check_render.py de V1.8 sans le modifier, puis trie :
  BLOQUANTS  = cassé mécanique (tout RETURN de check_render : débordement, contraste, test littéral, JS, structure...)
  ALERTES    = style face aux plafonds : > 5 tailles de texte, > 4 couleurs de texte, accents sans rôle déclaré
               (un élément coloré doit porter, lui ou un parent, data-role="personne|statut|donnee").
Sortie : quelques lignes ; code 0 sans bloquant, 1 avec bloquant, 2 si la mesure n'a pas pu s'exécuter.
Compteur de tours par page (3 max) : au 3e tour avec bloquant, « NON RÉSOLU » à mettre en tête du checkpoint.

Usage : porte.py PAGE.html --mode app|site [--assert EXPR ...] [--v18 CHEMIN_SCRIPTS] [--reset]
Non outillé ici (à suivre) : rayons emboîtés, comparaison aux références (D16 médiane), marqueurs (D35).
"""
import argparse, colorsys, json, os, re, subprocess, sys, tempfile
from pathlib import Path

PLAFOND_TAILLES, PLAFOND_COULEURS = 5, 4
ROLES = ("personne", "statut", "donnee")

JS_STYLE = """() => {
  const vis = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && +s.opacity > 0; };
  const out = {tailles: {}, couleurs: {}, colores: []};
  for (const e of document.body.querySelectorAll('*')) {
    if (!vis(e)) continue;
    const s = getComputedStyle(e);
    const texte = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    if (texte) { out.tailles[s.fontSize] = 1; out.couleurs[s.color] = 1; }
    const role = e.closest('[data-role]');
    for (const c of [texte ? s.color : null, s.backgroundColor, s.borderTopWidth !== '0px' ? s.borderTopColor : null])
      if (c) out.colores.push([c, role ? role.getAttribute('data-role') : null]);
  }
  return out;
}"""


def rgb(c):
    n = [float(x) for x in re.findall(r"[\d.]+", c)]
    if len(n) < 3 or (len(n) > 3 and n[3] == 0):
        return None
    return tuple(int(x) for x in n[:3])


def chromatique(t):
    h, l, s = colorsys.rgb_to_hls(*[x / 255 for x in t])
    return s > 0.35 and 0.15 < l < 0.85


JS_DEBORDE = """() => {
  const vw = document.documentElement.clientWidth, out = [];
  // contenu volontairement contenu : ancêtre (ou lui) qui coupe ou fait défiler, texte masqué pour lecteur d'écran
  const coupe = e => { for (let a = e; a && a !== document.body; a = a.parentElement) {
      const s = getComputedStyle(a);
      if (s.overflowX !== 'visible' || s.clip !== 'auto' || (s.clipPath && s.clipPath !== 'none')) return true; }
    return false; };
  const nom = e => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (e.classList.length ? '.' + [...e.classList].join('.') : '');
  for (const e of document.body.querySelectorAll('*')) {
    const r = e.getBoundingClientRect();
    if (r.width === 0 || r.right <= vw + 1) continue;
    const s = getComputedStyle(e); if (s.position === 'fixed' || coupe(e)) continue;
    // garde le plus haut élément fautif : son parent, lui, tient dans la largeur
    const p = e.parentElement; if (p && p !== document.body && p.getBoundingClientRect().right > vw + 1) continue;
    out.push(nom(e) + ' ' + Math.round(r.right) + '>' + vw);
  }
  // texte qui sort de sa boîte (nowrap…) : la boîte tient, le texte non
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const vus = new Set();
  while (w.nextNode()) {
    const t = w.currentNode; if (!t.textContent.trim()) continue;
    const e = t.parentElement; if (vus.has(e) || getComputedStyle(e).position === 'fixed' || coupe(e)) continue;
    const rg = document.createRange(); rg.selectNodeContents(t);
    const right = Math.max(...[...rg.getClientRects()].map(x => x.right), 0);
    if (right > vw + 1 && e.getBoundingClientRect().right <= vw + 1) { vus.add(e); out.push(nom(e) + ' (texte) ' + Math.round(right) + '>' + vw); }
  }
  return out;
}"""


def debordements(page, largeurs):
    """Tous les éléments qui dépassent, pas seulement le plus large (V1.8 n'en isole qu'un ; D27)."""
    from playwright.sync_api import sync_playwright
    res = []
    with sync_playwright() as p:
        nav = p.chromium.launch()
        for L in largeurs:
            pg = nav.new_page(viewport={"width": L, "height": 844})
            pg.goto(Path(page).resolve().as_uri(), wait_until="load")
            pg.wait_for_timeout(500)
            res += [f"{L} px : {x}" for x in pg.evaluate(JS_DEBORDE)]
            pg.close()
        nav.close()
    return res


def mesurer_style(page, largeur):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        nav = p.chromium.launch()
        pg = nav.new_page(viewport={"width": largeur, "height": 844})
        pg.goto(Path(page).resolve().as_uri(), wait_until="load")
        pg.wait_for_timeout(800)
        m = pg.evaluate(JS_STYLE)
        nav.close()
    accents = {}
    for c, role in m["colores"]:
        t = rgb(c)
        if t and chromatique(t):
            cle = "#%02x%02x%02x" % t
            accents.setdefault(cle, set()).add(role if role in ROLES else None)
    sans_role = sorted(k for k, roles in accents.items() if None in roles)
    return len(m["tailles"]), len(m["couleurs"]), sans_role


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("page")
    ap.add_argument("--mode", choices=["app", "site"], required=True, help="app : 390 px ; site/dashboard : 390 et 1440 px (D33)")
    ap.add_argument("--assert", dest="asserts", action="append", default=[])
    ap.add_argument("--v18", default=os.environ.get("DG_V18_SCRIPTS", "/tmp/v18/scripts"))
    ap.add_argument("--reset", action="store_true", help="remet le compteur de tours à zéro pour cette page")
    a = ap.parse_args()

    page = Path(a.page).resolve()
    compteur = page.parent / f".porte-{page.stem}.json"
    if a.reset and compteur.exists():
        compteur.unlink()
    tour = (json.loads(compteur.read_text())["tour"] if compteur.exists() else 0) + 1
    compteur.write_text(json.dumps({"tour": tour}))

    largeurs = "390" if a.mode == "app" else "390,1440"
    js = tempfile.mktemp(suffix=".json")
    cmd = [sys.executable, str(Path(a.v18) / "check_render.py"), str(page), "--widths", largeurs, "--json", js]
    for e in a.asserts:
        cmd += ["--assert", e]
    subprocess.run(cmd, capture_output=True, text=True)
    try:
        checks = json.loads(Path(js).read_text())["checks"]
    except (OSError, ValueError, KeyError):
        print(f"PORTE {page.name} : mesure impossible (navigateur ou page). NON VÉRIFIÉ.")
        return 2
    bloquants = [c for c in checks if c["status"] == "RETURN"]
    try:
        tous = debordements(page, [int(x) for x in largeurs.split(",")])
    except Exception:
        tous = []
    for c in bloquants:
        if c["check"].startswith("Débordement horizontal") and tous:
            c["detail"] = f"{len(tous)} élément(s) : " + " ; ".join(tous[:6])
    if tous and not any(c["check"].startswith("Débordement horizontal") for c in bloquants):
        bloquants.append({"check": "Débordement horizontal (porte)", "detail": f"{len(tous)} élément(s) : " + " ; ".join(tous[:6])})

    alertes = []
    try:
        nt, nc, sans_role = mesurer_style(page, 390)
        if nt > PLAFOND_TAILLES:
            alertes.append(f"{nt} tailles de texte (plafond {PLAFOND_TAILLES})")
        if nc > PLAFOND_COULEURS:
            alertes.append(f"{nc} couleurs de texte (plafond {PLAFOND_COULEURS})")
        if sans_role:
            alertes.append(f"{len(sans_role)} accent(s) sans rôle déclaré : {', '.join(sans_role[:4])}")
    except Exception as exc:
        alertes.append(f"mesure de style NON VÉRIFIÉE ({type(exc).__name__})")

    print(f"PORTE {page.name} · mode {a.mode} · {largeurs} px · tour {tour}/3")
    print(f"BLOQUANTS ({len(bloquants)})" + ("" if bloquants else " : aucun"))
    for c in bloquants:
        print(f"- {c['check']} : {c['detail'][:300]}")
    print(f"ALERTES ({len([x for x in alertes if 'NON VÉRIFIÉE' not in x])}) → contre-version, jamais refus" if alertes else "ALERTES : aucune")
    for x in alertes:
        print(f"- {x}")
    nb_alertes = len([x for x in alertes if "NON VÉRIFIÉE" not in x])
    print("ŒIL SÉPARÉ : " + ("à déclencher en STANDARD (≥2 alertes)" if nb_alertes >= 2 else "non déclenché (0-1 alerte)") + " ; toujours en DIRECTION et sur flux sensible")
    if bloquants and tour >= 3:
        print("NON RÉSOLU : bloquant persistant après 3 tours. Arrête la boucle et mets-le en tête du checkpoint.")
    elif bloquants:
        print("→ corrige, recapture, relance la porte.")
    return 1 if bloquants else 0


if __name__ == "__main__":
    sys.exit(main())
