#!/usr/bin/env python3
"""Tests de panne de controle.py (22/12, Junior) : sous-outils remplacés par des bouchons, aucun navigateur.
Pour medianes.py, porte.py et refs.py : plantage (Traceback, exit 1), code hors contrat, en-tête absent
→ controle.py sort 2 (NON VÉRIFIÉ), affiche stderr, jamais 0, jamais « D35 inversion demandée » ;
medianes en panne → porte reçoit --seuils 5,4 et le repli est annoncé. Usage : python3 test_controle_pannes.py (code 0 = tout passe)."""
import os, subprocess, sys, tempfile
from pathlib import Path

ICI = Path(__file__).resolve().parent
BON = {"medianes.py": 'print("MÉDIANES p\\nSEUILS : 3 tailles\\n→ porte.py --seuils 3,1")',
       "porte.py": 'print("PORTE p · tour 1/3\\nBLOQUANTS (0) : aucun")',
       "refs.py": 'print("REFS p\\nAucun marqueur mesuré sur le rendu.")'}
PANNES = {"plantage": 'raise RuntimeError("panne simulée")',
          "code hors contrat": 'import sys; print("{entete} p"); sys.exit(7)',
          "en-tête absent": 'print("sortie inattendue")'}
ENTETE = {"medianes.py": "MÉDIANES", "porte.py": "PORTE", "refs.py": "REFS"}


def essai(outil, panne):
    with tempfile.TemporaryDirectory() as d:
        d = Path(d); trace = d / "porte-args.txt"
        for nom, code in BON.items():
            corps = PANNES[panne].replace("{entete}", ENTETE[nom]) if nom == outil else code
            (d / nom).write_text(f"import sys, pathlib\npathlib.Path({str(trace)!r}).write_text(' '.join(sys.argv[1:])) if {nom == 'porte.py'} else None\n{corps}\n")
        r = subprocess.run([sys.executable, str(ICI / "controle.py"), "page.html", "--mode", "app", "--ref", "https://exemple.org", "--traces", str(ICI / "fixtures" / "traces" / "complete.md")],
                           capture_output=True, text=True, env={**os.environ, "DG_CONTROLE_OUTILS": str(d)})
        out = r.stdout + r.stderr
        args_porte = trace.read_text() if trace.exists() else ""
    echecs = []
    if r.returncode != 2: echecs.append(f"code {r.returncode} au lieu de 2")
    if "PANNE" not in out: echecs.append("panne non nommée")
    if "inversion demandée" in out: echecs.append("lue comme D35 inversion demandée")
    if panne == "plantage" and "RuntimeError: panne simulée" not in out: echecs.append("stderr non affiché")
    if outil == "medianes.py":
        if "--seuils 5,4" not in args_porte: echecs.append(f"porte relancée sans --seuils 5,4 ({args_porte!r})")
        if "repli annoncé" not in out: echecs.append("repli 5,4 non annoncé")
    return echecs


def temoin():
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        for nom, code in BON.items(): (d / nom).write_text(code + "\n")
        r = subprocess.run([sys.executable, str(ICI / "controle.py"), "page.html", "--mode", "app", "--ref", "https://exemple.org", "--traces", str(ICI / "fixtures" / "traces" / "complete.md")],
                           capture_output=True, text=True, env={**os.environ, "DG_CONTROLE_OUTILS": str(d)})
    return [] if r.returncode == 0 and "porte sans bloquant" in r.stdout else [f"témoin sain : code {r.returncode}"]


ko = 0
for e in temoin():
    print("ÉCHEC témoin :", e); ko += 1
for outil in BON:
    for panne in PANNES:
        e = essai(outil, panne)
        print(("OK   " if not e else "ÉCHEC") + f" {outil:12} {panne:18}" + ("" if not e else " : " + " ; ".join(e)))
        ko += bool(e)
print(f"{9 - ko if ko <= 9 else 0}/9 pannes + témoin : {'tout passe' if not ko else str(ko) + ' échec(s)'}")
sys.exit(1 if ko else 0)
