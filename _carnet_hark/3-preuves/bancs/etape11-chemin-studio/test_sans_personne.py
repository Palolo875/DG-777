#!/usr/bin/env python3
"""Recette sans-personne.py (D105, D114, D115) : réponses de juges simulées, 0 appel de modèle.

Couvre : juge non éprouvé qui choisit, juge recalé → palier sans juge, avis qui change avec l'ordre → A,
réponse manquante → NON VÉRIFIÉ + ancienne/A gardée, remarques et choix falsifiés détectés par les gardes.
"""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path

ICI = Path(__file__).resolve().parent
OUTILS = ICI.parents[2] / "1-vivant" / "dg-v4" / "outils"
T = Path(tempfile.mkdtemp())
ok = []

def t(nom, cond, detail=""):
    ok.append(bool(cond))
    print(("OK  " if cond else "ÉCHEC ") + nom)
    if not cond and detail:
        print("   ", detail[:600])

def sp(*args):
    return subprocess.run([sys.executable, ICI / "sans-personne.py", *map(str, args)], capture_output=True, text=True)

def page_html(titre, bg):
    return (f"<!doctype html><html lang='fr'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width'>"
            f"<style>body{{margin:0;background:{bg};color:#111;font:16px sans-serif}}main{{padding:24px}}</style></head>"
            f"<body><main><h1>{titre}</h1><p>Contenu de test.</p></main></body></html>")

def nouveau_dossier(nom, palier="autre-famille", statut=None):
    D = T / nom
    for sub in ("esquisses", "livrable", "rendus", "references"):
        (D / sub).mkdir(parents=True)
    (D / "presence.txt").write_text("sans-personne\n")
    (D / "juge.txt").write_text(f"{palier}\n")
    (D / "brief.md").write_text("Page pour un torréfacteur de Douala.\n")
    if statut is not None:
        (D / "juge-statut.json").write_text(json.dumps({"statut": statut}))
    for l, bg in (("A", "#eee"), ("B", "#dce"), ("C", "#edc")):
        (D / "esquisses" / f"{l}.html").write_text(page_html(f"Ecran {l}", bg))
    (D / "esquisses" / "cle.txt").write_text("X=B.html\nY=A.html\nZ=C.html\n")
    # fausse planche.png minimale (1x1)
    from PIL import Image
    Image.new("RGB", (40, 40), "#ddd").save(D / "esquisses" / "planche.png")
    (D / "livrable" / "index.html").write_text(page_html("Version 1", "#eee"))
    shutil.copytree(D / "livrable", D / "rendus" / "apres-phase-2")
    return D

def repondre_choix(D, nom, fini1, dist1, fini2=None, dist2=None):
    if fini2 is None: fini2, dist2 = fini1, dist1
    S = D / "duels-choix" / nom
    cle = json.loads(Path(str(S) + ".cle.json").read_text())
    for n, (fi, di) in (("1", (fini1, dist1)), ("2", (fini2, dist2))):
        inv = {v: k for k, v in cle["agents"][n].items()}
        (S / f"agent-{n}" / "reponse.json").write_text(json.dumps({"plus_fini": inv.get(fi, fi), "plus_distinctif": inv.get(di, di)}))

# 1. Juge non éprouvé : choisit B, étiquette NON VÉRIFIÉ, gardes OK ; puis falsification détectée
D1 = nouveau_dossier("non-eprouve", palier="meme-modele")
r = sp("preparer-choix", D1)
t("1. non éprouvé : preparer-choix crée oeil/choix et duels-choix", r.returncode == 0 and (D1 / "duels-choix/B-contre-A/agent-1/consigne.md").is_file(), r.stdout + r.stderr)
repondre_choix(D1, "B-contre-A", "égalité", "nouvelle")
repondre_choix(D1, "C-contre-A", "ancienne", "nouvelle")
repondre_choix(D1, "C-contre-B", "égalité", "égalité")
r = sp("clore-choix", D1)
cj = json.loads((D1 / "esquisses/choix-juge.json").read_text())
t("1. non éprouvé : choisit B (lettre X) + étiquette NON VÉRIFIÉ + palier plus bas",
  r.returncode == 0 and cj["choisi"] == "B" and (D1 / "choix.txt").read_text().startswith("X\n")
  and "goût choisi par un juge non éprouvé, NON VÉRIFIÉ" in cj["note"] and "palier plus bas" in cj["note"], cj.get("note", ""))
t("1. garde phase 2 passe sur choix intact", sp("verifier-gardes", D1, "2").returncode == 0)
# Falsification choix.txt
orig_choix = (D1 / "choix.txt").read_text()
(D1 / "choix.txt").write_text("Y\n")
t("1. garde phase 2 bloque choix.txt falsifié", sp("verifier-gardes", D1, "2").returncode == 1)
(D1 / "choix.txt").write_text(orig_choix)

# Critique non éprouvé + remarques falsifiées
r = sp("preparer-critique", D1, "1")
t("1. preparer-critique 1 crée oeil/critique-1/libre", r.returncode == 0 and (D1 / "oeil/critique-1/libre/consigne-libre.md").is_file(), r.stdout + r.stderr)
(D1 / "oeil/critique-1/libre/libre.json").write_text(json.dumps({
    "une_seconde": {"idee": "comptoir", "masse": "haut", "en_gris": "bouton"},
    "propre_au_sujet": "torréfacteur", "a_enlever": "rien",
    "defauts": [{"ou": "tranche 1", "largeur": 390, "on_voit": "titre trop petit", "on_doit_voir": "titre lisible"}],
    "ne_pas_toucher": "palette", "livrer": "non"
}))
subprocess.run([sys.executable, OUTILS / "oeil.py", "figer", D1 / "oeil/critique-1"], check=True, capture_output=True)
(D1 / "oeil/critique-1/questions/questions.json").write_text(json.dumps({"reponses": [], "defauts_ajoutes": [], "livrer": "non"}))
r = sp("clore-critique", D1, "1")
t("1. clore-critique 1 écrit remarques-1.txt depuis oeil.json", r.returncode == 0 and "titre trop petit" in (D1 / "remarques-1.txt").read_text(), r.stdout + r.stderr)
t("1. garde phase 3 passe sur remarques intactes", sp("verifier-gardes", D1, "3").returncode == 0)
(D1 / "remarques-1.txt").write_text("Remarques inventées à la main.\n")
t("1. garde phase 3 bloque remarques-1.txt falsifiées", sp("verifier-gardes", D1, "3").returncode == 1)

# 2. Juge recalé → palier sans juge (aucun appel, A reste, design non jugé, critique remet l'ancienne)
D2 = nouveau_dossier("recale", palier="autre-famille", statut="recale")
r = sp("preparer-choix", D2)
cj2 = json.loads((D2 / "esquisses/choix-juge.json").read_text())
t("2. recalé → palier sans juge : A reste (lettre Y), aucun duel posé, design non jugé",
  r.returncode == 0 and cj2["choisi"] == "A" and cj2["palier_effectif"] == "sans-juge"
  and "design non jugé" in cj2["note"] and not (D2 / "duels-choix").exists()
  and (D2 / "choix.txt").read_text().startswith("Y\n"), r.stdout)
t("2. recalé : garde phase 2 passe", sp("verifier-gardes", D2, "2").returncode == 0)
r = sp("preparer-critique", D2, "1")
t("2. recalé : critique sans appel de juge, design non jugé", r.returncode == 0 and "design non jugé" in (D2 / "remarques-1.txt").read_text() and not (D2 / "oeil/critique-1").exists())
t("2. recalé : garde phase 3 passe", sp("verifier-gardes", D2, "3").returncode == 0)
(D2 / "livrable/index.html").write_text(page_html("Version modifiée", "#f00"))
r = sp("poser-duel", D2, "1")
t("2. recalé : duel critique refuse et remet la version précédente", r.returncode == 1 and "Version 1" in (D2 / "livrable/index.html").read_text())

# 3. Avis qui change avec l'ordre → A reste au choix, ancienne version remise en critique
D3 = nouveau_dossier("ordre", palier="autre-famille", statut="eprouve")
sp("preparer-choix", D3)
repondre_choix(D3, "B-contre-A", "égalité", "nouvelle", "égalité", "ancienne")  # change avec l'ordre !
repondre_choix(D3, "C-contre-A", "ancienne", "ancienne")
repondre_choix(D3, "C-contre-B", "égalité", "égalité")
sp("clore-choix", D3)
cj3 = json.loads((D3 / "esquisses/choix-juge.json").read_text())
t("3. avis qui change avec l'ordre → A reste", cj3["choisi"] == "A" and (D3 / "choix.txt").read_text().startswith("Y\n"), str(cj3))
(D3 / "livrable/index.html").write_text(page_html("Version 2", "#cde"))
sp("poser-duel", D3, "1")
cle_d = json.loads((D3 / "duels-critique/tour-1.cle.json").read_text())
for n, pref in (("1", "nouvelle"), ("2", "ancienne")):
    inv = {v: k for k, v in cle_d["agents"][n].items()}
    (D3 / f"duels-critique/tour-1/agent-{n}/reponse.json").write_text(json.dumps({"meilleure": inv[pref], "raison": "x"}))
r = sp("trancher-duel", D3, "1", "--nature", "gout")
t("3. duel critique : avis qui change avec l'ordre → ancienne version remise (code 1)", r.returncode == 1 and "Version 1" in (D3 / "livrable/index.html").read_text(), r.stdout)

# 4. Réponse manquante → NON VÉRIFIÉ + A / ancienne version reste
D4 = nouveau_dossier("manquant", palier="autre-famille")
sp("preparer-choix", D4)
# Aucune reponse.json déposée
r = sp("clore-choix", D4)
cj4 = json.loads((D4 / "esquisses/choix-juge.json").read_text())
t("4. réponse manquante au choix → A reste + NON VÉRIFIÉ", cj4["choisi"] == "A" and "NON VÉRIFIÉ" in cj4["note"], str(cj4))
sp("preparer-critique", D4, "1")
# Aucun libre.json déposé
r = sp("clore-critique", D4, "1")
t("4. réponse manquante en critique → code 2, remarques-1.txt NON VÉRIFIÉ, garde phase 3 passe",
  r.returncode == 2 and "NON VÉRIFIÉ" in (D4 / "remarques-1.txt").read_text() and sp("verifier-gardes", D4, "3").returncode == 0, r.stdout)

# 5. Sans juge : la réparation d'un défaut nommé suit la règle machine ; le goût est retiré
import hashlib
def emp(P):
    h = hashlib.sha256()
    for f in sorted(Path(P).rglob("*")):
        if f.is_file():
            h.update(str(f.relative_to(P)).encode()); h.update(f.read_bytes())
    return h.hexdigest()[:16]

def page_reparee(prix="2 500", contact="Contactez-nous"):
    return ("<!doctype html><html><head><meta charset='utf-8'></head><body><main>"
            f"<section id='prix'><p>Prix {prix} FCFA</p></section>"
            f"<section id='contact'><p>{contact}</p></section></main></body></html>")

CLE = "verite|prix introuvable|390|section#prix"
FAUX = {"outil": "verite", "regle": "prix introuvable", "niveau": "BLOQUANT", "ou": "section#prix", "cle": CLE, "statut": "introduit"}

def tribunal(D, constats):
    (D / "tribunal.json").write_text(json.dumps({"empreinte": emp(D / "livrable"), "mode": "studio",
        "date": "2026-12-31", "constats": constats}, ensure_ascii=False))

def dossier_reparation(nom, palier="sans-juge", statut=None):
    D = nouveau_dossier(nom, palier=palier, statut=statut)
    (D / "livrable/index.html").write_text(page_reparee("9 900"))
    shutil.rmtree(D / "rendus/apres-phase-2"); shutil.copytree(D / "livrable", D / "rendus/apres-phase-2")
    tribunal(D, [FAUX])
    sp("preparer-choix", D)
    if palier != "sans-juge" and statut != "recale":
        sp("clore-choix", D)
    sp("preparer-critique", D, 1)
    return D

def phase(D, n=3):
    return subprocess.run(["bash", ICI / "verifier-phase.sh", D, str(n)], capture_output=True, text=True)

def livre(D): return (D / "livrable/index.html").read_text()

for nom, palier, statut in (("sj-rep", "sans-juge", None), ("rec-rep", "autre-famille", "recale")):
    D = dossier_reparation(nom, palier, statut)
    t(f"5. {nom} : le défaut machine est nommé dans les remarques", CLE in (D / "remarques-1.txt").read_text())
    (D / "livrable/index.html").write_text(page_reparee())
    tribunal(D, [])
    r0 = sp("poser-duel", D, 1, "--nature", "reparation")
    r = sp("trancher-duel", D, 1, "--nature", "reparation", "--cite", CLE)
    v = phase(D)
    t(f"5. {nom} : réparation gardée sans juge et conservée en phase 3",
      r0.returncode == 0 and r.returncode == 0 and v.returncode == 0 and livre(D) == page_reparee()
      and not list((D / "duels-critique").glob("**/agent-*")), r0.stdout + r.stdout + r.stderr + v.stdout + v.stderr)

D = dossier_reparation("sj-gout")
(D / "livrable/index.html").write_text(page_reparee("9 900", "Un nouveau style"))
r = sp("poser-duel", D, 1)
v = phase(D)
t("5. sans-juge : changement de goût retiré", r.returncode == 1 and v.returncode == 0 and livre(D) == page_reparee("9 900"))

for nom, contenu, constats in (
    ("hors-zone", page_reparee("2 500", "Un nouveau style"), []),
    ("nouveau-bloquant", page_reparee("2 500"), [dict(FAUX, cle="verite|autre", regle="autre")]),
):
    D = dossier_reparation("sj-" + nom)
    (D / "livrable/index.html").write_text(contenu)
    tribunal(D, constats)
    r = sp("trancher-duel", D, 1, "--nature", "reparation", "--cite", CLE)
    t(f"5. sans-juge : réparation {nom} refusée", r.returncode == 1 and livre(D) == page_reparee("9 900"), r.stdout + r.stderr)

# 6. Aucun verdict : la phase 3 remet la version précédente
D = dossier_reparation("sans-duel", "autre-famille", "eprouve")
# La critique simulée de ce dossier n'a pas eu de réponse : préparer des remarques manquantes.
sp("clore-critique", D, 1)
(D / "livrable/index.html").write_text(page_reparee("9 900", "Changement de goût"))
v = phase(D)
dec = json.loads((D / "duels-critique/tour-1/decision.json").read_text()) if (D / "duels-critique/tour-1/decision.json").is_file() else {}
t("6. phase 3 (défaut 3) : changement sans duel → arrêt en code 1, livrable conservé, message clair",
  v.returncode == 1 and livre(D) == page_reparee("9 900", "Changement de goût")
  and "trancher-duel" in (v.stdout + v.stderr),
  v.stdout + v.stderr)

def juger_tour(D, n, pref=("nouvelle", "nouvelle")):
    r = sp("poser-duel", D, n)
    cle = json.loads((D / f"duels-critique/tour-{n}.cle.json").read_text())
    for k, pr in zip(("1", "2"), pref):
        inv = {val: let for let, val in cle["agents"][k].items()}
        (D / f"duels-critique/tour-{n}/agent-{k}/reponse.json").write_text(json.dumps({"meilleure": inv[pr], "raison": "x"}))
    return sp("trancher-duel", D, n, "--nature", "gout")

D = dossier_reparation("gagnant", "autre-famille", "eprouve")
sp("clore-critique", D, 1)
gagnante = page_reparee("9 900", "Version préférée")
(D / "livrable/index.html").write_text(gagnante)
r = juger_tour(D, 1)
v = phase(D)
t("6. phase 3 : changement gagnant gardé", r.returncode == 0 and v.returncode == 0 and livre(D) == gagnante, r.stdout + r.stderr + v.stdout + v.stderr)

(D / "livrable/index.html").write_text(page_reparee("9 900", "Encore un changement"))
r = sp("poser-duel", D, 2)
v = sp("clore-phase", D, 4)
t("6. phase 4 (défaut 3) : duel posé sans verdict → arrêt en code 1, livrable conservé", v.returncode == 1 and livre(D) == page_reparee("9 900", "Encore un changement") and "trancher-duel" in (v.stdout + v.stderr), v.stdout + v.stderr)

D = dossier_reparation("apres-verdict", "autre-famille", "eprouve")
sp("clore-critique", D, 1)
(D / "livrable/index.html").write_text(gagnante)
juger_tour(D, 1)
(D / "livrable/index.html").write_text(page_reparee("9 900", "Modifié après le verdict"))
v = phase(D)
t("6. phase 3 : modification après le verdict → version précédente remise", v.returncode == 0 and livre(D) == page_reparee("9 900"), v.stdout + v.stderr)

shutil.rmtree(T, ignore_errors=True)
print(f"{sum(ok)}/{len(ok)}")
print("RECETTE RÉUSSIE" if all(ok) else "RECETTE ÉCHOUÉE")
sys.exit(0 if all(ok) else 1)
