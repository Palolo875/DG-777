#!/usr/bin/env python3
"""Recette controle.py (pièce 7, D85). Dossiers temporaires, aucun agent. Lente : chaque tour rend la page."""
import json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path
O = Path(__file__).resolve().parent; T = Path(tempfile.mkdtemp()); ok = True
DON = "# Données\n- Terrific Coffee, Douala, Bonapriso.\n- Café de Melong, paquet de 250 g : 3 500 FCFA.\n- Ouvert du mardi au samedi, de 9 h à 19 h.\n"
PAGE = """<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Terrific Coffee, Bonapriso</title><meta name="description" content="Café de Melong à Bonapriso, Douala.">
<style>:root{--fond:#F3ECE1;--encre:#221A14;--texte:system-ui,sans-serif}body{margin:0;background:var(--fond);color:var(--encre);font:17px/1.5 var(--texte)}
main{max-width:40rem;margin:0 auto;padding:24px 20px}h1{font-size:2rem;line-height:1.15}</style></head>
<body><main><h1>Terrific Coffee, Bonapriso</h1><p>Café de Melong, paquet de 250&nbsp;g&nbsp;: <strong>PRIX</strong>.</p>
<p>Ouvert du mardi au samedi, de 9&nbsp;h à 19&nbsp;h.</p>EXTRA</main></body></html>"""
def dossier(nom, donnees=True):
    D = T / nom; (D / "livrable").mkdir(parents=True)
    if donnees: (D / "donnees.md").write_text(DON, encoding="utf-8")
    return D
def page(D, prix="3&nbsp;500&nbsp;FCFA", extra=""):
    (D / "livrable/index.html").write_text(PAGE.replace("PRIX", prix).replace("EXTRA", extra), encoding="utf-8")
def tour(D, etape="construction"):
    r = subprocess.run([sys.executable, O / "controle.py", D, "--etape", etape, "--mode", "simple"], capture_output=True, text=True, timeout=900)
    t = json.loads((D / "tribunal.json").read_text()) if (D / "tribunal.json").exists() else {}
    return r.returncode, t, r.stdout + r.stderr
def verif(nom, cond, sortie=""):
    global ok; ok &= bool(cond); print("OK   " if cond else "ÉCHEC", nom)
    if not cond: print(sortie[-1200:])
def bloq(t): return [c for c in t.get("constats", []) if c["niveau"] == "BLOQUANT"]

D = dossier("a"); page(D)
c, t, o = tour(D); verif("tour 1 propre : code 0, gardé comme sain", c == 0 and t["sain"] and (D / "rendus/sain/livrable/index.html").exists(), o)
page(D, "4&nbsp;900&nbsp;FCFA")
c, t, o = tour(D); b = bloq(t)
verif("tour 2 : faux prix = bloquant introduit, sain inchangé", c == 1 and any(x["outil"] == "verite" and x["statut"] == "introduit" for x in b)
      and "3&nbsp;500" in (D / "rendus/sain/livrable/index.html").read_text(), o)
page(D, "5&nbsp;900&nbsp;FCFA", "<p>Livraison : 4&nbsp;900&nbsp;FCFA.</p>")
c, t, o = tour(D); b = bloq(t)
st = {re.sub(r"\s", " ", x["ou"])[:5]: x["statut"] for x in b if x["outil"] == "verite"}
verif("tour 3 : 5 900 au même endroit = nouveau constat (valeur dans la clé), 4 900 préexistant mais toujours bloquant",
      any(k.startswith("5 900") and v == "introduit" for k, v in st.items()) and any(k.startswith("4 900") and v == "préexistant" for k, v in st.items()), o + str(st))
verif("tour 3 avec bloquant : livrable remis au dernier sain, version fautive gardée, ÉCHEC écrit",
      "3&nbsp;500" in (D / "livrable/index.html").read_text() and (D / "rendus/echec-construction/index.html").exists()
      and "ÉCHEC" in (D / "tribunal.md").read_text() and "ÉCHEC" in (D / "bulletin.md").read_text(), o)
page(D, "3&nbsp;500&nbsp;FCFA", "<p>Corrigé après le tour 3.</p>")
c, t, o = tour(D); verif("D94 : passage de vérification après le tour 3 accepté, correction gardée", c == 0 and t["tour"] == 4 and "Corrigé" in (D / "livrable/index.html").read_text(), o)
page(D, "3&nbsp;500&nbsp;FCFA", "<p>Retouche jamais vérifiée.</p>")
c, t, o = tour(D); verif("D94 : 5e passage refusé (code 3), retouche non vérifiée retirée et gardée à part",
      c == 3 and "Corrigé" in (D / "livrable/index.html").read_text() and "jamais" not in (D / "livrable/index.html").read_text()
      and (D / "rendus/non-verifie-construction/index.html").exists(), o)
c, t, o = tour(D, "remarques-1"); verif("nouvelle étape : tours remis à 1, page saine", c == 0 and t["tour"] == 1, o)

# D91 : 1er tour d'une autre étape, sans --base : un défaut déjà vu ailleurs n'est pas « préexistant » ; avec --base, oui
G = dossier("g"); page(G, "4&nbsp;900&nbsp;FCFA"); tour(G, "phase-2")
page(G, "4&nbsp;900&nbsp;FCFA", "<p>Livraison : 7&nbsp;100&nbsp;FCFA.</p>"); tour(G, "harnais-2")
c, t, o = tour(G, "phase-3"); st = {x["statut"] for x in bloq(t) if x["outil"] == "verite"}
verif("D91 : 1er tour de phase-3 sans base = « sans référence » (ni le harnais ni une autre étape ne servent de référence)", st == {"sans référence"}, o + str(st))
r = subprocess.run([sys.executable, O / "controle.py", G, "--etape", "phase-4", "--mode", "simple", "--base", G / "rendus/tribunal-phase-3-1.json"], capture_output=True, text=True, timeout=900)
t = json.loads((G / "tribunal.json").read_text()); st = {re.sub(r"\s", " ", x["ou"])[:5]: x["statut"] for x in bloq(t) if x["outil"] == "verite"}
verif("D91 : 1er tour avec --base = statut comparé à la version de départ", st and all(v == "préexistant" for v in st.values()), r.stdout + str(st))

E2 = dossier("b"); page(E2, "4&nbsp;900&nbsp;FCFA")
for i in range(3): c, t, o = tour(E2)
verif("premier rendu qui ment : jamais sain ; au tour 3 rien à restaurer, dit tel quel",
      not (E2 / "rendus/sain").exists() and t.get("echec") and "aucun rendu sain" in t["echec"] and "4&nbsp;900" in (E2 / "livrable/index.html").read_text(), o)

E3 = dossier("c", donnees=False); page(E3)
c, t, o = tour(E3); verif("panne de vérité (pas de source) : NON VÉRIFIÉ, code 2, jamais « rien à signaler »",
                          c == 2 and any(x["outil"] == "verite" and x["niveau"] == "NON VÉRIFIÉ" for x in t["constats"]), o)
E4 = dossier("d"); page(E4, extra="<p>Horaires du dimanche : à renseigner.</p>")
c, t, o = tour(E4); verif("inachevé : bloquant de fini.py", c == 1 and any(x["outil"] == "fini" for x in bloq(t)), o)
shutil.rmtree(T, ignore_errors=True)

# D97 : une panne sans bloquant ne mange pas de tour
OP = T / "outils-panne"; shutil.copytree(O, OP, ignore=shutil.ignore_patterns("fixtures", "test_*", "__pycache__"))
(OP / "verite.py").write_text("import sys\nsys.exit(5)\n")
Dp = dossier("panne"); page(Dp)
r = subprocess.run([sys.executable, OP / "controle.py", Dp, "--etape", "construction", "--mode", "simple"], capture_output=True, text=True, timeout=900)
tp = json.loads((Dp / "tribunal.json").read_text())
verif("D97 : panne sans bloquant → code 2, ne compte pas comme tour", r.returncode == 2 and "ne compte pas" in str(tp.get("tour")) and not list((Dp / "rendus").glob("tribunal-construction-*.json")), r.stdout + r.stderr)
c, t, o = tour(Dp)
verif("D97 : outil réparé → le tour suivant est le tour 1, porte au tour 1/3", c == 0 and t.get("tour") == 1 and "tour 1/3" in o, o)

print("RECETTE", "RÉUSSIE" if ok else "ÉCHOUÉE"); sys.exit(0 if ok else 1)
