#!/usr/bin/env python3
"""Sert UNE recette de savoir/recettes.md (V1.8 R2026-11-25k). Sans argument : la liste."""
import re, sys, pathlib
t = (pathlib.Path(__file__).parent / "savoir" / "recettes.md").read_text(encoding="utf-8")
parts = re.split(r"(?m)^## ", t)[1:]
d = {p.split("\n", 1)[0].strip(): "## " + p for p in parts}
if len(sys.argv) < 2: print("\n".join(d)); sys.exit(0)
n = sys.argv[1]
if n not in d: print(f"recette inconnue : {n}", file=sys.stderr); sys.exit(2)
print(d[n].rstrip())
