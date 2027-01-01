#!/usr/bin/env python3
"""finition.py — la finition par lots (pièce 9, D87). 0 jeton ; le duel éventuel est posé par duel.py, joué par le harnais.

  finition.py DOSSIER debut [--mode studio|simple|retouche]
      Garde la page actuelle comme v0 (rendus/finition/v0/) après un tour de controle.py (étape finition-0).
      Refuse une page à bloquant (code 1). Mesure le bruit : la même version rendue deux fois, par largeur.
  finition.py DOSSIER lot --type reparation --cite CLÉ [--cite CLÉ …]
  finition.py DOSSIER lot --type amelioration
      L'agent a modifié livrable/. Tour de controle.py (étape finition-N), captures, décision :
      - un BLOQUANT : lot annulé, version précédente remise (l'alerte ne fait rien annuler ; elle va dans la note) ;
      - réparation : chaque clé citée est un constat machine de la version précédente (porte, detecteur, verite, sujet,
        fini, contrat, fidelite, etats ; jamais une QUESTION pour l'œil ni un point « œil » de la liste de passe),
        elle a disparu après le lot, et portee.py ne voit rien hors des zones (#id, .classe) que donnent les constats
        cités. Sinon : requalifiée en amélioration. Constat sans id ni classe : zone NON VÉRIFIÉE, dit dans la note ;
      - amélioration (D105, D114, D115) : palier sans-juge (juge.txt) ou juge recalé (juge-statut.json) → aucun duel,
        la version part en proposition (rendus/finition/propositions/), la précédente revient (« design non jugé »).
        Juge éprouvé ou non éprouvé → duel posé (duel.py poser), le lot attend « finition.py DOSSIER trancher » :
        l'amélioration est gardée seulement si elle gagne dans les deux ordres ; avis qui change avec l'ordre,
        égalité ou réponse manquante → l'avant reste, la version part en proposition. Seule l'étiquette dépend du statut.
      - arrêt : 3 lots ; ou garde contre l'amélioration vide : captures 390 et 1440 dans le bruit mesuré (rendu figé,
        bruit ≈ 0, donc aucun pixel changé ; la version jugée revient, plus d'amélioration ensuite). La condition d'arrêt
        de V1.8 (« un tour de plus ne changerait aucune relation visible ») n'est pas mesurée ici (D102). Une réparation valable est gardée même invisible (meta, alt).
  finition.py DOSSIER trancher       Lit le duel du lot en attente.
  finition.py DOSSIER revenir vN     Remet la version vN dans livrable/.
Captures : heure figée (2026-01-01 12:00), animations et transitions coupées, mouvement réduit, polices chargées.
État : rendus/finition/finition.json (lu par note.py). Codes : 0 lot gardé ou action faite ; 1 lot annulé, requalifié,
mis en proposition ou refusé ; 2 panne ; 3 plus de lot permis (arrêt).
"""
import argparse, hashlib, json, re, shutil, subprocess, sys
from pathlib import Path

O = Path(__file__).resolve().parent
PY = sys.executable
LARGEURS = (390, 1440)
MACHINE = {"porte", "detecteur", "verite", "sujet", "fini", "contrat", "fidelite", "etats", "portee"}
FIGE = "*,*::before,*::after{animation:none!important;transition:none!important;caret-color:transparent!important;scroll-behavior:auto!important}"


def empreinte(dossier):
    h = hashlib.sha256()
    for f in sorted(Path(dossier).rglob("*")):
        if f.is_file() and not f.name.startswith(".porte-"):
            h.update(str(f.relative_to(dossier)).encode()); h.update(f.read_bytes())
    return h.hexdigest()[:16]


def captures(page, dest):
    """Captures pleine page, heure figée et animations coupées. Rend {largeur: chemin}."""
    from playwright.sync_api import sync_playwright
    dest = Path(dest); dest.mkdir(parents=True, exist_ok=True); r = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for w in LARGEURS:
            ctx = b.new_context(viewport={"width": w, "height": 900}, reduced_motion="reduce", device_scale_factor=1)
            pg = ctx.new_page()
            pg.clock.install(time="2026-01-01T12:00:00")
            pg.clock.pause_at("2026-01-01T12:00:00")
            pg.goto(Path(page).resolve().as_uri(), wait_until="load")
            pg.add_style_tag(content=FIGE)
            pg.evaluate("document.fonts ? document.fonts.ready.then(() => 1) : 1")
            pg.evaluate("window.scrollTo(0, 0)")
            f = dest / f"plein-{w}.png"; pg.screenshot(path=str(f), full_page=True, animations="disabled"); r[w] = str(f)
            ctx.close()
        b.close()
    return r


def ecart(a, b):
    """Part des pixels qui diffèrent (0..1). Hauteurs différentes : comparées sur la plus grande toile."""
    from PIL import Image, ImageChops
    A, B = Image.open(a).convert("RGB"), Image.open(b).convert("RGB")
    W, H = max(A.width, B.width), max(A.height, B.height)
    ca, cb = Image.new("RGB", (W, H), (255, 0, 255)), Image.new("RGB", (W, H), (255, 0, 255))
    ca.paste(A); cb.paste(B)
    d = ImageChops.difference(ca, cb).convert("L").point(lambda v: 255 if v else 0)
    return d.histogram()[255] / float(W * H)


def controle(D, etape, mode, base=None):
    r = subprocess.run([PY, str(O / "controle.py"), str(D), "--etape", etape, "--mode", mode] + (["--base", str(base)] if base else []),
                       capture_output=True, text=True, timeout=1800)
    try:
        return r.returncode, json.loads((D / "tribunal.json").read_text(encoding="utf-8"))
    except Exception:
        return 2, None


def etat(D):
    f = D / "rendus" / "finition" / "finition.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else None


def ecrire(D, e):
    (D / "rendus" / "finition" / "finition.json").write_text(json.dumps(e, ensure_ascii=False, indent=1), encoding="utf-8")


def garder(D, n, tribunal):
    V = D / "rendus" / "finition" / f"v{n}"
    shutil.rmtree(V, ignore_errors=True); shutil.copytree(D / "livrable", V / "livrable")
    (V / "tribunal.json").write_text(json.dumps(tribunal, ensure_ascii=False, indent=1), encoding="utf-8")
    cap = captures(V / "livrable" / "index.html", V)
    return V, cap


def remettre(D, V):
    shutil.rmtree(D / "livrable"); shutil.copytree(Path(V) / "livrable", D / "livrable")


def zones(constats):
    z = set()
    for c in constats:
        z |= set(re.findall(r"[#.][A-Za-z][\w-]*", c.get("ou", "")))
    return sorted(z)


def fermer_critique_avant_finition(D):
    """Sans personne : la finition ne part que d'une version inchangée ou validée par le harnais."""
    R = D / "rendus"
    def js(f):
        try: return json.loads(f.read_text(encoding="utf-8"))
        except Exception: return {}
    g = js(R / "harnais-gardes.json")
    anc = R / "apres-phase-3"
    if not (anc / "index.html").is_file():
        print("FINITION : rendus/apres-phase-3 absent en mode sans personne : ARRÊT"); return 2
    palier = (D / "juge.txt").read_text(encoding="utf-8").strip() if (D / "juge.txt").is_file() else ""
    st = js(D / "juge-statut.json").get("statut", "non eprouve")
    sj = palier == "sans-juge" or st == "recale"
    autorises = {empreinte(anc)}
    df = D / "duels-critique" / "tour-2" / "decision.json"
    dec = js(df); info = g.get("tour-2") or {}
    if dec.get("gardee") == "nouvelle" and hashlib.sha256(df.read_bytes()).hexdigest() == info.get("decision"):
        if dec.get("nature") == "reparation" or not sj:
            autorises.add(info.get("livrable"))
    ancien = js(R / "finition" / "finition.json")
    if ancien and not ancien.get("attente"):
        vf = R / "finition" / f"v{ancien.get('courante')}" / "livrable"
        if vf.is_dir(): autorises.add(empreinte(vf))
    if empreinte(D / "livrable") in autorises: return 0

    rejete = R / "rejete-tour-2"
    shutil.rmtree(rejete, ignore_errors=True); shutil.copytree(D / "livrable", rejete)
    shutil.rmtree(D / "livrable"); shutil.copytree(anc, D / "livrable")
    if (D / "remarques-2.txt").exists() or "remarques-2" in g or df.parent.exists() or (D / "oeil/critique-2").exists():
        d = {"nature": "gout", "statut_juge": st, "palier": palier, "gardee": "ancienne",
             "resultat": "sans-juge" if sj else "sans-duel",
             "note": "aucun verdict : version précédente remise avant la finition"}
        df.parent.mkdir(parents=True, exist_ok=True)
        df.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
        g["tour-2"] = {"decision": hashlib.sha256(df.read_bytes()).hexdigest(), "livrable": empreinte(D / "livrable")}
        (R / "harnais-gardes.json").write_text(json.dumps(g, ensure_ascii=False, indent=1), encoding="utf-8")
    print("FINITION : changement sans verdict retiré ; version précédente remise avant la finition.")
    return 0


def debut(D, a):
    pres = (D / "presence.txt").read_text(encoding="utf-8").strip() if (D / "presence.txt").is_file() else ""
    if pres == "sans-personne":
        c = fermer_critique_avant_finition(D)
        if c: return c
    c, t = controle(D, "finition-0", a.mode)
    if t is None:
        print("FINITION : panne de controle.py → NON VÉRIFIÉ"); return 2
    if c == 1:
        print("FINITION refusée : la page a un bloquant ; la finition part d'une version saine."); return 1
    F = D / "rendus" / "finition"; shutil.rmtree(F, ignore_errors=True); F.mkdir(parents=True)
    V, cap = garder(D, 0, t)
    cap2 = captures(V / "livrable" / "index.html", F / "bruit")
    bruit = {str(w): ecart(cap[w], cap2[w]) for w in LARGEURS}
    e = {"mode": a.mode, "bruit": bruit, "courante": 0, "versions": [{"n": 0, "type": "départ", "empreinte": empreinte(V / "livrable")}],
         "lots": [], "attente": None, "arret": None}
    ecrire(D, e)
    print(f"FINITION : v0 gardée ; bruit {', '.join(f'{w} px {bruit[str(w)]:.4%}' for w in LARGEURS)}."); return 0


def lot(D, a):
    e = etat(D)
    if e is None:
        print("FINITION : lancer d'abord « finition.py DOSSIER debut »."); return 2
    if e["attente"]:
        print("FINITION : un duel attend ; « finition.py DOSSIER trancher »."); return 2
    n = len(e["lots"]) + 1
    if n > 3 or (e["arret"] and a.type == "amelioration"):
        e["arret"] = e["arret"] or "3 lots"; ecrire(D, e)
        print(f"FINITION : arrêt ({e['arret']}), plus de lot" + (" d'amélioration ; une réparation reste permise." if n <= 3 else ".")); return 3
    F = D / "rendus" / "finition"; Vp = F / f"v{e['courante']}"
    tp = json.loads((Vp / "tribunal.json").read_text(encoding="utf-8"))
    c, t = controle(D, f"finition-{n}", e["mode"], Vp / "tribunal.json")  # D91 : statut comparé à la version gardée
    L = {"n": n, "declare": a.type, "cite": a.cite or [], "type": a.type, "issue": None, "raisons": []}
    if t is None:
        L.update(issue="annulé", raisons=["panne de controle.py : NON VÉRIFIÉ"]); remettre(D, Vp)
        e["lots"].append(L); ecrire(D, e); print("FINITION : panne, lot annulé."); return 2
    bloq = [x for x in t["constats"] if x["niveau"] == "BLOQUANT"]
    if bloq:
        L.update(issue="annulé", raisons=[f"bloquant : {x['outil']} · {x['regle']}" for x in bloq[:5]])
        shutil.copytree(D / "livrable", F / f"annule-{n}", dirs_exist_ok=True); remettre(D, Vp)
        e["lots"].append(L); ecrire(D, e); print(f"FINITION lot {n} : annulé ({len(bloq)} bloquant(s)), v{e['courante']} remise."); return 1
    tmp = F / f"essai-{n}"; shutil.rmtree(tmp, ignore_errors=True)
    cap = captures(D / "livrable" / "index.html", tmp)
    ec = {str(w): ecart(Vp / f"plein-{w}.png", cap[w]) for w in LARGEURS}
    L["ecart"] = ec
    shutil.rmtree(tmp, ignore_errors=True)
    identique = all(ec[str(w)] <= e["bruit"][str(w)] for w in LARGEURS)
    if a.type == "reparation":
        avant = {x["cle"]: x for x in tp["constats"]}
        apres = {x["cle"] for x in t["constats"]}
        cites = []
        for k in a.cite or []:
            x = avant.get(k)
            if x is None: L["raisons"].append(f"clé absente de v{e['courante']} : {k[:80]}")
            elif x["niveau"] == "QUESTION" or x["outil"] not in MACHINE: L["raisons"].append(f"point pour l'œil, pas un constat : {k[:80]}")
            elif k in apres: L["raisons"].append(f"constat toujours là après le lot : {k[:80]}")
            else: cites.append(x)
        if not a.cite: L["raisons"].append("aucun constat cité")
        z = zones(cites)
        if cites and not L["raisons"]:
            if z:
                r = subprocess.run([PY, str(O / "portee.py"), str(Vp / "livrable" / "index.html"), str(D / "livrable" / "index.html"), "--json", "--ecran"]
                                   + sum((["--zone", x] for x in z), []), capture_output=True, text=True, timeout=300)
                try:
                    p = json.loads(r.stdout)
                    if p.get("BLOQUANT") or p.get("ALERTE"): L["raisons"].append(f"changement hors des zones {', '.join(z)} (portee.py)")
                except Exception:
                    L["raisons"].append("portee.py en panne : zone NON VÉRIFIÉE")
            else:
                L["zone"] = "NON VÉRIFIÉE (constat sans id ni classe)"
        if L["raisons"]:
            L["type"] = "amelioration"
    if L["type"] == "reparation":
        V, _ = garder(D, n, t); e["courante"] = n
        e["versions"].append({"n": n, "type": "réparation", "empreinte": empreinte(V / "livrable")}); L["issue"] = "gardé"
        e["lots"].append(L); ecrire(D, e); print(f"FINITION lot {n} : réparation gardée (v{n})."); return 0
    # amélioration
    if e["arret"]:  # réparation requalifiée après l'arrêt : plus d'amélioration permise
        remettre(D, Vp); L.update(type="amelioration", issue="refusé (arrêt)")
        e["lots"].append(L); ecrire(D, e)
        print(f"FINITION lot {n} : réparation requalifiée ({' ; '.join(L['raisons'])}) et refusée, la finition est arrêtée ; v{e['courante']} remise."); return 1
    if identique:  # garde contre l'amélioration vide (D102) : rien ne dépasse le bruit, la finition s'arrête, la version jugée revient
        remettre(D, Vp); e["arret"] = "captures identiques au bruit près"; L.update(type="amelioration", issue="arrêt")
        e["lots"].append(L); ecrire(D, e)
        print(f"FINITION : arrêt, captures identiques au bruit près ({', '.join(f'{w} px {ec[str(w)]:.4%}' for w in LARGEURS)}) ; v{e['courante']} remise."); return 3
    jf = D / "juge-statut.json"
    statut = json.loads(jf.read_text(encoding="utf-8")).get("statut", "non eprouve") if jf.exists() else "non eprouve"
    palier = (D / "juge.txt").read_text(encoding="utf-8").strip() if (D / "juge.txt").is_file() else ""
    P = F / "propositions" / f"lot-{n}"
    shutil.rmtree(P, ignore_errors=True); shutil.copytree(D / "livrable", P / "livrable")
    (P / "tribunal.json").write_text(json.dumps(t, ensure_ascii=False, indent=1), encoding="utf-8")
    if statut == "recale" or palier == "sans-juge":
        motif = "juge recalé → palier sans juge (design non jugé)" if statut == "recale" else "palier sans juge (design non jugé)"
        remettre(D, Vp); L["issue"] = "proposition"; L["raisons"].append(motif); L["resultat"] = "sans-juge"
        e["lots"].append(L); ecrire(D, e)
        print(f"FINITION lot {n} : amélioration mise en proposition ({motif}), v{e['courante']} remise." +
              (" Réparation requalifiée : " + " ; ".join(L["raisons"][1:]) if a.type == "reparation" else "")); return 1
    bf = D / "brief.md" if (D / "brief.md").exists() else D / "brief.txt"
    brief = bf.read_text(encoding="utf-8").strip().splitlines()[0] if bf.exists() and bf.read_text(encoding="utf-8").strip() else "la demande de la personne"
    Dd = F / f"duel-{n}"
    r = subprocess.run([PY, str(O / "duel.py"), "poser", str(Vp / "livrable" / "index.html"), str(P / "livrable" / "index.html"),
                        "--brief", brief, "--sortie", str(Dd)], capture_output=True, text=True, timeout=900)
    if r.returncode != 0:
        remettre(D, Vp); L.update(issue="proposition", raisons=L["raisons"] + ["duel non posé (panne) : avant gardé"])
        e["lots"].append(L); ecrire(D, e); print("FINITION : duel non posé, avant gardé."); return 2
    L["issue"] = "duel en attente"; e["attente"] = {"lot": n, "duel": str(Dd.relative_to(D)), "proposition": str(P.relative_to(D))}
    e["lots"].append(L); ecrire(D, e)
    print(f"FINITION lot {n} : amélioration, duel posé dans {Dd} (deux agents neufs, deux ordres) ; puis « trancher »."); return 0


def _resoudre(D, p, secours=None):
    P = Path(p)
    if not P.is_absolute():
        return D / P
    if P.exists():
        return P
    return (D / secours) if secours else P


def trancher(D, a):
    e = etat(D)
    if not e or not e["attente"]:
        print("FINITION : aucun duel en attente."); return 2
    sys.path.insert(0, str(O)); import duel
    w = e["attente"]; L = e["lots"][-1]; F = D / "rendus" / "finition"
    duel_dir = _resoudre(D, w["duel"], f"rendus/finition/duel-{w['lot']}")
    prop_dir = _resoudre(D, w["proposition"], f"rendus/finition/propositions/lot-{w['lot']}")
    try:
        _, rep = duel.lire(duel_dir)
    except Exception:
        rep = [None, None]
    jf = D / "juge-statut.json"
    statut = json.loads(jf.read_text(encoding="utf-8")).get("statut", "non eprouve") if jf.exists() else "non eprouve"
    palier = (D / "juge.txt").read_text(encoding="utf-8").strip() if (D / "juge.txt").is_file() else ""
    gagne = len(rep) == 2 and all(r and r.get("meilleure") == "nouvelle" for r in rep)
    t = json.loads((prop_dir / "tribunal.json").read_text(encoding="utf-8"))
    if statut == "recale" or palier == "sans-juge":
        remettre(D, F / f"v{e['courante']}"); L["issue"] = "proposition"; L["raisons"].append("palier sans juge (design non jugé)")
        code = 1
    elif gagne:
        remettre(D, prop_dir); n = L["n"]
        V, _ = garder(D, n, t); e["courante"] = n
        e["versions"].append({"n": n, "type": "amélioration", "empreinte": empreinte(V / "livrable")})
        L["issue"] = "gardé"; L["raisons"].append(f"gagne dans les deux ordres ; {duel.etiquette_gout(statut, palier)}"); code = 0
    else:
        remettre(D, F / f"v{e['courante']}"); L["issue"] = "proposition"
        L["raisons"].append("ne gagne pas dans les deux ordres : l'avant reste" + (" (réponse manquante : NON VÉRIFIÉ)" if any(r is None for r in rep) else ""))
        code = 1
    L["statut_juge"] = statut
    if statut == "recale" or palier == "sans-juge": L["resultat"] = "sans-juge"
    else:
        L["avis_par_ordre"] = [r.get("meilleure") if r else None for r in rep]
        L["resultat"] = duel.resultat_duel(L["avis_par_ordre"])
        if L["resultat"] in ("manquant", "ordre"):
            L["raisons"].append(duel.etiquette_resultat(L["resultat"], statut, palier))
    e["attente"] = None; ecrire(D, e)
    print(f"FINITION lot {L['n']} : {L['issue']}."); return code


def revenir(D, a):
    e = etat(D); V = D / "rendus" / "finition" / a.version
    if not e or not (V / "livrable").is_dir():
        print(f"FINITION : {a.version} introuvable."); return 2
    remettre(D, V); e["courante"] = int(a.version.lstrip("v")); ecrire(D, e)
    print(f"FINITION : {a.version} remise dans livrable/."); return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("dossier"); s = ap.add_subparsers(dest="action", required=True)
    d = s.add_parser("debut"); d.add_argument("--mode", default="studio", choices=["studio", "simple", "retouche"])
    l = s.add_parser("lot"); l.add_argument("--type", required=True, choices=["reparation", "amelioration"]); l.add_argument("--cite", action="append")
    s.add_parser("trancher")
    r = s.add_parser("revenir"); r.add_argument("version")
    a = ap.parse_args(); D = Path(a.dossier).resolve()
    if not (D / "livrable" / "index.html").is_file():
        print("FINITION : livrable/index.html absent"); return 2
    return {"debut": debut, "lot": lot, "trancher": trancher, "revenir": revenir}[a.action](D, a)


if __name__ == "__main__":
    sys.exit(main())
