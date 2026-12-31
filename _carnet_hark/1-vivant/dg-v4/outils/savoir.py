#!/usr/bin/env python3
"""savoir.py — le savoir servi (pièce 10, D88). 0 jeton. Appelé par controle.py ; utilisable seul :
  savoir.py verifier            chaque ligne de declencheurs.tsv : ancre existante, geste sans valeur hors des normes.
  savoir.py bilan DOSSIER…      par route : servie, suivie, efficace, cachée, introuvable, non mesurée ; bras du tirage.

declencheurs.tsv : outil, motif (regex sur la règle), route (fiche#ancre), geste (une relation, jamais une valeur).
Valeurs permises dans un geste : NORMES (WCAG : contraste 4,5:1 et 3:1, cible 24 px, reflow 320 px) et SEUILS_MAISON
(texte 12 px, à écrire « seuil maison »). Tout autre nombre est refusé.

À chaque tour de controle.py :
- chaque constat reçoit sa route et son geste ; sans route : ligne au journal du harnais (rendus/harnais-journal.md),
  rien dans le tribunal de l'agent ;
- tirage (étape 11, variable DG_TIRAGE=identifiant du run) : par règle (outil|règle) et par run, une règle sur deux reçoit
  son geste ; l'autre est montrée sans geste. Le tirage est écrit au journal ;
- l'élément de chaque constat (premier sélecteur de « où ») est mesuré : présent, visible, balise, surface, empreinte ;
- pour chaque constat du tour précédent : suivie = l'élément a changé (ou le constat a disparu) ; disparu →
  efficace si l'élément est toujours là (même sélecteur, visible, même balise, surface ≥ moitié d'avant), cachée si
  présent mais invisible, rétréci ou d'une autre balise, introuvable si le sélecteur ne trouve plus rien (restructuration
  possible : compté à part, jamais comme échec), non mesurée sans sélecteur.
Journal : rendus/savoir-journal.jsonl.
Réécriture proposée (bilan) : servie ≥ 10 et efficace < 1/3 des mesurées (cachée + efficace) ; introuvable et non mesurée
hors du compte.
"""
import hashlib, json, os, re, sys
from pathlib import Path

O = Path(__file__).resolve().parent
FICHES = O.parent / "fiches"
TSV = Path(os.environ.get("DG_DECLENCHEURS", O / "declencheurs.tsv"))
NORMES = [r"4,5\s*:\s*1", r"3\s*:\s*1", r"24\s*px", r"320\s*px"]
SEUILS_MAISON = [r"12\s*px"]
SEL = re.compile(r"\b[a-z0-9]+(?:[.#][\w-]+)+")


def charger():
    r = []
    for l in TSV.read_text(encoding="utf-8").splitlines():
        if not l.strip() or l.startswith("#") or l.startswith("outil\t"):
            continue
        o, m, route, geste = (l.split("\t") + ["", "", "", ""])[:4]
        r.append((o.strip(), re.compile(m.strip(), re.I), route.strip(), geste.strip()))
    return r


def router(c, regles=None):
    for o, m, route, geste in regles or charger():
        if o == c["outil"] and m.search(c["regle"]):
            return route, geste
    return None


def ancres():
    a = set()
    for f in FICHES.glob("*.md"):
        for l in f.read_text(encoding="utf-8").splitlines():
            if l.startswith("## "):
                a.add(f"{f.stem}#{l[3:].strip()}")
    return a


def valeurs_interdites(geste):
    g = geste
    for p in NORMES:
        g = re.sub(p, "", g)
    for p in SEUILS_MAISON:
        if re.search(p, g) and "seuil maison" not in geste:
            return [re.search(p, g).group(0) + " sans « seuil maison »"]
        g = re.sub(p, "", g)
    return re.findall(r"#[0-9a-fA-F]{3,8}\b|\d+(?:[.,]\d+)?\s*(?:px|rem|em|%|ms|s\b)?", g)


def verifier():
    A = ancres(); err = []
    for o, m, route, geste in charger():
        if route not in A:
            err.append(f"ancre absente : {route} ({o}|{m.pattern})")
        v = valeurs_interdites(geste)
        if v:
            err.append(f"valeur dans le geste {o}|{m.pattern} : {', '.join(v)}")
        if not geste:
            err.append(f"geste vide : {o}|{m.pattern}")
    return err


def regle(c):
    return f"{c['outil']}|{c['regle']}"


def servi(c, tirage):
    if not tirage:
        return True
    return int(hashlib.sha256(f"{tirage}|{regle(c)}".encode()).hexdigest(), 16) % 2 == 0


def selecteur(c):
    s = SEL.findall(c.get("ou", ""))
    return s[0] if s else None


def mesurer(page, demandes):
    """demandes : {(selecteur, largeur)} → {clé: {present, visible, tag, aire, h}}."""
    if not demandes:
        return {}
    from playwright.sync_api import sync_playwright
    out = {}
    JS = """(s) => { const e = document.querySelector(s); if (!e) return {present: false};
      const r = e.getBoundingClientRect(), st = getComputedStyle(e);
      const vis = r.width > 0 && r.height > 0 && st.visibility !== 'hidden' && st.display !== 'none' && +st.opacity > 0.05;
      return {present: true, visible: vis, tag: e.tagName.toLowerCase(), aire: Math.round(r.width * r.height), h: e.outerHTML.length + ':' + e.outerHTML.slice(0, 400)}; }"""
    with sync_playwright() as p:
        b = p.chromium.launch()
        for w in sorted({w for _, w in demandes}):
            pg = b.new_page(viewport={"width": w, "height": 900})
            pg.goto(Path(page).resolve().as_uri(), wait_until="load")
            for s, ww in demandes:
                if ww != w:
                    continue
                try:
                    m = pg.evaluate(JS, s)
                except Exception:
                    m = {"present": False}
                if m.get("h"):
                    m["h"] = hashlib.sha256(m["h"].encode()).hexdigest()[:12]
                out[f"{s}@{w}"] = m
            pg.close()
        b.close()
    return out


def servir(D, t, avant):
    """Ajoute route et geste aux constats de t, mesure les éléments, juge le tour précédent, écrit les journaux."""
    import os
    D = Path(D); R = D / "rendus"; tirage = os.environ.get("DG_TIRAGE", "")
    regles = charger(); J = []; sans = []
    dem = set()
    for c in t["constats"]:
        s = selecteur(c); w = (c["largeur"] or [390])[0]
        if s: c["element_cle"] = f"{s}@{w}"; dem.add((s, w))
    for c in avant:
        if c.get("element_cle"):
            s, w = c["element_cle"].rsplit("@", 1); dem.add((s, int(w)))
    try:
        mes = mesurer(D / "livrable" / "index.html", dem)
    except Exception as e:
        mes = {}; J.append({"evenement": "mesure en panne", "detail": str(e)[:200]})
    for c in t["constats"]:
        if c["niveau"] == "NON VÉRIFIÉ" and c["regle"] == "panne":
            continue
        r = router(c, regles)
        c["servi"] = servi(c, tirage)
        if r is None:
            sans.append(regle(c)); continue
        c["route"] = r[0]
        if c["servi"]:
            c["geste"] = r[1]
        if c.get("element_cle"):
            c["element"] = mes.get(c["element_cle"])
    cles = {c["cle"] for c in t["constats"]}
    for c in avant:
        if c["niveau"] not in ("BLOQUANT", "ALERTE") or not c.get("route"):
            continue
        disparu = c["cle"] not in cles
        e0, e1 = c.get("element"), mes.get(c.get("element_cle", ""), None)
        if not c.get("element_cle"):
            issue = "non mesurée" if disparu else "toujours là"
            suivie = disparu
        else:
            suivie = disparu or bool(e0 and e1 and e0.get("h") != e1.get("h"))
            if not disparu:
                issue = "toujours là"
            elif not e1 or not e1.get("present"):
                issue = "introuvable"
            elif e1.get("visible") and e0 and e1.get("tag") == e0.get("tag") and e1.get("aire", 0) >= 0.5 * e0.get("aire", 0):
                issue = "efficace"
            else:
                issue = "cachée"
        J.append({"regle": regle(c), "route": c["route"], "servi": c.get("servi", True), "tirage": tirage or None,
                  "etape": t["etape"], "tour": t["tour"], "suivie": suivie, "issue": issue, "cle": c["cle"]})
    for c in t["constats"]:
        if c.get("route"):
            J.append({"regle": regle(c), "route": c["route"], "servi": c["servi"], "tirage": tirage or None, "cle": c["cle"],
                      "etape": t["etape"], "tour": t["tour"], "evenement": "servie" if c["servi"] else "montrée sans geste"})
    R.mkdir(exist_ok=True)
    with open(R / "savoir-journal.jsonl", "a", encoding="utf-8") as f:
        for j in J:
            f.write(json.dumps(j, ensure_ascii=False) + "\n")
    if sans:
        with open(R / "harnais-journal.md", "a", encoding="utf-8") as f:
            for s in sorted(set(sans)):
                f.write(f"- {t['date']} · étape {t['etape']} tour {t['tour']} · constat sans route : {s}\n")


def bilan(dossiers):
    stats = {}
    bras = {True: {"efficace": 0, "mesurees": 0}, False: {"efficace": 0, "mesurees": 0}}
    vus = set()  # D94 : un constat servi compte une fois par dossier, pas une fois par tour où il reste à l'écran
    for d in dossiers:
        for f in Path(d).rglob("savoir-journal.jsonl"):
            for i, l in enumerate(f.read_text(encoding="utf-8").splitlines()):
                j = json.loads(l)
                if "route" not in j:
                    continue
                if j.get("evenement") == "servie":
                    k = (str(f), j.get("cle") or i)
                    if k in vus:
                        continue
                    vus.add(k)
                s = stats.setdefault(j["route"], {"servie": 0, "suivie": 0, "efficace": 0, "cachée": 0, "introuvable": 0, "non mesurée": 0})
                if j.get("evenement") == "servie":
                    s["servie"] += 1
                if "issue" in j:
                    s["suivie"] += j["suivie"]
                    if j["issue"] in s:
                        s[j["issue"]] += 1
                    if j["issue"] in ("efficace", "cachée", "toujours là") and j.get("tirage"):
                        bras[j["servi"]]["mesurees"] += 1; bras[j["servi"]]["efficace"] += j["issue"] == "efficace"
    out = {"routes": stats, "a_reecrire": [], "tirage": bras}
    for r, s in stats.items():
        m = s["efficace"] + s["cachée"]
        if s["servie"] >= 10 and m and s["efficace"] < m / 3:
            out["a_reecrire"].append(r)
    return out


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "verifier":
        e = verifier(); print("\n".join(e) or "declencheurs.tsv : conforme"); sys.exit(1 if e else 0)
    if len(sys.argv) > 2 and sys.argv[1] == "bilan":
        print(json.dumps(bilan(sys.argv[2:]), ensure_ascii=False, indent=1)); sys.exit(0)
    print(__doc__); sys.exit(2)
