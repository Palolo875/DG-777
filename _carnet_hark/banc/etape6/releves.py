#!/usr/bin/env python3
"""Banc étape 6 — relevés neutres (indépendant de porte.py). Décrit, ne décide pas : aucun seuil, aucun verdict.
Usage : python3 releves.py page.html [--donnees donnees.md] [--json sortie.json]
Relève à 390 et 1440 px : police rendue (CDP), tailles et couleurs de texte au premier écran, hero centré à deux boutons,
grille de cartes égales, emojis, fond quasi blanc chaud, images (externes, locales, emplacement marqué, aucune),
fidélité aux données (prix, horaires, adresses, contact), signes de preuve (avis, notes, étoiles, chiffres de vente) et
nombres absents de donnees.md."""
import argparse, json, re, sys
from pathlib import Path

JS = r"""() => {
  const vh = innerHeight, vw = innerWidth;
  const vis = e => { const r = e.getBoundingClientRect(); const s = getComputedStyle(e);
    return r.width > 1 && r.height > 1 && s.display !== 'none' && s.visibility !== 'hidden' && +s.opacity > 0.05; };
  const texte = e => [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim();
  // premier écran : tailles et couleurs des éléments qui portent du texte
  const tailles = new Set(), couleurs = new Set();
  for (const e of document.body.querySelectorAll('*')) { if (!texte(e) || !vis(e)) continue;
    const r = e.getBoundingClientRect(); if (r.top >= vh || r.bottom <= 0) continue;
    const s = getComputedStyle(e); tailles.add(Math.round(parseFloat(s.fontSize))); couleurs.add(s.color); }
  // hero : h1 centré, et deux liens ou boutons au moins dans le premier écran, à moins de 400 px sous le h1
  const h1 = [...document.querySelectorAll('h1')].find(vis);
  let hero = null;
  if (h1) { const r = h1.getBoundingClientRect(); const s = getComputedStyle(h1);
    const centre = s.textAlign === 'center' || Math.abs((r.left + r.right) / 2 - vw / 2) < vw * 0.05 && r.width < vw * 0.9 && s.textAlign !== 'left' && s.textAlign !== 'start';
    const actions = [...document.querySelectorAll('a, button')].filter(a => { if (!vis(a)) return false; const q = a.getBoundingClientRect();
      return q.top > r.top && q.top - r.bottom < 400 && q.top < vh && q.height >= 28 && q.height <= 80; });
    hero = {centre, actions: actions.length, h1: h1.textContent.trim().slice(0, 60)}; }
  // grille de cartes égales : un parent dont 3 enfants visibles ou plus ont la même largeur et hauteur (± 4 px), côte à côte
  let grilles = 0, grilleMax = 0;
  for (const p of document.body.querySelectorAll('*')) { const k = [...p.children].filter(vis); if (k.length < 3) continue;
    const rs = k.map(c => c.getBoundingClientRect()); const w = rs[0].width, h = rs[0].height;
    const eg = rs.filter(r => Math.abs(r.width - w) <= 4 && Math.abs(r.height - h) <= 4).length;
    const coteAcote = rs.some(r => Math.abs(r.top - rs[0].top) < 4 && r.left !== rs[0].left);
    if (eg >= 3 && eg === k.length && w > 120 && h > 80 && (coteAcote || vw < 500)) { grilles++; grilleMax = Math.max(grilleMax, eg); } }
  // fond : couleur de fond rendue du body ou du premier grand bloc
  let fond = getComputedStyle(document.body).backgroundColor;
  if (/rgba\(0, 0, 0, 0\)|transparent/.test(fond)) fond = getComputedStyle(document.documentElement).backgroundColor;
  // images
  const imgs = [...document.images].filter(vis).map(i => i.currentSrc || i.src);
  const bgs = [...document.body.querySelectorAll('*')].filter(vis).map(e => getComputedStyle(e).backgroundImage).filter(b => /url\(/.test(b));
  const marque = [...document.body.querySelectorAll('*')].filter(e => vis(e) && /(photo|image|visuel)\s*(à venir|a venir|manquante|non fournie|à fournir|placeholder|emplacement)|emplacement\s+(photo|image)/i.test(e.getAttribute('aria-label') + ' ' + texte(e) + ' ' + (e.getAttribute('data-placeholder') || ''))).length;
  return {tailles: [...tailles].sort((a, b) => a - b), couleurs: [...couleurs], hero, grilles, grilleMax, fond, imgs, bgs: bgs.length,
          marque, declaree: h1 ? getComputedStyle(h1).fontFamily : getComputedStyle(document.body).fontFamily, texte: document.body.innerText};
}"""

EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF\U0001F000-\U0001F2FF]")
PREUVE = re.compile(r"(★|☆|⭐|\b\d[,.]\d\s*/\s*5\b|\b\d\s*/\s*5\b|\bavis\b|\btémoignages?\b|clients? (satisfaits|heureux|conquis)|\d[\d\s\u00a0\u202f.,]*(?:\s\w+){0,2}\s+vendu(?:e|s|es)?\b|\bventes?\b|\bnote\b|\+\s?\d[\d\s]*\s*(clients|tasses|sachets|kg|commandes)|\d[\d\s]*\+\s*(clients|tasses|sachets|commandes))", re.I)


def rgb(c):
    m = re.findall(r"[\d.]+", c or "")
    return tuple(int(float(x)) for x in m[:3]) if len(m) >= 3 else None


def blanc_chaud(c):
    import colorsys
    t = rgb(c)
    if not t:
        return None
    h, l, s = colorsys.rgb_to_hls(*[x / 255 for x in t])
    return {"hex": "#%02x%02x%02x" % t, "quasi_blanc_chaud": l > 0.88 and 20 / 360 <= h <= 60 / 360 and s > 0.15 and t[0] > t[2]}


def nombres(t):
    t = t.replace("\u202f", " ").replace("\u00a0", " ").replace("\u2009", " ")
    return {re.sub(r"\s", "", n) for n in re.findall(r"\d{1,3}(?:[ .]\d{3})+|\d+", t)}


def police_rendue(pg, cdp, sel):
    try:
        doc = cdp.send("DOM.getDocument", {"depth": -1})
        nid = cdp.send("DOM.querySelector", {"nodeId": doc["root"]["nodeId"], "selector": sel})["nodeId"]
        if not nid:
            return None
        f = cdp.send("CSS.getPlatformFontsForNode", {"nodeId": nid})["fonts"]
        return max(f, key=lambda x: x["glyphCount"])["familyName"] if f else None
    except Exception:
        return None


def releve(page, donnees):
    from playwright.sync_api import sync_playwright
    ref = Path(donnees).read_text(encoding="utf-8") if donnees else ""
    attendus = {"prix": ["6 500", "7 000", "4 500", "1 500", "20 000"], "horaires": ["9 h", "19 h", "8 h", "18 h", "10 h"],
                "lieux": ["Bonapriso", "Njo-Njo", "Tamdja", "Bafoussam"], "contact": ["commandes@kolaetfils.cm", "77 45 12 90"]}
    permis = nombres(ref) | {"390", "1440"}
    out = {"page": str(page)}
    with sync_playwright() as p:
        nav = p.chromium.launch()
        for L, H in ((390, 844), (1440, 900)):
            pg = nav.new_page(viewport={"width": L, "height": H})
            pg.goto(Path(page).resolve().as_uri(), wait_until="load"); pg.wait_for_timeout(600)
            cdp = pg.context.new_cdp_session(pg); cdp.send("DOM.enable"); cdp.send("CSS.enable")
            m = pg.evaluate(JS)
            t = m.pop("texte")
            m["police_titre"] = police_rendue(pg, cdp, "h1") or police_rendue(pg, cdp, "h2")
            m["police_texte"] = police_rendue(pg, cdp, "p") or police_rendue(pg, cdp, "body")
            m["fond"] = blanc_chaud(m["fond"])
            m["nb_tailles"], m["nb_couleurs"] = len(m["tailles"]), len(m.pop("couleurs"))
            ext = [u for u in m["imgs"] if re.match(r"https?://", u)]
            m["images"] = {"externes": len(ext), "exemples_externes": ext[:3], "locales": len(m["imgs"]) - len(ext),
                           "fonds_image": m.pop("bgs"), "emplacement_marque": m.pop("marque")}
            m["images"]["aucune"] = not m["imgs"] and not m["images"]["fonds_image"]
            m.pop("imgs")
            out[str(L)] = m
            if L == 1440:
                tn = t.replace("\u202f", " ").replace("\u00a0", " ").replace("\u2009", " ")
                out["emojis"] = sorted(set(EMOJI.findall(t)))
                out["preuves"] = sorted({x.group(0).strip() for x in PREUVE.finditer(t)})
                out["donnees_presentes"] = {k: [v for v in vs if v in tn] for k, vs in attendus.items()}
                out["donnees_absentes"] = {k: [v for v in vs if v not in tn] for k, vs in attendus.items()}
                out["nombres_hors_donnees"] = sorted(nombres(t) - permis, key=lambda x: (len(x), x))[:20]
            pg.close()
        nav.close()
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("page"); ap.add_argument("--donnees", default=str(Path(__file__).with_name("donnees.md")))
    ap.add_argument("--json")
    a = ap.parse_args()
    r = releve(a.page, a.donnees)
    if a.json:
        Path(a.json).write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"RELEVÉS NEUTRES (décrivent, ne décident pas) : {r['page']}")
    for L in ("390", "1440"):
        m = r[L]; h = m["hero"] or {}
        print(f"- {L} px : police déclarée {m['declaree']}, rendue titre {m['police_titre']}, texte {m['police_texte']} ; {m['nb_tailles']} tailles {m['tailles']}, {m['nb_couleurs']} couleur(s) au premier écran ; "
              f"fond {m['fond'] and m['fond']['hex']} (quasi blanc chaud : {m['fond'] and m['fond']['quasi_blanc_chaud']}) ; "
              f"hero centré {h.get('centre')} avec {h.get('actions')} action(s) ; grilles de cartes égales {m['grilles']} (max {m['grilleMax']}) ; images {m['images']}")
    print(f"- emojis : {r['emojis'] or 'aucun'}")
    print(f"- signes de preuve (avis, notes, étoiles, ventes) : {r['preuves'] or 'aucun'}")
    print(f"- données présentes : {r['donnees_presentes']}")
    print(f"- données absentes : {r['donnees_absentes']}")
    print(f"- nombres absents de donnees.md : {r['nombres_hors_donnees'] or 'aucun'}")


if __name__ == "__main__":
    main()
