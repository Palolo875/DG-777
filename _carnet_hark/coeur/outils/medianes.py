#!/usr/bin/env python3
"""Médiane des références (D16) : seuils de retenue tirés des références du brief. Brouillon 1, 2026-12-20.

Enveloppe sans les modifier :
  - V1.8 parcours.mesures_page (la mesure de verifier --refs) : tailles de texte, couleurs de texte, page entière ;
  - Reverse_2 decompose.py (JS) : axes d'alignement (bords gauches des textes groupés à 8 px, ≥ 3 occurrences).
La page et les références sont mesurées par le MÊME instrument, à la même largeur.
Seuil = médiane des références lisibles ;
  références choisies par l'agent (--origine-refs agent) → seuil plafonné à 5 tailles / 4 couleurs (anti-contournement) ;
  références de la personne (humain) → médiane telle quelle.
Référence illisible (erreur, code ≥ 400, page quasi vide, voile > 50 %) → NON VÉRIFIÉE, nommée, jamais avalée par la médiane :
  médiane PARTIELLE annoncée (n/N) et code 2 ; aucune lisible → repli explicite 5 / 4, alignements NON VÉRIFIÉS.
Toujours une ALERTE de style → contre-version réduite (D16, D33), jamais un bloquant.

Usage : medianes.py PAGE.html --ref URL|FICHIER [--ref ...] --origine-refs agent|humain [--largeur 1440]
        [--v18 SCRIPTS_V18] [--decompose CHEMIN/decompose.py]
Code : 0 sous les seuils ; 1 alerte(s) de retenue ; 2 NON VÉRIFIÉ (référence illisible, repli, ou mesure impossible).
"""
import argparse, importlib.util, math, os, statistics, sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
REPLI_TAILLES, REPLI_COULEURS = 5, 4


def charger(nom, chemin):
    spec = importlib.util.spec_from_file_location(nom, chemin)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def mesurer(nav, cible, largeur, parcours, js_align, js_lisible):
    pg = nav.new_page(viewport={"width": largeur, "height": parcours.hauteur(largeur)})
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
        l = pg.evaluate(js_lisible)
        if l["texte"] < 80:
            return {"lisible": False, "raison": "page quasi vide"}
        if l["voile"]:
            return {"lisible": False, "raison": "voile couvrant plus de la moitié de l'écran"}
        al = pg.evaluate(js_align, largeur)["alignements"] if js_align else None  # premier écran + page, avant défilement
        m = parcours.mesures_page(pg)  # défile la page entière (mesure V1.8 de verifier --refs)
        return {"lisible": True, "tailles": m["tailles"], "couleurs": m["couleurs_texte"], "alignements": al}
    except Exception as exc:
        return {"lisible": False, "raison": type(exc).__name__}
    finally:
        pg.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("page")
    ap.add_argument("--ref", action="append", default=[])
    ap.add_argument("--origine-refs", choices=["agent", "humain"], required=True)
    ap.add_argument("--largeur", type=int, default=1440)
    ap.add_argument("--v18", default=os.environ.get("DG_V18_SCRIPTS", "/tmp/v18/scripts"))
    ap.add_argument("--decompose", default=os.environ.get("DG_DECOMPOSE", "/tmp/reverse2/decompose.py"))
    a = ap.parse_args()

    non_verifie = []
    try:
        sys.path.insert(0, a.v18)
        parcours = charger("parcours", Path(a.v18) / "parcours.py")
    except Exception as exc:
        print(f"MÉDIANES {Path(a.page).name} : parcours.py de V1.8 introuvable ({type(exc).__name__}). NON VÉRIFIÉ.")
        return 2
    try:
        js_align = charger("decompose", a.decompose).JS
    except Exception as exc:
        js_align = None
        non_verifie.append(f"alignements : decompose.py introuvable ({type(exc).__name__})")
    js_lisible = charger("refs", ICI / "refs.py").JS

    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        nav = p.chromium.launch(proxy=charger("refs2", ICI / "refs.py").proxy(), args=["--ignore-certificate-errors"])
        try:
            page = mesurer(nav, a.page, a.largeur, parcours, js_align, js_lisible)
            refs = {u: mesurer(nav, u, a.largeur, parcours, js_align, js_lisible) for u in a.ref}
        finally:
            nav.close()

    if not page["lisible"]:
        print(f"MÉDIANES {Path(a.page).name} : rendu illisible ({page['raison']}). NON VÉRIFIÉ.")
        return 2
    lues = {u: r for u, r in refs.items() if r["lisible"]}
    perdues = {u: r for u, r in refs.items() if not r["lisible"]}
    print(f"MÉDIANES {Path(a.page).name} · {a.largeur} px · références {a.origine_refs} : {len(lues)}/{len(refs)} lisible(s)")
    print(f"- rendu : {page['tailles']} tailles, {page['couleurs']} couleurs de texte, {page['alignements'] if page['alignements'] is not None else '?'} axes d'alignement")
    for u, r in refs.items():
        if r["lisible"]:
            print(f"- {u} : {r['tailles']} tailles, {r['couleurs']} couleurs, {r['alignements'] if r['alignements'] is not None else '?'} axes")
        else:
            print(f"- {u} : NON VÉRIFIÉE ({r['raison']}), hors médiane")

    med = lambda k: statistics.median(v) if (v := [r[k] for r in lues.values() if r[k] is not None]) else None
    if lues:
        st, sc, sa = med("tailles"), med("couleurs"), med("alignements")
        base = f"médiane de {len(lues)} référence(s)" + (f", PARTIELLE ({len(perdues)} perdue(s) : {', '.join(perdues)})" if perdues else "")
        if perdues:
            non_verifie.append(f"médiane calculée sur {len(lues)}/{len(refs)} références")
    else:
        st, sc, sa = REPLI_TAILLES, REPLI_COULEURS, None
        base = "REPLI 5 / 4 : aucune référence lisible" if refs else "REPLI 5 / 4 : sans références"
        if refs:
            non_verifie.append("aucune référence lisible")
        non_verifie.append("alignements : seuil provisoire, non tranché sans références")
    plafonne = []
    if a.origine_refs == "agent" and lues:
        if st > REPLI_TAILLES:
            plafonne.append(f"tailles {st:g} → {REPLI_TAILLES}"); st = REPLI_TAILLES
        if sc > REPLI_COULEURS:
            plafonne.append(f"couleurs {sc:g} → {REPLI_COULEURS}"); sc = REPLI_COULEURS
    print(f"SEUILS ({base}) : {st:g} tailles, {sc:g} couleurs, " + (f"{sa:g} axes" if sa is not None else "axes non fixés")
          + (f" ; plafond agent appliqué : {', '.join(plafonne)}" if plafonne else ""))

    alertes = []
    for nom, v, s in (("tailles de texte", page["tailles"], st), ("couleurs de texte", page["couleurs"], sc),
                      ("axes d'alignement", page["alignements"], sa)):
        if v is not None and s is not None and v > math.floor(s):
            alertes.append(f"{v} {nom} pour un seuil de {s:g}")
    print(f"ALERTES ({len(alertes)}) → contre-version réduite (premier écran, dans le max 2), jamais refus" if alertes else "ALERTES : aucune")
    for x in alertes:
        print(f"- {x}")
    for x in non_verifie:
        print(f"NON VÉRIFIÉ : {x}")
    if non_verifie and (perdues or not lues):
        return 2
    return 1 if alertes else 0


if __name__ == "__main__":
    sys.exit(main())
