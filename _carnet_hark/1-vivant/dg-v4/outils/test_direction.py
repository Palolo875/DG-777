#!/usr/bin/env python3
"""Recette direction.py (P12) : la fiche de direction en sept lignes dans idee.md, vérifiée sans modèle."""
import subprocess, sys, tempfile
from pathlib import Path
O = Path(__file__).resolve().parent; ok = []
def t(nom, cond): ok.append(cond); print(("OK  " if cond else "ÉCHEC ") + nom)
def run(d): return subprocess.run([sys.executable, O / "direction.py", str(d)], capture_output=True, text=True)
T = Path(tempfile.mkdtemp())
COMPLETE = ("## Idée retenue\nE — Le lot de 12 kg et le sachet de 250 g, côte à côte.\n\n"
            "## Direction\n"
            "- MATIÈRE : deux formes dessinées en code, le lot et le sachet, côte à côte.\n"
            "- HONNÊTETÉ : trait simple et aplats, aucune imitation d'un emballage réel.\n"
            "- GESTE FORT : la paire lot / sachet, grande, au premier écran ; le reste calme.\n"
            "- SYSTÈME : un seul trait pour les deux dessins ; accent réservé à la commande.\n"
            "- VOIX : « Torréfié par lots de 12 kg, deux fois par semaine. »\n"
            "- DÉCLINAISON : cafés : le sachet seul ; atelier : le lot seul, deux fois par semaine.\n"
            "- MOBILE : la paire sous le titre, jamais en bande étroite.\n\n"
            "## Autres pistes\n- B — offre par ville.\n")
def cas(nom, txt):
    d = T / nom; d.mkdir(); 
    if txt is not None: (d / "idee.md").write_text(txt, encoding="utf-8")
    return run(d)
r = cas("complete", COMPLETE)
t("fiche complète → code 0", r.returncode == 0 and "complète" in r.stdout)
r = cas("sans-section", "## Idée retenue\nE.\n")
t("section Direction absente → code 1", r.returncode == 1 and "Direction" in r.stdout)
r = cas("sans-mobile", COMPLETE.replace("- MOBILE : la paire sous le titre, jamais en bande étroite.\n", ""))
t("ligne MOBILE absente → code 1", r.returncode == 1 and "MOBILE absente" in r.stdout)
r = cas("matiere-aucune", COMPLETE.replace("deux formes dessinées en code, le lot et le sachet, côte à côte.", "aucune"))
t("ligne MATIÈRE « aucune » → code 1", r.returncode == 1 and "MATIÈRE vide" in r.stdout)
r = cas("voix-vide", COMPLETE.replace("- VOIX : « Torréfié par lots de 12 kg, deux fois par semaine. »", "- VOIX :"))
t("ligne VOIX vide → code 1", r.returncode == 1 and "VOIX vide" in r.stdout)
r = cas("sans-accents", COMPLETE.replace("## Direction", "## Direction de l'idée retenue").replace("MATIÈRE", "Matiere").replace("HONNÊTETÉ", "**Honnêteté**"))
t("titres et accents tolérés → code 0", r.returncode == 0)
r = cas("hors-section", COMPLETE.replace("## Direction\n", "## Direction\n").replace("- MOBILE : la paire sous le titre, jamais en bande étroite.\n", "") + "\n- MOBILE : ailleurs\n")
t("ligne placée hors de la section Direction → code 1", r.returncode == 1)
r = cas("absent", None)
t("idee.md absent → code 2", r.returncode == 2)
print(f"{sum(ok)}/{len(ok)}"); print("RECETTE RÉUSSIE" if all(ok) else "RECETTE ÉCHOUÉE"); sys.exit(0 if all(ok) else 1)
