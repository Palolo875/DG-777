#!/usr/bin/env python3
"""sujet.py — contrôle du sujet et du contrat, avant le build (pièce 3, D78). 0 jeton.
Usage : sujet.py DOSSIER --mode simple|studio|retouche [--brief BRIEF.md] [--page PAGE.html]
  --page (D79) : après le build, chaque pièce « forte » de matiere/ doit être dans la page
    (src, srcset, url(), poster) ou porter « inutilisée : raison ». Sinon BLOQUANT.
  --brief : un fait [fourni] dont un nombre ou un nom propre manque au brief BLOQUE (forme, pas sens).
  simple/studio : lit DOSSIER/sujet.md ; retouche : lit DOSSIER/retouche.md.
  --brief : contrôle de réalité (jour de la semaine ↔ date) sur le brief et sujet.md.
Codes : 0 = rien de bloquant · 1 = BLOQUANT · 2 = panne (fichier absent ou illisible).
Les ALERTES ne bloquent jamais. Ne prouve rien du design : seulement que le travail amont est écrit.
"""
import argparse, datetime, re, sys, unicodedata
from pathlib import Path

TAGS = ("fourni", "sourcé", "modèle", "supposé")
JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
        "septembre", "octobre", "novembre", "décembre"]
GABARIT = re.compile(r"…|\[fait\]|\[dispositif\]")


def norm(s):
    return unicodedata.normalize("NFC", s)


def sans_commentaires(t):
    return re.sub(r"<!--.*?-->", "", t, flags=re.S)


def sections(t):
    out, cur = {}, None
    for l in t.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", l)
        if m:
            cur = m.group(1).strip().lower(); out[cur] = []
        elif cur is not None and l.strip().startswith("- "):
            out[cur].append(l.strip()[2:].strip())
    return out


def remplies(lignes):
    return [l for l in lignes if l and not GABARIT.search(l)]


def plat(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def absents_du_brief(fait, brief):
    """Nombres et noms propres du fait introuvables dans le brief (forme seule, pas le sens)."""
    b = re.sub(r"(?<=\d)[\s\u00a0\u202f.](?=\d)", "", brief)
    bp = plat(b)
    manque = []
    for n in re.findall(r"\d[\d\s\u00a0\u202f.]*\d|\d", fait):
        k = re.sub(r"[\s\u00a0\u202f.]", "", n)
        if not re.search(r"(?<!\d)" + re.escape(k) + r"(?!\d)", b):
            manque.append(n.strip())
    mots = re.findall(r"[A-ZÀ-Ý][\w'’&-]{2,}", fait.strip())
    premier = re.match(r"\s*([\w'’&-]+)", fait)
    for m in mots:
        if premier and m == premier.group(1):
            continue
        if plat(m) not in bp:
            manque.append(m)
    return manque


def controle_matiere(D, S, page):
    bloq, alert = [], []
    md = D / "matiere"
    fichiers = sorted(p.name for p in md.iterdir() if p.is_file()) if md.is_dir() else []
    lignes = remplies(S.get("matière", []))
    if fichiers and not lignes:
        bloq.append("matière : section vide alors que matiere/ contient des fichiers")
    decl = {}
    for l in lignes:
        m = re.match(r"^([^\s:]+\.\w+)\s*:\s*(.+)$", l)
        if m:
            decl[m.group(1)] = m.group(2).lower()
    for n in fichiers:
        if n not in decl:
            alert.append(f"matière : {n} non inventoriée")
    fortes = [n for n, d in decl.items() if re.search(r"\bforte\b", d)]
    if fichiers and not fortes:
        alert.append("matière : aucune pièce marquée forte")
    if page:
        try:
            html = Path(page).read_text(encoding="utf-8", errors="replace")
        except OSError:
            return None, None
        for n in fortes:
            if n in html:
                continue
            if re.search(r"inutilis[ée]e\s*:\s*\S[^;·]{4,}", decl[n]):
                alert.append(f"matière : {n} forte, inutilisée avec raison")
            else:
                bloq.append(f"matière : {n} est forte mais absente de la page, sans raison")
    refs = D / "references"
    rf = sorted(p.name for p in refs.iterdir() if p.is_file()) if refs.is_dir() else []
    rl = remplies(S.get("références", []))
    for n in rf:
        l = next((x for x in rl if x.startswith(n)), None)
        if l is None:
            alert.append(f"références : {n} sans ligne")
        elif not (re.search(r"(?i)change\s*:\s*\S[^;]{3,}", l) and re.search(r"(?i)ne se transf[èe]re pas\s*:\s*\S.{3,}", l)):
            alert.append(f"références : {n} sans « change : … ; ne se transfère pas : … »")
    return bloq, alert


def controle_dates(texte, nom):
    alertes = []
    motif = re.compile(r"\b(" + "|".join(JOURS) + r")\s+(\d{1,2})(?:er)?\s+(" + "|".join(MOIS) + r")(?:\s+(\d{4}))?", re.I)
    for m in motif.finditer(texte):
        jour, j, mois, an = m.group(1).lower(), int(m.group(2)), m.group(3).lower(), m.group(4)
        if not an:
            alertes.append(f"{nom} : « {m.group(0)} » sans année, jour non vérifiable")
            continue
        try:
            d = datetime.date(int(an), MOIS.index(mois) + 1, j)
        except ValueError:
            alertes.append(f"{nom} : « {m.group(0)} » n'existe pas")
            continue
        vrai = JOURS[d.weekday()]
        if vrai != jour:
            alertes.append(f"{nom} : « {m.group(0)} » est un {vrai} → à écrire en tête de la note")
    return alertes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dossier"); ap.add_argument("--mode", required=True, choices=["simple", "studio", "retouche"])
    ap.add_argument("--brief")
    ap.add_argument("--page")
    a = ap.parse_args()
    D = Path(a.dossier)
    bloq, alert = [], []
    f = D / ("retouche.md" if a.mode == "retouche" else "sujet.md")
    try:
        brut = norm(f.read_text(encoding="utf-8"))
    except OSError:
        print(f"SUJET : {f} absent ou illisible → PANNE"); return 2
    t = sans_commentaires(brut); S = sections(t)

    if a.mode == "retouche":
        for s in ("change", "ne bouge pas"):
            if not remplies(S.get(s, [])):
                bloq.append(f"retouche.md : section « {s} » vide ou absente")
    else:
        faits = remplies(S.get("faits", []))
        if len(faits) < 8:
            alert.append(f"faits : {len(faits)} < 8 (brief maigre ? ne comble pas avec du [modèle] ou du [supposé])")
        elif len(faits) > 12:
            alert.append(f"faits : {len(faits)} > 12 (garde les plus propres au sujet)")
        for l in faits:
            m = re.match(r"^\[(\w+)(?:\s+([^\]]*))?\]\s*\S", l)
            if not m or m.group(1) not in TAGS:
                bloq.append(f"fait sans marque valide : « {l[:60]} »")
            elif m.group(1) == "sourcé" and not re.match(r"https?://\S+", (m.group(2) or "").strip()):
                bloq.append(f"fait sourcé sans lien : « {l[:60]} »")
        if all(l.startswith("[supposé]") or l.startswith("[modèle]") for l in faits) and faits:
            alert.append("aucun fait fourni ni sourcé : rien ne peut s'afficher comme vrai")
        hyp = remplies(S.get("hypothèses", []))
        cles = {l.split(":")[0].strip().lower() for l in hyp if ":" in l}
        for k in ("public", "usage", "situation", "porteuse"):
            if k not in cles:
                alert.append(f"hypothèses : « {k} » manquant")
        cl = remplies(S.get("clichés", []))
        if len(cl) < 3:
            alert.append(f"clichés : {len(cl)} < 3")
        co = remplies(S.get("concepts", []))
        if not any(l.lower().startswith("ordinaire") for l in co):
            bloq.append("concepts : ligne « ordinaire » absente")
        idees = [l for l in co if re.match(r"(?i)^sur cette page,\s*.+\s+(?:devient|deviennent)\s+.+", l)]
        if len(idees) < 2:
            bloq.append(f"concepts : {len(idees)} phrase(s) « Sur cette page, … devient … » sur 2")
        if not any(l.lower().startswith("concurrent") and len(l) > 15 for l in co):
            bloq.append("concepts : ligne « concurrent » absente ou vide")
        if not any(l.lower().startswith("choisi") for l in co):
            alert.append("concepts : ligne « choisi » absente")

    if a.mode != "retouche":
        b2, a2 = controle_matiere(D, S, a.page)
        if b2 is None:
            print(f"SUJET : page {a.page} illisible → PANNE"); return 2
        bloq += b2; alert += a2
    alert += controle_dates(t, f.name)
    brief = None
    if a.brief:
        try:
            brief = norm(Path(a.brief).read_text(encoding="utf-8"))
        except OSError:
            print(f"SUJET : brief {a.brief} illisible → PANNE"); return 2
        alert += controle_dates(brief, "brief")
    if a.mode != "retouche":
        fournis = [l for l in remplies(S.get("faits", [])) if l.startswith("[fourni]")]
        if fournis and brief is None:
            alert.append(f"{len(fournis)} fait(s) [fourni] non vérifiés : --brief absent")
        elif brief is not None:
            for l in fournis:
                manque = absents_du_brief(l[len("[fourni]"):], brief)
                if manque:
                    bloq.append(f"fait [fourni] absent du brief ({', '.join(manque)}) : « {l[:60]} »")

    print(f"SUJET {f.name} ({a.mode})")
    print(f"BLOQUANTS ({len(bloq)})" if bloq else "BLOQUANTS : aucun")
    for b in bloq: print("  - " + b)
    print(f"ALERTES ({len(alert)}) → corriger ou justifier, jamais refus" if alert else "ALERTES : aucune")
    for x in alert: print("  - " + x)
    print("NON COUVERT : adresse ↔ code postal ; vérité des faits (verite.py après le build)")
    return 1 if bloq else 0


if __name__ == "__main__":
    sys.exit(main())
