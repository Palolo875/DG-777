#!/usr/bin/env python3
"""sans-personne.py — harnais du mode sans personne (D105, D114, D115). 0 jeton, aucun appel de modèle.

Prépare les dossiers de l'œil neuf (oeil.py) et des duels (duel.py), transforme leurs sorties en
choix.txt et remarques-N.txt avec empreintes de garde (rendus/harnais-gardes.json), et vérifie ces gardes.
L'orchestrateur lance les agents neufs (constructeur et juges) ; ce script ne lance jamais de modèle.

Commandes :
  preparer-choix    DOSSIER
  clore-choix       DOSSIER
  preparer-critique DOSSIER N      (N = 1 ou 2)
  clore-critique    DOSSIER N      (N = 1 ou 2)
  poser-duel        DOSSIER N [--nature gout|reparation]   (duel avant/après critique pour le tour N)
  trancher-duel     DOSSIER N [--nature gout|reparation] [--cite "..."] [--zone Z] [--portee F] [--tribunal F]
  clore-phase       DOSSIER PHASE  (PHASE = 3 ou 4 ; retire un changement sans verdict ; appelé par verifier-phase.sh)
  verifier-gardes   DOSSIER PHASE  (PHASE = 2, 3 ou 4 ; appelé par verifier-phase.sh)
"""
import argparse, hashlib, json, re, shutil, subprocess, sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
OUTILS = ICI.parents[2] / "1-vivant" / "dg-v4" / "outils"
PY = sys.executable


def sha(f):
    return hashlib.sha256(Path(f).read_bytes()).hexdigest()


def lire_txt(f, defaut=""):
    p = Path(f)
    return p.read_text(encoding="utf-8").strip() if p.is_file() else defaut


def lire_json(f):
    try:
        return json.loads(Path(f).read_text(encoding="utf-8"))
    except Exception:
        return None


def gardes(D):
    return lire_json(D / "rendus" / "harnais-gardes.json") or {}


def sauver_gardes(D, g):
    p = D / "rendus" / "harnais-gardes.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(g, ensure_ascii=False, indent=1), encoding="utf-8")


def etat_juge(D):
    pres = lire_txt(D / "presence.txt")
    palier = lire_txt(D / "juge.txt", "meme-modele")
    st_f = D / "juge-statut.json"
    st = (lire_json(st_f) or {}).get("statut", "non eprouve") if st_f.is_file() else "non eprouve"
    effectif = "sans-juge" if (st == "recale" or palier == "sans-juge") else palier
    return pres, palier, st, effectif, (st_f if st_f.is_file() else None)


def brief_de(D):
    b = lire_txt(D / "brief.md")
    return b.splitlines()[0] if b else "la demande de la personne"


def lettre_pour(D, choisi):
    cle_f = D / "esquisses" / "cle.txt"
    if cle_f.is_file():
        for l in cle_f.read_text(encoding="utf-8").splitlines():
            if "=" in l:
                k, v = l.split("=", 1)
                if v.strip() == f"{choisi}.html":
                    return k.strip()
    return choisi


def exiger_sans_personne(D):
    pres = lire_txt(D / "presence.txt")
    if pres != "sans-personne":
        print(f"SANS-PERSONNE : presence.txt = « {pres or 'absent'} » (attendu sans-personne) : ARRÊT")
        return False
    return True


def run_outil(nom, *args):
    return subprocess.run([PY, str(OUTILS / nom), *map(str, args)], capture_output=True, text=True)


def preparer_choix(D):
    if not exiger_sans_personne(D): return 1
    _, palier, st, eff, _ = etat_juge(D)
    E = D / "esquisses"
    if eff == "sans-juge":
        motif = "juge recalé → palier sans juge" if st == "recale" else "palier sans juge"
        note = f"{motif} : A reste ; design non jugé"
        res = {"statut_juge": st, "palier": palier, "palier_effectif": "sans-juge", "choisi": "A", "note": note}
        (E / "choix-juge.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
        if (E / "A.html").is_file():
            shutil.copy(E / "A.html", E / "choisi.html")
        lettre = lettre_pour(D, "A")
        (D / "choix.txt").write_text(f"{lettre}\n# {note} (choisi=A)\n", encoding="utf-8")
        g = gardes(D)
        g["choix"] = {"choisi": "A", "lettre": lettre, "sha256": sha(D / "choix.txt"), "palier_effectif": "sans-juge", "statut": st}
        sauver_gardes(D, g)
        print(f"SANS-PERSONNE choix : {note} (choix.txt = {lettre}, aucun appel de juge).")
        return 0
    brief = brief_de(D)
    r1 = run_outil("oeil.py", "preparer", "--mode", "choix", "--esquisses", E, "--brief", brief, "--sortie", D / "oeil" / "choix")
    r2 = run_outil("duel.py", "choix", D, "--brief", brief)
    if r1.returncode != 0 or r2.returncode != 0:
        print("SANS-PERSONNE choix : PANNE préparation :", r1.stdout, r1.stderr, r2.stdout, r2.stderr)
        return 2
    print("SANS-PERSONNE choix préparé. Agents juges neufs à lancer par l'orchestrateur :")
    print(f"  - {D / 'oeil/choix/libre'} (consigne-libre.md → libre.json)")
    for n in ("B-contre-A", "C-contre-A", "C-contre-B"):
        for k in ("1", "2"):
            print(f"  - {D / 'duels-choix' / n / f'agent-{k}'} (consigne.md → reponse.json)")
    print(f"Puis : python3 {Path(__file__).name} clore-choix {D}")
    return 0


def clore_choix(D):
    if not exiger_sans_personne(D): return 1
    _, palier, st, eff, st_f = etat_juge(D)
    E = D / "esquisses"
    if (D / "oeil" / "choix" / "libre" / "libre.json").is_file() and eff != "sans-juge":
        run_outil("oeil.py", "figer", D / "oeil" / "choix")
        run_outil("oeil.py", "clore", D / "oeil" / "choix")
    args = ["trancher-choix", D, "--palier", eff]
    if st_f:
        args += ["--statut", st_f]
    r = run_outil("duel.py", *args)
    cj = lire_json(E / "choix-juge.json")
    if not cj or "choisi" not in cj:
        print("SANS-PERSONNE choix : PANNE trancher-choix :", r.stdout, r.stderr)
        return 2
    choisi = cj["choisi"]
    lettre = lettre_pour(D, choisi)
    note = cj.get("note", "")
    (D / "choix.txt").write_text(f"{lettre}\n# {note} (choisi={choisi})\n", encoding="utf-8")
    g = gardes(D)
    g["choix"] = {"choisi": choisi, "lettre": lettre, "sha256": sha(D / "choix.txt"), "palier_effectif": eff, "statut": st, "note": note}
    sauver_gardes(D, g)
    print(f"SANS-PERSONNE choix clos : {choisi} (lettre {lettre}) · {note}")
    return 0 if r.returncode == 0 else r.returncode


def preparer_critique(D, n):
    if not exiger_sans_personne(D): return 1
    _, palier, st, eff, _ = etat_juge(D)
    rem = D / f"remarques-{n}.txt"
    avant = memoriser_avant(D, n)
    if eff == "sans-juge":
        motif = "juge recalé → palier sans juge" if st == "recale" else "palier sans juge"
        texte = f"# Source : harnais (sans personne, {motif})\nAucune remarque de goût (design non jugé). Contrôles machine seulement.\n"
        for c in constats_machine(avant):
            texte += f"- Défaut machine réparable : {c['cle']} · {c.get('ou', '')}\n"
        rem.write_text(texte, encoding="utf-8")
        g = gardes(D)
        g[f"remarques-{n}"] = {"sha256": sha(rem), "palier_effectif": "sans-juge", "statut": st, "oeil_json": None}
        sauver_gardes(D, g)
        print(f"SANS-PERSONNE critique {n} : {motif} → remarques-{n}.txt écrites sans appel de juge (design non jugé).")
        return 0
    page = D / "livrable" / "index.html"
    if not page.is_file():
        print(f"SANS-PERSONNE critique {n} : {page} absent : ARRÊT")
        return 1
    sortie = D / "oeil" / f"critique-{n}"
    args = ["preparer", page, "--brief", brief_de(D), "--sortie", sortie, "--mode", "critique"]
    if (D / "tribunal.json").is_file():
        args += ["--tribunal", D / "tribunal.json"]
    refs = sorted(p for p in (D / "references").glob("*") if p.is_file())[:2] if (D / "references").is_dir() else []
    if refs:
        args += ["--refs", *refs]
    r = run_outil("oeil.py", *args)
    if r.returncode != 0:
        print(f"SANS-PERSONNE critique {n} : PANNE oeil.py :", r.stdout, r.stderr)
        return 2
    print(f"SANS-PERSONNE critique {n} préparée. Orchestrateur :")
    print(f"  1. Agent neuf (appel 1) sur {sortie / 'libre'} (consigne-libre.md → libre.json)")
    print(f"  2. python3 {OUTILS / 'oeil.py'} figer {sortie}")
    print(f"  3. Même agent (appel 2) sur {sortie / 'questions'} (consigne-questions.md → questions.json)")
    print(f"  4. python3 {Path(__file__).name} clore-critique {D} {n}")
    return 0


def clore_critique(D, n):
    if not exiger_sans_personne(D): return 1
    _, palier, st, eff, _ = etat_juge(D)
    rem = D / f"remarques-{n}.txt"
    if eff == "sans-juge":
        if not rem.is_file():
            return preparer_critique(D, n)
        print(f"SANS-PERSONNE critique {n} : palier sans juge, remarques-{n}.txt déjà prêtes.")
        return 0
    sortie = D / "oeil" / f"critique-{n}"
    g = gardes(D)
    if not (sortie / "libre" / "libre.json").is_file():
        rem.write_text("# Source : harnais (sans personne, NON VÉRIFIÉ)\nRéponse de l'œil neuf manquante (NON VÉRIFIÉ) : aucune retouche de goût, la version précédente reste.\n", encoding="utf-8")
        g[f"remarques-{n}"] = {"sha256": sha(rem), "palier_effectif": eff, "statut": st, "oeil_json": None, "manquant": True}
        sauver_gardes(D, g)
        print(f"SANS-PERSONNE critique {n} : réponse manquante → NON VÉRIFIÉ, version précédente à garder.")
        return 2
    # Si figer n'a pas encore été lancé, le faire avant clore
    if not (sortie / "questions").is_dir():
        rf = run_outil("oeil.py", "figer", sortie)
        if rf.returncode == 4:
            print(f"SANS-PERSONNE critique {n} : libre.json altéré (code 4) : REFUS")
            return 4
    rc = run_outil("oeil.py", "clore", sortie)
    if rc.returncode == 4:
        print(f"SANS-PERSONNE critique {n} : libre.json réécrit après le gel (code 4) : REFUS")
        return 4
    oj_path = sortie / "oeil.json"
    oj = lire_json(oj_path)
    if rc.returncode != 0 or not oj:
        rem.write_text("# Source : harnais (sans personne, NON VÉRIFIÉ)\nPanne ou réponse illisible de l'œil neuf (NON VÉRIFIÉ) : aucune retouche de goût, la version précédente reste.\n", encoding="utf-8")
        g[f"remarques-{n}"] = {"sha256": sha(rem), "palier_effectif": eff, "statut": st, "oeil_json": None, "manquant": True}
        sauver_gardes(D, g)
        print(f"SANS-PERSONNE critique {n} : PANNE oeil.py clore → NON VÉRIFIÉ.", rc.stdout, rc.stderr)
        return 2
    lignes = [
        f"# Source : œil neuf (sans personne, palier={eff}, statut={st})",
        "# Règle Studio 6 : réparation d'un défaut nommé gardée si rien hors zone et 0 bloquant nouveau ; changement de goût gardé seulement s'il gagne dans les deux ordres.",
    ]
    defauts = (oj.get("defauts_libre") or []) + (oj.get("defauts_questions") or [])
    if defauts:
        for i, d in enumerate(defauts, 1):
            lignes.append(f"{i}. [{d.get('largeur', '')} px, {d.get('ou', '')}] On voit : {d.get('on_voit', '')} → On doit voir : {d.get('on_doit_voir', '')}")
    else:
        lignes.append("Aucun défaut signalé par l'œil neuf (« rien à signaler »).")
    if oj.get("a_enlever"):
        lignes.append(f"À enlever : {oj['a_enlever']}")
    if oj.get("ne_pas_toucher"):
        lignes.append(f"Ne pas toucher : {oj['ne_pas_toucher']}")
    rem.write_text("\n".join(lignes) + "\n", encoding="utf-8")
    g[f"remarques-{n}"] = {"sha256": sha(rem), "palier_effectif": eff, "statut": st, "oeil_json": str(oj_path.relative_to(D)), "manquant": False}
    sauver_gardes(D, g)
    print(f"SANS-PERSONNE critique {n} close : {len(defauts)} défaut(s) dans remarques-{n}.txt.")
    return 0


MACHINE = {"porte", "detecteur", "verite", "sujet", "fini", "contrat", "fidelite", "etats", "portee"}

def arbre(P):
    h = hashlib.sha256()
    P = Path(P)
    if not P.is_dir(): return None
    for f in sorted(P.rglob("*")):
        if f.is_file() and not f.name.startswith(".porte-"):
            h.update(str(f.relative_to(P)).encode()); h.update(f.read_bytes())
    return h.hexdigest()[:16]

def remplacer(src, dst):
    shutil.rmtree(dst, ignore_errors=True)
    shutil.copytree(src, dst)

def tribunal_de(D, version):
    emp = arbre(version)
    if emp is None: return None
    R = D / "rendus"
    candidats = [D / "tribunal.json"] + sorted(R.glob("tribunal-*.json"), key=lambda x: x.stat().st_mtime, reverse=True)
    candidats += [R / "sain" / "tribunal.json"] + sorted(R.glob("finition/v*/tribunal.json"))
    for f in candidats:
        t = lire_json(f)
        if isinstance(t, dict) and t.get("empreinte") == emp and not t.get("panne"):
            return t
    return None

def constats_machine(t):
    return [c for c in (t or {}).get("constats", [])
            if c.get("outil") in MACHINE and c.get("niveau") in ("BLOQUANT", "ALERTE")]

def memoriser_avant(D, n):
    anc = D / "rendus" / f"apres-phase-{n + 1}"
    t = tribunal_de(D, anc)
    g = gardes(D)
    g[f"avant-tour-{n}"] = {"livrable": arbre(anc), "tribunal": t}
    sauver_gardes(D, g)
    return t

def ecrire_decision(D, n, dec):
    sortie = D / "duels-critique" / f"tour-{n}"
    sortie.mkdir(parents=True, exist_ok=True)
    f = sortie / "decision.json"
    f.write_text(json.dumps(dec, ensure_ascii=False, indent=1), encoding="utf-8")
    g = gardes(D)
    g[f"tour-{n}"] = {"decision": sha(f), "livrable": arbre(D / "livrable")}
    sauver_gardes(D, g)

def trancher_reparation(D, a):
    sys.path.insert(0, str(OUTILS))
    import duel
    n = a.tour
    sortie = D / "duels-critique" / f"tour-{n}"
    anc = D / "rendus" / f"apres-phase-{n + 1}"
    _, palier, st, eff, _ = etat_juge(D)
    cite = a.cite or ""
    avant = gardes(D).get(f"avant-tour-{n}") or {}
    tb = avant.get("tribunal") if avant.get("livrable") == arbre(anc) else None
    if tb is None: tb = tribunal_de(D, anc)
    tf = Path(a.tribunal) if a.tribunal else D / "tribunal.json"
    ta = lire_json(tf)
    raisons = []

    machines = [c for c in constats_machine(tb) if c.get("cle") and c["cle"] in cite]
    oeil = None
    if eff != "sans-juge":
        oeil = lire_json(D / "oeil" / f"critique-{n}" / "oeil.json")
    defauts_oeil = (oeil or {}).get("defauts_libre", []) + (oeil or {}).get("defauts_questions", [])
    cplat = duel._plat(cite)
    yeux = [d for d in defauts_oeil if cplat and any(
        len(duel._plat(d.get(k))) >= 6 and duel._plat(d.get(k)) in cplat for k in ("ou", "on_voit"))]
    if not machines and not yeux:
        raisons.append("aucun défaut nommé cité (constat machine ou défaut de l'œil)")

    zones_defaut = set()
    for c in machines + yeux:
        zones_defaut.update(re.findall(r"[#.][A-Za-z][\w-]*", c.get("ou", "") or ""))
    demandees = set(a.zone or [])
    if zones_defaut:
        if demandees - zones_defaut:
            raisons.append("zone demandée différente de celle du défaut cité")
        zones = zones_defaut
    else:
        zones = demandees

    sortie.mkdir(parents=True, exist_ok=True)
    pf = sortie / "portee.json"
    if zones and anc.is_dir() and (D / "livrable/index.html").is_file():
        r = run_outil("portee.py", anc / "index.html", D / "livrable/index.html", "--json", "--ecran",
                      *sum((["--zone", z] for z in sorted(zones)), []))
        try:
            po = json.loads(r.stdout)
            if r.returncode not in (0, 1) or po.get("BLOQUANT") or po.get("ALERTE"):
                raisons.append("changement hors de la zone (portee.py)")
        except Exception:
            po = {"PANNE": r.stderr}
            raisons.append("portee.py en panne : zone NON VÉRIFIÉE")
        pf.write_text(json.dumps(po, ensure_ascii=False, indent=1), encoding="utf-8")
    elif a.portee and zones_defaut == set():
        po = lire_json(a.portee)
        if not isinstance(po, dict) or "BLOQUANT" not in po or po.get("BLOQUANT") or po.get("ALERTE"):
            raisons.append("changement hors de la zone ou portée absente (portee.py)")
    else:
        raisons.append("zone de réparation inconnue : indiquer --zone")

    def autres(P):
        return {str(f.relative_to(P)): sha(f) for f in P.rglob("*") if f.is_file() and str(f.relative_to(P)) != "index.html" and not f.name.startswith(".porte-")} if P.is_dir() else {}
    if autres(anc) != autres(D / "livrable"):
        raisons.append("autre fichier du livrable modifié hors de la page")

    if not isinstance(ta, dict) or not isinstance(ta.get("constats"), list):
        raisons.append("tribunal de la version réparée absent")
    elif ta.get("panne"):
        raisons.append("tribunal en panne : NON VÉRIFIÉ")
    elif ta.get("empreinte") != arbre(D / "livrable"):
        raisons.append("tribunal d'une autre version : relancer controle.py")
    else:
        anciens = {c.get("cle") for c in (tb or {}).get("constats", [])}
        actuels = {c.get("cle") for c in ta["constats"]}
        for c in ta["constats"]:
            if c.get("niveau") == "BLOQUANT":
                nouveau = c.get("cle") not in anciens if tb is not None else c.get("statut") != "préexistant"
                if nouveau:
                    raisons.append("nouveau bloquant (tribunal)"); break
            if c.get("niveau") == "NON VÉRIFIÉ" and c.get("regle") == "panne":
                raisons.append("tribunal en panne : NON VÉRIFIÉ"); break
        if any(c.get("cle") in actuels for c in machines):
            raisons.append("le défaut machine cité est toujours là")

    # Règle existante : un juge éprouvé qui a répondu peut refuser la réparation dans les deux ordres.
    if not raisons and eff != "sans-juge" and st == "eprouve" and Path(str(sortie) + ".cle.json").is_file():
        try:
            _, rep = duel.lire(sortie)
            if [r.get("meilleure") if r else None for r in rep] == ["ancienne", "ancienne"]:
                raisons.append("les deux agents préfèrent l'ancienne")
        except Exception:
            pass

    garder = not raisons
    if not garder and anc.is_dir():
        remplacer(anc, D / "livrable")
    dec = {"nature": "reparation", "statut_juge": st, "palier": palier, "palier_effectif": eff,
           "cite": cite, "zones": sorted(zones), "gardee": "nouvelle" if garder else "ancienne",
           "raisons": raisons,
           "note": "réparation gardée, goût NON VÉRIFIÉ" if garder else "réparation non prouvée : l'ancienne reste"}
    ecrire_decision(D, n, dec)
    print(f"SANS-PERSONNE réparation {n} : {dec['note']}" + (" (" + " ; ".join(raisons) + ")" if raisons else ""))
    return 0 if garder else 1

def poser_duel(D, n, nature="gout"):
    if not exiger_sans_personne(D): return 1
    _, palier, st, eff, _ = etat_juge(D)
    anc_dir = D / "rendus" / f"apres-phase-{n + 1}"
    anc = anc_dir / "index.html"
    nouv = D / "livrable" / "index.html"
    if not anc.is_file() or not nouv.is_file():
        print(f"SANS-PERSONNE duel {n} : {anc} ou {nouv} absent : ARRÊT")
        return 1
    sortie = D / "duels-critique" / f"tour-{n}"
    g = gardes(D)
    g.pop(f"tour-{n}", None)
    sauver_gardes(D, g)
    if nature == "reparation":
        print(f"SANS-PERSONNE réparation {n} : aucun duel nécessaire ; puis trancher-duel DOSSIER {n} --nature reparation --cite \"...\" [--zone \"#id\"].")
        (sortie / "decision.json").unlink(missing_ok=True)
        Path(str(sortie) + ".cle.json").unlink(missing_ok=True)
        return 0
    if eff == "sans-juge":
        remplacer(anc_dir, D / "livrable")
        motif = "juge recalé → palier sans juge" if st == "recale" else "palier sans juge"
        dec = {"nature": "gout", "statut_juge": st, "palier": palier, "palier_effectif": "sans-juge", "resultat": "sans-juge",
               "gardee": "ancienne", "note": f"{motif} : l'ancienne reste ; design non jugé"}
        ecrire_decision(D, n, dec)
        print(f"SANS-PERSONNE duel {n} : {dec['note']} (l'ancienne version est remise dans livrable/).")
        return 1
    r = run_outil("duel.py", "poser", anc, nouv, "--brief", brief_de(D), "--sortie", sortie)
    g = gardes(D)
    g[f"pose-tour-{n}"] = {"livrable": arbre(D / "livrable")}
    sauver_gardes(D, g)
    if r.returncode != 0:
        print(f"SANS-PERSONNE duel {n} : PANNE duel.py poser :", r.stdout, r.stderr)
        return 2
    print(f"SANS-PERSONNE duel {n} posé : {sortie / 'agent-1'} et {sortie / 'agent-2'}.")
    return 0


def trancher_duel(D, a):
    if not exiger_sans_personne(D): return 1
    _, palier, st, eff, st_f = etat_juge(D)
    n = a.tour
    sortie = D / "duels-critique" / f"tour-{n}"
    anc_dir = D / "rendus" / f"apres-phase-{n + 1}"
    pose = gardes(D).get(f"pose-tour-{n}")
    if a.nature == "reparation":
        return trancher_reparation(D, a)
    if eff == "sans-juge":
        return poser_duel(D, n)
    args = ["trancher", sortie, "--nature", a.nature, "--palier", eff]
    if st_f: args += ["--statut", st_f]
    oeil_j = D / "oeil" / f"critique-{n}" / "oeil.json"
    if oeil_j.is_file(): args += ["--oeil", oeil_j]

    modifie = not pose or pose.get("livrable") != arbre(D / "livrable")
    (sortie / "decision.json").unlink(missing_ok=True)
    if modifie:
        code = 1
        dec = {"nature": "gout", "statut_juge": st, "palier": palier, "resultat": "sans-duel",
               "gardee": "ancienne", "note": "duel absent ou livrable modifié depuis le duel : l'ancienne reste"}
        print(f"SANS-PERSONNE duel {n} : {dec['note']}")
    else:
        r = run_outil("duel.py", *args)
        code = r.returncode
        dec = lire_json(sortie / "decision.json")
        print(r.stdout.strip())
        if not dec:
            dec = {"nature": "gout", "statut_juge": st, "palier": palier, "resultat": "manquant",
                   "gardee": "ancienne", "note": "réponse du juge manquante, goût NON VÉRIFIÉ"}
            code = code or 2
    if code != 0 or dec.get("gardee") != "nouvelle":
        dec["gardee"] = "ancienne"
        if anc_dir.is_dir():
            remplacer(anc_dir, D / "livrable")
            print(f"SANS-PERSONNE duel {n} : ancienne version remise dans livrable/.")
    ecrire_decision(D, n, dec)
    return code


def version_autorisee(D, n):
    f = D / "duels-critique" / f"tour-{n}" / "decision.json"
    dec = lire_json(f)
    info = gardes(D).get(f"tour-{n}")
    if not dec or not info or not f.is_file() or sha(f) != info.get("decision"):
        return None
    if dec.get("gardee") != "nouvelle":
        return None
    if etat_juge(D)[3] == "sans-juge" and dec.get("nature") != "reparation":
        return None
    return info.get("livrable")


def clore_tour(D, n):
    """À la fin d'un tour sans personne : garder le livrable seulement s'il a un verdict ; sinon remettre l'avant."""
    if not exiger_sans_personne(D): return 1
    anc = D / "rendus" / f"apres-phase-{n + 1}"
    actuel = arbre(D / "livrable")
    if not (anc / "index.html").is_file():
        print(f"GARDE tour {n} : version précédente absente ({anc}) : ARRÊT")
        return 1
    if actuel == arbre(anc):
        return 0
    if actuel is not None and actuel == version_autorisee(D, n):
        return 0
    dec_f = D / "duels-critique" / f"tour-{n}" / "decision.json"
    if not dec_f.is_file():
        print(f"GARDE tour {n} : livrable modifié sans verdict ; lance poser-duel puis trancher-duel avant verifier-phase.sh (livrable conservé)")
        return 1
    rejete = D / "rendus" / f"rejete-tour-{n}"
    if (D / "livrable").is_dir():
        remplacer(D / "livrable", rejete)
    remplacer(anc, D / "livrable")
    _, palier, st, eff, _ = etat_juge(D)
    if eff == "sans-juge":
        res, note = "sans-juge", "palier sans juge : changement sans réparation validée retiré ; design non jugé"
    else:
        res, note = "sans-duel", "aucun verdict de duel pour ce livrable : version précédente remise, goût NON VÉRIFIÉ"
    ecrire_decision(D, n, {"nature": "gout", "statut_juge": st, "palier": palier, "palier_effectif": eff,
                          "gardee": "ancienne", "resultat": res, "note": note})
    print(f"GARDE tour {n} : {note}. Version retirée : {rejete}")
    return 0


def critique2_commencee(D):
    return (D / "remarques-2.txt").exists() or "remarques-2" in gardes(D) or (D / "duels-critique/tour-2").exists() \
        or (D / "oeil/critique-2").exists()


def clore_phase(D, phase):
    if not exiger_sans_personne(D): return 1
    if phase == 3:
        return clore_tour(D, 1)
    if phase != 4: return 1
    F = D / "rendus" / "finition"
    fin = lire_json(F / "finition.json")
    if fin is None:
        if critique2_commencee(D):
            return clore_tour(D, 2)
        anc = D / "rendus" / "apres-phase-3"
        if not (anc / "index.html").is_file():
            print("GARDE phase 4 : version précédente absente (rendus/apres-phase-3) : ARRÊT"); return 1
        if arbre(D / "livrable") != arbre(anc):
            remplacer(anc, D / "livrable")
            print("GARDE phase 4 : changement sans verdict ni finition : version précédente remise.")
        return 0

    # La finition a clos la critique 2 avant de commencer ; vérifier sa base et la version finale.
    v0 = arbre(F / "v0" / "livrable")
    anc = D / "rendus" / "apres-phase-3"
    base_ok = v0 is not None and (v0 == arbre(anc) or (critique2_commencee(D) and v0 == version_autorisee(D, 2)))
    if not base_ok:
        if not (anc / "index.html").is_file():
            print("GARDE phase 4 : base de finition non autorisée et version précédente absente : ARRÊT"); return 1
        remplacer(anc, D / "livrable")
        shutil.rmtree(D / "rendus" / "finition-retiree", ignore_errors=True)
        shutil.move(str(F), str(D / "rendus" / "finition-retiree"))
        print("GARDE phase 4 : finition partie d'une version sans verdict : version précédente remise.")
        return 0

    courante = F / f"v{fin.get('courante')}"
    if not (courante / "livrable" / "index.html").is_file():
        print("GARDE phase 4 : version de finition gardée absente : ARRÊT"); return 1
    change = False
    if fin.get("attente"):
        L = fin["lots"][-1]
        L["issue"] = "proposition"; L["resultat"] = "manquant"
        L.setdefault("raisons", []).append("duel de finition sans verdict : avant gardé")
        fin["attente"] = None; change = True
    if change or arbre(D / "livrable") != arbre(courante / "livrable"):
        remplacer(courante / "livrable", D / "livrable")
        print("GARDE phase 4 : finition sans verdict : dernière version gardée remise.")
    if change:
        (F / "finition.json").write_text(json.dumps(fin, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


def verifier_gardes(D, phase):
    if not exiger_sans_personne(D): return 1
    g = gardes(D)
    if phase == 2:
        info = g.get("choix")
        if not info or not (D / "choix.txt").is_file() or not (D / "esquisses" / "choix-juge.json").is_file():
            print("GARDE phase 2 : choix.txt ou esquisses/choix-juge.json absent en mode sans-personne : ARRÊT")
            return 1
        if sha(D / "choix.txt") != info.get("sha256"):
            print("GARDE phase 2 : choix.txt modifié hors harnais : ARRÊT")
            return 1
        cj = lire_json(D / "esquisses" / "choix-juge.json") or {}
        choisi = cj.get("choisi")
        lettre_att = lettre_pour(D, choisi)
        m = re.search(r"\b([XYZABC])\b", lire_txt(D / "choix.txt"))
        if not m or m.group(1) != lettre_att:
            print(f"GARDE phase 2 : choix.txt ({m.group(1) if m else 'vide'}) ≠ choix-juge.json ({choisi} / lettre {lettre_att}) : ARRÊT")
            return 1
        return 0
    if phase == 3:
        info = g.get("remarques-1")
        rem = D / "remarques-1.txt"
        if not info or not rem.is_file():
            print("GARDE phase 3 : remarques-1.txt non généré par le harnais (sans-personne) : ARRÊT")
            return 1
        if sha(rem) != info.get("sha256"):
            print("GARDE phase 3 : remarques-1.txt modifié hors harnais (empreinte fausse) : ARRÊT")
            return 1
        if info.get("palier_effectif") != "sans-juge" and not info.get("manquant"):
            oj = info.get("oeil_json")
            if not oj or not (D / oj).is_file():
                print("GARDE phase 3 : oeil.json absent pour remarques-1.txt : ARRÊT")
                return 1
        return 0
    if phase == 4:
        rem2 = D / "remarques-2.txt"
        info2 = g.get("remarques-2")
        if rem2.is_file() or info2:
            if not info2 or not rem2.is_file():
                print("GARDE phase 4 : remarques-2.txt présent sans empreinte harnais : ARRÊT")
                return 1
            if sha(rem2) != info2.get("sha256"):
                print("GARDE phase 4 : remarques-2.txt modifié hors harnais (empreinte fausse) : ARRÊT")
                return 1
        return 0
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    s = ap.add_subparsers(dest="cmd", required=True)
    for c in ("preparer-choix", "clore-choix"):
        p = s.add_parser(c); p.add_argument("dossier")
    for c in ("preparer-critique", "clore-critique"):
        p = s.add_parser(c); p.add_argument("dossier"); p.add_argument("tour", type=int, choices=[1, 2])
    pd = s.add_parser("poser-duel"); pd.add_argument("dossier"); pd.add_argument("tour", type=int, choices=[1, 2])
    pd.add_argument("--nature", choices=["gout", "reparation"], default="gout")
    td = s.add_parser("trancher-duel"); td.add_argument("dossier"); td.add_argument("tour", type=int, choices=[1, 2])
    td.add_argument("--nature", choices=["gout", "reparation"], default="gout")
    for o in ("--cite", "--portee", "--tribunal"): td.add_argument(o)
    td.add_argument("--zone", action="append", default=[])
    cp = s.add_parser("clore-phase"); cp.add_argument("dossier"); cp.add_argument("phase", type=int, choices=[3, 4])
    vg = s.add_parser("verifier-gardes"); vg.add_argument("dossier"); vg.add_argument("phase", type=int, choices=[2, 3, 4])
    a = ap.parse_args(argv)
    D = Path(a.dossier)
    if a.cmd == "preparer-choix": return preparer_choix(D)
    if a.cmd == "clore-choix": return clore_choix(D)
    if a.cmd == "preparer-critique": return preparer_critique(D, a.tour)
    if a.cmd == "clore-critique": return clore_critique(D, a.tour)
    if a.cmd == "poser-duel": return poser_duel(D, a.tour, a.nature)
    if a.cmd == "clore-phase": return clore_phase(D, a.phase)
    if a.cmd == "trancher-duel": return trancher_duel(D, a)
    return verifier_gardes(D, a.phase)


if __name__ == "__main__":
    sys.exit(main())
