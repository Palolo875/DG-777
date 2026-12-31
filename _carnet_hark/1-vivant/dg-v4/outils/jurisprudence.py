#!/usr/bin/env python3
"""Format d'un exemple : FORMAT-EXEMPLE.md (D95).
jurisprudence.py — les cas, entre les tâches (pièce 10, D88). 0 jeton.

  jurisprudence.py ajouter --quoi "…" --qui Junior|oeil|machine --categorie juste|metier|contexte|gout
                           [--page PAGE.html] [--brief NOM] [--personne NOM] [--destin controle|exemple|rien]
      Inscrit un cas (date, empreinte de la page, catégorie, destin, statut). Goût : destin « rien », jamais promu.
      Destin contrôle : 5 en essai au plus.
  jurisprudence.py essayer ID --commande "python3 detecteur.py {page} --json" --attendu MOTIF --cas PAGE.html
                           [--corpus corpus-propre.txt]
      Rejoue le contrôle candidat : il doit trouver MOTIF sur la page du cas et rien sur le corpus propre.
      Corpus < 20 pages : reste en essai (0 faux positif sur 20 laisse jusqu'à ~14 % de faux positifs réels).
      ≥ 20 et 0 faux positif et cas attrapé : ALERTE permise. ≥ 40 : BLOQUANT proposable à Junior (jamais d'office).
  jurisprudence.py promouvoir-exemple  Métier, contexte : exemple servi quand 3 cas, 2 briefs, 2 personnes partagent
                           le même « quoi » (--cle) ; sinon refusé.
  jurisprudence.py liste
Fichiers : 1-vivant/jurisprudence.json (machine) et 1-vivant/jurisprudence.md (lecture), réécrits ensemble.
Codes : 0 fait ; 1 refusé ; 2 panne.
"""
import argparse, json, re, subprocess, sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

O = Path(__file__).resolve().parent
V = O.parent.parent  # 1-vivant
CORPUS = O / "corpus-propre.txt"
sys.path.insert(0, str(O))


def fichier(a):
    return Path(a.registre) if getattr(a, "registre", None) else V / "jurisprudence.json"


def lire(a):
    f = fichier(a)
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {"cas": []}


def ecrire(a, j):
    f = fichier(a); f.write_text(json.dumps(j, ensure_ascii=False, indent=1), encoding="utf-8")
    L = ["# Jurisprudence de DG (généré par jurisprudence.py, ne pas éditer à la main)", "",
         "Entrée : juste → contrôle en essai dès un cas reproductible ; ALERTE avec cas attrapé et 0 faux positif sur ≥ 20 pages propres ;",
         "BLOQUANT seulement par décision de Junior (proposable à ≥ 40). Métier, contexte : 3 cas, 2 briefs, 2 personnes → exemple servi.",
         "Goût : jamais promu. 5 contrôles en essai au plus. Sortie : alerte sur une page propre → retour en essai ; route inefficace → bilan de savoir.py.", ""]
    for c in j["cas"]:
        L.append(f"## {c['id']} · {c['date']} · {c['categorie']} · {c['statut']}")
        L.append(f"- Quoi : {c['quoi']}")
        L.append(f"- Vu par : {c['qui']} · page : {c.get('empreinte') or '—'} · brief : {c.get('brief') or '—'} · personne : {c.get('personne') or '—'}")
        L.append(f"- Destin : {c['destin']}")
        for e in c.get("essais", []):
            L.append(f"- Essai {e['date']} : cas {'attrapé' if e['attrape'] else 'manqué'}, {e['faux_positifs']}/{e['corpus']} faux positifs → {e['verdict']}")
        L.append("")
    f.with_suffix(".md").write_text("\n".join(L), encoding="utf-8")


def maintenant():
    return datetime.now(ZoneInfo("Africa/Douala")).strftime("%Y-%m-%d %H:%M WAT")


def ajouter(a):
    j = lire(a)
    destin = "rien" if a.categorie == "gout" else (a.destin or ("controle" if a.categorie == "juste" else "exemple"))
    if destin == "controle" and not a.statut and sum(1 for c in j["cas"] if c["statut"] == "essai") >= 5:
        print("REFUSÉ : 5 contrôles déjà en essai ; en clore un d'abord."); return 1
    emp = None
    if a.page:
        from controle import empreinte
        p = Path(a.page); emp = empreinte(p.parent) if p.name == "index.html" else __import__("hashlib").sha256(p.read_bytes()).hexdigest()[:16]
    n = f"J{len(j['cas']) + 1:03d}"
    j["cas"].append({"id": n, "date": maintenant(), "quoi": a.quoi, "qui": a.qui, "categorie": a.categorie, "empreinte": emp,
                     "page": a.page, "brief": a.brief, "personne": a.personne, "destin": destin,
                     "statut": a.statut or "essai" if destin == "controle" else ("en attente" if destin == "exemple" else "noté"), "essais": []})
    ecrire(a, j); print(f"{n} inscrit ({a.categorie}, destin {destin})."); return 0


def trouve(commande, page, motif):
    r = subprocess.run(commande.replace("{page}", str(page)), shell=True, capture_output=True, text=True, timeout=600)
    return bool(re.search(motif, r.stdout + r.stderr, re.I)), r.returncode


def essayer(a):
    j = lire(a); c = next((x for x in j["cas"] if x["id"] == a.id), None)
    if c is None:
        print(f"{a.id} inconnu"); return 2
    corpus = [l.strip() for l in Path(a.corpus or CORPUS).read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    corpus = [str((Path(a.corpus or CORPUS).parent / p).resolve()) if not Path(p).is_absolute() else p for p in corpus]
    att, _ = trouve(a.commande, a.cas, a.attendu)
    fp = [p for p in corpus if trouve(a.commande, p, a.attendu)[0]]
    n = len(corpus)
    if not att:
        v = "reste en essai : le cas n'est pas attrapé"
    elif fp:
        v = f"reste en essai : {len(fp)} faux positif(s) sur le corpus propre"
    elif n < 20:
        v = f"reste en essai : corpus trop petit ({n} < 20)"
    elif n < 40:
        v = "ALERTE permise"
    else:
        v = "ALERTE permise ; BLOQUANT proposable à Junior"
    c["essais"].append({"date": maintenant(), "attrape": att, "faux_positifs": len(fp), "corpus": n, "verdict": v, "fp": fp[:10]})
    if v.startswith("ALERTE"):
        c["statut"] = "alerte"
    elif c["statut"] == "alerte":
        c["statut"] = "essai"
    ecrire(a, j); print(f"{a.id} : {v}."); return 0 if v.startswith("ALERTE") else 1


def promouvoir(a):
    j = lire(a)
    cs = [c for c in j["cas"] if c["categorie"] in ("metier", "contexte") and a.cle.lower() in c["quoi"].lower()]
    b, p = {c.get("brief") for c in cs} - {None}, {c.get("personne") for c in cs} - {None}
    if len(cs) >= 3 and len(b) >= 2 and len(p) >= 2:
        for c in cs: c["statut"] = "exemple servi"
        ecrire(a, j); print(f"Exemple promu : {len(cs)} cas, {len(b)} briefs, {len(p)} personnes."); return 0
    print(f"REFUSÉ : {len(cs)} cas, {len(b)} brief(s), {len(p)} personne(s) ; il faut 3, 2 et 2."); return 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0]); ap.add_argument("--registre")
    s = ap.add_subparsers(dest="action", required=True)
    x = s.add_parser("ajouter"); x.add_argument("--quoi", required=True); x.add_argument("--qui", required=True)
    x.add_argument("--categorie", required=True, choices=["juste", "metier", "contexte", "gout"])
    x.add_argument("--page"); x.add_argument("--brief"); x.add_argument("--personne"); x.add_argument("--destin", choices=["controle", "exemple", "rien"]); x.add_argument("--statut", help="statut déjà acquis (ex. « en place : fini.py, D85 »)")
    e = s.add_parser("essayer"); e.add_argument("id"); e.add_argument("--commande", required=True); e.add_argument("--attendu", required=True)
    e.add_argument("--cas", required=True); e.add_argument("--corpus")
    p = s.add_parser("promouvoir-exemple"); p.add_argument("--cle", required=True)
    s.add_parser("liste")
    a = ap.parse_args()
    if a.action == "liste":
        for c in lire(a)["cas"]: print(c["id"], c["categorie"], c["statut"], c["quoi"][:80])
        return 0
    return {"ajouter": ajouter, "essayer": essayer, "promouvoir-exemple": promouvoir}[a.action](a)


if __name__ == "__main__":
    sys.exit(main())
