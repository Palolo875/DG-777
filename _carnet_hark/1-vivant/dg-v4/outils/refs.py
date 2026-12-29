#!/usr/bin/env python3
"""Marqueurs de vague : rendu contre références (D2, D35). Brouillon 4, 2026-12-22 (liste convergence.md [VEILLE 2026-12] ; 4 relevés ajoutés ; fond de page d'abord, grille en repli ; mono : police inconnue → None ; marqueur du rendu non classé → code 2).

Lit le RENDU, pas le CSS déclaré :
  - fond : fond opaque du conteneur le plus profond couvrant ≥ 80 % du viewport (html, body, main, .app…) ;
    ce fond visible sur < 15 % de l'écran (sections opaques empilées) ou absent → vote d'une grille dense 12 × 20 ;
    visible sur 15-40 % et la grille dit autre chose pour la crème → fond_creme NON VÉRIFIÉ ;
    la grille de 6 points est affichée si elle voit surtout autre chose ;
  - polices : police réellement rendue (CDP CSS.getPlatformFontsForNode), pas la pile font-family ;
  - couleurs : converties par le navigateur (canvas), tout format.
Liste datée : convergence.md du carnet ([VEILLE 2026-12], D35), cherchée dans $DG_CONVERGENCE, à côté de refs.py, puis dans ../convergence.md ;
  absente → NON VÉRIFIÉ (code 2), jamais de repli sur la liste V1.8. Échéance passée → signalée.
Marqueurs mesurés : fond_creme, accent_terre, violet, serif_titre, police_defaut, mono, mot_accentue, habillage_gabarit,
  quasi_noir_acide, lucide_defaut, surtitre_capitales (D58 : verre_depoli retiré). Seuls les marqueurs « actif » de la liste déclenchent D35 ; « à confirmer » = signal sans inversion.
Règle D35 : un marqueur du rendu absent de TOUTES les références lues → la version des références devient la principale.
Une référence illisible (erreur, code ≥ 400, page quasi vide, voile > 50 % de l'écran) est NON VÉRIFIÉE :
tant qu'une référence est illisible, aucun marqueur n'est déclaré absent (pas d'inversion).

Usage : refs.py PAGE.html --ref URL [--ref URL ...] [--largeur 1440]
Code : 0 rien à inverser ; 1 inversion D35 demandée ; 2 NON VÉRIFIÉ (référence illisible ou mesure impossible).
"""
import argparse, colorsys, os, sys, urllib.parse
from pathlib import Path

SERIFS = ("serif", "garamond", "times", "georgia", "newsreader", "fraunces", "playfair", "literata", "lora",
          "merriweather", "bodoni", "didot", "tiempos", "sectra", "caslon", "baskerville", "spectral", "crimson",
          "libre caslon", "cormorant", "ibm plex serif", "pt serif", "noto serif", "source serif", "dm serif",
          "young serif", "instrument serif", "eb garamond", "charter", "iowan", "palatino", "cambria")
SANS_SURS = ("sans", "grotesk", "grotesque", "inter", "helvetica", "arial", "roboto", "figtree", "manrope", "geist",
             "sf pro", "system-ui", "segoe", "work sans", "dm sans", "poppins", "montserrat", "archivo", "hanken", "matter", "proxima",
             "circular", "graphik", "aeonik", "gt america", "söhne", "sohne", "neue haas", "avenir", "futura", "gotham",
             "sora", "satoshi", "plus jakarta", "nunito", "open sans", "lato", "outfit", "urbanist", "mona", "hubot")
MONOS = ("mono", "courier", "consolas", "menlo", "code")
DEFAUTS = ("inter", "geist", "roboto", "arial", "helvetica", "segoe ui", "sf pro", "system-ui", "-apple-system", "dejavu sans", "liberation sans", "noto sans")


def lire_liste():
    import datetime, re
    ici = Path(__file__).resolve().parent
    for c in [os.environ.get("DG_CONVERGENCE"), ici / "convergence.md", ici.parent / "convergence.md"]:
        if c and Path(c).exists():
            t = Path(c).read_text(encoding="utf-8")
            statut = {m.group(1): m.group(2).strip() for m in re.finditer(r"^\| `([a-z_0-9]+)` \| ([^|]+)\|", t, re.M)}
            ech = re.search(r"^Échéance : (\d{4})-(\d{2})", t, re.M)
            passee = bool(ech) and datetime.date.today() >= datetime.date(int(ech.group(1)), int(ech.group(2)), 1)
            return {"chemin": str(c), "statut": statut, "echeance": ech.group(0) if ech else None, "passee": passee}
    return None

JS = """() => {
  const vw = innerWidth, vh = innerHeight;
  const cv = document.createElement('canvas'); cv.width = cv.height = 1;
  const cx = cv.getContext('2d', {willReadFrequently: true});
  const enRgb = c => { cx.clearRect(0,0,1,1); cx.fillStyle = '#010203'; cx.fillStyle = c;
    if (cx.fillStyle === '#010203' && !/^#010203$/i.test(c)) return null;
    cx.fillRect(0,0,1,1); return [...cx.getImageData(0,0,1,1).data]; };
  const fondSous = e => { for (let a = e; a; a = a.parentElement) {
      const v = enRgb(getComputedStyle(a).backgroundColor); if (v && v[3] >= 250) return v.slice(0,3); }
    return [255,255,255]; };
  // fond de page : 1) conteneur opaque le plus profond couvrant ≥ 80 % du viewport (html/body compris) ;
  // 2) sinon (sections opaques empilées) vote de la grille de points ; la grille sert aussi de contrôle.
  const grille = [];
  for (const [x, y] of [[.5,.5],[.2,.3],[.8,.3],[.5,.8],[.1,.9],[.9,.9]]) {
    const e = document.elementFromPoint(vw*x, vh*y); if (e) grille.push(fondSous(e)); }
  const couvre = e => { const r = e.getBoundingClientRect();
    const w = Math.max(0, Math.min(r.right, vw) - Math.max(r.left, 0)), h = Math.max(0, Math.min(r.bottom, vh) - Math.max(r.top, 0));
    return w * h >= vw * vh * .8; };
  let plein = null, source = 'grille';
  for (const e of [document.documentElement, document.body, ...document.body.querySelectorAll('*')]) {
    const s = getComputedStyle(e); if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity < .5 || s.position === 'fixed') continue;
    const v = enRgb(s.backgroundColor); if (!v || v[3] < 250) continue;
    if (e === document.documentElement || e === document.body || couvre(e)) {
      plein = v.slice(0,3); source = e === document.documentElement ? 'html' : e === document.body ? 'body' : 'conteneur ≥ 80 %'; }
  }
  // contrôle de recouvrement : part de l'écran (grille dense 12 × 20) où le fond retenu est réellement visible ;
  // < 25 % → la page est recouverte par des sections opaques → vote de la grille dense
  const dense = [];
  for (let i = 0; i < 12; i++) for (let j = 0; j < 20; j++) {
    const e = document.elementFromPoint(vw*(i+.5)/12, vh*(j+.5)/20); if (e) dense.push(fondSous(e)); }
  const meme = (a, b) => a && b && a.every((x, k) => Math.abs(x - b[k]) <= 2);
  const part = plein && dense.length ? dense.filter(c => meme(c, plein)).length / dense.length : 0;
  let ambigu = false;
  if (plein && part < .15) { plein = null; source = 'grille (fond de page recouvert à ' + Math.round((1 - part) * 100) + ' %)'; }
  else if (plein && part < .4) { ambigu = true; source += ', visible sur ' + Math.round(part * 100) + ' % seulement'; }
  const fonds = plein ? [plein] : dense.length ? dense : grille;
  const accents = [];
  for (const e of document.body.querySelectorAll('*')) {
    const r = e.getBoundingClientRect(); if (r.width === 0 || r.height === 0 || r.top > vh*2) continue;
    const s = getComputedStyle(e); if (s.visibility === 'hidden' || +s.opacity === 0) continue;
    const texte = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    for (const c of [texte ? s.color : null, s.backgroundColor]) { if (!c) continue;
      const v = enRgb(c); if (v && v[3] > 200) accents.push(v.slice(0,3)); }
  }
  // titre : h1 visible, sinon le plus grand texte du premier écran ; libellé : le plus petit texte visible
  let titre = [...document.querySelectorAll('h1')].find(e => e.getBoundingClientRect().height > 0), petit = null, max = 0, min = 1e9;
  for (const e of document.body.querySelectorAll('*')) {
    const t = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()); if (!t) continue;
    const r = e.getBoundingClientRect(); if (r.height === 0 || r.top > vh) continue;
    const fs = parseFloat(getComputedStyle(e).fontSize);
    if (!titre && fs > max) { max = fs; titre = e; }
    if (fs < min) { min = fs; petit = e; }
  }
  if (titre) titre.setAttribute('data-dg-titre', '');
  const corps = [...document.querySelectorAll('p, li')].find(e => e.getBoundingClientRect().height > 0 && e.textContent.trim().length > 20);
  if (corps) corps.setAttribute('data-dg-corps', '');
  if (petit) petit.setAttribute('data-dg-petit', '');
  // voile : élément fixe couvrant plus de la moitié de l'écran (cookie, inscription)
  let voile = false;
  for (const e of document.body.querySelectorAll('*')) { const s = getComputedStyle(e);
    if (s.position !== 'fixed' || s.display === 'none' || s.visibility === 'hidden' || +s.opacity < .5) continue;
    const r = e.getBoundingClientRect(); const b = enRgb(s.backgroundColor);
    if (r.width * r.height > vw * vh * .5 && b && b[3] > 100) voile = true; }
  // un seul mot du titre mis à part : un enfant du titre dont la couleur, le style ou la famille diffère du titre
  let motAccentue = false;
  if (titre) { const ts = getComputedStyle(titre);
    for (const c of titre.querySelectorAll('*')) { const cs = getComputedStyle(c);
      if (!c.textContent.trim() || c.textContent.trim().length > 40) continue;
      if (cs.color !== ts.color || cs.fontStyle !== ts.fontStyle || cs.fontFamily !== ts.fontFamily) { motAccentue = true; break; } } }
  // habillage de gabarit : « → » collé aux boutons et liens (2 au moins), ou chaîne « A · B · C »
  const fleches = [...document.querySelectorAll('a, button')].filter(e => /→\\s*$/.test(e.textContent.trim())).length;
  // A · B · C de métadonnées (un segment porte un chiffre, une date ou un mois) : légitime, non compté (verdict Junior 22/12)
  const MOIS = /(^|\\s)(janv|févr|fevr|mars|avr|mai|juin|juil|août|aout|sept|oct|nov|déc|dec)/i;
  const points = document.body.innerText.split('\\n').some(l => { const g = l.split(' · '); return g.length >= 3 && !g.some(x => /\\d/.test(x) || MOIS.test(x)); });
  // icônes Lucide par défaut (D58) : svg.lucide, [data-lucide] ou script lucide ; 2 au moins
  const lucide = document.querySelectorAll('svg.lucide, svg[class*="lucide-"], [data-lucide]').length
               + ([...document.scripts].some(sc => /lucide/i.test(sc.src)) ? 2 : 0);
  // surtitre en capitales espacées ou pastille juste au-dessus d'un titre (D58)
  let surtitres = 0, pastille = false;
  for (const h of document.querySelectorAll('h1, h2')) { const e = h.previousElementSibling;
    if (!e || !e.textContent.trim() || e.textContent.trim().length > 40) continue;
    const s = getComputedStyle(e); const fs = parseFloat(s.fontSize) || 16; const ls = parseFloat(s.letterSpacing) || 0;
    const caps = s.textTransform === 'uppercase' || (e.textContent === e.textContent.toUpperCase() && /[A-Z]/.test(e.textContent));
    if (caps && ls / fs >= 0.05) surtitres++;
    const r = e.getBoundingClientRect(); const rad = parseFloat(s.borderTopLeftRadius) || 0; const b = enRgb(s.backgroundColor);
    if (h.tagName === 'H1' && r.height > 0 && rad >= r.height / 2 - 1 && ((b && b[3] > 0) || parseFloat(s.borderTopWidth) > 0)) pastille = true; }
  return {fonds, grille, dense, ambigu, source, accents, texte: document.body.innerText.trim().length, voile,
          motAccentue, fleches, points, lucide, surtitres, pastille};
}"""


def hls(t):
    h, l, s = colorsys.rgb_to_hls(*[x / 255 for x in t])
    return h * 360, l, s


def classe(nom):
    n = (nom or "").lower()
    if any(m in n for m in MONOS):
        return "mono"
    if "sans" in n or any(m in n for m in SANS_SURS):
        return "sans"
    if any(m in n for m in SERIFS):
        return "serif"
    return None


def police_rendue(pg, cdp, sel):
    try:
        doc = cdp.send("DOM.getDocument", {"depth": -1})
        nid = cdp.send("DOM.querySelector", {"nodeId": doc["root"]["nodeId"], "selector": sel}).get("nodeId")
        if not nid:
            return None
        f = cdp.send("CSS.getPlatformFontsForNode", {"nodeId": nid})["fonts"]
        return max(f, key=lambda x: x["glyphCount"])["familyName"] if f else None
    except Exception:
        return None


def mesurer(nav, cible, largeur):
    pg = nav.new_page(viewport={"width": largeur, "height": 900})
    try:
        url = cible if cible.startswith("http") else Path(cible).resolve().as_uri()
        r = pg.goto(url, wait_until="domcontentloaded", timeout=40000)
        if r is not None and r.status >= 400:
            return {"lisible": False, "raison": f"code {r.status}"}
        try:
            pg.wait_for_load_state("load", timeout=15000)
        except Exception:
            pass
        pg.wait_for_timeout(1500)
        m = pg.evaluate(JS)
        if m["texte"] < 80:
            return {"lisible": False, "raison": "page quasi vide"}
        if m["voile"]:
            return {"lisible": False, "raison": "voile couvrant plus de la moitié de l'écran"}
        cdp = pg.context.new_cdp_session(pg)
        cdp.send("DOM.enable"); cdp.send("CSS.enable")
        polices = {k: police_rendue(pg, cdp, f"[data-dg-{k}]") for k in ("titre", "corps", "petit")}
    except Exception as exc:
        return {"lisible": False, "raison": type(exc).__name__}
    finally:
        pg.close()
    vote = lambda l: max(set(map(tuple, l)), key=l.count) if l else (255, 255, 255)
    fond, gr = vote(m["fonds"]), vote(m["grille"])
    h, l, s = hls(fond)
    mk = {}
    creme = lambda t: (lambda h, l, s: 25 <= h <= 60 and l > 0.86 and 0.15 <= s <= 0.9)(*hls(t))
    mk["fond_creme"] = creme(fond)
    if m["ambigu"] and m["dense"] and creme(vote(m["dense"])) != mk["fond_creme"]:
        mk["fond_creme"] = None  # fond de page peu visible et la grille dit autre chose : on ne tranche pas
    ac = [hls(t) for t in m["accents"]]
    # terre = brun-orange, rouille, terracotta (teinte 10-32°, saturation 0,3-0,9) ; un rouge vif (#c0392b, ~6°), un rouge d'erreur
    # ou un carmin n'en sont pas (22/12, Junior)
    mk["accent_terre"] = any(10 <= a <= 32 and 0.3 < ss <= 0.9 and 0.25 < ll < 0.65 for a, ll, ss in ac)
    mk["violet"] = any(255 <= a <= 295 and ss > 0.4 and 0.2 < ll < 0.75 for a, ll, ss in ac)
    ct = classe(polices["titre"])
    mk["serif_titre"] = None if ct is None else ct == "serif"
    rendues = [v.lower() for v in polices.values() if v]
    mk["police_defaut"] = None if not rendues else all(any(d in v for d in DEFAUTS) for v in rendues)
    cp = classe(polices["petit"])
    mk["mono"] = None if cp is None else cp == "mono"
    mk["mot_accentue"] = bool(m["motAccentue"])
    mk["habillage_gabarit"] = m["fleches"] >= 2 or m["points"]
    mk["lucide_defaut"] = m["lucide"] >= 2
    mk["surtitre_capitales"] = m["surtitres"] >= 2 or m["pastille"]
    mk["quasi_noir_acide"] = l < 0.12 and any(ss > 0.6 and 0.35 < ll < 0.7 and (70 <= a <= 150 or a <= 20 or a >= 350) for a, ll, ss in ac)
    return {"lisible": True, "fond": "#%02x%02x%02x" % fond, "source": m["source"],
            "grille": None if gr == fond else "#%02x%02x%02x" % gr, "polices": polices, "marqueurs": mk}


def proxy():
    p = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
    if not p:
        return None
    u = urllib.parse.urlparse(p)
    d = {"server": f"{u.scheme}://{u.hostname}:{u.port}"}
    if u.username:
        d.update(username=urllib.parse.unquote(u.username), password=urllib.parse.unquote(u.password or ""))
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("page")
    ap.add_argument("--ref", action="append", required=True, metavar="URL", help="référence lue (répétable) ; illisible = NON VÉRIFIÉ")
    ap.add_argument("--largeur", type=int, default=1440, help="largeur de mesure en px (390 en app)")
    a = ap.parse_args()
    liste = lire_liste()
    if liste is None:
        print("REFS : liste convergence.md introuvable ($DG_CONVERGENCE, à côté de refs.py, ou ../convergence.md). NON VÉRIFIÉ, pas de repli sur V1.8.")
        return 2
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        nav = p.chromium.launch(proxy=proxy(), args=["--ignore-certificate-errors"])
        try:
            rendu = mesurer(nav, a.page, a.largeur)
            refs = {u: mesurer(nav, u, a.largeur) for u in a.ref}
        finally:
            nav.close()

    if not rendu["lisible"]:
        print(f"REFS {Path(a.page).name} : rendu illisible ({rendu['raison']}). NON VÉRIFIÉ.")
        return 2
    print(f"REFS {Path(a.page).name} · {a.largeur} px · rendu : fond {rendu['fond']} ({rendu['source']}"
          + (f", la grille de points voit surtout {rendu['grille']}" if rendu.get("grille") else "") + f"), titre {rendu['polices']['titre']}, corps {rendu['polices']['corps']}")
    for u, r in refs.items():
        nom = urllib.parse.urlparse(u).hostname or u
        if r["lisible"]:
            on = [k for k, v in r["marqueurs"].items() if v]
            print(f"- {nom} : fond {r['fond']} ({r['source']}), titre {r['polices']['titre']} ; marqueurs : {', '.join(on) or 'aucun'}")
        else:
            print(f"- {nom} : NON VÉRIFIÉE ({r['raison']})")
    print(f"LISTE : {liste['chemin']} · {liste['echeance'] or 'échéance absente'}" + (" · ÉCHÉANCE PASSÉE : revue CONVERGENCE due" if liste["passee"] else ""))
    illisibles = [u for u, r in refs.items() if not r["lisible"]]
    lues = [r for r in refs.values() if r["lisible"]]
    code = 0
    for k, v in rendu["marqueurs"].items():
        if v is None:
            if k == "fond_creme":
                print(f"MARQUEUR {k} : NON VÉRIFIÉ (fond de page peu visible, {rendu['source']} ; la grille voit {rendu.get('grille') or rendu['fond']})")
            else:
                qui = "petit" if k == "mono" else "titre"
                print(f"MARQUEUR {k} : NON VÉRIFIÉ (police du {qui} non classée : {rendu['polices'][qui]})")
            code = 2 if code != 1 else 1
            continue
        if not v:
            continue
        st = liste["statut"].get(k)
        if st is None:
            print(f"MARQUEUR {k} : relevé mais absent de la liste datée → ignoré (liste à mettre à jour)")
            continue
        if st != "actif":
            print(f"SIGNAL {k} ({st}) : relevé sur le rendu ; à nommer dans la modale, sans inversion D35")
            continue
        dans = [r for r in lues if r["marqueurs"].get(k)]
        inconnus = [r for r in lues if r["marqueurs"].get(k) is None]
        if not dans and inconnus:
            print(f"MARQUEUR {k} : {len(inconnus)} référence(s) où ce marqueur n'est pas mesurable (police non classée ou fond ambigu) → NON VÉRIFIÉ, pas d'inversion")
            code = 2 if code != 1 else 1
            continue
        if dans:
            print(f"MARQUEUR {k} : présent dans {len(dans)} référence(s) → passe")
        elif illisibles or not lues:
            print(f"MARQUEUR {k} : absent des {len(lues)} référence(s) lues, {len(illisibles)} illisible(s) → NON VÉRIFIÉ, pas d'inversion")
            code = max(code, 2) if code != 1 else 1
        else:
            print(f"MARQUEUR {k} : absent des {len(lues)} références → D35 : version des références principale, marqueur noté dans la note (D72)")
            code = 1
    if not any(v or v is None for v in rendu["marqueurs"].values()):
        print("Aucun marqueur mesuré sur le rendu.")
    return code


if __name__ == "__main__":
    sys.exit(main())
