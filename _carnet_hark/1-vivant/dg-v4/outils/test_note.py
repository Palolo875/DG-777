#!/usr/bin/env python3
"""Recette rapide note.py (D105, D114, D115) : quatre paliers de juge, oeil/critique-N/oeil.json, juge recalé."""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path
O = Path(__file__).resolve().parent
sys.path.insert(0, str(O))
from controle import empreinte

T = Path(tempfile.mkdtemp()); ok = []
def t(nom, cond): ok.append(bool(cond)); print(("OK  " if cond else "ÉCHEC ") + nom)
def verdict(genre, D, choix="B", mode="ok", sortie=None):
    """Crée des réponses simulées et fait écrire le verdict par duel.py, sans capture d'écran."""
    def poser(S, question, rep):
        shutil.rmtree(S, ignore_errors=True)
        S.mkdir(parents=True, exist_ok=True)
        Path(str(S) + ".cle.json").write_text(json.dumps({"question": question, "agents": {
            "1": {"K": "ancienne", "L": "nouvelle"}, "2": {"K": "ancienne", "L": "nouvelle"}}}))
        lettre = {"ancienne": "K", "nouvelle": "L", "égalité": "égalité"}
        for n, v in enumerate(rep, 1):
            if v is None: continue
            if question == "choix":
                x = {"plus_fini": lettre["égalité"], "plus_distinctif": lettre[v]}
            else:
                x = {"meilleure": lettre[v]}
            (S / f"agent-{n}").mkdir(exist_ok=True)
            (S / f"agent-{n}" / "reponse.json").write_text(json.dumps(x))
    st = ["--statut", D / "juge-statut.json"] if (D / "juge-statut.json").is_file() else []
    premier = ["nouvelle", "nouvelle"] if mode == "ok" else ["nouvelle", "ancienne"] if mode == "ordre" else ["nouvelle", None]
    if genre == "choix":
        for c in "ABC":
            q = D / "esquisses" / f"{c}.html"
            q.parent.mkdir(exist_ok=True); q.write_text(c)
        poser(D / "duels-choix/B-contre-A", "choix", premier if choix == "B" else ["ancienne", "ancienne"])
        poser(D / "duels-choix/C-contre-A", "choix", premier if choix == "C" else ["ancienne", "ancienne"])
        poser(D / "duels-choix/C-contre-B", "choix", ["égalité", "égalité"])
        subprocess.run([sys.executable, O / "duel.py", "trancher-choix", D, "--palier", (D / "juge.txt").read_text().strip(), *st], capture_output=True, check=True)
    else:
        S = D / sortie
        poser(S, "duel", premier)
        subprocess.run([sys.executable, O / "duel.py", "trancher", S, "--palier", (D / "juge.txt").read_text().strip(), *st], capture_output=True)

def cas(nom, palier, statut, avec_oeil=True, choix=None):
    D = T / nom; (D / "livrable").mkdir(parents=True); (D / "rendus").mkdir()
    (D / "livrable/index.html").write_text("<h1>Test</h1>")
    emp = empreinte(D / "livrable")
    (D / "tribunal.json").write_text(json.dumps({"empreinte": emp, "mode": "studio", "date": "2026-12-31", "constats": [], "pannes": []}))
    (D / "juge.txt").write_text(palier + "\n")
    if statut: (D / "juge-statut.json").write_text(json.dumps({"statut": statut}))
    if avec_oeil:
        (D / "oeil/critique-1").mkdir(parents=True)
        (D / "oeil/critique-1/oeil.json").write_text("{}")
    if choix:
        (D / "esquisses").mkdir(exist_ok=True)
        (D / "esquisses/choix-juge.json").write_text(json.dumps({"choisi": choix}))
    if choix and choix != "A":
        verdict("choix", D, choix, "ok")
    r = subprocess.run([sys.executable, O / "note.py", D], capture_output=True, text=True)
    return r.returncode, (D / "bulletin.md").read_text() if (D / "bulletin.md").is_file() else ""

c, b = cas("pers", "personne", None, False)
t("palier personne → goût choisi par la personne", c == 0 and "goût choisi par la personne" in b)
c, b = cas("ep", "autre-famille", "eprouve", True, "B")
t("juge éprouvé autre-famille → PROUVÉ, goût vérifié par le juge, choix piste B",
  c == 0 and "goût vérifié par le juge" in b.split("## PROUVÉ")[1].split("## NON VÉRIFIÉ")[0] and "piste B" in b)
c, b = cas("ne", "meme-modele", "non eprouve", True, "C")
t("juge non éprouvé même modèle → NON VÉRIFIÉ + palier plus bas",
  c == 0 and "goût choisi par un juge non éprouvé, NON VÉRIFIÉ" in b and "palier plus bas" in b)
c, b = cas("rec", "autre-famille", "recale", False, "A")
t("juge recalé → palier sans juge, design non jugé", c == 0 and "design non jugé" in b and "juge recalé" in b)
c, b = cas("sj", "sans-juge", None, False, "A")
t("palier sans-juge → design non jugé", c == 0 and "design non jugé" in b)
def relire(nom):
    D = T / nom
    r = subprocess.run([sys.executable, O / "note.py", D], capture_output=True, text=True)
    b = (D / "bulletin.md").read_text()
    return r.returncode, b

def verifier_choix(nom, mode):
    cas(nom, "autre-famille", "eprouve", True, "B")
    D = T / nom
    verdict("choix", D, "B", mode)
    cj = json.loads((D / "esquisses/choix-juge.json").read_text())
    c, b = relire(nom)
    return c, b, cj

c, b, cj = verifier_choix("ep-manque", "manque")
ligne = b.splitlines()[1]
t("juge éprouvé, réponse manquante au choix → A, réponse du juge manquante, goût NON VÉRIFIÉ",
  c == 0 and cj["choisi"] == "A" and "choix=piste A" in ligne and "réponse du juge manquante, goût NON VÉRIFIÉ" in ligne
  and "goût vérifié par le juge" not in b and "réponse du juge manquante" in b.split("## NON VÉRIFIÉ")[1])
c, b, cj = verifier_choix("ep-ordre", "ordre")
ligne = b.splitlines()[1]
t("juge éprouvé, avis différent selon l'ordre → A gardée, goût NON VÉRIFIÉ",
  c == 0 and cj["choisi"] == "A" and "choix=piste A" in ligne and "avis différent selon l'ordre" in ligne
  and "goût vérifié par le juge" not in b)

for nom, mode, attendu in (("cr-manque", "manque", "réponse du juge manquante, goût NON VÉRIFIÉ"),
                           ("cr-ordre", "ordre", "avis différent selon l'ordre, goût NON VÉRIFIÉ")):
    cas(nom, "autre-famille", "eprouve", True, "B")
    verdict("duel", T / nom, mode=mode, sortie="duels-critique/tour-1")
    c, b = relire(nom)
    t(f"critique {nom} → chaque décision garde son étiquette",
      c == 0 and attendu in b.splitlines()[1]
      and any(l.startswith("- choix : piste B ; goût vérifié par le juge") for l in b.splitlines())
      and any(l.startswith("- critique 1 : ancienne version gardée ; " + attendu) for l in b.splitlines()))

cas("fin-manque", "autre-famille", "eprouve", True, "B")
D = T / "fin-manque"; (D / "rendus/finition").mkdir()
(D / "rendus/finition/finition.json").write_text(json.dumps({"mode": "studio", "lots": [
    {"n": 1, "declare": "amelioration", "type": "amelioration", "issue": "proposition", "resultat": "manquant", "raisons": []}]}))
c, b = relire("fin-manque")
t("finition, réponse manquante → NON VÉRIFIÉ dans la ligne Juge",
  c == 0 and "réponse du juge manquante, goût NON VÉRIFIÉ" in b.splitlines()[1])

cas("sans-verdict", "autre-famille", "eprouve", True)
c, b = relire("sans-verdict")
t("juge éprouvé sans verdict consigné → pas de goût vérifié", c == 0 and "goût vérifié par le juge" not in b)

# P8 & P9 (L12) : idee.md dans bulletin.md (étiquettes + idées conditionnelles + duel d'idée)
cas("p8-p9", "autre-famille", "eprouve", True)
Dp = T / "p8-p9"
(Dp / "presence.txt").write_text("sans-personne\n", encoding="utf-8")
(Dp / "idee.md").write_text(
    "## Idée retenue\nB — Carte d'origine des lots de Bafoussam.\n\n"
    "## Direction\n- MATIÈRE : carte des lots dessinée en aplats.\n- MOBILE : la carte sous le titre.\n\n"
    "## Autres pistes\n- C — Calendrier de torréfaction.\n- D — Carnet de dégustation.\n\n"
    "## Idées conditionnelles\n- Traçabilité par producteur (question : pouvez-vous fournir le nom des coopératives ?)\n",
    encoding="utf-8"
)
(Dp / "duels-idee").mkdir(exist_ok=True)
(Dp / "duels-idee/decision.json").write_text(json.dumps({"gardee": "nouvelle", "repli": False, "note": "idée vérifiée à l'écran sans défaut de plancher"}), encoding="utf-8")
c, b = relire("p8-p9")
t("P8/P9 : étiquettes, idées conditionnelles et duel d'idée dans bulletin.md",
  c == 0 and "choisie sans humain, non vérifiée" in b and "plafond limité par le brief" in b
  and "coopératives" in b and "idée vérifiée" in b)
c, b = relire("p8-p9")
t("P12 : fiche de direction de idee.md reportée dans bulletin.md",
  c == 0 and "### Direction" in b and "carte des lots dessinée en aplats" in b)

# P10 (L13) : registre demandes.md (ouverte → code 1, soldé → code 0)
cas("p10-ouvert", "autre-famille", "eprouve", True)
(T / "p10-ouvert" / "demandes.md").write_text(
    "| Demande | Nature | État | Raison |\n| --- | --- | --- | --- |\n"
    "| Contraste cartes | défaut | faite | lot 1 |\n"
    "| Ajouter photo atelier | matière | ouverte | |\n", encoding="utf-8")
c, b = relire("p10-ouvert")
t("P10 : demandes.md avec demande ouverte → refusé (code 1) et signalé",
  c == 1 and "demande(s) encore ouverte(s)" in b)

cas("p10-solde", "autre-famille", "eprouve", True)
(T / "p10-solde" / "demandes.md").write_text(
    "| Demande | Nature | État | Raison |\n| --- | --- | --- | --- |\n"
    "| Contraste cartes | défaut | faite | lot 1 |\n"
    "| Ajouter photo atelier | matière | refusée | aucune photo fournie dans le brief |\n", encoding="utf-8")
c, b = relire("p10-solde")
t("P10 : demandes.md soldé (faite + refusée avec raison) → code 0",
  c == 0 and "1 faite(s), 1 refusée(s), 0 ouverte(s)" in b)

# L15 : comparaison finale à l'œil en aveugle (idee.md vs oeil.json idee_vue)
(T / "p8-p9" / "oeil.json").write_text(json.dumps({"idee_vue": "Carte des lots de Bafoussam"}), encoding="utf-8")
c, b = relire("p8-p9")
t("L15 : idée vue en aveugle par l'œil reportée en face de l'idée retenue dans bulletin.md",
  c == 0 and "Vérification finale à l'œil en aveugle (L15)" in b and "Carte des lots de Bafoussam" in b)

shutil.rmtree(T)
print(f"{sum(ok)}/{len(ok)}"); print("RECETTE RÉUSSIE" if all(ok) else "RECETTE ÉCHOUÉE"); sys.exit(0 if all(ok) else 1)
