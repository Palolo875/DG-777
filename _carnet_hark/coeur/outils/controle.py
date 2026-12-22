#!/usr/bin/env python3
"""Commande unique de contrôle (C2, 2026-12-22, Junior) : un appel au lieu de trois.

Enchaîne, sur la même page et la même largeur :
  1. medianes.py (si --ref) : seuils de retenue tirés des références (D16), passés à la porte ;
  2. porte.py : bloquants mécaniques et alertes (compte 1 tour sur 3, comme un appel direct) ;
  3. refs.py (si --ref) : marqueurs de vague du rendu contre les références (D35).
Chaque outil garde son verdict, imprimé dans son bloc. Un outil qui échoue est NON VÉRIFIÉ et n'efface pas les autres.
refs.py et medianes.py tournent à chaque appel : la page change entre deux tours, ses marqueurs aussi.

Usage : controle.py PAGE.html --mode app|site [--ref URL ...] [--origine-refs agent|humain] [--assert EXPR ...] [--reset]
Largeur des références : 390 en app, 1440 en site.
Code : 0 rien à corriger ; 1 bloquant (porte) ; 2 NON VÉRIFIÉ (un outil n'a pas pu mesurer) ; 3 tour refusé (4e appel de porte).
La ligne D35 dit si refs.py demande l'inversion (version des références principale) : c'est une décision, pas un bloquant.
"""
import argparse, re, subprocess, sys
from pathlib import Path

ICI = Path(__file__).resolve().parent


def lancer(nom, args):
    try:
        r = subprocess.run([sys.executable, str(ICI / nom), *args], capture_output=True, text=True, timeout=300)
        return r.returncode, (r.stdout + (("\n" + r.stderr.strip()) if r.returncode not in (0, 1) and r.stderr.strip() else "")).strip()
    except Exception as exc:  # outil absent, délai dépassé...
        return 2, f"{nom} n'a pas pu s'exécuter ({type(exc).__name__}). NON VÉRIFIÉ."


def main():
    ap = argparse.ArgumentParser(description="porte + refs + medianes en un appel (C2).")
    ap.add_argument("page")
    ap.add_argument("--mode", choices=["app", "site"], required=True)
    ap.add_argument("--ref", action="append", default=[], metavar="URL", help="référence lue (répétable) ; sans --ref : porte seule, seuils 5,4")
    ap.add_argument("--origine-refs", choices=["agent", "humain"], default="agent", help="qui a choisi les références (plafond 5/4 si agent)")
    ap.add_argument("--assert", dest="asserts", action="append", default=[], metavar="EXPRESSION", help="test littéral transmis à porte.py (répétable)")
    ap.add_argument("--reset", action="store_true", help="remet le compteur de tours de la porte à zéro (nouvelle page)")
    a = ap.parse_args()
    largeur = "390" if a.mode == "app" else "1440"
    codes, seuils = {}, None
    print(f"CONTROLE {Path(a.page).name} · mode {a.mode} · références : {len(a.ref)}")

    if a.ref:
        refs_args = [x for r in a.ref for x in ("--ref", r)]
        c, out = lancer("medianes.py", [a.page, *refs_args, "--origine-refs", a.origine_refs, "--largeur", largeur])
        codes["medianes"] = c
        m = re.search(r"porte\.py --seuils (\S+)", out)
        seuils = m.group(1) if m else None
        garde = [l for l in out.splitlines() if l.startswith(("MÉDIANES", "- rendu", "- http", "- ", "SEUILS", "NON VÉRIFIÉ", "→")) and "seuil de" not in l]
        print(f"\n## medianes (code {c} ; ses alertes sont reprises par la porte)\n" + "\n".join(garde or [out]))

    porte_args = [a.page, "--mode", a.mode] + (["--seuils", seuils] if seuils else []) + [x for e in a.asserts for x in ("--assert", e)] + (["--reset"] if a.reset else [])
    c, out = lancer("porte.py", porte_args)
    codes["porte"] = c
    print(f"\n## porte (code {c}{', seuils ' + seuils if seuils else ''})\n{out}")
    if c == 3:
        print("\nRÉSUMÉ : tour refusé (4e appel). NON RÉSOLU en tête du checkpoint.")
        return 3

    if a.ref:
        c, out = lancer("refs.py", [a.page, *refs_args, "--largeur", largeur])
        codes["refs"] = c
        print(f"\n## refs (code {c})\n{out}")
    else:
        print("\n## refs\nnon lancé (aucune --ref) : marqueurs de vague NON VÉRIFIÉS.")

    nv = [k for k, v in codes.items() if v == 2] + ([] if a.ref else ["refs"])
    d35 = "inversion demandée" if codes.get("refs") == 1 else ("NON VÉRIFIÉ" if "refs" in nv else "rien à inverser")
    print(f"\nRÉSUMÉ : porte {'BLOQUANT' if codes['porte'] == 1 else 'NON VÉRIFIÉE' if codes['porte'] == 2 else 'sans bloquant'} ; "
          f"D35 {d35} ; NON VÉRIFIÉ : {', '.join(nv) if nv else 'aucun'}")
    if codes["porte"] == 1:
        return 1
    return 2 if nv else 0


if __name__ == "__main__":
    sys.exit(main())
