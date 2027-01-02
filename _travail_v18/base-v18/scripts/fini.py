#!/usr/bin/env python3
"""fini.py PAGE.html [--json] — l'inachevé (pièce 7, D85). Rendu à 390 et 1440 px, 0 jeton.
BLOQUANT (faits mécaniques) :
  - mot d'inachevé visible : à fournir, à renseigner, à compléter, à venir (seul), lorem, TODO, XXX, [nom…], exemple.com ;
  - image cassée : <img> visible dont naturalWidth vaut 0 après chargement.
ALERTE :
  - lien ou bouton sans effet : le harnais clique (lien « # » ou vide, bouton hors formulaire) et observe 600 ms :
    DOM, adresse ou ancre, popover ou dialog ouvert, éléments masqués, et pour un lien le défilement (parti de 600 px).
    Aucun effet : alerte (un effet réseau seul n'est pas vu ; le focus seul ne compte pas) ;
  - note de source dans le texte (« source : », « d'après ») : une source citée honnêtement n'est pas un défaut ;
  - bloc visible de 120 px de haut ou plus sans texte, image, SVG, canvas, vidéo ni fond image ;
  - titre h1 ou h2 de plus de 4 lignes ;
  - défauts mobiles (défaut n°7, D128) : image principale réduite en bande à 390 px, action d'en-tête visible
    à 1440 px et masquée à 390 px, lien d'évitement qui dépasse hors focus.
QUESTION POUR L'ŒIL : phrase spatiale (ci-dessous, ci-dessus, à gauche, à droite, côte à côte, ci-contre) :
  vérifier la mise en page à chaque largeur, ne pas supprimer la phrase d'office.
Code : 0 sans bloquant, 1 bloquant, 2 panne.
"""
import json, re, sys
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); import horloge  # noqa: F401  D93 : heure figée pour tout rendu
from pathlib import Path

INACHEVE = re.compile(r"\bà (?:fournir|renseigner|compléter|définir|confirmer)\b|\blorem\b|\bipsum\b|\bTODO\b|\bXXX\b|\[(?:nom|prix|adresse|texte|titre|photo|image)[^\]]*\]|\bexemple\.com\b|\bexample\.com\b", re.I)
SOURCE = re.compile(r"\bsource\s*:|\bd'après (?:la|le|les) (?:page|site|fiche)", re.I)
SPATIAL = re.compile(r"\bci-(?:dessous|dessus|contre)\b|\bà (?:gauche|droite)\b|\bcôte à côte\b", re.I)

JS = r"""() => {
  const vis = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && +s.opacity > 0.05; };
  const out = {texte: document.body.innerText, cassees: [], vides: [], titres: [], bandes: [], header_actions: [], skip_depasse: []};
  for (const i of document.images) if (vis(i) && i.complete && i.naturalWidth === 0) out.cassees.push(i.getAttribute('src') || '(sans src)');
  const nom = e => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (e.classList[0] ? '.' + e.classList[0] : '');
  for (const e of document.querySelectorAll('body div, body section, body figure, body article, body aside')) {
    if (!vis(e)) continue; const r = e.getBoundingClientRect(); if (r.height < 120 || r.width < 120) continue;
    if (e.innerText.trim()) continue;
    if (e.querySelector('img,svg,canvas,video,picture,iframe,input,select,textarea')) continue;
    let fond = false; for (const x of [e, ...e.querySelectorAll('*')]) if (getComputedStyle(x).backgroundImage !== 'none') { fond = true; break; }
    if (fond) continue;
    if ([...e.children].some(c => vis(c) && c.getBoundingClientRect().height >= 120)) continue;  // le plus petit bloc vide seulement
    out.vides.push(nom(e) + ' ' + Math.round(r.width) + '×' + Math.round(r.height));
  }
  for (const h of document.querySelectorAll('h1,h2')) { if (!vis(h)) continue;
    const s = getComputedStyle(h), lh = parseFloat(s.lineHeight) || parseFloat(s.fontSize) * 1.2;
    const n = Math.round(h.getBoundingClientRect().height / lh); if (n > 4) out.titres.push(h.innerText.trim().slice(0, 40) + ' (' + n + ' lignes)'); }

  for (const i of document.images) {
    if (!vis(i) || i.closest('header,footer')) continue;
    const r = i.getBoundingClientRect();
    const natR = i.naturalHeight ? i.naturalWidth / i.naturalHeight : 0;
    if (innerWidth <= 420 && r.width >= 200 && r.height > 0 && r.height < 160 && (r.width / r.height) >= 2.4 && natR < 2.4) {
      out.bandes.push((i.getAttribute('src') || '(image)') + ' (' + Math.round(r.width) + '×' + Math.round(r.height) + ' px)');
    }
  }
  const hdr = document.querySelector('header, [role="banner"]');
  if (hdr) {
    for (const a of hdr.querySelectorAll('a, button')) {
      if (a.closest('nav')) continue;
      const href = (a.getAttribute('href') || '').trim();
      if (a === hdr.querySelector('a') && ['#', '#contenu', '#main', '/', 'index.html'].includes(href)) continue;
      const txt = (a.innerText || a.getAttribute('aria-label') || '').trim().slice(0, 40);
      if (txt && vis(a)) out.header_actions.push(txt + '|' + href);
    }
  }
  for (const a of document.querySelectorAll('a[href^="#"]')) {
    const s = getComputedStyle(a), r = a.getBoundingClientRect();
    if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity <= 0.05) continue;
    if ((s.clip && s.clip !== 'auto') || /inset|rect/.test(s.clipPath || '')) continue;
    if ((s.position === 'absolute' || s.position === 'fixed') && r.top < -2 && r.bottom > 0.5 && r.width > 4) {
      const txt = (a.innerText || a.getAttribute('aria-label') || 'lien').trim().slice(0, 40);
      out.skip_depasse.push('« ' + txt + ' » dépasse de ' + (Math.round(r.bottom * 10) / 10) + ' px hors focus');
    }
  }
  return out; }"""

CIBLES = r"""() => { const vis = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none'; };
  const l = [...document.querySelectorAll('a,button')].filter(vis).filter(e => e.tagName === 'A'
    ? ['', '#'].includes((e.getAttribute('href') || '').trim()) : !e.closest('form'));
  return l.slice(0, 25).map((e, i) => { e.setAttribute('data-fini', i); return [i, (e.innerText || e.getAttribute('aria-label') || e.tagName).trim().slice(0, 30)]; }); }"""
ETAT = r"""() => [document.body.innerHTML.replace(/ data-fini="\d+"/g, ''), location.href.replace(/#$/, ''),
  document.querySelectorAll(':popover-open, dialog[open]').length, '',
  [...document.querySelectorAll('[aria-expanded]')].map(e => e.getAttribute('aria-expanded')).join(','),
  [...document.querySelectorAll('body *')].filter(e => getComputedStyle(e).display === 'none').length]"""  # focus et défilement seuls ne comptent pas


def inerte(b, url, w):
    pg = b.new_page(viewport={"width": w, "height": 900})
    pg.goto(url, wait_until="load"); pg.wait_for_timeout(300)
    cibles = pg.evaluate(CIBLES); pg.close()
    morts = []
    for i, nom in cibles:
        pg = b.new_page(viewport={"width": w, "height": 900})
        pg.goto(url, wait_until="load"); pg.wait_for_timeout(300); pg.evaluate(CIBLES)
        lien = pg.evaluate(f'() => document.querySelector(\'[data-fini="{i}"]\').tagName === "A"')
        if lien and not pg.evaluate(f'() => !!document.querySelector(\'[data-fini="{i}"]\').closest("header,footer,[role=banner]")'):
            morts.append((nom or "(sans nom)") + " (lien « # » hors en-tête : retour en haut au mieux)"); pg.close(); continue
        if lien:  # un lien « # » remonte en haut : on part de plus bas pour voir cet effet
            pg.evaluate("scrollTo(0, 600)"); pg.wait_for_timeout(100)
        avant = pg.evaluate(ETAT) + ([pg.evaluate("scrollY")] if lien else [])
        try:
            pg.click(f'[data-fini="{i}"]', timeout=1500, no_wait_after=True)
        except Exception:
            pg.close(); continue
        pg.wait_for_timeout(600)
        try:
            apres = pg.evaluate(ETAT) + ([pg.evaluate("scrollY")] if lien else [])
        except Exception:
            apres = None  # navigation : effet
        if apres == avant:
            morts.append(nom or "(sans nom)")
        pg.close()
    return morts


def mesurer(page):
    from playwright.sync_api import sync_playwright
    url = Path(page).resolve().as_uri()
    res = {"BLOQUANT": [], "ALERTE": [], "QUESTION": []}
    with sync_playwright() as p:
        b = p.chromium.launch()
        vu = set()
        hdr_actions = {}
        for w in (390, 1440):
            pg = b.new_page(viewport={"width": w, "height": 900})
            pg.goto(url, wait_until="load"); pg.wait_for_timeout(1200)
            d = pg.evaluate(JS); pg.close()
            def ajoute(niv, regle, txt):
                if (regle, txt) not in vu:
                    vu.add((regle, txt)); res[niv].append({"regle": regle, "largeur": w, "ou": txt})
            for m in INACHEVE.finditer(d["texte"]):
                ajoute("BLOQUANT", "inachevé", m.group(0))
            for s in d["cassees"]:
                ajoute("BLOQUANT", "image cassée", s)
            for m in SOURCE.finditer(d["texte"]):
                ajoute("ALERTE", "note de source dans le texte", d["texte"][max(0, m.start() - 20):m.end() + 30].replace("\n", " "))
            for v in d["vides"]:
                ajoute("ALERTE", "bloc vide", v)
            for t in d["titres"]:
                ajoute("ALERTE", "titre de plus de 4 lignes", t)
            for bd in d.get("bandes", []):
                ajoute("ALERTE", "image réduite en bande à 390 px", bd)
            for sk in d.get("skip_depasse", []):
                ajoute("ALERTE", "lien d'évitement qui dépasse", sk)
            hdr_actions[w] = set(d.get("header_actions", []))
            for m in SPATIAL.finditer(d["texte"]):
                ajoute("QUESTION", "phrase spatiale : la mise en page la tient-elle à cette largeur ?", d["texte"][max(0, m.start() - 30):m.end() + 20].replace("\n", " "))
            for n in inerte(b, url, w):
                ajoute("ALERTE", "lien ou bouton sans effet visible", n)
        for act in sorted(hdr_actions.get(1440, set()) - hdr_actions.get(390, set())):
            txt = act.split("|", 1)[0]
            res["ALERTE"].append({"regle": "action d'en-tête masquée à 390 px", "largeur": 390, "ou": f"« {txt} » visible à 1440 px, absente de l'en-tête à 390 px"})
        b.close()
    return res


def _empreinte_page(page):
    """Charge la fonction unique empreinte_page depuis le parcours.py voisin (D150)."""
    import importlib.util
    voisin = Path(__file__).resolve().parent / "parcours.py"
    existant = sys.modules.get("parcours")
    if existant is not None and getattr(existant, "__file__", None) and Path(existant.__file__).resolve() == voisin:
        return existant.empreinte_page(page)
    spec = importlib.util.spec_from_file_location("_dg_parcours_empreinte", voisin)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.empreinte_page(page)


def main():
    pages = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not pages: print(__doc__); return 2
    # Chemin absolu sans suivre les liens symboliques, comme empreinte_page et trace (D150).
    page = Path(_os.path.abspath(pages[0]))
    if not page.is_file():
        print(f"FINI {pages[0]} : page introuvable. NON VÉRIFIÉ.", file=sys.stderr)
        return 2
    try:
        emp = _empreinte_page(page)
        r = mesurer(pages[0])
    except Exception as e:
        print(f"FINI : PANNE ({type(e).__name__}) : NON VÉRIFIÉ", file=sys.stderr); return 2
    verdict = {"page": page.name, "empreinte": emp, **r}
    (page.parent / f"fini-verdict-{page.stem}.json").write_text(json.dumps(verdict, ensure_ascii=False, indent=1), encoding="utf-8")
    if "--json" in sys.argv:
        print(json.dumps(r, ensure_ascii=False, indent=1))
    else:
        for niv in ("BLOQUANT", "ALERTE", "QUESTION"):
            for x in r[niv]: print(f"{niv} {x['regle']} ({x['largeur']} px) : {x['ou']}")
        print(f"FINI : {len(r['BLOQUANT'])} bloquant(s), {len(r['ALERTE'])} alerte(s), {len(r['QUESTION'])} question(s) pour l'œil")
    return 1 if r["BLOQUANT"] else 0


if __name__ == "__main__":
    sys.exit(main())
