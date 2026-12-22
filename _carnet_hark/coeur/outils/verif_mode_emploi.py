#!/usr/bin/env python3
"""C3 : chaque outil et chaque option cités dans MODE-EMPLOI.md existent dans le --help de l'outil.
Usage : verif_mode_emploi.py [DOSSIER_SCRIPTS] (défaut : dossier de ce fichier). Code 0 = synchronisé, 1 = écart."""
import re, subprocess, sys
from pathlib import Path
d = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent)
doc = (d / "MODE-EMPLOI.md").read_text(encoding="utf-8")
ecarts, vus = [], {}
for bloc in re.findall(r"`([^`]+)`", doc):
    m = re.match(r"([a-z_]+\.py)\b(.*)", bloc)
    if not m: continue
    outil, reste = m.groups()
    if outil not in vus:
        if not (d / outil).exists(): ecarts.append(f"{outil} : absent"); vus[outil] = ""; continue
        r = subprocess.run([sys.executable, str(d / outil), "--help"], capture_output=True, text=True, cwd=d.parent)
        vus[outil] = r.stdout + r.stderr
    aide = vus[outil]
    sous = re.match(r"\s+([a-z][a-z-]*)\b", reste)  # sous-commande listée dans {…} du --help (ex. parcours.py typo)
    if aide and sous and re.search(r"\{[^}]*\b" + sous.group(1) + r"\b", aide):
        r = subprocess.run([sys.executable, str(d / outil), sous.group(1), "--help"], capture_output=True, text=True, cwd=d.parent)
        aide = r.stdout + r.stderr
    for opt in re.findall(r"(--[a-z][a-z-]*)", reste):
        if aide and not re.search(re.escape(opt) + r"(?![a-z-])", aide): ecarts.append(f"{outil} {opt} : absent du --help")
for e in ecarts: print("ÉCART :", e)
print(f"mode d'emploi : {len(vus)} outil(s), {'synchronisé' if not ecarts else str(len(ecarts)) + ' écart(s)'}")
sys.exit(1 if ecarts else 0)
