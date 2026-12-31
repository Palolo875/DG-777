#!/usr/bin/env python3
"""Recette de sujet.py : 3 bons, 5 fautifs, matière rendue à 390 px (8 cas, D79), contrôle de date, panne.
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
K = H/"fixtures"/"sujet"/"matiere-kola"
for nom,pg,code,motif,note in (
    ("phase 1 (packshot caché + vignette 40 px)","phase1.html",1,"packshot.jpg est forte mais trop petite ou cachée",None),
    ("corrigée (packshot-800.webp)","corrigee.html",0,"torrefaction.jpg forte, absente, avec raison","note.md"),
    ("renommée (produit-hero.webp)","renommee.html",1,"packshot.jpg est forte mais absente",None),
    ("texte seul","texte-seul.html",1,"aucune photo fournie affichée",None),
    ("hors écran (left:-9999px)","hors-ecran.html",1,"packshot.jpg est forte mais absente",None),
    ("écartée sans note","corrigee.html",0,"ticket.jpg écartée sans raison dans la note",None)):
    x = ["--brief",str(H/"fixtures"/"sujet"/"brief-kola.md"),"--page",str(K/"livrable"/pg)] + (["--note",str(K/note)] if note else [])
    c,o = run("matiere-kola","simple",*x)
    bon = c==code and motif in o and (note is None or "ticket.jpg écartée" not in o)
    ok &= bon; print(("OK   " if bon else "ÉCHEC"), "matière :", nom, "code", c)
for d,code,motif in (("matiere-vide",1,"section vide alors que matiere/"),("matiere-non-inventoriee",1,"ticket.jpg non inventoriée")):
    c,o = run(d,"simple","--brief",str(H/"fixtures"/"sujet"/"brief-kola.md"))
    bon = c==code and motif in o
    ok &= bon; print(("OK   " if bon else "ÉCHEC"), d, "code", c)
c,o = run("ok-retouche","retouche","--brief",str(H/"fixtures"/"sujet"/"brief-date-fausse.md"))
bon = c==0 and "dimanche 3 janvier 2027" not in o and "vendredi 9 janvier 2027" in o
ok &= bon; print(("OK   " if bon else "ÉCHEC"), "date : 3 janv. 2027 vrai dimanche ignoré, 9 janv. 2027 faux vendredi en alerte")
# D92 : même fait sous une autre forme (run 1 : « 1 kg » contre « 1 000 g », « 1er » contre « première édition »)
sys.path.insert(0, str(H)); import sujet
B = "Sachet de 1 000 g à 10 000 FCFA. Lauréate de la première édition. Deuxième au national."
cas = [("Sachet de 1 kg à 10 000 FCFA", []), ("Lauréate de la 1re édition", []), ("2e au national", []),
       ("Sachet de 2 kg", ["2"]), ("Lauréate de la 3e édition", ["3"]), ("Sachet de 500 g", ["500"])]
bon = all(sujet.absents_du_brief(f, B) == m for f, m in cas)
ok &= bon; print(("OK   " if bon else "ÉCHEC"), "D92 : 1 kg = 1 000 g et 1re = première passent ; 2 kg, 3e, 500 g inventés bloquent")
# D124 : matiere/ sans image (vide ou fichier texte pas-de-photo.txt) ne bloque pas sur « aucune photo fournie affichée »
import tempfile, shutil
with tempfile.TemporaryDirectory() as td:
    for cas_nom, avec_txt in (("matiere/ vide", False), ("matiere/ avec pas-de-photo.txt", True)):
        D = Path(td) / ("txt" if avec_txt else "vide")
        shutil.copytree(H / "fixtures" / "sujet" / "ok-studio", D)
        (D / "matiere").mkdir(exist_ok=True)
        if avec_txt:
            (D / "matiere" / "pas-de-photo.txt").write_text("Pas de photo fournie.\n", encoding="utf-8")
        pg = D / "page.html"
        pg.write_text("<!doctype html><html><body><h1>Kola &amp; Fils</h1><p>Torréfaction à Bafoussam.</p></body></html>", encoding="utf-8")
        p = subprocess.run([sys.executable, str(H / "sujet.py"), str(D), "--mode", "studio",
                            "--brief", str(H / "fixtures" / "sujet" / "brief-kola.md"), "--page", str(pg)],
                           capture_output=True, text=True)
        bon = p.returncode == 0 and "aucune photo fournie" not in p.stdout and "pas-de-photo.txt" not in p.stdout
        ok &= bon; print(("OK   " if bon else "ÉCHEC"), "D124 :", cas_nom, "code", p.returncode)
print("Recette sujet.py RÉUSSIE" if ok else "Recette sujet.py ÉCHOUÉE"); sys.exit(0 if ok else 1)
