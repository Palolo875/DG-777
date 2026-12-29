#!/usr/bin/env python3
"""Recette amplitude.py --ecrans (D82) : signale deux écrans proches ET laisse passer deux écrans vraiment différents.
Pages : banc 7, lot 2 (marques fictives). Variante cosmétique fabriquée ici : couleurs et police changées, même charpente."""
import json, re, shutil, subprocess, sys, tempfile
from pathlib import Path
ICI = Path(__file__).resolve().parent
LOT = ICI.parents[2] / "3-preuves/bancs/etape7/lot2-atelier"
t = Path(tempfile.mkdtemp())
for bras in ("A7", "B7", "F7", "P7"):
    for f in (LOT / "resultats" / bras).iterdir():
        if not (t / f.name).exists(): (shutil.copytree if f.is_dir() else shutil.copy)(f, t / f.name)
    shutil.copy(LOT / "resultats" / bras / "accueil.html", t / f"{bras}.html")
s = (t / "A7.html").read_text(encoding="utf-8")
s = s.replace("--iroko:#9C5F2F", "--iroko:#2F6B9C").replace("--papier:#F3ECE1", "--papier:#E9EEF3")
(t / "A7-cosmetique.html").write_text(re.sub(r"(--serif:)[^;]*", r"\1Georgia,serif", s, 1), encoding="utf-8")
def proches(a, b):
    r = json.loads(subprocess.run([sys.executable, str(ICI / "amplitude.py"), str(t / a), str(t / b), "--json"], capture_output=True, text=True).stdout)
    return bool(r["trop_proches"]), list(r["paires"].values())[0]["charpente"]
cas = [("A7.html", "A7-cosmetique.html", True), ("A7.html", "P7.html", True),
       ("A7.html", "B7.html", False), ("A7.html", "F7.html", False), ("B7.html", "F7.html", False)]
ok = True
for a, b, attendu in cas:
    vu, c = proches(a, b); ok &= vu == attendu
    print(f"{'OK ' if vu == attendu else 'ÉCHEC'} {a} ↔ {b} : charpente {c}, {'proches' if vu else 'distincts'} (attendu {'proches' if attendu else 'distincts'})")
print("RECETTE", "RÉUSSIE" if ok else "ÉCHOUÉE"); sys.exit(0 if ok else 1)
