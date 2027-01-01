#!/usr/bin/env python3
"""Recette oeil.py (pièce 8, D86) : dossier libre sans gros plans ni questions, tranches, gel, refus d'un libre réécrit."""
import json, subprocess, sys, tempfile
from pathlib import Path
O = Path(__file__).resolve().parent; F = O / "fixtures"; ok = []
def run(*a): return subprocess.run([sys.executable, O / "oeil.py", *map(str, a)], capture_output=True, text=True)
def t(nom, cond): ok.append(cond); print(("OK  " if cond else "ÉCHEC ") + nom)
T = Path(tempfile.mkdtemp())
page = T / "longue.html"
page.write_text("<!doctype html><html><head><meta name=viewport content='width=device-width'><style>body{margin:0;font:18px sans-serif}"
                "section{height:1500px;border-bottom:4px solid #333}h1{font-size:48px}</style></head><body><main><h1 id=titre>Titre</h1>"
                + "".join(f"<section><h2 class=s{i}>Section {i}</h2><p>Texte {i}</p></section>" for i in range(9)) + "</main></body></html>")
trib = T / "tribunal.json"
trib.write_text(json.dumps({"constats": [{"niveau": "ALERTE", "ou": "h1#titre trop près du bord", "largeur": [390]},
                                         {"niveau": "QUESTION", "ou": "phrase « côte à côte » : h2.s1 et h2.s2 sont-ils côte à côte ?", "largeur": [1440]},
                                         {"niveau": "BLOQUANT", "ou": "section", "largeur": [390]}]}))
D = T / "oeil" / "critique-1"
r = run("preparer", page, "--brief", "Une page test.", "--sortie", D, "--tribunal", trib)
t("préparer : code 0", r.returncode == 0)
L = D / "libre"; noms = sorted(x.name for x in L.iterdir())
t("libre : seulement des images et consigne-libre.md", all(n.endswith(".png") or n == "consigne-libre.md" for n in noms))
t("libre : aucun gros plan, aucune consigne de questions", not any(n.startswith("g-") or "questions" in n for n in noms))
t("tranches : 8 au plus par largeur", len([n for n in noms if n.startswith("t-390-")]) == 8 and len([n for n in noms if n.startswith("t-1440-")]) == 8)
c = (L / "consigne-libre.md").read_text()
t("consigne : page vue en partie signalée", "premières hauteurs" in c)
t("consigne : au plus 3 défauts, « rien à signaler » permis, pas de sous-agent", "Au plus 3" in c and "Rien à signaler" in c and "sous-agent" in c)
R = Path(str(D) + ".reserve")
g = [x.name for x in R.iterdir() if x.name.startswith("g-")]
t("réserve hors du dossier : gros plans des ALERTE et QUESTION, pas des BLOQUANT", len(g) == 2)
cq = (R / "consigne-questions.md").read_text()
t("questions : la QUESTION est posée, la raison de l'ALERTE est tue", "côte à côte" in cq and "trop près" not in cq)
t("questions : premier écran demandé (D97)", "premier_ecran" in cq and "dès le premier écran" in cq)
t("consigne : tâche « une seconde » sur sans-texte et vignette (D99)", "une seconde" in c and "une_seconde" in c)
# D100 : le masque sans texte couvre le <text> d'un SVG en ligne
from PIL import Image
sv = T / "svg.html"
sv.write_text("<!doctype html><html><body style='margin:0;background:#fff'><svg width='1440' height='600'><text x='20' y='400' font-size='300' fill='#ff0000'>KOLA</text></svg></body></html>")
Ds = T / "oeil" / "svg-1"
r = run("preparer", sv, "--brief", "x", "--sortie", Ds)
im = Image.open(Ds / "libre" / "sans-texte-1440.png").convert("RGB")
rouges = sum(1 for (rr, gg, bb) in im.getdata() if rr > 200 and gg < 80 and bb < 80)
t("sans-texte : le texte d'un SVG en ligne est masqué (D100)", r.returncode == 0 and rouges == 0)
t("figer sans libre.json : panne, code 2", run("figer", D).returncode == 2)
(L / "libre.json").write_text(json.dumps({"defauts": [{"ou": "tranche 1", "largeur": 390, "on_voit": "titre collé au bord", "on_doit_voir": "marge de 24 px"}], "livrer": "non"}))
r = run("figer", D)
t("figer : code 0 et questions/ déposé après le gel", r.returncode == 0 and (D / "questions" / "consigne-questions.md").exists() and len(list((D / "questions").glob("g-*.png"))) == 2)
(D / "questions" / "questions.json").write_text(json.dumps({"gros_plans": [{"image": "g-02-1440.png", "defaut": True, "ou": "h2", "largeur": 1440, "on_voit": "empilés", "on_doit_voir": "côte à côte"}], "premier_ecran": {"porte_idee": "non", "pourquoi": "photo repoussée sous le titre"}, "idee_vue": "Une carte d'origine des cafés de Bafoussam.", "livrer": "non"}))
(L / "libre.json").write_text(json.dumps({"defauts": [], "livrer": "oui"}))
t("clore : libre.json réécrit après le gel → code 4", run("clore", D).returncode == 4)
(L / "libre.json").write_text(json.dumps({"defauts": [{"ou": "tranche 1", "largeur": 390, "on_voit": "titre collé au bord", "on_doit_voir": "marge de 24 px"}], "livrer": "non"}))
t("second gel refusé : code 4", run("figer", D).returncode == 4)
r = run("clore", D)
o = json.loads((D / "oeil.json").read_text())
t("clore : libre et questions comptés à part, relation, goût et idee_vue (L15) notés",
  r.returncode == 0 and len(o["defauts_libre"]) == 1 and len(o["defauts_questions"]) == 1 and o["relation"] == "UNINVOLVED" and o["gout"] == "NON VÉRIFIÉ" and "Bafoussam" in o.get("idee_vue", ""))
Dt = T / "oeil" / "temoin-1"
r = run("preparer", page, "--brief", "Une page test.", "--sortie", Dt, "--temoin")
t("témoin : l'auteur se critique, SAME-AUTHOR", r.returncode == 0 and "tu as construit" in (Dt / "libre" / "consigne-libre.md").read_text()
  and json.loads((Path(str(Dt) + ".reserve") / "meta.json").read_text())["relation"] == "SAME-AUTHOR")
r = run("preparer", T / "absente.html", "--brief", "x", "--sortie", T / "oeil" / "panne")
t("page absente : panne, code 2, NON VÉRIFIÉ", r.returncode == 2 and "NON VÉRIFIÉ" in r.stdout)
print(f"{sum(ok)}/{len(ok)}"); print("RECETTE RÉUSSIE" if all(ok) else "RECETTE ÉCHOUÉE"); sys.exit(0 if all(ok) else 1)
