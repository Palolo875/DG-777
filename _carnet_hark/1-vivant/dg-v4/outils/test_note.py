#!/usr/bin/env python3
"""Recette rapide note.py (D105, D114, D115) : quatre paliers de juge, oeil/critique-N/oeil.json, juge recalé."""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path
O = Path(__file__).resolve().parent
sys.path.insert(0, str(O))
from controle import empreinte

T = Path(tempfile.mkdtemp()); ok = []
def t(nom, cond): ok.append(bool(cond)); print(("OK  " if cond else "ÉCHEC ") + nom)
def cas(nom, palier, statut, avec_oeil=True, choix=None):
    D = T / nom; (D / "livrable").mkdir(parents=True); (D / "rendus").mkdir()
    (D / "livrable/index.html").write_text("<h1>Test</h1>")
    emp = empreinte(D / "livrable")
    (D / "tribunal.json").write_text(json.dumps({"empreinte": emp, "mode": "studio", "date": "2026-12-31", "constats": [], "pannes": []}))
    (D / "juge.txt").write_text(palier + "\n")
    if statut: (D / "juge-statut.json").write_text(json.dumps({"statut": statut}))
    if avec_oeil:
        (D / "oeil/critique-1").mkdir(parents=True)
        (D / "oeil/critique-1/oeil.json").write_text("{}")
    if choix:
        (D / "esquisses").mkdir(exist_ok=True)
        (D / "esquisses/choix-juge.json").write_text(json.dumps({"choisi": choix}))
    r = subprocess.run([sys.executable, O / "note.py", D], capture_output=True, text=True)
    return r.returncode, (D / "bulletin.md").read_text() if (D / "bulletin.md").is_file() else ""

c, b = cas("pers", "personne", None, False)
t("palier personne → goût choisi par la personne", c == 0 and "goût choisi par la personne" in b)
c, b = cas("ep", "autre-famille", "eprouve", True, "B")
t("juge éprouvé autre-famille → PROUVÉ, goût vérifié par le juge, choix piste B",
  c == 0 and "goût vérifié par le juge" in b.split("## PROUVÉ")[1].split("## NON VÉRIFIÉ")[0] and "piste B" in b)
c, b = cas("ne", "meme-modele", "non eprouve", True, "C")
t("juge non éprouvé même modèle → NON VÉRIFIÉ + palier plus bas",
  c == 0 and "goût choisi par un juge non éprouvé, NON VÉRIFIÉ" in b and "palier plus bas" in b)
c, b = cas("rec", "autre-famille", "recale", False, "A")
t("juge recalé → palier sans juge, design non jugé", c == 0 and "design non jugé" in b and "juge recalé" in b)
c, b = cas("sj", "sans-juge", None, False, "A")
t("palier sans-juge → design non jugé", c == 0 and "design non jugé" in b)
shutil.rmtree(T)
print(f"{sum(ok)}/{len(ok)}"); print("RECETTE RÉUSSIE" if all(ok) else "RECETTE ÉCHOUÉE"); sys.exit(0 if all(ok) else 1)
