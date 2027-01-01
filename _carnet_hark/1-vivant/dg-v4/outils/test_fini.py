#!/usr/bin/env python3
"""Recette fini.py et requalification SVG de la porte (pièce 7, D85)."""
import json, subprocess, sys
from pathlib import Path
O = Path(__file__).resolve().parent; F = O / "fixtures"; ok = True
def verif(nom, cond, x=""):
    global ok; ok &= bool(cond); print("OK   " if cond else "ÉCHEC", nom); (not cond) and print(str(x)[-800:])
r = subprocess.run([sys.executable, O / "fini.py", F / "fini-piege.html", "--json"], capture_output=True, text=True); d = json.loads(r.stdout)
regles = {(x["regle"], x["ou"].split(" (")[0]) for k in d for x in d[k]}
verif("piège : code 1, inachevé et image cassée bloquants", r.returncode == 1 and {x["regle"] for x in d["BLOQUANT"]} == {"inachevé", "image cassée"}, d)
verif("piège : source, bloc vide, titre long, lien « # » et bouton sans effet en alerte",
      {"note de source dans le texte", "bloc vide", "titre de plus de 4 lignes", "lien ou bouton sans effet visible"} <= {x["regle"] for x in d["ALERTE"]}
      and sum(1 for x in d["ALERTE"] if x["regle"] == "lien ou bouton sans effet visible") >= 2, d)
verif("piège : phrase spatiale en question pour l'œil", any("spatiale" in x["regle"] for x in d["QUESTION"]), d)
r = subprocess.run([sys.executable, O / "fini.py", F / "fini-propre.html", "--json"], capture_output=True, text=True); d = json.loads(r.stdout)
verif("propre (popovertarget, écouteur sur le document, ancre, fond dégradé) : rien", r.returncode == 0 and not any(d.values()), d)
sys.path.insert(0, str(O)); import porte
verif("SVG dont l'encre se touche : reste bloquant", porte.svg_faux(F / "svg-encre-touche.html", "390 px : « Robusta » et « du Noun » (100×20 px)") is False)
verif("SVG aux boîtes qui se touchent, encre séparée : requalifié", porte.svg_faux(F / "svg-encre-touche.html", "390 px : « Arabica » et « des monts » (100×4 px)") is True)
r = subprocess.run([sys.executable, O / "fini.py", F / "fini-mobile-piege.html", "--json"], capture_output=True, text=True); d = json.loads(r.stdout)
verif("défaut 7 mobile piège : bande image, action d'en-tête masquée et lien d'évitement signalés",
      {"image réduite en bande à 390 px", "action d'en-tête masquée à 390 px", "lien d'évitement qui dépasse"} <= {x["regle"] for x in d["ALERTE"]}, d)
r = subprocess.run([sys.executable, O / "fini.py", F / "fini-mobile-propre.html", "--json"], capture_output=True, text=True); d = json.loads(r.stdout)
verif("défaut 7 mobile propre : 0 alerte", r.returncode == 0 and not any(d.values()), d)
print("RECETTE", "RÉUSSIE" if ok else "ÉCHOUÉE"); sys.exit(0 if ok else 1)
