#!/usr/bin/env python3
"""etats.py PAGE.html [--captures DOSSIER] [--json] — états provoqués par le harnais (pièce 6, D83). 0 jeton.
Remplace le « NON SIMULÉ » de la porte. Pour chaque état : APPLICABLE ou NON APPLICABLE, puis RÉUSSI / ÉCHEC /
NON VÉRIFIÉ, avec capture à 390 px. Un ÉCHEC revient une fois à l'agent ; ce qui reste va dans la note.
  Chargement  si formulaire ou fetch/XHR : réseau ralenti (2,5 s), envoi ; un repère visible (aria-busy, role=status
              ou progressbar, bouton désactivé ou relibellé), page non vide.
  Erreur      si formulaire ou fetch/XHR : requêtes coupées, envoi ; un message (role=alert ou aria-live) et une issue
              (bouton ou lien visible et actif).
  Hors-ligne  si formulaire ou fetch/XHR : réseau coupé après chargement, envoi ; contenu lisible ou message.
  Sans JS     toujours : le contenu essentiel (titre h1 et ≥ 50 % du texte de la page normale) reste lisible.
  Mouvement   si la page anime : prefers-reduced-motion: reduce ; ni déplacement ni changement d'échelle ;
              un fondu (opacité seule) ≤ 400 ms est permis.
  Vide        si la page lit __etat : window.__etat = "vide" posé avant tout script ; le texte change et une
              action (bouton ou lien) est visible. Sinon NON VÉRIFIÉ.
  Contenu long toujours : le harnais double les titres, paragraphes et listes (hors nav, en-tête, pied, boutons, liens) ;
              rien ne déborde à 390.
Une image chargée au défilement ne compte pas comme un appel.
"""
import json, re, sys
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); import horloge  # noqa: F401  D93 : heure figée pour tout rendu
from pathlib import Path

REPERE = r"""() => { const v = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e);
  return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none'; };
 const busy = [...document.querySelectorAll('[aria-busy=true],[role=status],[role=progressbar],progress,[data-chargement]')].some(v);
 const btn = [...document.querySelectorAll('button[disabled],button[aria-disabled=true],input[type=submit][disabled]')].some(v);
 return {repere: busy || btn || window.__relibelle === true, texte: document.body.innerText.trim().length}; }"""
MESSAGE = r"""() => { const v = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e);
  return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none'; };
 const msg = [...document.querySelectorAll('[role=alert],[aria-live]')].filter(v).some(e => e.innerText.trim().length > 3);
 const issue = [...document.querySelectorAll('button:not([disabled]),a[href]')].some(v);
 return {message: msg, issue, texte: document.body.innerText.trim().length}; }"""
ANIM = r"""() => document.getAnimations().map(a => { const ef = a.effect, k = ef && ef.getKeyframes ? ef.getKeyframes() : [];
  const t = ef ? ef.getComputedTiming() : {}; const props = new Set();
  k.forEach(f => Object.keys(f).forEach(p => { if (!['offset','easing','composite','computedOffset'].includes(p)) props.add(p); }));
  if (a.transitionProperty) props.add(a.transitionProperty);
  return {props: [...props], duree: t.duration === Infinity ? 1e9 : (t.duration || 0), iter: t.iterations}; })"""
ALLONGE = r"""() => { const els = [...document.querySelectorAll('h1,h2,h3,h4,p,li,td,dd,blockquote')].filter(e => !e.closest('nav,header,footer,button,a'));
  els.forEach(e => { const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT); const ns = [];
    while (w.nextNode()) if (w.currentNode.textContent.trim().length > 1) ns.push(w.currentNode);
    ns.forEach(n => { const t = n.textContent.trim(); n.textContent = t + ' ' + t; }); });
  return [document.documentElement.scrollWidth, innerWidth,
    [...document.querySelectorAll('body *')].filter(e => { const r = e.getBoundingClientRect(); return r.right > innerWidth + 1 && r.width > 0; })
      .slice(0, 3).map(e => e.tagName.toLowerCase() + (e.className && typeof e.className === 'string' ? '.' + e.className.split(' ')[0] : ''))]; }"""


def envoyer(pg):
    f = pg.query_selector("form")
    if f:
        for i in f.query_selector_all("input:not([type=hidden]):not([type=submit]):not([type=checkbox]):not([type=radio]), textarea"):
            t = (i.get_attribute("type") or "text").lower()
            try: i.fill({"email": "test@exemple.cm", "tel": "+237600000000", "number": "1"}.get(t, "Essai"))
            except Exception: pass
        for c in f.query_selector_all("input[type=checkbox][required]"):
            try: c.check()
            except Exception: pass
        b = f.query_selector("button[type=submit], input[type=submit], button:not([type])")
        try: (b.click(timeout=1500) if b else f.evaluate("f => f.requestSubmit()"))
        except Exception: pass
    else:
        b = pg.query_selector("button:not([disabled])")
        if b:
            try: b.click(timeout=1500)
            except Exception: pass


def mesurer(page, captures=None):
    html = Path(page).read_text(encoding="utf-8")
    reseau = bool(re.search(r"<form\b|\bfetch\s*\(|XMLHttpRequest", html, re.I))
    anime = bool(re.search(r"@keyframes|\banimation\s*:|\btransition\s*:|\.animate\s*\(", html))
    lit_etat = "__etat" in html
    url = Path(page).resolve().as_uri()
    res = {}
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        def ctx(**kw): return b.new_context(viewport={"width": 390, "height": 844}, **kw)
        def cap(pg, nom):
            if captures: Path(captures).mkdir(parents=True, exist_ok=True); pg.screenshot(path=f"{captures}/etat-{nom}.png")
        c = ctx(); pg = c.new_page(); pg.goto(url, wait_until="load"); pg.wait_for_timeout(300)
        texte_normal = pg.evaluate("() => document.body.innerText.trim()"); c.close()

        if reseau:
            c = ctx(); pg = c.new_page(); pg.goto(url, wait_until="load")
            pg.route("**/*", lambda r: None if r.request.resource_type in ("fetch", "xhr") or (r.request.resource_type == "document" and r.request.method != "GET") else r.continue_())
            envoyer(pg); pg.wait_for_timeout(500); m = pg.evaluate(REPERE); cap(pg, "chargement")
            res["chargement"] = "RÉUSSI" if m["repere"] and m["texte"] > 0 else "ÉCHEC : aucun repère de chargement visible"
            c.close()
            c = ctx(); pg = c.new_page(); pg.goto(url, wait_until="load")
            pg.route("**/*", lambda r: r.abort() if r.request.resource_type in ("fetch", "xhr") or (r.request.resource_type == "document" and r.request.method != "GET") else r.continue_())
            envoyer(pg); pg.wait_for_timeout(800); m = pg.evaluate(MESSAGE); cap(pg, "erreur")
            res["erreur"] = "RÉUSSI" if m["message"] and m["issue"] else ("ÉCHEC : aucun message d'erreur visible" if not m["message"] else "ÉCHEC : message sans issue")
            c.close()
            c = ctx(); pg = c.new_page(); pg.goto(url, wait_until="load"); c.set_offline(True)
            envoyer(pg); pg.wait_for_timeout(800); m = pg.evaluate(MESSAGE); cap(pg, "hors-ligne")
            res["hors-ligne"] = "RÉUSSI" if m["texte"] > 0.5 * len(texte_normal) or m["message"] else "ÉCHEC : contenu perdu sans message"
            c.close()
        else:
            for e in ("chargement", "erreur", "hors-ligne"): res[e] = "NON APPLICABLE"

        c = ctx(java_script_enabled=False); pg = c.new_page(); pg.goto(url, wait_until="load")
        t = pg.inner_text("body").strip()
        h1 = pg.query_selector("h1"); cap(pg, "sans-js")
        res["sans-js"] = "RÉUSSI" if h1 and h1.is_visible() and len(t) >= 0.5 * len(texte_normal) else f"ÉCHEC : contenu essentiel absent ({len(t)}/{len(texte_normal)} caractères, h1 {'visible' if h1 and h1.is_visible() else 'absent'})"
        c.close()

        if anime:
            c = ctx(reduced_motion="reduce"); pg = c.new_page(); pg.goto(url, wait_until="load"); pg.wait_for_timeout(150)
            pg.mouse.wheel(0, 900); pg.wait_for_timeout(150)
            fautes = [a for a in pg.evaluate(ANIM) if a["duree"] > 10 and (any(x in ("transform", "translate", "scale", "rotate", "left", "top", "margin-top", "all") for x in a["props"]) or (set(a["props"]) <= {"opacity"} and a["duree"] > 400))]
            res["mouvement"] = "RÉUSSI" if not fautes else f"ÉCHEC : {len(fautes)} animation(s) de déplacement ou d'échelle sous mouvement réduit ({fautes[0]['props']}, {int(fautes[0]['duree'])} ms)"
            c.close()
        else:
            res["mouvement"] = "NON APPLICABLE"

        if lit_etat:
            c = ctx(); c.add_init_script("window.__etat = 'vide';"); pg = c.new_page(); pg.goto(url, wait_until="load"); pg.wait_for_timeout(300)
            t = pg.evaluate("() => document.body.innerText.trim()")
            act = pg.evaluate("() => [...document.querySelectorAll('button,a[href]')].some(e => e.getBoundingClientRect().width > 0)"); cap(pg, "vide")
            res["vide"] = "RÉUSSI" if t != texte_normal and act else "ÉCHEC : l'état vide ne change rien ou n'offre aucune action"
            c.close()
        else:
            res["vide"] = "NON VÉRIFIÉ : la page ne lit pas __etat"

        c = ctx(); pg = c.new_page(); pg.goto(url, wait_until="load"); pg.wait_for_timeout(200)
        sw, iw, qui = pg.evaluate(ALLONGE); cap(pg, "contenu-long")
        res["contenu-long"] = "RÉUSSI" if sw <= iw + 1 and not qui else f"ÉCHEC : débordement à 390 ({sw} px ; {', '.join(qui) or 'page'})"
        c.close(); b.close()
    return res


def main():
    a = sys.argv[1:]
    pages = [x for x in a if not x.startswith("--")]
    if not pages: print(__doc__); return 2
    capt = a[a.index("--captures") + 1] if "--captures" in a else None
    if capt in pages: pages.remove(capt)
    r = mesurer(pages[0], capt)
    if "--json" in a: print(json.dumps(r, ensure_ascii=False, indent=1)); return 0
    for k, v in r.items(): print(f"{k:13} {v}")
    print("ÉTATS :", sum(v.startswith("ÉCHEC") for v in r.values()), "échec(s) ; un tour de reprise, puis la note")
    return 0


if __name__ == "__main__":
    sys.exit(main())
