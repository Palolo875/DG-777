#!/usr/bin/env python3
"""sujet.py — contrôle du sujet et du contrat, avant le build (pièce 3, D78). 0 jeton.
Usage : sujet.py DOSSIER --mode simple|studio|retouche [--brief BRIEF.md] [--page PAGE.html]
  --page (D79, Junior 30/12 00h21) : rend la page à 390 px (playwright) et regarde ce qui S'AFFICHE.
    BLOQUANT : fichier de matiere/ non inventorié ; aucune photo fournie affichée à 120 px ou plus ;
    pièce « forte » absente, cachée ou en vignette sans « inutilisée : raison ».
    Nom de base gardé à l'optimisation : packshot.jpg → packshot-800.webp, jamais produit.webp.
  --note NOTE.md : une photo écartée non nommée dans la note → alerte.
  --brief : un fait [fourni] dont un nombre ou un nom propre manque au brief BLOQUE (forme, pas sens).
  simple/studio : lit DOSSIER/sujet.md ; retouche : lit DOSSIER/retouche.md.
  --brief : contrôle de réalité (jour de la semaine ↔ date) sur le brief et sujet.md.
Codes : 0 = rien de bloquant · 1 = BLOQUANT · 2 = panne (fichier absent ou illisible).
Les ALERTES ne bloquent jamais. Ne prouve rien du design : seulement que le travail amont est écrit.
"""
import argparse, datetime, re, sys, unicodedata
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); import horloge  # noqa: F401  D93 : heure figée pour tout rendu
from urllib.parse import unquote
from pathlib import Path

TAGS = ("fourni", "sourcé", "modèle", "supposé")
JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
        "septembre", "octobre", "novembre", "décembre"]
GABARIT = re.compile(r"…|\[fait\]|\[dispositif\]")
EXT_IMAGES = {".jpg", ".jpeg", ".png", ".webp", ".avif", ".gif", ".svg"}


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


UNITES = {"kg": ("g", 1000), "g": ("g", 1), "mg": ("g", 0.001), "l": ("ml", 1000), "cl": ("ml", 10), "ml": ("ml", 1),
          "km": ("m", 1000), "m": ("m", 1), "cm": ("m", 0.01)}
ORDINAUX = {1: ("premier", "premiere", "1er", "1re"), 2: ("deuxieme", "second", "seconde", "2e", "2nd"), 3: ("troisieme", "3e"),
            4: ("quatrieme", "4e"), 5: ("cinquieme", "5e"), 6: ("sixieme", "6e"), 7: ("septieme", "7e"), 8: ("huitieme", "8e"),
            9: ("neuvieme", "9e"), 10: ("dixieme", "10e")}
RE_QTE = re.compile(r"(\d+(?:,\d+)?)\s*(kg|mg|g|cl|ml|l|km|cm|m)\b", re.I)


def quantites(texte):
    out = set()
    for q, u in RE_QTE.findall(texte):
        base, f = UNITES[u.lower()]
        out.add((base, round(float(q.replace(",", ".")) * f, 6)))
    return out


def equivalent(k, suite, b, bp):
    """D92 : même fait sous une autre forme — même quantité dans une autre unité, ou ordinal écrit en lettres.
    k : le nombre du fait sans séparateurs ; suite : ce qui le suit ; b : brief sans séparateurs ; bp : brief sans accents."""
    mu = re.match(r"\s*(kg|mg|g|cl|ml|l|km|cm|m)\b", suite, re.I)
    if mu and k.isdigit():
        base, f = UNITES[mu.group(1).lower()]
        if (base, round(int(k) * f, 6)) in quantites(b):
            return True
    mo = re.match(r"(er|re|e|ème|eme|nd|nde)\b", suite, re.I)
    if mo and k.isdigit() and int(k) in ORDINAUX:
        return any(re.search(r"\b" + re.escape(w) + r"s?\b", bp) for w in ORDINAUX[int(k)])
    return False


def absents_du_brief(fait, brief):
    """Nombres et noms propres du fait introuvables dans le brief (forme seule, pas le sens)."""
    b = re.sub(r"(?<=\d)[\s\u00a0\u202f.](?=\d)", "", brief)
    bp = plat(b)
    manque = []
    for m in re.finditer(r"\d[\d\s\u00a0\u202f.]*\d|\d", fait):
        n = m.group()
        k = re.sub(r"[\s\u00a0\u202f.]", "", n)
        suite = fait[m.end():m.end() + 12]
        if re.search(r"(?<!\d)" + re.escape(k) + r"(?!\d)", b):
            continue
        if equivalent(k, suite, b, bp):  # D92 : « 1 kg » = « 1 000 g », « 1er » = « première »
            continue
        manque.append(n.strip())
    mots = re.findall(r"[A-ZÀ-Ý][\w'’&-]{2,}", fait.strip())
    premier = re.match(r"\s*([\w'’&-]+)", fait)
    for m in mots:
        if premier and m == premier.group(1):
            continue
        if plat(m) not in bp:
            manque.append(m)
    return manque


LARGEUR_MOBILE, SEUIL_PX = 390, 120

JS_IMAGES = r"""() => {
  const out = [], W = document.documentElement.scrollWidth;
  for (const el of document.querySelectorAll('*')) {
    const r = el.getBoundingClientRect();
    if (r.width < 1 || r.height < 1 || r.right + scrollX <= 0 || r.left + scrollX >= W) continue;
    if (el.checkVisibility && !el.checkVisibility({opacityProperty: true, visibilityProperty: true})) continue;
    const u = [];
    if (el.tagName === 'IMG') u.push(el.currentSrc || el.getAttribute('src') || '');
    if (el.tagName === 'VIDEO' && el.poster) u.push(el.poster);
    for (const m of getComputedStyle(el).backgroundImage.matchAll(/url\(["']?([^"')]+)/g)) u.push(m[1]);
    for (const x of u) if (x) out.push([x, Math.round(r.width), Math.round(r.height)]);
  }
  return out;
}"""


def images_affichees(page):
    """Images réellement affichées à 390 px : [(nom de base, largeur, hauteur)]. None si rendu impossible."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return None
    try:
        with sync_playwright() as p:
            nav = p.chromium.launch()
            pg = nav.new_page(viewport={"width": LARGEUR_MOBILE, "height": 844})
            pg.goto(Path(page).resolve().as_uri(), wait_until="load")
            pg.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            pg.wait_for_timeout(300)
            pg.evaluate("window.scrollTo(0, 0)")
            res = pg.evaluate(JS_IMAGES)
            nav.close()
    except Exception as e:
        print(f"SUJET : rendu de {page} impossible ({e.__class__.__name__})")
        return None
    return [(norm(unquote(Path(re.sub(r"[?#].*$", "", u)).name)).lower(), w, h) for u, w, h in res]


VARIANTE = r"([-_.@](\d{2,4}w?|\dx|min|opt))+"


def meme_piece(fichier, base_url, tous=()):
    """packshot.jpg ↔ packshot.webp, packshot-800.webp, packshot@2x.avif. cafe.jpg n'est pas cafe-boutique.jpg."""
    tige, vu = norm(Path(fichier).stem).lower(), Path(base_url).stem
    if vu == tige:
        return True
    if vu in {norm(Path(x).stem).lower() for x in tous}:
        return False
    return re.fullmatch(re.escape(tige) + VARIANTE, vu) is not None


def controle_matiere(D, S, page, note=None):
    bloq, alert = [], []
    md = D / "matiere"
    fichiers = sorted(norm(p.name) for p in md.iterdir() if p.is_file() and p.suffix.lower() in EXT_IMAGES) if md.is_dir() else []
    lignes = remplies(S.get("matière", []))
    if fichiers and not lignes:
        bloq.append("matière : section vide alors que matiere/ contient des fichiers")
    decl = {}
    for l in lignes:
        m = re.match(r"^(.+?\.\w+)\s*:\s*(.+)$", l)
        if m:
            decl[norm(m.group(1).strip("` "))] = m.group(2).lower()
    for n in fichiers:
        if n not in decl:
            bloq.append(f"matière : {n} non inventoriée")
    fortes = [n for n, d in decl.items() if re.search(r"\bforte\b", d)]
    if fichiers and not fortes:
        alert.append("matière : aucune pièce marquée forte")
    if page and fichiers:
        aff = images_affichees(page)
        if aff is None:
            return None, None
        def vue(n):
            tailles = [w for b, w, h in aff if meme_piece(n, b, fichiers)]
            return max(tailles) if tailles else 0
        vues = {n: vue(n) for n in fichiers}
        if not any(v >= SEUIL_PX for v in vues.values()):
            bloq.append(f"matière : aucune photo fournie affichée à {SEUIL_PX} px ou plus (mobile {LARGEUR_MOBILE})")
        for n in fortes:
            if vues.get(n, 0) >= SEUIL_PX:
                continue
            etat = "trop petite ou cachée" if vues.get(n, 0) else "absente"
            if re.search(r"inutilis[ée]e\s*:\s*\S[^;·]{4,}", decl[n]):
                alert.append(f"matière : {n} forte, {etat}, avec raison")
            else:
                bloq.append(f"matière : {n} est forte mais {etat} à l'affichage ({vues.get(n, 0)} px < {SEUIL_PX}), sans raison")
        texte_note = plat(Path(note).read_text(encoding="utf-8")) if note and Path(note).is_file() else ""
        for n in fichiers:
            if vues[n] < SEUIL_PX and n not in fortes and Path(n).stem.lower() not in texte_note:
                alert.append(f"matière : {n} écartée sans raison dans la note")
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
    ap.add_argument("--note")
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
        ord_ok = any(l.lower().startswith("ordinaire") and len(l.split(":", 1)[-1].strip(" .…")) >= 8 for l in co)
        if not ord_ok:
            bloq.append("concepts : phrase « ordinaire » absente ou vide (3 phrases d'idée attendues : ordinaire + 2)")
        idees = [l for l in co if re.match(r"(?i)^sur cette page,\s*.+\s+(?:devient|deviennent)\s+.+", l)]
        if len(idees) < 2:
            bloq.append(f"concepts : {len(idees)} phrase(s) « Sur cette page, … devient … » sur 2 (3 phrases d'idée attendues avec l'ordinaire)")
        if not any(l.lower().startswith("concurrent") and len(l) > 15 for l in co):
            bloq.append("concepts : ligne « concurrent » absente ou vide")
        if not any(l.lower().startswith("choisi") for l in co):
            alert.append("concepts : ligne « choisi » absente")

    if a.mode != "retouche":
        b2, a2 = controle_matiere(D, S, a.page, a.note)
        if b2 is None:
            print(f"SUJET : page {a.page} non rendue (playwright absent ou page illisible) → PANNE"); return 2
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
