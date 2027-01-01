#!/usr/bin/env python3
"""note.py DOSSIER [--sortie bulletin.md] — la note de livraison, générée (pièce 9, D87). 0 jeton, lancé par le harnais.

La preuve ne se déclare pas, elle se lit : PROUVÉ, NON VÉRIFIÉ, ÉCHEC, alertes et finition viennent de tribunal.json
et de rendus/finition/finition.json, pour la version livrée seulement (empreinte du livrable). L'agent n'écrit que
notes-agent.md : « ## Manque » (faits absents, prises de vue à faire, photo écartée et sa raison), « ## Hypothèses »,
« ## Proposition » (l'amélioration non livrée). Une ligne de l'agent qui se déclare prouvée (PROUVÉ, VÉRIFIÉ sauf « NON VÉRIFIÉ », ÉCHEC,
« aucun bloquant ») est retirée et signalée : la preuve n'est pas son texte.
Ordre : Ce qui manque, PROUVÉ, NON VÉRIFIÉ, ÉCHEC, alertes, finition, hypothèses et proposition, coût.
Codes : 0 note écrite ; 1 aucun tribunal pour la version livrée (relancer controle.py) ; 2 panne.
"""
import argparse, json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from controle import empreinte  # même empreinte que le tribunal

OUTILS = {"simple": ["porte", "detecteur", "verite", "fini", "contrat"],
          "retouche": ["porte", "detecteur", "verite", "portee", "fini", "contrat"],
          "studio": ["porte", "detecteur", "verite", "sujet", "fini", "contrat", "fidelite"]}
DECLARE = re.compile(r"\bPROUV[ÉE]|(?<!NON )\bV[ÉE]RIFI[ÉE]|\b[ÉE]CHEC\b|aucun bloquant", re.I)  # D89 : « NON VÉRIFIÉ » reste


def lire(f):
    try:
        return json.loads(Path(f).read_text(encoding="utf-8"))
    except Exception:
        return None



def analyser_demandes(txt):
    """P10 (L13) : lit demandes.md (table ou puces : nature défaut|idée|matière, état ouverte|faite|refusée + raison)."""
    lignes = [l.strip() for l in txt.splitlines() if l.strip() and not l.strip().startswith("#")]
    entrees = []
    for l in lignes:
        if l.startswith("|"):
            cols = [c.strip() for c in l.strip("|").split("|")]
            if not cols or all(set(c) <= set("-: ") for c in cols) or cols[0].lower() in ("id", "demande", "n°", "#"):
                continue
            nature = cols[1].lower() if len(cols) > 1 else ""
            etat = cols[2].lower() if len(cols) > 2 else ""
            raison = cols[3].strip() if len(cols) > 3 else ""
            entrees.append((cols[0], nature, etat, raison))
        elif l.startswith("-"):
            m = re.search(r"\[(défaut|defaut|idée|idee|matière|matiere)\].*?\b(ouverte|faite|refusée|refusee)\b(.*)", l, re.I)
            if m:
                entrees.append((l[1:].strip()[:80], m.group(1).lower(), m.group(2).lower(), m.group(3).strip(" :—-")))
    ouvertes = [e for e in entrees if e[2] == "ouverte"]
    refusees_sans_raison = [e for e in entrees if e[2].startswith("refus") and not e[3]]
    faites = [e for e in entrees if e[2] == "faite"]
    refusees = [e for e in entrees if e[2].startswith("refus")]
    return {"total": len(entrees), "faites": len(faites), "refusees": len(refusees),
            "ouvertes": ouvertes, "refusees_sans_raison": refusees_sans_raison}


def sections(txt):
    s, cur = {}, None
    for l in txt.splitlines():
        m = re.match(r"^##\s+(.+)", l)
        if m: cur = m.group(1).strip().lower(); s[cur] = []; continue
        if cur and l.strip(): s[cur].append(l.rstrip())
    return s


MANQUE = "réponse du juge manquante, goût NON VÉRIFIÉ"

def decisions_juge(D, cj, fin, pres, juge, palier):
    """Libellé de chaque décision, tiré des verdicts enregistrés (jamais du seul statut du juge)."""
    bas = " (palier plus bas : même modèle en contexte neuf)" if palier == "meme-modele" else ""
    def label(res, st=None):
        if res == "sans-juge": return "sans juge, design non jugé"
        if res == "manquant": return MANQUE
        if res == "sans-duel": return "aucun verdict de duel, version précédente remise, goût NON VÉRIFIÉ"
        if res == "ordre": return "avis différent selon l'ordre, goût NON VÉRIFIÉ"
        if res == "reparation": return "réparation gardée, goût NON VÉRIFIÉ"
        if res == "reparation-refusee": return "réparation refusée, ancienne version gardée"
        if res in ("nouvelle", "ancienne", "égalité"):
            if juge == "eprouve" and (st is None or st == "eprouve"): return "goût vérifié par le juge" + bas
            return "goût choisi par un juge non éprouvé, NON VÉRIFIÉ" + bas
        return "aucun verdict consigné, goût NON VÉRIFIÉ"

    out = []
    def ajouter(nom, issue, res, st=None):
        out.append({"nom": nom, "res": res, "texte": f"{nom} : {issue} ; {label(res, st)}", "label": label(res, st)})

    if cj:
        ajouter("choix", f"piste {cj.get('choisi', '?')}", cj.get("resultat"), cj.get("statut_juge"))
    elif pres == "sans-personne":
        ajouter("choix", "verdict absent", "manquant")

    g = lire(D / "rendus" / "harnais-gardes.json") or {}
    for n in (1, 2):
        oj_f = D / "oeil" / f"critique-{n}" / "oeil.json"
        info = g.get(f"remarques-{n}") or {}
        if info.get("manquant"):
            ajouter(f"critique {n} (œil)", "réponse absente", "manquant")
        elif oj_f.is_file():
            oj = lire(oj_f) or {}
            if oj.get("panne_questions"):
                ajouter(f"critique {n} (œil)", "réponse partielle", "manquant")
        df = D / "duels-critique" / f"tour-{n}"
        if df.is_dir():
            d = lire(df / "decision.json")
            if not d:
                ajouter(f"critique {n}", "aucun verdict", "manquant")
            elif d.get("nature") == "reparation":
                ajouter(f"critique {n}", "réparation", "reparation" if d.get("gardee") == "nouvelle" else "reparation-refusee")
            else:
                res = d.get("resultat")
                if not res:
                    if d.get("palier_effectif") == "sans-juge": res = "sans-juge"
                    elif "avis_par_ordre" in d:
                        av = d["avis_par_ordre"]
                        if len(av) != 2 or any(x is None for x in av): res = "manquant"
                        elif av[0] != av[1]: res = "ordre"
                        else: res = av[0]
                issue = "nouvelle version gardée" if d.get("gardee") == "nouvelle" else "ancienne version gardée"
                ajouter(f"critique {n}", issue, res, d.get("statut_juge"))
    for l in fin.get("lots", []):
        if l.get("type") != "amélioration" and l.get("type") != "amelioration": continue
        nom = f"finition lot {l.get('n')}"
        if l.get("issue") in ("arrêt", "refusé (arrêt)", "annulé"): continue
        res = l.get("resultat")
        if l.get("issue") == "duel en attente": res = "manquant"
        elif not res:
            raisons = " ; ".join(l.get("raisons", []))
            if "design non jugé" in raisons: res = "sans-juge"
            elif "réponse manquante" in raisons or "panne" in raisons: res = "manquant"
        issue = "amélioration gardée" if l.get("issue") == "gardé" else "ancienne version gardée"
        ajouter(nom, issue, res, l.get("statut_juge"))
    return out

def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("dossier"); ap.add_argument("--sortie")
    a = ap.parse_args(); D = Path(a.dossier).resolve(); L = D / "livrable"
    if not (L / "index.html").is_file():
        print("NOTE : livrable/index.html absent"); return 2
    e = empreinte(L)
    cand = [D / "tribunal.json", D / "rendus" / "sain" / "tribunal.json"] + sorted((D / "rendus" / "finition").glob("v*/tribunal.json"))
    t = next((x for x in map(lire, cand) if x and x.get("empreinte") == e), None)
    if t is None:
        print(f"NOTE refusée : aucun tribunal pour la version livrée (empreinte {e}) ; relancer controle.py sur cette version."); return 1
    fin = lire(D / "rendus" / "finition" / "finition.json") or {}
    mode = fin.get("mode") or ("studio" if (D / "sujet.md").exists() else "simple")
    C = t["constats"]
    par = lambda n: [c for c in C if c["niveau"] == n]
    pannes = {c["outil"] for c in C if c["regle"] == "panne"}
    agent = sections((D / "notes-agent.md").read_text(encoding="utf-8")) if (D / "notes-agent.md").exists() else {}
    retirees = []
    for k in agent:
        garde = []
        for l in agent[k]:
            (retirees if DECLARE.search(l) else garde).append(l)
        agent[k] = garde
    pres = (D / "presence.txt").read_text(encoding="utf-8").strip() if (D / "presence.txt").is_file() else ""
    palier = (D / "juge.txt").read_text(encoding="utf-8").strip() if (D / "juge.txt").is_file() else ("personne" if pres == "personne" else "")
    st_f = D / "juge-statut.json"
    if not st_f.is_file():
        alt = Path(__file__).resolve().parents[3] / "3-preuves/bancs/etape11-chemin-studio/epreuve-oeil/juge-statut.json"
        if alt.is_file(): st_f = alt
    juge = (lire(st_f) or {}).get("statut", "non eprouve") if st_f.is_file() else "non eprouve"
    effectif = "sans-juge" if (juge == "recale" or palier == "sans-juge") else (palier or "non déclaré")
    oeils = ([D / "oeil.json"] if (D / "oeil.json").is_file() else []) + list(D.glob("oeil/**/oeil.json")) + list(D.glob("rendus/**/oeil.json"))
    cj = lire(D / "esquisses" / "choix-juge.json")
    choix_txt = f"piste {cj['choisi']}" if (cj and cj.get("choisi")) else ("personne" if palier == "personne" else "non consigné")
    details = []
    if palier == "personne":
        etiquette = "goût choisi par la personne"
    elif effectif == "sans-juge":
        etiquette = "design non jugé"
    else:
        details = decisions_juge(D, cj, fin, pres, juge, palier)
        problemes = [d for d in details if d["res"] == "manquant"]
        if not problemes:
            problemes = [d for d in details if not (d["label"].startswith("goût vérifié par le juge") or d["label"].startswith("goût choisi par un juge non éprouvé"))]
        if not details:
            etiquette = "aucun verdict consigné, goût NON VÉRIFIÉ"
        elif problemes:
            etiquette = " ; ".join(dict.fromkeys(d["label"] for d in problemes))
        else:
            etiquette = " ; ".join(dict.fromkeys(d["label"] for d in details))
    out = [f"# Note de livraison · version {e}",
           f"Juge : palier={effectif} · statut={juge} · choix={choix_txt} · {etiquette}"]
    out += [f"- {d['texte']}" for d in details]
    out += [""]
    # Ce qui manque
    # P8 & P9 (L12, amende D82) : choix d'idée sur texte, idées conditionnelles, étiquettes et duel de vérification
    idee_txt = (D / "idee.md").read_text(encoding="utf-8") if (D / "idee.md").is_file() else ""
    if idee_txt:
        sec_i = sections(idee_txt)
        li = ["## Idée (P8, P9)"]
        etiquettes = []
        if pres == "sans-personne":
            etiquettes.append("choisie sans humain, non vérifiée")
        if "plafond limité par le brief" in idee_txt.lower() or (sec_i.get("idées conditionnelles") and not sec_i.get("fait propre")):
            etiquettes.append("plafond limité par le brief")
        if etiquettes:
            li.append("Étiquettes : " + " · ".join(etiquettes))
        for cle_s in ("Idée retenue", "Direction", "Autres pistes", "Idées conditionnelles"):
            if sec_i.get(cle_s.lower()):
                li.append(f"### {cle_s}\n" + "\n".join(sec_i[cle_s.lower()]))
        di = D / "duels-idee" / "decision.json"
        if di.is_file():
            try:
                dj = json.loads(di.read_text(encoding="utf-8"))
                li.append(f"Duel de vérification (idée contre ordinaire) : {dj.get('gardee', '?')} · {dj.get('note', '')}")
            except Exception:
                li.append("Duel de vérification : decision.json illisible (NON VÉRIFIÉ)")
        # L15 : comparaison entre l'idée écrite (idee.md) et l'idée vue en aveugle par le dernier œil
        vues = []
        for of in sorted(oeils):
            oj = lire(of) or {}
            if oj.get("idee_vue"):
                vues.append(oj["idee_vue"])
        if vues:
            li.append(f"Vérification finale à l'œil en aveugle (L15) : œil voit « {vues[-1]} » (à comparer à l'idée retenue ci-dessus).")
        out += ["", "\n".join(li)]

    out.append("## Ce qui manque")
    manque = list(agent.get("manque", []))
    suj = (D / "sujet.md").read_text(encoding="utf-8") if (D / "sujet.md").exists() else ""
    mat = sections(suj).get("matière", [])
    if any(re.search(r"\baucune\b", l, re.I) for l in mat): manque.append("- Aucune photo fournie.")
    manque += [f"- Non vérifié : {c['outil']} · {c['regle']} · {c['ou'][:120]}" for c in par("NON VÉRIFIÉ")]
    out += manque or ["- Rien de signalé."]
    # PROUVÉ
    out += ["", f"## PROUVÉ (machine, sur cette version, {t['date']})"]
    for o in OUTILS.get(mode, OUTILS["simple"]):
        if o in pannes: continue
        nb = sum(1 for c in C if c["outil"] == o and c["niveau"] == "BLOQUANT")
        na = sum(1 for c in C if c["outil"] == o and c["niveau"] == "ALERTE")
        if nb == 0 and not any(c["outil"] == o and c["niveau"] == "NON VÉRIFIÉ" for c in C):
            out.append(f"- {o} : 0 bloquant" + (f", {na} alerte(s) ci-dessous" if na else ""))
    verifie = [d for d in details if d["label"].startswith("goût vérifié par le juge")]
    if palier == "personne":
        out.append("- Goût : choisi par la personne.")
    elif effectif != "sans-juge" and verifie:
        out += [f"- Juge ({effectif}) · {d['texte']}." for d in verifie]
    # NON VÉRIFIÉ
    out += ["", "## NON VÉRIFIÉ"]
    nv = [f"- {o} : panne de l'outil" for o in sorted(pannes)]
    if palier == "personne":
        pass
    elif effectif == "sans-juge":
        motif = "juge recalé → palier sans juge" if juge == "recale" else "palier sans juge"
        nv.append(f"- Juge ({motif}) : design non jugé.")
    else:
        if not details:
            nv.append("- Œil neuf : aucun verdict consigné, goût NON VÉRIFIÉ.")
        nv += [f"- Juge ({effectif}) · {d['texte']}." for d in details if d not in verifie]
    nv += [f"- Réparation du lot {l['n']} : zone {l['zone']}" for l in fin.get("lots", []) if l.get("zone")]
    nv += [f"- Question pour l'œil : {c['regle']} · {c['ou'][:120]}" for c in par("QUESTION")]
    out += nv or ["- Rien."]
    # ÉCHEC
    out += ["", "## ÉCHEC"]
    ech = [f"- {c['outil']} · {c['regle']} · {c['ou'][:120]}" for c in par("BLOQUANT")]
    for f in sorted((D / "rendus").glob("tribunal-*.json")):
        x = lire(f)
        if x and x.get("echec"): ech.append(f"- {x['echec']}")
    ech += [f"- Lot {l['n']} de finition annulé : {' ; '.join(l['raisons'][:3])}" for l in fin.get("lots", []) if l["issue"] == "annulé"]
    out += list(dict.fromkeys(ech)) or ["- Aucun."]
    # alertes
    al = par("ALERTE")
    out += ["", f"## Alertes restantes ({len(al)})"] + ([f"- [{c['statut']}] {c['outil']} · {c['regle']} · {c['ou'][:120]}" for c in al] or ["- Aucune."])
    # finition
    if fin:
        out += ["", "## Finition"]
        out += [f"- Lot {l['n']} ({l['declare']}{', requalifié en amélioration' if l['declare'] != l['type'] else ''}) : {l['issue']}"
                + (f" ; {' ; '.join(l['raisons'][:3])}" if l["raisons"] else "") for l in fin.get("lots", [])] or ["- Aucun lot."]
        if fin.get("arret"): out.append(f"- Arrêt : {fin['arret']}.")
        props = [l for l in fin.get("lots", []) if l["issue"] == "proposition"]
        if props:
            out.append(f"- Proposition(s) non livrée(s) : {', '.join('rendus/finition/propositions/lot-%d' % l['n'] for l in props)}.")
    # agent
    out += ["", "## Hypothèses (agent)"] + (agent.get("hypothèses") or agent.get("hypotheses") or ["- Aucune."])
    if agent.get("proposition"):
        out += ["", "## Proposition non livrée (agent)"] + agent["proposition"]
    if retirees:
        out += ["", "## Retiré du texte de l'agent (la preuve se lit, elle ne se déclare pas)"] + [f"- {l.lstrip('- ')}" for l in retirees]
    # coût
    # P10 (L13) : registre demandes.md soldé à la livraison
    dem_non_soldees = False
    dem_f = D / "demandes.md"
    if dem_f.is_file():
        dm = analyser_demandes(dem_f.read_text(encoding="utf-8"))
        ld = [f"## Demandes (P10)\nSoldé : {dm['faites']} faite(s), {dm['refusees']} refusée(s), {len(dm['ouvertes'])} ouverte(s) (sur {dm['total']})."]
        if dm["ouvertes"]:
            dem_non_soldees = True
            ld.append("BLOQUANT : demande(s) encore ouverte(s) à la livraison (P10) :")
            ld += [f"- {e[0]} [{e[1]}] : ouverte" for e in dm["ouvertes"]]
        if dm["refusees_sans_raison"]:
            dem_non_soldees = True
            ld.append("BLOQUANT : demande(s) refusée(s) sans raison écrite (P10) :")
            ld += [f"- {e[0]} [{e[1]}] : refusée sans raison" for e in dm["refusees_sans_raison"]]
        out += ["", "\n".join(ld)]

    cout = (D / "cout.txt").read_text(encoding="utf-8").strip() if (D / "cout.txt").exists() else "NON VÉRIFIÉ (cout.txt absent)"
    out += ["", f"## Coût\n{cout}"]
    S = Path(a.sortie) if a.sortie else D / "bulletin.md"
    S.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"NOTE écrite : {S} (version {e}, {len(par('BLOQUANT'))} bloquant(s), {len(al)} alerte(s)).")
    if dem_non_soldees:
        print("NOTE : demandes.md non soldé (P10) : ARRÊT"); return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
