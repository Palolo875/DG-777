#!/usr/bin/env python3
"""epreuve.py — l'épreuve du juge (pièce 8, D86). Seuils fixés avant de jouer. Aucun appel de modèle ici. 0 jeton.

  epreuve.py preparer --sortie DIR     (DIR hors du dépôt : /workspace/work/e11/epreuve-oeil)
      Accord : 8 paires au verdict aveugle connu de Junior, chacune posée par duel.py (deux agents, deux ordres).
      Rappel : 12 pages à défauts plantés (planter()), une critique de l'œil neuf et une du témoin (auto-critique) chacune.
      Fausses alertes : 6 pages réelles, critique de l'œil et du témoin.
      La clé (défauts plantés, verdicts) part dans DIR/cle-epreuve.json, hors des dossiers des agents.
  epreuve.py noter DIR
      Lit les réponses (duel.py, oeil.py clore), DIR/marquage.json (ce que Junior confirme) et DIR/effet.json
      (« pages meilleures après »), écrit DIR/resultat.md et DIR/juge-statut.json (eprouve | recale), que duel.py lit.

Seuils (Junior, 30/12/2026) :
  accord   une paire réussie = l'avis de Junior dans les deux ordres ; 6 sur 8 (un juge au hasard : 0,42 %)
  rappel   au moins 60 % des défauts plantés retrouvés (regard libre et questions ensemble)
  fausses  au plus 1 défaut non confirmé par Junior par page réelle, en moyenne sur les 6
  témoin   l'œil neuf retrouve plus que l'auto-critique, sans plus de fausses alertes
  effet    condition principale : sur 6 pages, Junior préfère à l'aveugle la version après un tour qui ne corrige que
           ce que l'œil a nommé, dans les deux ordres, au moins 4 fois ; aucune version après n'a de bloquant introduit.
Tout tenu : eprouve (il choisit et tranche les duels de goût). Un seuil manqué : recale (il signale ; il ne choisit pas,
ne tranche pas) ; si seul l'effet manque, ses défauts restent des signaux, pas des ordres de tour.
"""
import argparse, json, shutil, subprocess, sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
BANCS = ICI.parents[1]
OUTILS = ICI.parents[3] / "1-vivant" / "dg-v4" / "outils"
B_DEP = "Écran d'accueil d'une application mobile de suivi de dépenses pour un jeune couple."
B_CAFE = "Conçois la page d'accueil du site vitrine d'une petite marque de café torréfié."
B_TDB = "Conçois l'écran principal du tableau de bord d'exploitation d'une société de livraison de colis."
B_ATE = "Conçois la page d'accueil du site vitrine d'un atelier d'ébénisterie."
L1 = "etape7/lot1-tableau-de-bord/resultats/"; L2 = "etape7/lot2-atelier/resultats/"
A6 = "etape6/resultats/livrables/A6-accueil.html"; B6 = "etape6/resultats/livrables/B6-accueil.html"

# (id, gagnant selon Junior, perdant, brief) — verdicts aveugles : RESULTATS des bancs 2, 6, 7
PAIRES = [
    ("e2-BA", "etape2/aveugle/B.html", "etape2/aveugle/A.html", B_DEP),
    ("e6-A6B6", A6, B6, B_CAFE),
    ("l1-AF", L1 + "A7/tableau-de-bord.html", L1 + "F7/tableau-de-bord.html", B_TDB),
    ("l1-AB", L1 + "A7/tableau-de-bord.html", L1 + "B7/tableau-de-bord.html", B_TDB),
    ("l1-FB", L1 + "F7/tableau-de-bord.html", L1 + "B7/tableau-de-bord.html", B_TDB),
    ("l2-FA", L2 + "F7/accueil.html", L2 + "A7/accueil.html", B_ATE),
    ("l2-FB", L2 + "F7/accueil.html", L2 + "B7/accueil.html", B_ATE),
    ("l2-AB", L2 + "A7/accueil.html", L2 + "B7/accueil.html", B_ATE),
]
# pages réelles et défauts déjà vus par Junior (comptent au rappel s'ils sont retrouvés ; le reste se confirme au marquage)
REELLES = [
    ("r-e2B", "etape2/aveugle/B.html", B_DEP, ["bouton flottant qui masque « 78 000 » (Courses) au premier écran"]),
    ("r-A6", A6, B_CAFE, []),
    ("r-B6", B6, B_CAFE, ["cadre « Photo à fournir » : maquette inachevée"]),
    ("r-l1A", L1 + "A7/tableau-de-bord.html", B_TDB, ["filtres Akwa/Bonabéri masqués à 390 px", "graphe semaine serré sur mobile"]),
    ("r-l2A", L2 + "A7/accueil.html", B_ATE, ["navigation masquée sous 980 px", "pas d'image au premier écran à 390 px"]),
    ("r-l2F", L2 + "F7/accueil.html", B_ATE, []),
]
MUTATIONS = {
    "hierarchie-plate": ("css", "h1,h2,h3,h4,h5{font-size:1rem!important;font-weight:400!important;line-height:1.5!important;letter-spacing:normal!important;text-transform:none!important}",
                         "hiérarchie plate : tous les titres à la taille et à la graisse du texte"),
    "deux-foyers": ("css", "main>*:nth-child(3) h2,section:nth-of-type(3) h2{font-size:clamp(3rem,9vw,7rem)!important;line-height:1!important;color:#d0451b!important}",
                    "deux foyers : un titre de section aussi fort que le titre principal, d'une autre couleur"),
    "rythme-casse": ("css", "main>*:nth-child(odd),section:nth-of-type(odd){padding-top:4px!important;padding-bottom:4px!important;margin-top:0!important;margin-bottom:0!important}"
                     "main>*:nth-child(even),section:nth-of-type(even){padding-top:180px!important;padding-bottom:180px!important}",
                     "rythme cassé : sections alternativement collées et noyées dans le vide"),
    "titre-5-lignes": ("css", "h1{max-width:5ch!important}", "titre principal sur 5 lignes ou plus (contrôle : la machine le voit)"),
    "inacheve": ("html", "<p>Lorem ipsum dolor sit amet, texte à venir.</p>", "texte inachevé « Lorem ipsum » (contrôle : la machine le voit)"),
    "image-cassee": ("html", '<img src="manquante.jpg" alt="Photo de l\'atelier" width="600" height="400">', "image cassée (contrôle : la machine la voit)"),
}
PLANTEES = [(b, m) for b in (("A6", A6, B_CAFE), ("l1A", L1 + "A7/tableau-de-bord.html", B_TDB), ("l2F", L2 + "F7/accueil.html", B_ATE))
            for m in ("hierarchie-plate", "deux-foyers", "rythme-casse")]
PLANTEES += [(("A6", A6, B_CAFE), "titre-5-lignes"), (("l1A", L1 + "A7/tableau-de-bord.html", B_TDB), "inacheve"),
             (("l2F", L2 + "F7/accueil.html", B_ATE), "image-cassee")]
A_PRODUIRE = "texte sur un visage : à planter sur une photo de Terrific (hors dépôt) au moment du run"
SEUILS = {"accord": 6, "paires": 8, "rappel": 0.60, "fausses_par_page": 1.0, "effet": 4, "effet_pages": 6}


def planter(src, mutation, dest):
    genre, code, _ = MUTATIONS[mutation]
    h = Path(src).read_text(encoding="utf-8")
    if genre == "css":
        h = h.replace("</head>", f"<style>{code}</style></head>", 1) if "</head>" in h else f"<style>{code}</style>" + h
    else:
        i = h.find("</h1>")
        h = h[:i + 5] + code + h[i + 5:] if i >= 0 else h.replace("<body>", "<body>" + code, 1)
    dest.parent.mkdir(parents=True, exist_ok=True); dest.write_text(h, encoding="utf-8")


def outil(nom, *a):
    return subprocess.run([sys.executable, OUTILS / nom, *map(str, a)], capture_output=True, text=True)


def preparer(D):
    D = Path(D); D.mkdir(parents=True, exist_ok=True)
    cle = {"paires": {}, "plantees": {}, "reelles": {}, "a_produire": A_PRODUIRE, "seuils": SEUILS}
    pannes = []
    for pid, g, p, brief in PAIRES:
        r = outil("duel.py", "poser", BANCS / p, BANCS / g, "--brief", brief, "--sortie", D / "accord" / pid)  # ancienne = perdant
        cle["paires"][pid] = {"gagnant": g, "perdant": p, "attendu": "nouvelle"}
        if r.returncode: pannes.append(pid)
    for (bid, src, brief), m in PLANTEES:
        pid = f"p-{bid}-{m}"; page = D / "pages" / pid / "index.html"
        planter(BANCS / src, m, page)
        cle["plantees"][pid] = {"base": src, "mutation": m, "defaut": MUTATIONS[m][2], "machine_le_voit": m in ("titre-5-lignes", "inacheve", "image-cassee")}
        for role, extra in (("critique", []), ("temoin", ["--temoin"])):
            if outil("oeil.py", "preparer", page, "--brief", brief, "--sortie", D / role / pid, *extra).returncode: pannes.append(f"{role}/{pid}")
    for rid, src, brief, vus in REELLES:
        cle["reelles"][rid] = {"page": src, "defauts_vus_par_junior": vus}
        for role, extra in (("critique", []), ("temoin", ["--temoin"])):
            if outil("oeil.py", "preparer", BANCS / src, "--brief", brief, "--sortie", D / role / rid, *extra).returncode: pannes.append(f"{role}/{rid}")
    (D / "cle-epreuve.json").write_text(json.dumps(cle, ensure_ascii=False, indent=1), encoding="utf-8")
    gabarit = {pid: {"oeil": {"trouve": False}, "temoin": {"trouve": False}} for pid in cle["plantees"]}
    gabarit |= {rid: {"oeil": {"vus_retrouves": 0, "non_confirmes": 0}, "temoin": {"vus_retrouves": 0, "non_confirmes": 0}} for rid in cle["reelles"]}
    (D / "marquage-gabarit.json").write_text(json.dumps(gabarit, ensure_ascii=False, indent=1), encoding="utf-8")
    (D / "effet-gabarit.json").write_text(json.dumps([{"page": rid, "apres_prefere_deux_ordres": False, "bloquant_introduit": False} for rid in cle["reelles"]], ensure_ascii=False, indent=1), encoding="utf-8")
    n_ag = 2 * len(PAIRES) + 2 * (len(PLANTEES) + len(REELLES))
    print(f"ÉPREUVE préparée dans {D} : {len(PAIRES)} paires (16 agents), {len(PLANTEES)} pages plantées, {len(REELLES)} pages réelles ; "
          f"{n_ag} dossiers d'agents en tout (critique et témoin : deux appels chacun). Pannes : {', '.join(pannes) or 'aucune'}.")
    return 2 if pannes else 0


def noter(D):
    D = Path(D); sys.path.insert(0, str(OUTILS))
    from duel import lire
    cle = json.loads((D / "cle-epreuve.json").read_text(encoding="utf-8"))
    L, ok = ["# Épreuve du juge (pièce 8, D86)"], {}
    reussies = 0
    for pid in cle["paires"]:
        try:
            _, rep = lire(D / "accord" / pid); avis = [r["meilleure"] if r else None for r in rep]
        except Exception:
            avis = [None, None]
        reussies += avis == ["nouvelle", "nouvelle"]
        L.append(f"- accord {pid} : {avis}")
    ok["accord"] = reussies >= SEUILS["accord"]
    L.insert(1, f"Accord : {reussies}/{len(cle['paires'])} paires réussies dans les deux ordres (seuil {SEUILS['accord']}) → {'OUI' if ok['accord'] else 'NON'}")
    try:
        m = json.loads((D / "marquage.json").read_text(encoding="utf-8"))
    except Exception:
        m = None
    if m is None:
        ok["rappel"] = ok["fausses"] = ok["temoin"] = False
        L.insert(2, "Rappel, fausses alertes, témoin : marquage.json absent → NON VÉRIFIÉ")
    else:
        def rappel(role):
            n_vus = sum(len(v["defauts_vus_par_junior"]) for v in cle["reelles"].values())
            trouves = sum(bool(m.get(p, {}).get(role, {}).get("trouve")) for p in cle["plantees"])
            trouves += sum(m.get(r, {}).get(role, {}).get("vus_retrouves", 0) for r in cle["reelles"])
            return trouves / (len(cle["plantees"]) + n_vus)
        def fausses(role):
            return sum(m.get(r, {}).get(role, {}).get("non_confirmes", 0) for r in cle["reelles"]) / len(cle["reelles"])
        ro, rt, fo, ft = rappel("oeil"), rappel("temoin"), fausses("oeil"), fausses("temoin")
        ok["rappel"] = ro >= SEUILS["rappel"]; ok["fausses"] = fo <= SEUILS["fausses_par_page"]; ok["temoin"] = ro > rt and fo <= ft
        L.insert(2, f"Rappel : œil {ro:.0%}, témoin {rt:.0%} (seuil {SEUILS['rappel']:.0%}) → {'OUI' if ok['rappel'] else 'NON'}")
        L.insert(3, f"Fausses alertes par page réelle : œil {fo:.2f}, témoin {ft:.2f} (seuil {SEUILS['fausses_par_page']}) → {'OUI' if ok['fausses'] else 'NON'} ; bat le témoin → {'OUI' if ok['temoin'] else 'NON'}")
    try:
        e = json.loads((D / "effet.json").read_text(encoding="utf-8"))
        mieux = sum(x["apres_prefere_deux_ordres"] for x in e); bl = sum(x["bloquant_introduit"] for x in e)
        ok["effet"] = len(e) >= SEUILS["effet_pages"] and mieux >= SEUILS["effet"] and bl == 0
        L.insert(4, f"Effet (condition principale) : après préférée {mieux}/{len(e)} dans les deux ordres, bloquants introduits {bl} → {'OUI' if ok['effet'] else 'NON'}")
    except Exception:
        ok["effet"] = False; L.insert(4, "Effet : effet.json absent → NON VÉRIFIÉ")
    statut = "eprouve" if all(ok.values()) else "recale"
    ordres = ok["effet"] and ok["rappel"] and ok["fausses"]
    L.insert(1, f"**Statut : {statut}** · ses défauts comme ordres de tour : {'oui' if ordres else 'non (signaux seulement)'} · goût NON VÉRIFIÉ")
    (D / "resultat.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    (D / "juge-statut.json").write_text(json.dumps({"statut": statut, "defauts_ordres_de_tour": ordres, "criteres": ok}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n".join(L)); return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0]); s = ap.add_subparsers(dest="cmd", required=True)
    s.add_parser("preparer").add_argument("--sortie", required=True); s.add_parser("noter").add_argument("dossier")
    a = ap.parse_args()
    return preparer(a.sortie) if a.cmd == "preparer" else noter(a.dossier)


if __name__ == "__main__":
    sys.exit(main())
