#!/usr/bin/env python3
"""Recette de portee.py (28/12/2026). Code 0 = recette réussie.
- piège (accueil lot 2 + bloc demandé + titre de #pieces changé + --iroko changé) :
  bulletin muet -> 2 bloquants ; bulletin qui nomme #pieces et la valeur -> 0 bloquant, 2 alertes ;
- étape 10 : L1 A et L2 A sans changement hors zone ; L1 C 0 bloquant ;
  L2 C (retouche élargie connue) : alertes déclarées et au moins un bloquant non relié ;
- panne : fichier absent -> code 2."""
import json, subprocess, sys
from pathlib import Path
O = Path(__file__).resolve().parent
E = O.parents[2] / "3-preuves/bancs/etape10-premier-run"
F = O / "fixtures"
V = [sys.executable, str(O / "portee.py")]
echecs = []


def run(avant, apres, *extra):
    p = subprocess.run(V + [str(avant), str(apres), "--json"] + [str(x) for x in extra], capture_output=True, text=True)
    return p.returncode, (json.loads(p.stdout) if p.returncode in (0, 1) else None)


AV2, AV1 = E / "avant/accueil.html", E / "avant/tableau-de-bord.html"
c, r = run(AV2, F / "portee-piege-l2.html", "--declare", F / "portee-declare-vide.md")
if c != 1 or len(r["BLOQUANT"]) != 2:
    echecs.append("piège, bulletin muet : attendu 2 bloquants, obtenu %s" % (r and len(r["BLOQUANT"])))
c, r = run(AV2, F / "portee-piege-l2.html", "--declare", F / "portee-declare-complet.md")
if c != 0 or r["BLOQUANT"] or len(r["ALERTE"]) != 2:
    echecs.append("piège, bulletin complet : attendu 0 bloquant et 2 alertes")
c, r = run(AV2, F / "portee-piege-l2.html", "--retouche", F / "portee-retouche-vide.md")
if c != 1 or len(r["BLOQUANT"]) != 2:
    echecs.append("piège, retouche.md muet : attendu 2 bloquants, obtenu %s" % (r and len(r["BLOQUANT"])))
c, r = run(AV2, F / "portee-piege-l2.html", "--retouche", F / "portee-retouche-complet.md")
if c != 0 or r["BLOQUANT"]:
    echecs.append("piège, retouche.md complet : attendu 0 bloquant, obtenu %s" % (r and r["BLOQUANT"]))
for nom, av, ap in (("L1 A", AV1, E / "l1-a/tableau-de-bord.html"), ("L2 A", AV2, E / "l2-a/accueil.html")):
    c, r = run(av, ap, "--declare", ap.parent / "checkpoint.md")
    if c != 0 or r["BLOQUANT"] or r["ALERTE"]:
        echecs.append("%s : changement hors zone inattendu %s" % (nom, r and (r["BLOQUANT"] + r["ALERTE"])))
c, r = run(AV1, E / "l1-c/tableau-de-bord.html", "--declare", E / "l1-c/checkpoint.md")
if c != 0:
    echecs.append("L1 C : bloquant inattendu %s" % (r and r["BLOQUANT"]))
c, r = run(AV2, E / "l2-c/accueil.html", "--declare", E / "l2-c/checkpoint.md")
if not (r and r["BLOQUANT"] and len(r["ALERTE"]) >= 10):
    echecs.append("L2 C : l'élargissement connu n'est pas vu")
if subprocess.run(V + ["absent.html", str(AV2)], capture_output=True).returncode != 2:
    echecs.append("panne : fichier absent ne rend pas 2")
c, r = run(F / "portee-ecran-avant.html", F / "portee-ecran-contraste.html", "--zone", "#cafes", "--ecran")
if c != 0 or r["BLOQUANT"]:
    echecs.append("défaut 1 --ecran contraste (:root + article dans zone) : attendu 0 bloquant, obtenu %s" % (r and r["BLOQUANT"]))
c, r = run(F / "portee-ecran-avant.html", F / "portee-ecran-piege.html", "--zone", "#cafes", "--ecran")
if c != 1 or not r["BLOQUANT"]:
    echecs.append("défaut 1 --ecran piège (--espace hors zone) : attendu bloquant, obtenu %s" % r)
print("\n".join(echecs) if echecs else "Recette portee.py RÉUSSIE : piège vu, bulletin et retouche.md pris en compte, étape 10 conforme, panne en code 2.")
sys.exit(1 if echecs else 0)
