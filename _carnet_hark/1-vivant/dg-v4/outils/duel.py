#!/usr/bin/env python3
"""duel.py — le duel croisé (pièce 8, D86). Le harnais garantit les deux ordres ; aucun appel de modèle ici. 0 jeton.

  duel.py poser ANCIENNE NOUVELLE --brief "…" --sortie DIR [--question duel|choix|idee]
      Deux dossiers pour deux agents neufs distincts : DIR/agent-1 (l'ancienne présentée d'abord) et DIR/agent-2
      (la nouvelle d'abord), lettres tirées au hasard et différentes d'un agent à l'autre. Chacun : premier écran et
      tranches (390 et 1440, 8 au plus par largeur), consigne.md. Aucun ne voit l'autre réponse.
      La clé part dans DIR.cle.json, hors des dossiers des agents.
      --question choix : deux questions (lequel passe le mieux pour un produit fini de son genre ; lequel se distingue
      le plus sans cesser de l'être), pour le choix de la phase 1 (D82).
  duel.py trancher DIR [--nature gout|reparation|idee] [--statut juge-statut.json]
                   [--oeil oeil.json --cite "texte du tour"] [--portee portee.json] [--tribunal tribunal.json]
      Écrit DIR/decision.json. Code 0 : la nouvelle est gardée ; 1 : l'ancienne reste ; 2 : panne (l'ancienne reste).
  duel.py choix DOSSIER --brief "…"         Pose B contre A, C contre A, B contre C (esquisses/A,B,C.html), question choix.
  duel.py trancher-choix DOSSIER [--statut juge-statut.json]   Écrit esquisses/choix-juge.json et choisi (A, B ou C).

Règles (D86, D105, D114, D115 — « choisir n'est pas certifier ») :
- Changement de goût (juge éprouvé ou non éprouvé) : la nouvelle gagne seulement si les deux agents la préfèrent.
  Un avis qui change avec l'ordre, une égalité ou une réponse manquante : l'ancienne reste.
  Seule l'étiquette dépend du statut : éprouvé → « goût vérifié par le juge » ; non éprouvé →
  « goût choisi par un juge non éprouvé, NON VÉRIFIÉ ».
- Juge recalé (juge-statut.json = « recale ») ou palier « sans-juge » : ne choisit jamais ; l'ancienne reste au
  changement de goût et A reste au choix (« design non jugé »).
- Réparation : gardée si a) le tour cite un défaut de l'œil (où, ce qu'on voyait), b) portee.py ne voit rien hors de
  la zone (ni BLOQUANT ni ALERTE), c) le tribunal ne trouve aucun bloquant introduit ; note « réparation gardée, goût
  NON VÉRIFIÉ ». Juge éprouvé : même règle, sauf si les deux agents préfèrent l'ancienne.
- Choix (D82, D105) : B ou C remplace A s'il paraît au moins aussi fini ET plus distinctif pour les deux agents ;
  B et C tous deux : leur duel, à égalité le plus fini, sinon A. Étiquette selon le statut.
"""
import argparse, json, random, re, shutil, string, sys, unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

CONSIGNE = """Tu es directeur artistique senior. Tu ne vois que les images de ce dossier ; tu n'as construit aucune de ces pages. N'ouvre aucun autre fichier, ne lance pas de sous-agent.

Demande : « {brief} »
Deux versions : {l1} (images `{l1}-…`), puis {l2} (images `{l2}-…`). `premier-LARGEUR` est le premier écran ; `t-LARGEUR-NN` la page de haut en bas.

{question}

Règle de langue : « propre », « premium », « moderne », « élégant », « cohérent » ne concluent rien seuls ; nomme la relation visible.
Écris ta réponse dans `reponse.json`, et rien d'autre :
{gabarit}
"""
Q_DUEL = "Laquelle sert le mieux cette demande ? « égalité » est permis. Une raison observable."
G_DUEL = '{{"meilleure": "{l1}|{l2}|égalité", "raison": ""}}'
Q_CHOIX = ("1. Laquelle passe le mieux pour un produit fini de son genre, pour cette demande ?\n"
           "2. Laquelle se distingue le plus, sans cesser d'être un produit fini ?\n« égalité » est permis à chaque question.")
G_CHOIX = '{{"plus_fini": "{l1}|{l2}|égalité", "plus_distinctif": "{l1}|{l2}|égalité", "raison": ""}}'
Q_IDEE = "Deux versions du même sujet, à armes égales. Laquelle porte une idée visuelle singulière qui tient à l'écran sans défaut de plancher (mise en page cassée, texte illisible, hiérarchie brouillée) ? Réponds en JSON."
G_IDEE = '{{"meilleure": "{l1}|{l2}|égalité", "idee_visible": "{l1}|{l2}|les_deux|aucune", "defaut_plancher": "{l1}|{l2}|les_deux|aucune", "raison": ""}}'


def _lettres():
    l = random.SystemRandom().sample([c for c in string.ascii_uppercase if c not in "AIOQ"], 2)
    return l[0], l[1]


def _captures(page, dest, lettre):
    from playwright.sync_api import sync_playwright
    from oeil import tranches, premiers
    with sync_playwright() as p:
        b = p.chromium.launch()
        premiers(b, page, dest, f"{lettre}-premier")
        tranches(b, page, dest, f"{lettre}-t")
        b.close()


def _lire_brief(brief):
    p = Path(brief)
    if p.is_file():
        for l in p.read_text(encoding="utf-8", errors="replace").splitlines():
            if l.strip():
                return l.strip()
    return brief


def poser(anc, nouv, brief, D, question="duel"):
    D = Path(D); shutil.rmtree(D, ignore_errors=True); D.mkdir(parents=True)
    cle = {"ancienne": str(anc), "nouvelle": str(nouv), "question": question, "agents": {}}
    for n, ordre in ((1, (("ancienne", anc), ("nouvelle", nouv))), (2, (("nouvelle", nouv), ("ancienne", anc)))):
        A = D / f"agent-{n}"; A.mkdir()
        l1, l2 = _lettres()
        try:
            _captures(ordre[0][1], A, l1); _captures(ordre[1][1], A, l2)
        except Exception as e:
            print(f"DUEL : PANNE ({type(e).__name__}: {e}) : NON VÉRIFIÉ, l'ancienne reste"); return 2
        q, g = (Q_CHOIX, G_CHOIX) if question == "choix" else (Q_IDEE, G_IDEE) if question == "idee" else (Q_DUEL, G_DUEL)
        (A / "consigne.md").write_text(CONSIGNE.format(brief=_lire_brief(brief), l1=l1, l2=l2, question=q, gabarit=g.format(l1=l1, l2=l2)), encoding="utf-8")
        cle["agents"][str(n)] = {l1: ordre[0][0], l2: ordre[1][0]}
    Path(str(D) + ".cle.json").write_text(json.dumps(cle, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"DUEL : deux agents neufs distincts, un par dossier : {D / 'agent-1'} et {D / 'agent-2'} ; message : leur consigne.md")
    return 0


def lire(D):
    """Rend la liste des réponses traduites (ancienne / nouvelle / égalité / None), une par agent."""
    D = Path(D); cle = json.loads(Path(str(D) + ".cle.json").read_text(encoding="utf-8"))
    rep = []
    for n, m in sorted(cle["agents"].items()):
        try:
            r = json.loads((D / f"agent-{n}" / "reponse.json").read_text(encoding="utf-8"))
        except Exception:
            rep.append(None); continue
        t = lambda v: m.get((v or "").strip().upper()[:1]) if (v or "").strip().upper()[:1] in m else ("égalité" if "gal" in (v or "") else None)
        if cle["question"] == "choix":
            rep.append({"fini": t(r.get("plus_fini")), "distinctif": t(r.get("plus_distinctif"))})
        elif cle["question"] == "idee":
            t2 = lambda v: ("les_deux" if "deux" in (v or "").lower() else "aucune" if "aucun" in (v or "").lower() else t(v))
            rep.append({"meilleure": t(r.get("meilleure")), "idee_visible": t2(r.get("idee_visible")), "defaut_plancher": t2(r.get("defaut_plancher"))})
        else:
            rep.append({"meilleure": t(r.get("meilleure"))})
    return cle, rep


def statut_juge(f):
    try:
        return json.loads(Path(f).read_text(encoding="utf-8")).get("statut", "non eprouve")
    except Exception:
        return "non eprouve"


def etiquette_gout(st, palier=None):
    base = "goût vérifié par le juge" if st == "eprouve" else "goût choisi par un juge non éprouvé, NON VÉRIFIÉ"
    if palier == "meme-modele":
        base += " (palier plus bas : même modèle en contexte neuf)"
    return base


MANQUE = "réponse du juge manquante, goût NON VÉRIFIÉ"

def resultat_duel(avis):
    if len(avis) != 2 or any(x is None for x in avis): return "manquant"
    if avis == ["nouvelle", "nouvelle"]: return "nouvelle"
    if avis[0] != avis[1]: return "ordre"
    return avis[0]

def resultat_choix(paires):
    if not paires: return "manquant"
    votes = []
    for rep in paires.values():
        if len(rep) != 2 or any(not r or r.get("fini") is None or r.get("distinctif") is None for r in rep):
            return "manquant"
        votes.append([remplace([r, r]) for r in rep])
    if any(v[0] != v[1] for v in votes[:2]): return "ordre"
    if votes[0][0] and len(votes) > 2 and votes[1][0]:
        bc = list(paires.values())[2]
        sens = [("nouvelle" if remplace([r, r]) else
                 "ancienne" if r["fini"] in ("ancienne", "égalité") and r["distinctif"] == "ancienne" else "égalité") for r in bc]
        if sens[0] != sens[1]: return "ordre"
    return "nouvelle" if any(v[0] and v[1] for v in votes[:2]) else "ancienne"

def etiquette_resultat(resultat, st, palier=None):
    if resultat == "manquant": return MANQUE
    if resultat == "ordre": return "avis différent selon l'ordre, goût NON VÉRIFIÉ"
    return etiquette_gout(st, palier)

def _plat(s):
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKD", (s or "").lower()).encode("ascii", "ignore").decode()).strip()


def reparation(oeil, cite, portee, tribunal):
    """Rend (gardable, raisons)."""
    raisons = []
    try:
        o = json.loads(Path(oeil).read_text(encoding="utf-8"))
        defauts = o.get("defauts_libre", []) + o.get("defauts_questions", [])
        c = _plat(cite)
        ok_a = bool(c) and any(len(_plat(d.get(k))) >= 6 and _plat(d.get(k)) in c for d in defauts for k in ("ou", "on_voit"))
    except Exception:
        ok_a = False
    raisons.append(("a) défaut de l'œil cité", ok_a))
    try:
        p = json.loads(Path(portee).read_text(encoding="utf-8"))
        ok_b = not p.get("BLOQUANT") and not p.get("ALERTE")
    except Exception:
        ok_b = False
    raisons.append(("b) rien hors de la zone (portee.py)", ok_b))
    try:
        t = json.loads(Path(tribunal).read_text(encoding="utf-8"))
        ok_c = not [x for x in t["constats"] if x["niveau"] == "BLOQUANT" and x.get("statut") != "préexistant"]  # D91 : sans référence = non absous
    except Exception:
        ok_c = False
    raisons.append(("c) aucun bloquant introduit (tribunal)", ok_c))
    return all(v for _, v in raisons), raisons


def trancher(a):
    D = Path(a.dossier)
    try:
        cle, rep = lire(D)
    except Exception as e:
        print(f"DUEL : PANNE ({e}) : l'ancienne reste"); return 2
    st = statut_juge(a.statut)
    palier = getattr(a, "palier", None)
    avis = [r["meilleure"] if r else None for r in rep]
    juge_nouvelle = avis == ["nouvelle", "nouvelle"]
    juge_ancienne = avis == ["ancienne", "ancienne"]
    dec = {"nature": a.nature, "statut_juge": st, "palier": palier or "", "avis_par_ordre": avis, "gardee": "ancienne", "note": ""}
    if a.nature == "reparation":
        ok, raisons = reparation(a.oeil, a.cite, a.portee, a.tribunal)
        dec["conditions"] = {k: v for k, v in raisons}
        if ok and not (st == "eprouve" and palier != "sans-juge" and juge_ancienne):
            dec["gardee"], dec["note"] = "nouvelle", "réparation gardée, goût NON VÉRIFIÉ"
        else:
            dec["note"] = "réparation non prouvée : l'ancienne reste" if not ok else "les deux agents préfèrent l'ancienne : elle reste"
    elif a.nature == "idee":
        # P9 (amende D82) : le duel vérifie que l'idée choisie (nouvelle = I) tient à l'écran sans défaut de plancher ; sinon repli sur l'idée suivante
        if st == "recale" or palier == "sans-juge":
            dec["palier_effectif"] = "sans-juge"
            dec["gardee"], dec["repli"], dec["note"] = "nouvelle", False, "palier sans juge : idée conservée sans vérification visuelle (NON VÉRIFIÉE)"
        elif len(rep) == 2 and all(r for r in rep):
            idee_ok = all(r.get("idee_visible") in ("nouvelle", "les_deux") for r in rep)
            plancher_ok = all(r.get("defaut_plancher") not in ("nouvelle", "les_deux") for r in rep)
            # P9 : le duel ne choisit plus ; la préférence des juges (meilleure) ne recale pas l'idée
            if idee_ok and plancher_ok:
                dec["gardee"], dec["repli"] = "nouvelle", False
                dec["note"] = f"idée vérifiée à l'écran sans défaut de plancher ; {etiquette_gout(st, palier)}"
            else:
                dec["gardee"], dec["repli"] = "ancienne", True
                motif = "défaut de plancher" if not plancher_ok else "idée invisible à l'écran"
                dec["note"] = f"idée recalée ({motif}) : repli sur l'idée suivante de idee.md (ordinaire seulement si le repli échoue)"
        else:
            dec["gardee"], dec["repli"], dec["note"] = "ancienne", True, "réponse manquante au duel d'idée : repli sur l'idée suivante ; NON VÉRIFIÉ"
    elif st == "recale" or palier == "sans-juge":
        dec["palier_effectif"] = "sans-juge"
        motif = "juge recalé → palier sans juge" if st == "recale" else "palier sans juge"
        dec["note"] = f"{motif} : l'ancienne reste ; design non jugé"
    elif juge_nouvelle:
        dec["gardee"], dec["note"] = "nouvelle", f"gagne dans les deux ordres ; {etiquette_gout(st, palier)}"
    else:
        dec["note"] = "ne gagne pas dans les deux ordres : l'ancienne reste"
    if st != "recale" and palier != "sans-juge":
        if a.nature == "idee":
            pass  # D130 : conserver la note de vérification de l'idée
        elif a.nature != "reparation":
            dec["resultat"] = resultat_duel(avis)
            if dec["resultat"] in ("manquant", "ordre"):
                dec["note"] = "l'ancienne reste ; " + etiquette_resultat(dec["resultat"], st, palier)
        elif None in avis:
            dec["note"] += " ; une réponse manque : NON VÉRIFIÉ"
    (D / "decision.json").write_text(json.dumps(dec, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"DUEL : {dec['gardee']} gardée · {dec['note']} · avis {avis}")
    return 0 if dec["gardee"] == "nouvelle" else 1


def remplace(rep):
    """D82 : la nouvelle (le challenger) remplace si au moins aussi finie ET plus distinctive pour les deux agents."""
    return len(rep) == 2 and all(r and r["fini"] in ("nouvelle", "égalité") and r["distinctif"] == "nouvelle" for r in rep)


def plus_fini(rep):
    f = [r["fini"] if r else None for r in rep]
    return "nouvelle" if f == ["nouvelle", "nouvelle"] else "ancienne" if f == ["ancienne", "ancienne"] else "égalité"


def choix(a):
    E = Path(a.dossier) / "esquisses"; S = Path(a.dossier) / "duels-choix"
    code = 0
    for nom, anc, nouv in (("B-contre-A", "A", "B"), ("C-contre-A", "A", "C"), ("C-contre-B", "B", "C")):
        code |= poser(E / f"{anc}.html", E / f"{nouv}.html", a.brief, S / nom, "choix")
    return code


def trancher_choix(a):
    S = Path(a.dossier) / "duels-choix"; E = Path(a.dossier) / "esquisses"
    st = statut_juge(a.statut)
    palier = getattr(a, "palier", None)
    if not palier and (Path(a.dossier) / "juge.txt").is_file():
        palier = (Path(a.dossier) / "juge.txt").read_text(encoding="utf-8").strip()
    res = {"statut_juge": st, "palier": palier or ""}
    if st == "recale" or palier == "sans-juge":
        motif = "juge recalé → palier sans juge" if st == "recale" else "palier sans juge"
        res |= {"palier_effectif": "sans-juge", "choisi": "A", "note": f"{motif} : A reste ; design non jugé"}
        rb = None
    else:
        try:
            rb, rc, rbc = (lire(S / n)[1] for n in ("B-contre-A", "C-contre-A", "C-contre-B"))
        except Exception as e:
            res |= {"choisi": "A", "note": f"PANNE ({e}) : A reste ; NON VÉRIFIÉ"}; rb = rc = rbc = None
    if rb is not None:
        if True:
            b, c = remplace(rb), remplace(rc)
            if b and c:
                inv = [None if r is None else {"fini": {"nouvelle": "ancienne", "ancienne": "nouvelle"}.get(r["fini"], r["fini"]),
                                               "distinctif": {"nouvelle": "ancienne", "ancienne": "nouvelle"}.get(r["distinctif"], r["distinctif"])} for r in rbc]
                if remplace(rbc):
                    res |= {"choisi": "C", "note": "B et C battent A ; C bat B dans les deux ordres"}
                elif remplace(inv):
                    res |= {"choisi": "B", "note": "B et C battent A ; B bat C dans les deux ordres"}
                elif plus_fini(rbc) != "égalité":
                    res |= {"choisi": "C" if plus_fini(rbc) == "nouvelle" else "B", "note": "B et C battent A ; départagés par la finition"}
                else:
                    res |= {"choisi": "A", "note": "B et C battent A mais rien ne les départage : A reste, la personne départage"}
            else:
                res["choisi"] = "B" if b else "C" if c else "A"
                res["note"] = "remplace A dans les deux ordres" if (b or c) else "aucun ne bat A dans les deux ordres : A reste"
            res["avis"] = {"B-contre-A": rb, "C-contre-A": rc, "C-contre-B": rbc}
            res["resultat"] = resultat_choix(res["avis"])
            res["note"] += f" ; {etiquette_resultat(res['resultat'], st, palier)}"
    if st == "recale" or palier == "sans-juge":
        res["resultat"] = "sans-juge"
    elif "resultat" not in res:
        res["resultat"] = "manquant"
    (E / "choix-juge.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    shutil.copy(E / f"{res['choisi']}.html", E / "choisi.html")
    print(f"CHOIX : {res['choisi']} · {res['note']}")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    s = ap.add_subparsers(dest="cmd", required=True)
    p = s.add_parser("poser"); p.add_argument("ancienne"); p.add_argument("nouvelle"); p.add_argument("--brief", required=True)
    p.add_argument("--sortie", required=True); p.add_argument("--question", choices=["duel", "choix", "idee"], default="duel")
    t = s.add_parser("trancher"); t.add_argument("dossier"); t.add_argument("--nature", choices=["gout", "reparation", "idee"], default="gout")
    for o in ("--statut", "--palier", "--oeil", "--cite", "--portee", "--tribunal"):
        t.add_argument(o)
    c = s.add_parser("choix"); c.add_argument("dossier"); c.add_argument("--brief", required=True)
    tc = s.add_parser("trancher-choix"); tc.add_argument("dossier"); tc.add_argument("--statut"); tc.add_argument("--palier")
    a = ap.parse_args()
    if a.cmd == "poser":
        return poser(a.ancienne, a.nouvelle, a.brief, a.sortie, a.question)
    return {"trancher": trancher, "choix": choix, "trancher-choix": trancher_choix}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
