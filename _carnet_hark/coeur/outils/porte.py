#!/usr/bin/env python3
"""Porte de fin du cœur DG amélioré (D10, D30, D33, D34). Brouillon 5, 2026-12-20 (rayons emboîtés ; tailles/couleurs au premier écran par mesure.py ; finition des nombres).

Appelle check_render.py de V1.8 sans le modifier, puis trie :
  BLOQUANTS = cassé mécanique : tout RETURN de check_render (contraste, test littéral, JS, structure...) ;
              débordements horizontaux tous listés (V1.8 n'en isole qu'un par tour).
  ALERTES   = style face aux plafonds, à chaque largeur du mode, PREMIER ÉCRAN, instrument partagé mesure.py :
              > 5 tailles de texte, > 4 couleurs de texte (ou seuils --seuils de medianes.py, axes compris),
              accents sans rôle déclaré, rayons emboîtés faux (enfant arrondi à ≤ 24 px du bord d'un conteneur arrondi :
              rayon intérieur ≈ rayon extérieur − écart, tolérance max(4 px, 25 %) ; champs, boutons, badges < 32 px et pilules exclus). Un élément coloré porte, lui ou un parent,
              data-accent-role="personne|statut|donnee" (liste fermée ; une autre valeur = rôle inconnu).
Couleurs converties par le navigateur (canvas 1×1), quel que soit le format (rgb, oklch, color(display-p3)...) ;
format non converti → NON VÉRIFIÉ. Toute mesure qui plante → NON VÉRIFIÉ, jamais un silence.
Sortie courte ; code 0 sans bloquant, 1 avec bloquant, 2 si check_render n'a pas pu s'exécuter.
Compteur de tours par page (3 max) : au 3e tour avec bloquant, NON RÉSOLU en tête du checkpoint.

Usage : porte.py PAGE.html --mode app|site [--seuils T,C] [--assert EXPR ...] [--v18 CHEMIN_SCRIPTS] [--reset]
Médiane des références (D16) : medianes.py, seuils passés par --seuils. Marqueurs dans les références (D35) : refs.py.
"""
import argparse, colorsys, json, os, subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import mesure  # instrument partagé avec medianes.py (premier écran, px entiers, couleurs converties)

PLAFOND_TAILLES, PLAFOND_COULEURS, PLAFOND_AXES = 5, 4, None
ROLES = ("personne", "statut", "donnee")

JS = """() => {
  const vw = document.documentElement.clientWidth;
  const cv = document.createElement('canvas'); cv.width = cv.height = 1;
  const cx = cv.getContext('2d', {willReadFrequently: true});
  // couleur CSS quelconque -> [r,g,b,a] lu sur canvas ; null si le format n'est pas compris
  const enRgb = c => { cx.clearRect(0, 0, 1, 1); cx.fillStyle = '#010203'; cx.fillStyle = c;
    if (cx.fillStyle === '#010203' && !/^#010203$/i.test(c)) return null;
    cx.fillRect(0, 0, 1, 1); return [...cx.getImageData(0, 0, 1, 1).data]; };
  const coupe = e => { for (let a = e; a && a !== document.body; a = a.parentElement) {
      const s = getComputedStyle(a);
      if (s.overflowX !== 'visible' || s.clip !== 'auto' || (s.clipPath && s.clipPath !== 'none')) return true; }
    return false; };
  const nom = e => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (e.classList.length ? '.' + [...e.classList].join('.') : '');
  const vis = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && +s.opacity > 0; };
  const out = {deborde: [], colores: [], inconnues: [], rayons: [], rayons_vus: 0};
  // rayons emboîtés : enfant arrondi collé près du bord d'un conteneur arrondi -> rayon attendu = R - écart
  const ISOLES = new Set(['input', 'button', 'select', 'textarea', 'img', 'svg', 'video', 'canvas', 'label']);
  const rayon = (s, r) => Math.min(parseFloat(s.borderTopLeftRadius) || 0, r.height / 2, r.width / 2);
  const pilule = (s, r) => (parseFloat(s.borderTopLeftRadius) || 0) >= Math.min(r.height, r.width) / 2 - 1;
  const cadre = s => { const b = c => c && enRgb(c) && enRgb(c)[3] > 0;
    return b(s.backgroundColor) || (s.borderTopWidth !== '0px' && b(s.borderTopColor)) || (s.boxShadow && s.boxShadow !== 'none'); };
  for (const e of document.body.querySelectorAll('*')) {
    const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    if (r.width > 0 && r.right > vw + 1 && s.position !== 'fixed' && !coupe(e)) {
      const p = e.parentElement;
      if (!(p && p !== document.body && p.getBoundingClientRect().right > vw + 1)) out.deborde.push(nom(e) + ' ' + Math.round(r.right) + '>' + vw);
    }
    if (!vis(e)) continue;
    const texte = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    const porteur = e.closest('[data-accent-role]');
    const role = porteur ? porteur.getAttribute('data-accent-role') : null;
    for (const c of [texte ? s.color : null, s.backgroundColor, s.borderTopWidth !== '0px' ? s.borderTopColor : null]) {
      if (!c) continue;
      const v = enRgb(c);
      if (v === null) { out.inconnues.push(c); continue; }
      if (v[3] > 0) out.colores.push([v.slice(0, 3), role]);
    }
  }
  for (const e of document.body.querySelectorAll('*')) {
    if (ISOLES.has(e.tagName.toLowerCase()) || !vis(e)) continue;
    const s = getComputedStyle(e), r = e.getBoundingClientRect();
    if (!(parseFloat(s.borderTopLeftRadius) > 0) || !cadre(s) || pilule(s, r) || r.height < 32) continue;
    let p = e.parentElement, ps, pr;
    for (; p && p !== document.body; p = p.parentElement) {
      ps = getComputedStyle(p); pr = p.getBoundingClientRect();
      if (parseFloat(ps.borderTopLeftRadius) > 0 && cadre(ps) && vis(p)) break; }
    if (!p || p === document.body || pilule(ps, pr)) continue;
    // écart au coin le plus proche du conteneur ; au-delà de 24 px les coins ne se lisent plus ensemble
    const ecart = Math.min(Math.max(r.left - pr.left, r.top - pr.top), Math.max(pr.right - r.right, pr.bottom - r.bottom),
                           Math.max(r.left - pr.left, pr.bottom - r.bottom), Math.max(pr.right - r.right, r.top - pr.top));
    if (ecart < 0 || ecart > 24) continue;
    out.rayons_vus++;
    const R = rayon(ps, pr), ri = rayon(s, r), attendu = Math.max(R - ecart, 0);
    if (Math.abs(ri - attendu) > Math.max(4, R * 0.25))
      out.rayons.push(nom(e) + ' ' + Math.round(ri) + 'px dans ' + nom(p) + ' ' + Math.round(R) + 'px, écart ' + Math.round(ecart) + ' → attendu ~' + Math.round(attendu));
  }
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT), vus = new Set();
  while (w.nextNode()) {
    const t = w.currentNode; if (!t.textContent.trim()) continue;
    const e = t.parentElement; if (vus.has(e) || getComputedStyle(e).position === 'fixed' || coupe(e)) continue;
    const rg = document.createRange(); rg.selectNodeContents(t);
    const right = Math.max(...[...rg.getClientRects()].map(x => x.right), 0);
    if (right > vw + 1 && e.getBoundingClientRect().right <= vw + 1) { vus.add(e); out.deborde.push(nom(e) + ' (texte) ' + Math.round(right) + '>' + vw); }
  }
  return out;
}"""


def chromatique(t):
    h, l, s = colorsys.rgb_to_hls(*[x / 255 for x in t])
    return s > 0.35 and 0.15 < l < 0.85


ESP = "[ \u00a0\u202f]"


def nombres(texte):
    """Finition (proposition 20/12, à trancher) : format des nombres homogène dans la page.
    Signale : nombres de 4 chiffres et plus non groupés quand d'autres sont groupés par espace
    (ex. 9375 à côté de 112 500 ; piège : toLocaleString('fr-FR') ne groupe pas 4 chiffres,
    corriger par useGrouping: 'always') ; décimales au point et à la virgule mêlées (1930.07 / 469,93).
    Années (1900-2099) ignorées. Retourne une liste de constats."""
    import re
    t = re.sub(r"\b\d{1,2}[:h]\d{2}\b", " ", texte)  # heures
    groupes = re.findall(r"(?<![\d.,])\d{1,3}(?:" + ESP + r"\d{3})+(?![\d])", t)
    reste = re.sub(r"(?<![\d.,])\d{1,3}(?:" + ESP + r"\d{3})+(?![\d])", " ", t)
    nus = [n for n in re.findall(r"(?<![\d.,])\d{4,}(?![\d])", reste) if not (len(n) == 4 and 1900 <= int(n) <= 2099)]
    out = []
    if groupes and nus:
        out.append(f"milliers : {len(set(nus))} nombre(s) non groupé(s) ({', '.join(sorted(set(nus))[:4])}) alors que d'autres le sont ({groupes[0]}) → useGrouping: 'always' ou espace fine")
    pts = re.findall(r"(?<![\d.])\d+\.\d{2}(?![\d.])", t)
    vgs = re.findall(r"(?<![\d,])\d+,\d{1,2}(?![\d,])", t)
    if pts and vgs:
        out.append(f"décimales mêlées : {pts[0]} (point) et {vgs[0]} (virgule)")
    return out


def mesurer(page, largeurs):
    """Une seule ouverture du navigateur pour toutes les largeurs du mode."""
    from playwright.sync_api import sync_playwright
    par_largeur = {}
    with sync_playwright() as p:
        nav = p.chromium.launch()
        try:
            for L in largeurs:
                pg = nav.new_page(viewport={"width": L, "height": mesure.hauteur(L)})
                pg.goto(Path(page).resolve().as_uri(), wait_until="load")
                pg.wait_for_timeout(800)
                par_largeur[L] = pg.evaluate(JS)
                par_largeur[L]["ecran"] = mesure.premier_ecran(pg)
                par_largeur[L]["texte"] = pg.evaluate("() => document.body.innerText")
                pg.close()
        finally:
            nav.close()
    return par_largeur


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("page")
    ap.add_argument("--mode", choices=["app", "site"], required=True, help="app : 390 px ; site/dashboard : 390 et 1440 px (D33)")
    ap.add_argument("--assert", dest="asserts", action="append", default=[])
    ici = Path(__file__).resolve().parent  # installé dans scripts/ d'un paquet V1.8 : check_render.py est à côté
    ap.add_argument("--v18", default=os.environ.get("DG_V18_SCRIPTS", str(ici) if (ici / "check_render.py").exists() else "/tmp/v18/scripts"))
    ap.add_argument("--seuils", help="T,C[,A] : seuils tailles,couleurs[,axes] donnés par medianes.py (D16) ; défaut 5,4 sans références")
    ap.add_argument("--reset", action="store_true", help="remet le compteur de tours à zéro pour cette page")
    a = ap.parse_args()

    global PLAFOND_TAILLES, PLAFOND_COULEURS, PLAFOND_AXES
    if a.seuils:
        v = [int(float(x)) for x in a.seuils.split(",")]
        PLAFOND_TAILLES, PLAFOND_COULEURS = v[0], v[1]
        PLAFOND_AXES = v[2] if len(v) > 2 else None
    page = Path(a.page).resolve()
    compteur = page.parent / f".porte-{page.stem}.json"
    if a.reset and compteur.exists():
        compteur.unlink()
    tour = (json.loads(compteur.read_text())["tour"] if compteur.exists() else 0) + 1
    compteur.write_text(json.dumps({"tour": tour}))
    largeurs = [390] if a.mode == "app" else [390, 1440]

    fd, js = tempfile.mkstemp(suffix=".json"); os.close(fd)
    try:
        cmd = [sys.executable, str(Path(a.v18) / "check_render.py"), str(page),
               "--widths", ",".join(map(str, largeurs)), "--json", js]
        for e in a.asserts:
            cmd += ["--assert", e]
        subprocess.run(cmd, capture_output=True, text=True)
        checks = json.loads(Path(js).read_text())["checks"]
    except (OSError, ValueError, KeyError):
        print(f"PORTE {page.name} : check_render n'a pas pu s'exécuter. NON VÉRIFIÉ.")
        return 2
    finally:
        Path(js).unlink(missing_ok=True)
    bloquants = [dict(c) for c in checks if c["status"] == "RETURN"]
    non_verifie = []

    try:
        m = mesurer(page, largeurs)
    except Exception as exc:
        m = {}
        non_verifie.append(f"débordements et style ({type(exc).__name__})")

    # débordements : tous les éléments, à chaque largeur
    tous = [f"{L} px : {x}" for L, d in m.items() for x in d["deborde"]]
    if tous:
        detail = f"{len(tous)} élément(s) : " + " ; ".join(tous[:6])
        ov = [c for c in bloquants if c["check"].startswith("Débordement horizontal")]
        if ov:
            ov[0]["detail"] = detail
        else:
            bloquants.append({"check": "Débordement horizontal (porte)", "detail": detail})

    alertes, roles_vus = [], {}
    for L, d in m.items():
        ec = d["ecran"]
        nt, nc, na = ec["tailles"], ec["couleurs"], ec["axes"]
        if nt > PLAFOND_TAILLES:
            alertes.append(f"{L} px, premier écran : {nt} tailles de texte (plafond {PLAFOND_TAILLES})")
        if nc > PLAFOND_COULEURS:
            alertes.append(f"{L} px, premier écran : {nc} couleurs de texte (plafond {PLAFOND_COULEURS})")
        if PLAFOND_AXES is not None and na > PLAFOND_AXES:
            alertes.append(f"{L} px, premier écran : {na} axes d'alignement (plafond {PLAFOND_AXES})")
        if ec["inconnues"]:
            non_verifie.append(f"{L} px : couleur de texte non convertie, ex. {ec['inconnues'][0][:40]}")
        if d["inconnues"]:
            non_verifie.append(f"{L} px : {len(set(d['inconnues']))} format(s) de couleur non converti(s), ex. {d['inconnues'][0][:40]}")
        for t, role in d["colores"]:
            if chromatique(t):
                roles_vus.setdefault("#%02x%02x%02x" % tuple(t), set()).add(role)
    # rayons : une seule alerte toutes largeurs confondues (un même défaut vu à 390 et 1440 compte une fois)
    rayons = {}
    for L, d in m.items():
        for x in d.get("rayons", []):
            rayons.setdefault(x.split(" → ")[0].rsplit(", écart", 1)[0], f"{x} ({L} px)")
    if rayons:
        vus = max(d.get("rayons_vus", 0) for d in m.values())
        alertes.append(f"{len(rayons)} rayon(s) emboîté(s) faux sur ~{vus} contrôlé(s) (R intérieur ≈ R extérieur − écart) : " + " ; ".join(list(rayons.values())[:3]))
    sans_role = sorted(k for k, r in roles_vus.items() if None in r)
    inconnu = sorted(k for k, r in roles_vus.items() if any(x and x not in ROLES for x in r))
    if sans_role:
        alertes.append(f"{len(sans_role)} accent(s) sans rôle déclaré : {', '.join(sans_role[:5])}")
    if inconnu:
        alertes.append(f"{len(inconnu)} accent(s) au rôle hors liste (personne, statut, donnee) : {', '.join(inconnu[:5])}")

    finition = []
    for d in m.values():
        for x in nombres(d.get("texte", "")):
            if x not in finition:
                finition.append(x)

    print(f"PORTE {page.name} · mode {a.mode} · {', '.join(map(str, largeurs))} px · tour {tour}/3")
    print(f"BLOQUANTS ({len(bloquants)})" + ("" if bloquants else " : aucun"))
    for c in bloquants:
        print(f"- {c['check']} : {c['detail'][:300]}")
    print(f"ALERTES ({len(alertes)}) → contre-version, jamais refus" if alertes else "ALERTES : aucune")
    for x in alertes:
        print(f"- {x}")
    print(f"FINITION ({len(finition)}) → corrige en direct ; ne compte pas pour l'œil séparé" if finition else "FINITION : aucune")
    for x in finition:
        print(f"- {x}")
    declares = {k: sorted(x for x in r if x) for k, r in roles_vus.items() if any(r)}
    if declares:
        print("RÔLES : " + " ; ".join(f"{k} → {'/'.join(v)}" for k, v in sorted(declares.items())))
    for x in non_verifie:
        print(f"NON VÉRIFIÉ : {x}")
    print("ŒIL SÉPARÉ : " + ("à déclencher en STANDARD (≥2 alertes)" if len(alertes) >= 2 else "non déclenché (0-1 alerte)")
          + " ; toujours en DIRECTION et sur flux sensible")
    if bloquants and tour >= 3:
        print("NON RÉSOLU : bloquant persistant après 3 tours. Arrête la boucle et mets-le en tête du checkpoint.")
    elif bloquants:
        print("→ corrige, recapture, relance la porte.")
    return 1 if bloquants else 0


if __name__ == "__main__":
    sys.exit(main())
