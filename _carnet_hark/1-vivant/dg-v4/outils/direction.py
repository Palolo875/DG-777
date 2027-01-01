#!/usr/bin/env python3
"""direction.py DOSSIER — P12 : la fiche de direction de l'idée retenue, dans idee.md. 0 jeton, aucun modèle.

Après le choix de l'idée et avant le premier rendu, idee.md porte une section « ## Direction » avec sept lignes remplies :
MATIÈRE, HONNÊTETÉ, GESTE FORT, SYSTÈME, VOIX, DÉCLINAISON, MOBILE.
Codes : 0 fiche complète ; 1 fiche absente, ligne absente ou ligne vide ; 2 idee.md absent.
"""
import re, sys, unicodedata
from pathlib import Path

LIGNES = ["MATIÈRE", "HONNÊTETÉ", "GESTE FORT", "SYSTÈME", "VOIX", "DÉCLINAISON", "MOBILE"]


def norm(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", s).strip().upper()


def verifier(txt):
    """Rend la liste des problèmes (vide si la fiche est complète)."""
    lignes = txt.splitlines()
    debut = None
    for i, l in enumerate(lignes):
        if re.match(r"^##\s+", l) and norm(l.lstrip("#")).startswith("DIRECTION"):
            debut = i + 1
            break
    if debut is None:
        return ["section « ## Direction » absente de idee.md"]
    bloc = []
    for l in lignes[debut:]:
        if re.match(r"^##\s+", l):
            break
        bloc.append(l)
    problemes = []
    for nom in LIGNES:
        trouve = None
        for l in bloc:
            m = re.match(r"^\s*(?:[-*]\s*)?(?:\*\*)?\s*([^:*]+?)\s*(?:\*\*)?\s*:\s*(.*)$", l)
            if m and norm(m.group(1)) == norm(nom):
                trouve = m.group(2).replace("*", "").strip()
                break
        if trouve is None:
            problemes.append(f"ligne {nom} absente")
        elif not trouve or norm(trouve) in ("...", "…", "A REMPLIR", "AUCUNE", "-"):
            problemes.append(f"ligne {nom} vide")
    return problemes


def main(argv):
    if len(argv) != 2:
        print("usage : direction.py DOSSIER"); return 2
    f = Path(argv[1]) / "idee.md"
    if not f.is_file():
        print("DIRECTION : idee.md absent : fiche de direction non vérifiable"); return 2
    p = verifier(f.read_text(encoding="utf-8"))
    if p:
        print("DIRECTION : fiche incomplète avant le premier rendu : " + " ; ".join(p)); return 1
    print("DIRECTION : fiche de direction complète (sept lignes remplies)."); return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
