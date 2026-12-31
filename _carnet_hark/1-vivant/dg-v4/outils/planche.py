#!/usr/bin/env python3
"""Planche aveugle d'un lot (banc 7) : lettres tirées au hasard, captures refaites par le même script (DPR 1), clé HORS DÉPÔT.
Usage : planche.py N PAGE_A PAGE_F PAGE_B [PAGE_P]   (ordre fixe des bras : A, F, B, P ; P seulement s'il a été lancé)
Écrit : /workspace/work/e7/hors-depot/cle-lotN.txt (clé) et /workspace/work/e7/lN/planche/<LETTRE>-<largeur>-{premier-ecran,page-entiere}.png + <LETTRE>.html.
La planche du jugement montre A, F, B ; P reste hors planche (comme à l'étape 6) et sert au coût et aux bloquants."""
import random, shutil, sys
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); import horloge  # noqa: F401  D93 : heure figée pour tout rendu
from pathlib import Path
from playwright.sync_api import sync_playwright
n, pages = sys.argv[1], sys.argv[2:]
bras = ["A", "F", "B", "P"][:len(pages)]
W = Path(f"/workspace/work/e7/l{n}"); out = W / "planche"; shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True)
juges = [b for b in bras if b != "P"]; lettres = random.SystemRandom().sample(["K", "L", "M"], len(juges))
cle = dict(zip(juges, lettres))
largeurs = [390] if "lot3" in str(W) or n == "3" else [390, 1440]
with sync_playwright() as p:
    nav = p.chromium.launch()
    for b, page in zip(bras, pages):
        if b == "P": continue
        L_ = cle[b]; shutil.copy(page, out / f"{L_}.html")
        for L in largeurs:
            pg = nav.new_page(viewport={"width": L, "height": 844 if L == 390 else 900}, device_scale_factor=1)
            pg.goto(Path(page).resolve().as_uri(), wait_until="load"); pg.wait_for_timeout(800)
            pg.screenshot(path=str(out / f"{L_}-{L}-premier-ecran.png")); pg.screenshot(path=str(out / f"{L_}-{L}-page-entiere.png"), full_page=True)
            pg.close()
    nav.close()
k = Path("/workspace/work/e7/hors-depot") / f"cle-lot{n}.txt"; k.parent.mkdir(parents=True, exist_ok=True)
k.write_text(f"Clé lot {n} (hors dépôt jusqu'aux verdicts) : " + ", ".join(f"{L_} = {b}7" for b, L_ in sorted(cle.items(), key=lambda x: x[1])) + "\n")
print(f"Planche lot {n} : {', '.join(sorted(cle.values()))} dans {out} ; clé dans {k} (ne pas pousser avant les verdicts).")
