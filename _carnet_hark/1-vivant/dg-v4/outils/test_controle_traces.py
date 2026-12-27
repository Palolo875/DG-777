#!/usr/bin/env python3
"""Tests des traces D55 dans controle.py (22/12, Junior) : sous-outils en bouchons sains, aucun navigateur.
Chaque fixture de fixtures/traces/ → code et mots attendus. Existence seulement, jamais la qualité.
Usage : python3 test_controle_traces.py (code 0 = tout passe)."""
import os, subprocess, sys, tempfile
from pathlib import Path

ICI = Path(__file__).resolve().parent
FX = ICI / "fixtures" / "traces"
BON = {"medianes.py": 'print("MÉDIANES p\\nSEUILS : 3 tailles\\n→ porte.py --seuils 3,1")',
       "porte.py": 'print("PORTE p · tour 1/3\\nBLOQUANTS (0) : aucun")',
       "refs.py": 'print("REFS p\\nAucun marqueur mesuré sur le rendu.")'}
# (nom, arguments en plus, code attendu, mots qui doivent apparaître)
CAS = [
    ("trace complète", ["--traces", "complete.md"], 0, ["traces complètes"]),
    ("références manquantes", ["--traces", "manquante-refs.md"], 1, ["BLOQUANT : Références : trace manquante"]),
    ("typo manquante", ["--traces", "manquante-typo.md"], 1, ["BLOQUANT : Typo : trace manquante"]),
    ("capture manquante", ["--traces", "manquante-capture.md"], 1, ["BLOQUANT : Capture : trace manquante"]),
    ("une seule référence", ["--traces", "refs-une-seule.md"], 1, ["Références : 1 lue(s)"]),
    ("typo sans raison", ["--traces", "typo-sans-raison.md"], 1, ["BLOQUANT : Typo"]),
    ("capture citée introuvable", ["--traces", "capture-introuvable.md"], 1, ["capture-1440px.png introuvable"]),
    ("absence annoncée : références", ["--traces", "absence-refs.md"], 0, ["ABSENCE ANNONCÉE : Références", "ABSENCE ANNONCÉE (au checkpoint) : Références"]),
    ("absence annoncée : capture", ["--traces", "absence-capture.md"], 0, ["ABSENCE ANNONCÉE (au checkpoint) : Capture"]),
    ("absence sans raison", ["--traces", "absence-sans-raison.md"], 1, ["Références : absence sans raison"]),
    ("absence de typo refusée", ["--traces", "absence-typo.md"], 1, ["Typo : absence refusée"]),
    ("fichier de traces absent", ["--traces", "inexistant.md"], 1, ["traces absentes"]),
    ("traces.md par défaut à côté de la page", [], 0, ["traces complètes"]),
    ("LITE, aucune trace", ["--niveau", "lite", "--traces", "inexistant.md"], 0, ["non requises (LITE)"]),
    ("constat vague « RAS »", ["--traces", "capture-ras.md"], 1, ["constat vague"]),
    ("constat vague « Rendu propre. »", ["--traces", "capture-propre.md"], 1, ["constat vague"]),
    ("sans --niveau : STANDARD par défaut, capture manquante", ["--traces", "manquante-capture.md"], 1, ["niveau standard", "BLOQUANT : Capture"]),
    ("DIRECTION, capture manquante", ["--niveau", "direction", "--traces", "manquante-capture.md"], 1, ["niveau direction", "BLOQUANT : Capture"]),
]


def essai(args, defaut):
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        for nom, code in BON.items(): (d / nom).write_text(code + "\n")
        page = d / "page.html"; page.write_text("<html></html>")
        if defaut:
            (d / "traces.md").write_text((FX / "complete.md").read_text()); (d / "capture-390px.png").write_bytes((FX / "capture-390px.png").read_bytes())
        args = [str(FX / x) if i and args[i - 1] == "--traces" else x for i, x in enumerate(args)]
        r = subprocess.run([sys.executable, str(ICI / "controle.py"), str(page), "--mode", "app", "--ref", "https://exemple.org", *args],
                           capture_output=True, text=True, env={**os.environ, "DG_CONTROLE_OUTILS": str(d)})
    return r.returncode, r.stdout + r.stderr


ko = 0
for nom, args, code, mots in CAS:
    c, out = essai(args, defaut=not args)
    e = ([f"code {c} au lieu de {code}"] if c != code else []) + [f"« {m} » absent" for m in mots if m not in out]
    print(("OK   " if not e else "ÉCHEC") + f" {nom}" + ("" if not e else " : " + " ; ".join(e)))
    ko += bool(e)
print(f"{len(CAS) - ko}/{len(CAS)} cas de traces : {'tout passe' if not ko else str(ko) + ' échec(s)'}")
sys.exit(1 if ko else 0)
