#!/usr/bin/env python3
"""Recette de sujet.py : 3 bons, 5 fautifs, matière (3 cas, D79), contrôle de date, panne.
Limite assumée (Junior 29/12) : « banal » passe. Le script vérifie la forme, pas la fouille."""
import subprocess, sys
from pathlib import Path
H = Path(__file__).parent
def run(d, mode, *x):
    p = subprocess.run([sys.executable, str(H/"sujet.py"), str(H/"fixtures"/"sujet"/d), "--mode", mode, *x], capture_output=True, text=True)
    return p.returncode, p.stdout
cas = [("ok-simple","simple",0,None,"brief-kola.md"),("ok-studio","studio",0,None,"brief-kola.md"),("ok-retouche","retouche",0,None),
       ("ko-faits","simple",1,"sourcé sans lien"),("ko-fourni","simple",1,"absent du brief (2015)","brief-kola.md"),("banal","simple",0,"BLOQUANTS : aucun","brief-kola.md"),("ko-concepts","studio",1,"concurrent"),
       ("ko-retouche","retouche",1,"ne bouge pas"),("ko-gabarit","simple",1,"faits : 0 < 8"),("absent","simple",2,"PANNE")]
ok = True
for d,m,code,motif,*b in cas:
    c,o = run(d,m,*(["--brief",str(H/"fixtures"/"sujet"/b[0])] if b else []))
    bon = c==code and (motif is None or motif in o)
    ok &= bon; print(("OK   " if bon else "ÉCHEC"), d, m, "code", c)
for d,pg,code,motif in (("matiere-ok","page-sans-produit.html",1,"packshot.jpg est forte mais absente"),("matiere-ok","page-avec-produit.html",0,"torrefaction.jpg forte, inutilisée avec raison"),("matiere-vide",None,1,"section vide alors que matiere/")):
    x = ["--brief",str(H/"fixtures"/"sujet"/"brief-kola.md")] + (["--page",str(H/"fixtures"/"sujet"/pg)] if pg else [])
    c,o = run(d,"simple",*x)
    bon = c==code and motif in o
    ok &= bon; print(("OK   " if bon else "ÉCHEC"), d, pg or "", "code", c)
c,o = run("ok-retouche","retouche","--brief",str(H/"fixtures"/"sujet"/"brief-date-fausse.md"))
bon = c==0 and "dimanche 3 janvier 2027" not in o and "vendredi 9 janvier 2027" in o
ok &= bon; print(("OK   " if bon else "ÉCHEC"), "date : 3 janv. 2027 vrai dimanche ignoré, 9 janv. 2027 faux vendredi en alerte")
print("Recette sujet.py RÉUSSIE" if ok else "Recette sujet.py ÉCHOUÉE"); sys.exit(0 if ok else 1)
