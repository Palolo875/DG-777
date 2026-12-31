#!/usr/bin/env python3
"""Recette savoir.py + jurisprudence.py (pièce 10, D88). Dossiers temporaires, aucun agent, 0 jeton (~3 min)."""
import json, os, shutil, subprocess, sys, tempfile
from pathlib import Path
O = Path(__file__).resolve().parent; T = Path(tempfile.mkdtemp()); ok = True
sys.path.insert(0, str(O)); import savoir
def verif(nom, cond, sortie=""):
    global ok; ok &= bool(cond); print("OK   " if cond else "ÉCHEC", nom, flush=True)
    if not cond: print(str(sortie)[-1500:])

# 1. Déclencheurs : ancres, valeurs, normes, seuil maison
verif("declencheurs.tsv conforme (ancres existantes, aucune valeur hors normes)", not savoir.verifier(), savoir.verifier())
verif("geste avec une valeur (16 px) : refusé", savoir.valeurs_interdites("Marge d'au moins 16 px."))
verif("geste avec une couleur (#c0392b) : refusé", savoir.valeurs_interdites("Mets le bouton en #c0392b."))
verif("norme (contraste 4,5:1, cible 24 px) : permise", not savoir.valeurs_interdites("Contraste d'au moins 4,5:1, cible de 24 px."))
verif("12 px sans « seuil maison » : refusé (pas une norme WCAG)", savoir.valeurs_interdites("Texte d'au moins 12 px."))
verif("12 px écrit « seuil maison » : permis", not savoir.valeurs_interdites("Texte d'au moins 12 px (seuil maison)."))
em = json.loads((O / "regles-emises.json").read_text(encoding="utf-8"))
sans = [k for k in em if savoir.router({"outil": k.split("|")[0], "regle": k.split("|", 1)[1]}) is None]
verif(f"chaque règle émise sur les fixtures ({len(em)}) a une route", not sans, sans)

# 2. Tirage par règle et par run
c390 = {"outil": "fini", "regle": "bloc vide", "largeur": [390]}; c1440 = dict(c390, largeur=[1440])
verif("tirage : même règle à 390 et 1440 dans le même bras", savoir.servi(c390, "run-A") == savoir.servi(c1440, "run-A"))
verif("tirage reproductible", all(savoir.servi(c390, f"r{i}") == savoir.servi(c390, f"r{i}") for i in range(20)))
moit = sum(savoir.servi({"outil": "x", "regle": f"r{i}"}, "run-A") for i in range(400))
verif(f"tirage : environ une règle sur deux servie ({moit}/400)", 160 <= moit <= 240)

# 3. Journal : efficace, cachée, introuvable, sans route
DON = "# Données\n- Terrific Coffee, Douala, Bonapriso.\n- Café de Melong, paquet de 250 g : 3 500 FCFA.\n"
PAGE = """<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Terrific Coffee, Bonapriso</title><meta name="description" content="Café de Melong à Bonapriso, Douala.">
<style>:root{--fond:#F3ECE1;--encre:#221A14}body{margin:0;background:var(--fond);color:var(--encre);font:17px/1.5 system-ui,sans-serif}
main{max-width:40rem;margin:0 auto;padding:24px 20px}.vide{height:160px;STYLE}</style></head>
<body><main><h1>Terrific Coffee, Bonapriso</h1><p>Café de Melong, paquet de 250&nbsp;g&nbsp;: <strong>3&nbsp;500&nbsp;FCFA</strong>.</p>
<div class="CLASSE">CONTENU</div></main></body></html>"""
def dossier(nom):
    D = T / nom; (D / "livrable").mkdir(parents=True); (D / "donnees.md").write_text(DON, encoding="utf-8"); return D
def page(D, style="", classe="vide", contenu=""):
    (D / "livrable/index.html").write_text(PAGE.replace("STYLE", style).replace("CLASSE", classe).replace("CONTENU", contenu), encoding="utf-8")
def tour(D, etape, env=None):
    subprocess.run([sys.executable, O / "controle.py", D, "--etape", etape, "--mode", "simple"], capture_output=True, text=True, timeout=900, env=env)
def journal(D):
    f = D / "rendus/savoir-journal.jsonl"
    return [json.loads(l) for l in f.read_text().splitlines()] if f.exists() else []
def issue(D):
    return [j["issue"] for j in journal(D) if j.get("regle") == "fini|bloc vide" and "issue" in j]

for nom, apres, attendu in [("efficace", dict(contenu="Torréfié chaque mardi à Bonapriso."), "efficace"),
                            ("cachee", dict(style="display:none"), "cachée"),
                            ("introuvable", dict(classe="autre"), "introuvable")]:
    D = dossier(nom); page(D); tour(D, "a")
    tm = (D / "tribunal.md").read_text()
    page(D, **apres); tour(D, "b")
    verif(f"{nom} : issue « {attendu} »", attendu in issue(D), issue(D) + [tm[-400:]])
    if nom == "efficace":
        verif("tribunal.md montre la route et le geste", "→ media-image#routes" in tm, tm)
        verif("efficace : suivie", any(j.get("suivie") for j in journal(D) if "issue" in j))
D = dossier("sansroute"); page(D)
tsv = T / "d.tsv"; tsv.write_text("\n".join(l for l in (O / "declencheurs.tsv").read_text().splitlines() if not l.startswith("fini\tbloc vide")))
tour(D, "a", env=dict(os.environ, DG_DECLENCHEURS=str(tsv)))
hj = (D / "rendus/harnais-journal.md").read_text() if (D / "rendus/harnais-journal.md").exists() else ""
verif("constat sans route : au journal du harnais, rien dans le tribunal de l'agent",
      "constat sans route : fini|bloc vide" in hj and "sans route" not in (D / "tribunal.md").read_text(), hj)

# 4. Bilan : réécriture, introuvables à part, bras du tirage
B = T / "bilan"; (B / "rendus").mkdir(parents=True)
L = [{"regle": "x|r", "route": "typo#titre", "servi": True, "evenement": "servie", "tirage": "t"} for _ in range(10)]
L += [{"regle": "x|r", "route": "typo#titre", "servi": True, "tirage": "t", "suivie": True, "issue": "cachée"} for _ in range(8)]
L += [{"regle": "x|r", "route": "typo#titre", "servi": True, "tirage": "t", "suivie": True, "issue": "efficace"} for _ in range(2)]
L += [{"regle": "y|r", "route": "typo#voix", "servi": True, "evenement": "servie", "tirage": "t"} for _ in range(10)]
L += [{"regle": "y|r", "route": "typo#voix", "servi": True, "tirage": "t", "suivie": True, "issue": "introuvable"} for _ in range(9)]
L += [{"regle": "y|r", "route": "typo#voix", "servi": True, "tirage": "t", "suivie": True, "issue": "efficace"}]
L += [{"regle": "z|r", "route": "typo#lecture-echelle", "servi": False, "tirage": "t", "suivie": False, "issue": "toujours là"} for _ in range(3)]
(B / "rendus/savoir-journal.jsonl").write_text("\n".join(json.dumps(j) for j in L))
b = savoir.bilan([B])
# D94 : la même alerte restée 30 tours = servie une fois
Tz = T / "bilan-d94"; (Tz / "rendus").mkdir(parents=True)
(Tz / "rendus/savoir-journal.jsonl").write_text("\n".join(json.dumps({"regle": "z|r", "route": "typo#z", "servi": True, "evenement": "servie", "tirage": "t", "cle": "k1", "tour": i}) for i in range(30)) + "\n")
verif("D94 : une alerte servie 30 tours compte 1", savoir.bilan([Tz])["routes"]["typo#z"]["servie"] == 1, savoir.bilan([Tz]))
verif("bilan : route servie 10 fois, efficace 2 sur 10 mesurées → à réécrire", "typo#titre" in b["a_reecrire"], b)
verif("bilan : introuvables comptés à part, jamais comme échec", "typo#voix" not in b["a_reecrire"] and b["routes"]["typo#voix"]["introuvable"] == 9, b)
verif("bilan : bras du tirage séparés", b["tirage"][False]["mesurees"] == 3 and b["tirage"][True]["efficace"] == 3, b["tirage"])

# 5. Jurisprudence
R = T / "j.json"
def j(*a): return subprocess.run([sys.executable, O / "jurisprudence.py", "--registre", R, *a], capture_output=True, text=True, timeout=900)
r = j("ajouter", "--quoi", "Barre aplatie : longueur rendue ≠ valeur (D65)", "--qui", "juges", "--categorie", "juste", "--page", O / "fixtures/det-barre-faux.html")
verif("ajouter : cas juste → contrôle en essai", r.returncode == 0 and json.loads(R.read_text())["cas"][0]["statut"] == "essai", r.stdout + r.stderr)
cmd = f"{sys.executable} {O / 'detecteur.py'} {{page}} --json"
r = j("essayer", "J001", "--commande", cmd, "--attendu", "barre", "--cas", O / "fixtures/det-barre-faux.html")
verif("D65 rejoué : cas attrapé, mais corpus propre < 20 → reste en essai", r.returncode == 1 and "corpus trop petit" in r.stdout, r.stdout + r.stderr)
for n, attendu in ((20, "ALERTE permise"), (40, "BLOQUANT proposable")):
    C = T / f"corpus{n}"; C.mkdir()
    for i in range(n): shutil.copy(O / "fixtures/det-barre-propre.html", C / f"p{i}.html")
    (C / "liste.txt").write_text("\n".join(f"p{i}.html" for i in range(n)))
    r = j("essayer", "J001", "--commande", cmd, "--attendu", "barre", "--cas", O / "fixtures/det-barre-faux.html", "--corpus", C / "liste.txt")
    verif(f"corpus de {n} pages, 0 faux positif : {attendu}", attendu in r.stdout, r.stdout + r.stderr)
C = T / "corpusfp"; C.mkdir()
for i in range(19): shutil.copy(O / "fixtures/det-barre-propre.html", C / f"p{i}.html")
shutil.copy(O / "fixtures/det-barre-faux.html", C / "p19.html"); (C / "liste.txt").write_text("\n".join(f"p{i}.html" for i in range(20)))
r = j("essayer", "J001", "--commande", cmd, "--attendu", "barre", "--cas", O / "fixtures/det-barre-faux.html", "--corpus", C / "liste.txt")
verif("un faux positif sur le corpus : retour en essai", r.returncode == 1 and json.loads(R.read_text())["cas"][0]["statut"] == "essai", r.stdout)
r = j("ajouter", "--quoi", "Préfère un fond sombre", "--qui", "Junior", "--categorie", "gout")
verif("goût : jamais promu (destin rien)", json.loads(R.read_text())["cas"][-1]["destin"] == "rien")
for i in range(4): j("ajouter", "--quoi", f"contrôle candidat {i}", "--qui", "oeil", "--categorie", "juste")
r = j("ajouter", "--quoi", "sixième", "--qui", "oeil", "--categorie", "juste")
verif("6e contrôle en essai : refusé (5 au plus)", r.returncode == 1, r.stdout)
for b_, p_ in (("cafe", "Junior"), ("cafe", "Junior")):
    j("ajouter", "--quoi", "horaires du marché en premier", "--qui", "Junior", "--categorie", "metier", "--brief", b_, "--personne", p_)
r = j("promouvoir-exemple", "--cle", "horaires du marché")
verif("métier : 2 cas, 1 brief → exemple refusé", r.returncode == 1, r.stdout)
j("ajouter", "--quoi", "horaires du marché en premier", "--qui", "Awa", "--categorie", "metier", "--brief", "boulangerie", "--personne", "Awa")
r = j("promouvoir-exemple", "--cle", "horaires du marché")
verif("métier : 3 cas, 2 briefs, 2 personnes → exemple servi", r.returncode == 0, r.stdout)

shutil.rmtree(T, ignore_errors=True)
print("Recette savoir.py + jurisprudence.py", "RÉUSSIE" if ok else "ÉCHOUÉE"); sys.exit(0 if ok else 1)
