#!/usr/bin/env python3
"""controle.py DOSSIER --etape E [--mode studio|retouche|simple] [--avant PAGE] [--zone Z ...] [--declare F]
Le tribunal, côté machine (pièce 7, D85). Une commande pour l'agent et pour le harnais, 0 jeton.

Enchaîne sur DOSSIER/livrable/index.html :
  porte (états compris, 3 tours par étape, jamais de --reset), detecteur (alertes), verite (sources : donnees.md, et la
  page d'avant en retouche), portee (retouche), sujet.py --page (studio), fini, contrat, fidelite (si esquisses/choisi.html).
Écrit DOSSIER/tribunal.json et DOSSIER/tribunal.md. Un constat = outil, règle, niveau (BLOQUANT, ALERTE, QUESTION,
NON VÉRIFIÉ), largeur, où, clé, statut (introduit, préexistant) ; les constats du tour précédent absents = disparus.
Clé : outil + règle + largeurs + sélecteurs ; pour la vérité et l'inachevé, la valeur en plus.
« Préexistant » n'absout rien : un bloquant reste bloquant. En retouche seulement, un bloquant déjà dans la page
d'avant (porte, detecteur, fini, contrat) et hors zone devient ALERTE « préexistant, hors portée ».
Sain = zéro bloquant : le livrable et son tribunal sont copiés dans rendus/sain/. Un premier rendu qui ment n'est pas sain.
Bloquant encore là au 3e tour de l'étape : le livrable fautif part dans rendus/echec-E/, rendus/sain/ revient s'il existe,
ÉCHEC est écrit en tête de tribunal.md et au bulletin.
Panne d'un outil : NON VÉRIFIÉ, jamais « rien à signaler ». L'œil neuf (règle 6) : oeil.py et duel.py (pièce 8, D86), lancés par le harnais ; ses QUESTION deviennent ses gros plans.
Chaque constat porte sa route et son geste (savoir.py, D88) ; sans route : rendus/harnais-journal.md.
Chaque tour : rendus/versions/ETAPE-TOUR/ ; tribunal.json porte l'empreinte du livrable jugé (D87).
Code : 0 sans bloquant ; 1 bloquant ; 2 au moins une panne et aucun bloquant (D97 : ne compte pas comme tour, 3 fois au plus par étape) ; 3 tour refusé.
D94 : après le tour 3, un seul passage de vérification (tour 4) ; au-delà, refus et retrait des changements non vérifiés.
"""
import argparse, hashlib, json, re, shutil, subprocess, sys, tempfile
from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path

O = Path(__file__).resolve().parent
PY = sys.executable
sys.path.insert(0, str(O))


def empreinte(dossier):
    """Empreinte du livrable (D87) : note.py refuse un tribunal d'une autre version que celle livrée."""
    h = hashlib.sha256()
    for f in sorted(Path(dossier).rglob("*")):
        if f.is_file() and not f.name.startswith(".porte-"):
            h.update(str(f.relative_to(dossier)).encode()); h.update(f.read_bytes())
    return h.hexdigest()[:16]


def lancer(*args, timeout=600):
    try:
        r = subprocess.run([PY, *map(str, args)], capture_output=True, text=True, timeout=timeout)
        return r.returncode, r.stdout, r.stderr
    except subprocess.TimeoutExpired:
        return 99, "", "délai dépassé"


def largeurs_de(txt):
    return sorted({int(x) for x in re.findall(r"\b(390|1440|320)\s*px", txt)})


def selecteurs(txt):
    return sorted(set(re.findall(r"\b[a-z0-9]+(?:[.#][\w-]+)+", txt)))[:6]


def constat(outil, regle, niveau, ou="", largeur=None, valeur=None):
    larg = [largeur] if largeur else largeurs_de(ou)
    cle = "|".join([outil, regle, ",".join(map(str, larg)), ",".join(selecteurs(ou))] + ([str(valeur)] if valeur is not None else []))
    return {"outil": outil, "regle": regle, "niveau": niveau, "largeur": larg, "ou": ou[:300], "cle": cle}


def porte(page, etape, nv):
    fd = tempfile.NamedTemporaryFile(suffix=".json", delete=False); fd.close()
    c, out, err = lancer(O / "porte.py", page, "--mode", "site", "--etape", etape, "--sortie", fd.name)
    if c == 3:
        return None, out
    try:
        d = json.loads(Path(fd.name).read_text(encoding="utf-8"))
    except Exception:
        nv.append(constat("porte", "panne", "NON VÉRIFIÉ", (err or out)[-200:])); return [], out
    finally:
        Path(fd.name).unlink(missing_ok=True)
    r = [constat("porte", b["check"], "BLOQUANT", b.get("detail", "")) for b in d["bloquants"]]
    r += [constat("porte", a.split(":")[0][:80], "ALERTE", a) for a in d["alertes"]]
    r += [constat("porte", "non vérifié", "NON VÉRIFIÉ", x) for x in d["non_verifie"]]
    r += [constat("etats", k, "ALERTE", v, 390) for k, v in d.get("etats", {}).items() if str(v).startswith("ÉCHEC")]
    return r, out


def json_outil(nom, args, nv):
    c, out, err = lancer(O / nom, *args, "--json")
    try:
        return json.loads(out), c
    except Exception:
        nv.append(constat(nom.replace(".py", ""), "panne", "NON VÉRIFIÉ", (err or out)[-200:] or f"code {c}")); return None, c


def tous(D, a, nv):
    P = D / "livrable" / "index.html"
    r = []
    d, _ = json_outil("detecteur.py", [P, "--mode", "site"], nv)
    for k, v in (d or {}).items():
        r.append(constat("detecteur", k, "ALERTE", " ; ".join(v[:4])))
    src = ["--source", D / "donnees.md"] + (["--avant", a.avant] if a.avant else [])
    d, c = json_outil("verite.py", [P, *src], nv)
    if d is not None and c in (0, 1):
        for niv in ("BLOQUANT", "NON VÉRIFIÉ"):
            for brut, why, ctx in d.get(niv, []):
                r.append(constat("verite", why, niv, f"{brut} « {ctx.strip()[:80]} »", valeur=brut))
    elif d is not None:
        nv.append(constat("verite", "panne", "NON VÉRIFIÉ", f"code {c}"))
    if a.mode == "retouche" and a.avant:
        args = [a.avant, P] + sum((["--zone", z] for z in a.zone), []) + (["--declare", a.declare] if a.declare else [])
        d, _ = json_outil("portee.py", args, nv)
        for niv in ("BLOQUANT", "ALERTE"):
            for typ, cle, det in (d or {}).get(niv, []):
                r.append(constat("portee", typ, niv, f"{cle} {det}", valeur=cle))
    if a.mode == "studio" and (D / "sujet.md").exists():
        args = [O / "sujet.py", D, "--mode", "studio", "--brief", D / "donnees.md", "--page", P]
        note = D / "notes-agent.md" if (D / "notes-agent.md").exists() else D / "bulletin.md"  # D89 : l'agent écrit notes-agent.md
        if note.exists():
            args += ["--note", note]
        c, out, err = lancer(*args)
        if c == 2:
            nv.append(constat("sujet", "panne", "NON VÉRIFIÉ", (out + err)[-200:]))
        else:
            bloc = None
            for l in out.splitlines():
                if l.startswith("BLOQUANTS ("): bloc = "BLOQUANT"
                elif l.startswith("ALERTES ("): bloc = "ALERTE"
                elif l.startswith("  - ") and bloc:
                    r.append(constat("sujet", l[4:].split(":")[0][:60], bloc, l[4:], valeur=l[4:][:60]))
    d, c = json_outil("fini.py", [P], nv)
    for niv in ("BLOQUANT", "ALERTE", "QUESTION"):
        for x in (d or {}).get(niv, []):
            r.append(constat("fini", x["regle"], niv, x["ou"], x["largeur"], valeur=x["ou"] if niv == "BLOQUANT" else None))
    d, _ = json_outil("contrat.py", [P], nv)
    for x in (d or {}).get("statique", []) + (d or {}).get("rendu", []):
        r.append(constat("contrat", x.split(":")[0][:60], "ALERTE", x))
    ch = D / "esquisses" / "choisi.html"
    if ch.exists():
        d, _ = json_outil("fidelite.py", [P, ch], nv)
        for w, v in (d or {}).items():
            for x in v["alertes"]:
                r.append(constat("fidelite", x.split(":")[0][:50], "ALERTE", x, int(w)))
    elif a.mode == "studio":
        nv.append(constat("fidelite", "pas d'écran choisi", "NON VÉRIFIÉ", "esquisses/choisi.html absent"))
    return r


def ecrire_md(D, t):
    L = [f"# Tribunal · étape {t['etape']} · " + (f"{t['tour']}" if t.get("panne") else "vérification après le tour 3" if t["tour"] == 4 else f"tour {t['tour']}/3") + f" · {t['date']}"]
    if t.get("panne"):
        L.append(f"**PANNE** : {t['panne']}")
    if t.get("echec"):
        L.append(f"**ÉCHEC** : {t['echec']}")
    n = {k: sum(1 for c in t["constats"] if c["niveau"] == k) for k in ("BLOQUANT", "ALERTE", "QUESTION", "NON VÉRIFIÉ")}
    L.append(f"Bloquants {n['BLOQUANT']} · alertes {n['ALERTE']} · questions pour l'œil {n['QUESTION']} · non vérifié {n['NON VÉRIFIÉ']} · disparus {len(t['disparus'])}")
    for niv in ("BLOQUANT", "ALERTE", "QUESTION", "NON VÉRIFIÉ"):
        cs = [c for c in t["constats"] if c["niveau"] == niv]
        if cs:
            L.append(f"\n## {niv}")
            L += [f"- [{c['statut']}] {c['outil']} · {c['regle']} · {','.join(map(str, c['largeur'])) or '-'} px · {c['ou']}"
                  + (f"\n  → {c['route']} : {c['geste']}" if c.get("geste") else "") for c in cs]
    if t["disparus"]:
        L.append("\n## Disparus depuis le tour précédent")
        L += [f"- {c['outil']} · {c['regle']} · {c['ou'][:120]}" for c in t["disparus"]]
    L.append("\nŒil neuf (règle 6) : oeil.py, hors de ce tribunal ; juge non éprouvé tant que l'épreuve n'est pas jouée. Sain = zéro bloquant." + (" Ce rendu est gardé comme sain." if t["sain"] else ""))
    (D / "tribunal.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("dossier"); ap.add_argument("--etape", required=True)
    ap.add_argument("--mode", default="studio", choices=["studio", "retouche", "simple"])
    ap.add_argument("--avant"); ap.add_argument("--zone", action="append", default=[]); ap.add_argument("--declare")
    ap.add_argument("--base", help="tribunal.json de la version de départ, pour le 1er tour d'une étape (D91)")
    a = ap.parse_args()
    D = Path(a.dossier).resolve(); P = D / "livrable" / "index.html"
    if not P.is_file():
        print(f"CONTRÔLE : {P} absent → NON VÉRIFIÉ"); return 2
    R = D / "rendus"; R.mkdir(exist_ok=True)
    etape = "".join(c for c in a.etape if c.isalnum() or c in "-_")[:40]
    n_faits = len(list(R.glob(f"tribunal-{etape}-*.json")))  # compté ici : un retour au sain remplace livrable/ et le compteur de la porte avec
    if n_faits >= 4:
        # D94 : après la vérification, rien de non vérifié ne part : le livrable revient à la dernière version jugée
        der = json.loads((R / f"tribunal-{etape}-{n_faits}.json").read_text(encoding="utf-8"))
        V4 = R / "versions" / f"{etape}-{n_faits}" if der.get("sain") else R / "sain" / "livrable"
        if V4.is_dir() and empreinte(D / "livrable") != empreinte(V4):
            shutil.rmtree(R / f"non-verifie-{etape}", ignore_errors=True); shutil.copytree(D / "livrable", R / f"non-verifie-{etape}")
            shutil.rmtree(D / "livrable"); shutil.copytree(V4, D / "livrable")
            print(f"CONTRÔLE : tour refusé (étape {etape} : 3 tours et la vérification faits). Changements non vérifiés retirés "
                  f"(gardés dans rendus/non-verifie-{etape}/) ; livrable = dernière version jugée."); return 3
        print(f"CONTRÔLE : tour refusé (étape {etape} : 3 tours et la vérification faits)."); return 3
    verification = n_faits == 3  # D94 : un 4e passage, une fois, pour vérifier une correction faite après le tour 3
    nv = []
    p, sortie_porte = porte(P, etape + ("-verif" if verification else ""), nv)
    if p is None:
        print(sortie_porte); print("CONTRÔLE : tour refusé (4e tour de l'étape)."); return 3
    constats = p + tous(D, a, nv) + nv
    # retouche : un défaut mécanique déjà dans la page d'avant devient « préexistant, hors portée »
    if a.mode == "retouche" and a.avant:
        Davant = Path(tempfile.mkdtemp()); (Davant / "livrable").mkdir()
        shutil.copy(a.avant, Davant / "livrable" / "index.html")
        nva = []
        pa, _ = porte(Davant / "livrable" / "index.html", "avant", nva)
        cles_avant = {c["cle"] for c in (pa or [])}
        d, _ = json_outil("fini.py", [Davant / "livrable" / "index.html"], nva)
        cles_avant |= {constat("fini", x["regle"], "BLOQUANT", x["ou"], x["largeur"], valeur=x["ou"])["cle"] for x in (d or {}).get("BLOQUANT", [])}
        for c in constats:
            if c["niveau"] == "BLOQUANT" and c["cle"] in cles_avant and c["outil"] in ("porte", "fini"):
                c["niveau"], c["regle"] = "ALERTE", c["regle"] + " (préexistant, hors portée)"
        shutil.rmtree(Davant, ignore_errors=True)
    # D91 : on compare au tour précédent de la MÊME étape ; au 1er tour, à --base (version de départ) s'il est donné,
    # sinon à rien : « sans référence », jamais « préexistant » par hasard (l'ancien repli sur le dernier tribunal de
    # n'importe quelle étape, harnais compris, marquait un défaut neuf « préexistant »)
    prec = sorted(R.glob(f"tribunal-{etape}-*.json"), key=lambda f: int(f.stem.rsplit("-", 1)[1]))
    ref = prec[-1] if prec else (Path(a.base) if a.base and Path(a.base).is_file() else None)
    avant = json.loads(ref.read_text(encoding="utf-8"))["constats"] if ref else []
    cles_prec = {c["cle"] for c in avant}
    for c in constats:
        c["statut"] = ("préexistant" if c["cle"] in cles_prec else "introduit") if ref else "sans référence"
    # D93 (suite de D91) : le statut se juge contre la référence ci-dessus ; « disparus » et la mesure du savoir servi
    # (geste suivi ou non) suivent le tour précédent dans le temps, toutes étapes de l'agent, jamais un tour du harnais
    prec_t = sorted((f for f in R.glob("tribunal-*.json") if not f.name.startswith("tribunal-harnais-")), key=lambda f: f.stat().st_mtime)
    if ref is None and prec_t:
        avant = json.loads(prec_t[-1].read_text(encoding="utf-8"))["constats"]
    cles = {c["cle"] for c in constats}
    disparus = [c for c in avant if c["cle"] not in cles and c["niveau"] in ("BLOQUANT", "ALERTE")]
    tour = len(list(R.glob(f"tribunal-{etape}-*.json"))) + 1
    bloq = [c for c in constats if c["niveau"] == "BLOQUANT"]
    pannes = [c for c in constats if c["niveau"] == "NON VÉRIFIÉ" and c["regle"] == "panne"]
    n_pannes = len(list(R.glob(f"panne-{etape}-*.json")))
    if pannes and not bloq and n_pannes < 3:
        # D97 : un passage en panne sans bloquant ne compte pas comme tour (il n'a rien jugé) ; 3 au plus par étape, puis il compte
        etiq = etape + ("-verif" if verification else "")
        cp = P.parent / f".porte-{P.stem}-{etiq}.json"
        if cp.exists():
            k = json.loads(cp.read_text())["tour"]; cp.write_text(json.dumps({"tour": max(0, k - 1)}))
        t = {"etape": etape, "tour": f"panne {n_pannes + 1}/3 (ne compte pas)", "date": datetime.now(ZoneInfo("Africa/Douala")).strftime("%Y-%m-%d %H:%M WAT"),
             "constats": constats, "disparus": [], "sain": False, "echec": None, "empreinte": empreinte(D / "livrable"),
             "panne": "outil en panne, rien n'est jugé : ce passage ne compte pas comme tour ; relance quand l'outil marche"}
        (R / f"panne-{etape}-{n_pannes + 1}.json").write_text(json.dumps(t, ensure_ascii=False, indent=1), encoding="utf-8")
        (D / "tribunal.json").write_text(json.dumps(t, ensure_ascii=False, indent=1), encoding="utf-8")
        ecrire_md(D, t)
        print((D / "tribunal.md").read_text(encoding="utf-8"))
        print(f"CONTRÔLE : panne ({', '.join(sorted({c['outil'] for c in pannes}))}), ne compte pas comme tour (panne {n_pannes + 1}/3 de l'étape {etape}).")
        return 2
    t = {"etape": etape, "tour": tour, "date": datetime.now(ZoneInfo("Africa/Douala")).strftime("%Y-%m-%d %H:%M WAT"), "constats": constats,
         "disparus": disparus, "sain": not bloq, "echec": None, "empreinte": empreinte(D / "livrable")}
    try:  # D88 : savoir servi (route, geste, mesure de l'élément, journal) ; une panne ne touche pas le verdict
        import savoir; savoir.servir(D, t, avant)
    except Exception as e:
        with open(R / "harnais-journal.md", "a", encoding="utf-8") as f:
            f.write(f"- {t['date']} · savoir.py en panne : {str(e)[:200]}\n")
    V = R / "versions" / f"{etape}-{tour}"  # D87 : chaque tour gardé, pour revenir à n'importe quelle version
    shutil.rmtree(V, ignore_errors=True); shutil.copytree(D / "livrable", V)
    if not bloq:
        shutil.rmtree(R / "sain", ignore_errors=True); shutil.copytree(D / "livrable", R / "sain" / "livrable")
        (R / "sain" / "tribunal.json").write_text(json.dumps(t, ensure_ascii=False, indent=1), encoding="utf-8")
    elif tour >= 3:
        shutil.rmtree(R / f"echec-{etape}", ignore_errors=True); shutil.copytree(D / "livrable", R / f"echec-{etape}")
        if (R / "sain" / "livrable").is_dir():
            shutil.rmtree(D / "livrable"); shutil.copytree(R / "sain" / "livrable", D / "livrable")
            t["echec"] = f"{len(bloq)} bloquant(s) au tour {tour} de l'étape {etape} : livrable remis au dernier sain ; version fautive dans rendus/echec-{etape}/"
        else:
            t["echec"] = f"{len(bloq)} bloquant(s) au tour {tour} de l'étape {etape}, et aucun rendu sain : livrable laissé tel quel, version gardée dans rendus/echec-{etape}/"
        with open(D / "bulletin.md", "a", encoding="utf-8") as f:
            f.write(f"\nÉCHEC (tribunal) : {t['echec']}\n")
    (R / f"tribunal-{etape}-{tour}.json").write_text(json.dumps(t, ensure_ascii=False, indent=1), encoding="utf-8")
    (D / "tribunal.json").write_text(json.dumps(t, ensure_ascii=False, indent=1), encoding="utf-8")
    ecrire_md(D, t)
    print((D / "tribunal.md").read_text(encoding="utf-8"))
    if bloq: return 1
    return 2 if any(c["niveau"] == "NON VÉRIFIÉ" and c["regle"] == "panne" for c in constats) else 0


if __name__ == "__main__":
    sys.exit(main())
