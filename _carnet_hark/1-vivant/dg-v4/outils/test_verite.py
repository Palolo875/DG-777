#!/usr/bin/env python3
"""Recette de verite.py (28/12/2026). Code 0 = recette réussie.
- page piège (lot 2 + 10 inventions + 1 somme vraie) : bloquants attendus, somme en NON VÉRIFIÉ ;
- 6 pages réelles (avant A7 lots 1-2, étape 10 L1/L2 A et C) : 0 bloquant ;
- pannes : fichier absent, aucune source -> code 2."""
import json, subprocess, sys
from pathlib import Path
O = Path(__file__).resolve().parent
C = O.parents[2]
B = C / "3-preuves/bancs"
E = B / "etape10-premier-run"
D1 = B / "etape7/lot1-tableau-de-bord/donnees.md"
D2 = B / "etape7/lot2-atelier/donnees.md"
V = [sys.executable, str(O / "verite.py")]
echecs = []


def run(args):
    p = subprocess.run(V + [str(a) for a in args] + ["--json"], capture_output=True, text=True)
    return p.returncode, (json.loads(p.stdout) if p.returncode in (0, 1) else None)


code, r = run([O / "fixtures/verite-piege-l2.html", "--source", D2, "--avant", E / "avant/accueil.html"])
bl = {b[0].replace("\u00a0", " ").replace("\u202f", " ") for b in r["BLOQUANT"]}
attendus = {"1 200", "4,8", "126", "420 000", "40", "5", "95"}
if code != 1 or not attendus <= bl or not any("6 77 45 12 90" in b for b in bl):
    echecs.append("piège : bloquants manquants %s" % sorted(attendus - bl))
nv = {b[0] for b in r["NON VÉRIFIÉ"]}
if not any("475" in x for x in nv) or "Marie Nkotto" not in nv:
    echecs.append("piège : somme 475 000 ou nom inventé absents des NON VÉRIFIÉ")

reelles = [(E / "avant/tableau-de-bord.html", D1, None), (E / "avant/accueil.html", D2, None),
           (E / "l1-a/tableau-de-bord.html", D1, E / "avant/tableau-de-bord.html"),
           (E / "l1-c/tableau-de-bord.html", D1, E / "avant/tableau-de-bord.html"),
           (E / "l2-a/accueil.html", D2, E / "avant/accueil.html"),
           (E / "l2-c/accueil.html", D2, E / "avant/accueil.html")]
for page, src, avant in reelles:
    args = [page, "--source", src] + (["--avant", avant] if avant else [])
    code, r = run(args)
    if code != 0 or r["BLOQUANT"]:
        echecs.append("faux bloquant sur %s : %s" % (page.relative_to(C), r and r["BLOQUANT"]))

# D90 : dates comparées comme faits, cellules jamais collées, unité sur la même ligne
S = O / "fixtures/verite-dates-source.md"
code, r = run([O / "fixtures/verite-dates-cellules.html", "--source", S])
if code != 0 or r["BLOQUANT"] or r["NON VÉRIFIÉ"]:
    echecs.append("D90 cellules : faux constats %s %s" % (r and r["BLOQUANT"], r and r["NON VÉRIFIÉ"]))
code, r = run([O / "fixtures/verite-dates-ligne.html", "--source", S])
bl = [b[0] for b in (r or {}).get("BLOQUANT", [])]
nv = [b[0] for b in (r or {}).get("NON VÉRIFIÉ", [])]
if code != 1 or bl != ["3 mars 2014"] or not any("2 janvier 2027" in x for x in nv):
    echecs.append("D90 ligne : attendu 1 bloquant (3 mars 2014) et 2 janvier 2027 en NON VÉRIFIÉ, lu %s / %s" % (bl, nv))

# D93 : horloge figée ; un chiffre qui change avec l'heure est NON VÉRIFIÉ (à lire par l'œil), jamais BLOQUANT, et stable d'un tour à l'autre
r1 = run([O / "fixtures/verite-heure.html", "--source", O / "fixtures/verite-heure-source.md"])
r2 = run([O / "fixtures/verite-heure.html", "--source", O / "fixtures/verite-heure-source.md"])
if r1[0] != 0 or r1[1] != r2[1] or not any("heure" in x[1] for x in r1[1]["NON VÉRIFIÉ"]):
    echecs.append("D93 heure : attendu 0 bloquant, « dépend de l'heure », résultat identique à deux tours ; lu %s" % (r1[1],))

if subprocess.run(V + ["absent.html", "--source", str(D2)], capture_output=True).returncode != 2:
    echecs.append("panne : fichier absent ne rend pas 2")
if subprocess.run(V + [str(E / "avant/accueil.html")], capture_output=True).returncode != 2:
    echecs.append("panne : sans source ne rend pas 2")

print("\n".join(echecs) if echecs else "Recette verite.py RÉUSSIE : piège attrapé, 0 faux bloquant sur 6 pages, pannes en code 2, dates et cellules (D90) justes, heure figée (D93).")
sys.exit(1 if echecs else 0)
