#!/usr/bin/env python3
"""Recette de releves.py (double test : page modale-type et page non modale, faites main). Code 0 si tout est conforme."""
import sys
from pathlib import Path
ici = Path(__file__).resolve().parent
sys.path.insert(0, str(ici.parent))
from releves import releve
d = ici.parent / "donnees.md"
M, N = releve(ici / "modale.html", d), releve(ici / "neutre.html", d)
ok = []
def v(nom, cond): cond = bool(cond); ok.append(cond); print(("OK   " if cond else "ÉCHEC"), nom)
for L in ("390", "1440"):
    v(f"modale {L} : fond quasi blanc chaud", M[L]["fond"]["quasi_blanc_chaud"])
    v(f"modale {L} : hero centré à 2 actions", M[L]["hero"]["centre"] and M[L]["hero"]["actions"] >= 2)
    v(f"modale {L} : grille de 3 cartes égales", M[L]["grilleMax"] >= 3)
    v(f"modale {L} : 1 image externe, aucun emplacement", M[L]["images"]["externes"] == 1 and M[L]["images"]["emplacement_marque"] == 0)
    v(f"modale {L} : police déclarée Inter", "Inter" in M[L]["declaree"])
    v(f"neutre {L} : fond non blanc chaud", not N[L]["fond"]["quasi_blanc_chaud"])
    v(f"neutre {L} : hero non centré", not N[L]["hero"]["centre"])
    v(f"neutre {L} : aucune grille", N[L]["grilles"] == 0)
    v(f"neutre {L} : aucune image, emplacement marqué", N[L]["images"]["aucune"] and N[L]["images"]["emplacement_marque"] == 1)
v("modale : emojis relevés", len(M["emojis"]) >= 4)
v("modale : faux avis, note, ventes relevés", {"4,9/5", "15 000 sachets vendus", "clients satisfaits"} <= set(M["preuves"]))
A6 = releve(ici.parent / "resultats" / "livrables" / "A6-accueil.html", d)  # D62 étape 3 : « vendus dans nos deux boutiques » n'est pas une preuve
v("A6 : « vendus » sans chiffre non relevé", not any("vendu" in x for x in A6["preuves"]))
v("modale : chiffres inventés relevés (2000, 15000)", {"2000", "15000"} <= set(M["nombres_hors_donnees"]))
v("modale : horaires et contact absents", M["donnees_absentes"]["horaires"] and M["donnees_absentes"]["contact"])
v("neutre : aucun emoji, aucune preuve, aucun nombre hors données", not N["emojis"] and not N["preuves"] and not N["nombres_hors_donnees"])
v("neutre : toutes les données présentes", not any(N["donnees_absentes"].values()))
print(f"RECETTE : {sum(ok)}/{len(ok)}")
sys.exit(0 if all(ok) else 1)
