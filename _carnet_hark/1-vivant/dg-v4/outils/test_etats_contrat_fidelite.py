#!/usr/bin/env python3
"""Recette pièce 6 (D83) : contrat.py, etats.py, fidelite.py sur fixtures conformes et piégées."""
import json, subprocess, sys
from pathlib import Path
O = Path(__file__).resolve().parent; F = O / "fixtures"
def run(*a): return json.loads(subprocess.run([sys.executable, *map(str, a), "--json"], capture_output=True, text=True).stdout)
ok = True
def verif(nom, cond):
    global ok; ok &= bool(cond); print("OK " if cond else "ÉCHEC", nom)
c = run(O / "contrat.py", F / "contrat-conforme.html"); verif("contrat conforme : 0 alerte", not c["statique"] and not c["rendu"])
c = run(O / "contrat.py", F / "contrat-piege.html"); t = " ".join(c["statique"] + c["rendu"])
verif("contrat piège : couleur, durée, police absente signalées", "couleur en dur" in t and "durée en dur" in t and "DgPoliceAbsenteZz" in t and "hors charte" in t)
e = run(O / "etats.py", F / "etats-bon.html"); verif("états bons : aucun échec", not any(v.startswith("ÉCHEC") for v in e.values()))
e = run(O / "etats.py", F / "etats-casse.html")
verif("états cassés : chargement, erreur, sans-js, mouvement, contenu long échouent", all(e[k].startswith("ÉCHEC") for k in ("chargement", "erreur", "sans-js", "mouvement", "contenu-long")))
f = run(O / "fidelite.py", F / "fid-livre-fidele.html", F / "fid-esquisse.html"); verif("fidélité : page fidèle sans alerte", not f["390"]["alertes"] and not f["1440"]["alertes"])
f = run(O / "fidelite.py", F / "fid-livre-retreci.html", F / "fid-esquisse.html"); verif("fidélité : image forte rétrécie signalée", any("image forte" in x for x in f["390"]["alertes"] + f["1440"]["alertes"]))
c = run(O / "contrat.py", F / "contrat-titre-abime.html"); verif("contrat titre abîmé (défaut 6) : traits fins disparus signalés", any("rendu des titres" in x for x in c["rendu"]))
c = run(O / "contrat.py", F / "contrat-titre-sain.html"); verif("contrat titre sain (défaut 6) : 0 alerte", not c["statique"] and not c["rendu"])
print("RECETTE", "RÉUSSIE" if ok else "ÉCHOUÉE"); sys.exit(0 if ok else 1)
