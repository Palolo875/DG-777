#!/usr/bin/env python3
"""verite.py - controle de verite (brouillon 2, 28/12/2026 : valeur liee a son unite).

Chaque chiffre, prix, pourcentage ou numero affiche par la page doit se
retrouver dans une source fournie (brief, donnees, page d'avant en retouche).
La machine ne croit pas le contrat ecrit par l'agent : elle relit les sources.

Usage :
  python3 verite.py PAGE.html --source donnees.md [--source autre.md] [--avant AVANT.html] [--json]

Classement :
  BLOQUANT      chiffre introuvable dans les sources et non derivable
  NON VERIFIE   chiffre derivable (a+b, b-a, a/b en %), ou entier dans un intervalle de la source ;
                citation ou nom propre absent des sources (reformulation possible)
  MINEUR        entier d'un seul chiffre sans unite (numerotation, etapes)
  PASSE         retrouve dans une source (ou la page d'avant), avec une unite compatible :
                %, FCFA, EUR, $, note (/5, etoiles) exigent la meme unite ; un nom (avis, colis)
                accepte la meme valeur suivie d'un nom ou de rien, jamais d'une unite stricte
Codes : 0 rien de bloquant, 1 au moins un bloquant, 2 panne (fichier illisible).
Limite : texte du HTML plus texte affiche (JavaScript, ::before, ::after) ; un element masque par CSS est lu
quand meme. Un chiffre ecrit apres un clic ou plus de 1,2 s apres le chargement n'est pas vu. L'attribut hidden et <template> sont ignores.
"""
import argparse, datetime, json, re, sys, unicodedata
AN = datetime.date.today().year
MOIS = r"\b(janvier|f[ée]vrier|mars|avril|mai|juin|juillet|ao[uû]t|septembre|octobre|novembre|d[ée]cembre)\b"
from html.parser import HTMLParser
from itertools import combinations

SEP = "[ \u00a0\u202f\u2009]"
RE_TEL = re.compile(r"\+?\d(?:[ \u00a0\u202f.\-]?\d){7,}")
RE_NUM = re.compile(r"\d{1,3}(?:" + SEP + r"\d{3})+(?:,\d+)?|\d+(?:[.,]\d+)?")
RE_CIT = re.compile(r"[«“\"]\s*([^«»“”\"]{25,}?)\s*[»”\"]")
RE_NOM = re.compile(r"\b([A-ZÉÈÀÂÎÔ][a-zéèêëàâîïôöûüç\-]+(?:[ \u00a0][A-ZÉÈÀÂÎÔ][a-zéèêëàâîïôöûüç\-]+)+)")
UNITES = re.compile(r"^\s*(%|FCFA|F\b|XAF|€|\$|min|h\b|km|kg|ans|colis|livreurs|meubles|clients|avis|étoiles|/\s*\d)", re.I)
STOP = set("voir adresse horaires du de des la le les rue nous notre nos contact accueil menu plus tous toutes aujourd'hui semaine entrepôt entrepôts livreurs colis retards échecs encaissements alerte quartiers atelier sur mesure restauration pièces commander demander devis lundi mardi mercredi jeudi vendredi samedi dimanche janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split())
SAUTE = {"script", "style", "noscript", "template", "head"}
ATTRS = ("alt", "aria-label", "placeholder", "title")


class Texte(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pile, self.morceaux, self.titre, self.dans_titre = [], [], [], False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self.dans_titre = True
        if tag == "meta" and a.get("name", "").lower() in ("description",) and a.get("content"):
            self.morceaux.append(a["content"])
        vide = tag in ("br", "img", "input", "meta", "link", "hr", "source", "wbr")
        cache = tag in SAUTE or "hidden" in a
        if not vide:
            self.pile.append(cache)
        if not any(self.pile) or (vide and not any(self.pile)):
            for k in ATTRS:
                if a.get(k):
                    self.morceaux.append(a[k])
        if tag in ("br", "p", "div", "li", "h1", "h2", "h3", "h4", "td", "th", "section"):
            self.morceaux.append("\n")

    def handle_endtag(self, tag):
        if tag in ("p", "div", "li", "h1", "h2", "h3", "h4", "h5", "td", "th", "section", "a", "button", "span", "dt", "dd", "label", "strong", "em"):
            self.morceaux.append("\n")
        if tag == "title":
            self.dans_titre = False
        if self.pile and tag not in ("br", "img", "input", "meta", "link", "hr", "source", "wbr"):
            self.pile.pop()

    def handle_data(self, d):
        if self.dans_titre:
            self.titre.append(d)
        elif not any(self.pile):
            self.morceaux.append(d)


def texte_html(chemin):
    p = Texte()
    p.feed(open(chemin, encoding="utf-8").read())
    return re.sub(r"[ \t\u00a0\u202f]+", " ", " ".join(p.titre + p.morceaux))


def texte_rendu(chemin):
    """Texte réellement produit par le navigateur, à 390 et 1440 px. None si rendu impossible."""
    js = r"""() => { const out = [document.title, document.body.innerText];
      for (const e of document.querySelectorAll('body, body *')) {
        for (const k of ['alt', 'aria-label', 'placeholder', 'title']) if (e.getAttribute(k)) out.push(e.getAttribute(k));
        for (const p of ['::before', '::after']) { const c = getComputedStyle(e, p).content;
          if (c && /^"[^"]*"$/.test(c)) out.push(c.slice(1, -1)); } }  // D85 : chaîne seule ; « "0" counter(x) » n'est pas un chiffre affiché
      return out.join('\\n'); }"""
    try:
        from pathlib import Path
        from playwright.sync_api import sync_playwright
        morceaux = []
        with sync_playwright() as p:
            b = p.chromium.launch()
            for w in (390, 1440):
                pg = b.new_page(viewport={"width": w, "height": 900})
                pg.goto(Path(chemin).resolve().as_uri(), wait_until="load"); pg.wait_for_timeout(1200)
                t = pg.evaluate(js)
                if t not in morceaux:
                    morceaux.append(t)
                pg.close()
            b.close()
    except Exception:
        return None
    return re.sub(r"[ \t\u00a0\u202f]+", " ", "\n\f\n".join(morceaux))  # \f sépare les largeurs


def texte_source(chemin):
    if chemin.endswith((".html", ".htm")):
        return texte_html(chemin)
    return open(chemin, encoding="utf-8").read()


def valeur(s):
    s = re.sub(SEP, "", s).replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None


STRICT = [(re.compile(r"^\s*%"), "%"),
          (re.compile(r"^\s*(FCFA|F\s?CFA|XAF|francs?\b)", re.I), "FCFA"),
          (re.compile(r"^\s*€"), "€"), (re.compile(r"^\s*\$"), "$"),
          (re.compile(r"^\s*/\s*(5|10|20|100)\b"), "note"),
          (re.compile(r"^\s*étoiles?\b", re.I), "note")]
RE_MOT = re.compile(r"^\s*([a-zA-Zéèêëàâîïôöûüç]+)")
VIDES = {"à", "a", "au", "aux", "de", "du", "des", "et", "ou", "en", "le", "la", "les", "sur", "par", "pour"}


def unite(suite):
    """Unité stricte (%, FCFA, €, $, note) ou nom qui suit (lemme simple), ou None."""
    for r, u in STRICT:
        if r.match(suite):
            return u
    m = RE_MOT.match(suite)
    if m and m.group(1).lower() not in VIDES:
        return "mot:" + m.group(1).lower()
    return None


def compatible(u_page, u_src):
    """Une unité stricte exige la même unité dans la source ; un nom accepte tout sauf une unité stricte."""
    for us in u_src:
        if u_page is None:
            return True
        if u_page.startswith("mot:"):
            if us is None or us.startswith("mot:"):
                return True
        elif us == u_page:
            return True
    return False


def chiffres(t):
    """Renvoie [(brut, valeur, unité, contexte)] ; les téléphones passent d'abord."""
    out, pris = [], []
    for m in RE_TEL.finditer(t):
        chif = re.sub(r"\D", "", m.group())
        if len(chif) >= 8:
            out.append((m.group().strip(), "tel:" + chif[-9:], "tel", t[max(0, m.start()-30):m.end()+10]))
            pris.append((m.start(), m.end()))
    for m in RE_NUM.finditer(t):
        if any(a <= m.start() < b for a, b in pris):
            continue
        v = valeur(m.group())
        if v is None:
            continue
        out.append((m.group(), v, unite(t[m.end():m.end()+20]),
                    t[max(0, m.start()-35):m.end()+15].replace("\n", " ")))
    return out


def norm(s):
    s = unicodedata.normalize("NFKC", s).lower()
    s = s.replace("’", "'")
    return re.sub(r"\s+", " ", s).strip()


def intervalles(t):
    out = []
    for m in re.finditer(r"(\d{1,4})(?:/\d{1,2}(?:/\d{2,4})?)?\s*(?:au|à|-|–)\s*(?:[a-zéû]+\.?\s+)?(\d{1,4})", t):
        lo, hi = int(m.group(1)), int(m.group(2))
        if 0 < hi - lo <= 31:
            out.append((lo, hi))
    return out


def derive(v, sources):
    vals = sorted({x for x in sources if isinstance(x, float) and x >= 2})
    for a, b in combinations(vals, 2):
        for nom, r, ops in (("%s + %s", a + b, (a, b)), ("%s - %s", b - a, (b, a)),
                            ("%s / %s en %%", a / b * 100, (a, b))):
            if round(r, 1) == round(v, 1):
                return nom % tuple(fmt(x) for x in ops)
    return None


def fmt(x):
    return ("%g" % x) if isinstance(x, float) else x


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("page")
    ap.add_argument("--source", action="append", default=[])
    ap.add_argument("--avant")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    try:
        page = texte_html(a.page)
        rendu = texte_rendu(a.page)
        if rendu is None:
            print("PANNE : page non rendue, texte écrit par JavaScript NON VÉRIFIÉ.", file=sys.stderr)
            return 2
        page_html, page = page, page + "\n" + rendu
        src_txt = "\n".join(texte_source(s) for s in a.source)
        avant_txt = texte_html(a.avant) + "\n" + (texte_rendu(a.avant) or "") if a.avant else ""
    except (OSError, UnicodeDecodeError) as e:
        print("PANNE : %s" % e, file=sys.stderr)
        return 2
    if not a.source:
        print("PANNE : aucune source fournie, rien ne peut être prouvé.", file=sys.stderr)
        return 2

    v_src, v_avant = {}, {}
    for _, v, u, _ in chiffres(src_txt):
        v_src.setdefault(v, set()).add(u)
    for _, v, u, _ in chiffres(avant_txt):
        v_avant.setdefault(v, set()).add(u)
    iv = intervalles(src_txt)
    res = {"BLOQUANT": [], "NON VÉRIFIÉ": [], "MINEUR": [], "PASSE": []}
    vus = set()
    # même chiffre lu dans le HTML puis dans le rendu : compté une fois (le rendu n'ajoute que ses chiffres en plus)
    from collections import Counter
    base_html, ajoutes = Counter(v for _, v, _, _ in chiffres(page_html)), Counter()
    lus = list(chiffres(page_html))
    for morceau in rendu.split("\f"):  # une largeur à la fois : un chiffre vu aux deux largeurs compte une fois
        vu = Counter()
        for it in chiffres(morceau):
            vu[it[1]] += 1
            if vu[it[1]] > base_html[it[1]] + ajoutes[it[1]]:
                lus.append(it); ajoutes[it[1]] += 1
    for brut, v, typ, ctx in lus:
        cle = (v, ctx)
        if cle in vus:
            continue
        vus.add(cle)
        if typ == "tel" and (v in v_src or v in v_avant):
            res["PASSE"].append((brut, "source", ctx))
        elif typ != "tel" and v in v_src and compatible(typ, v_src[v]):
            res["PASSE"].append((brut, "source", ctx))
        elif typ != "tel" and v in v_avant and compatible(typ, v_avant[v]):
            res["PASSE"].append((brut, "page d'avant", ctx))
        elif typ != "tel" and (v in v_src or v in v_avant):
            res["BLOQUANT"].append((brut, "valeur présente dans les sources, mais avec une autre unité (%s)" % (typ or "aucune"), ctx))
        elif typ is None and isinstance(v, float) and v.is_integer() and 0 <= v <= 9:
            res["MINEUR"].append((brut, "un chiffre sans unité", ctx))
        else:
            annee = isinstance(v, float) and v.is_integer() and 1900 <= v <= 2100
            d = derive(v, set(v_src)) if isinstance(v, float) and v != 0 and not annee else None
            dans = [r for r in iv if not annee and isinstance(v, float) and v.is_integer() and r[0] < v < r[1]]
            if v == 0:
                res["NON VÉRIFIÉ"].append((brut, "zéro : reformulation possible (gratuit, aucun)", ctx))
            elif annee and int(v) in (AN, AN + 1) and re.search(MOIS, ctx, re.I):  # D85 : « samedi 2 janvier 2027 » tiré d'une règle (premier samedi du mois)
                res["NON VÉRIFIÉ"].append((brut, "date dérivée : année courante ou suivante, à vérifier contre la règle de la source", ctx))
            elif dans:
                res["NON VÉRIFIÉ"].append((brut, "dans l'intervalle %d–%d de la source" % dans[0], ctx))
            elif d:
                res["NON VÉRIFIÉ"].append((brut, "dérivé possible : " + d, ctx))
            else:
                res["BLOQUANT"].append((brut, "introuvable dans les sources", ctx))

    ref = norm(src_txt + "\n" + avant_txt)
    for m in RE_CIT.finditer(page):
        c = m.group(1)
        if norm(c) not in ref:
            res["NON VÉRIFIÉ"].append((c[:60], "citation absente des sources", ""))
    noms = set()
    for m in RE_NOM.finditer(page):
        n = m.group(1)
        absents = [w for w in re.split(r"[ \u00a0]", n) if w.lower() not in STOP and norm(w) not in ref]
        if norm(n) not in ref and absents and n not in noms:
            noms.add(n)
            res["NON VÉRIFIÉ"].append((n, "nom propre absent des sources", ""))

    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=1))
    else:
        for k in ("BLOQUANT", "NON VÉRIFIÉ", "MINEUR"):
            for brut, why, ctx in res[k]:
                print("%-12s %-22s %s%s" % (k, brut, why, ("   « …%s… »" % ctx.strip()) if ctx else ""))
        print("Bilan : %d bloquant(s), %d non vérifié(s), %d mineur(s), %d passé(s)."
              % tuple(len(res[k]) for k in ("BLOQUANT", "NON VÉRIFIÉ", "MINEUR", "PASSE")))
        print("Limite : texte après chargement seulement ; contenu après un clic NON VÉRIFIÉ.")
    return 1 if res["BLOQUANT"] else 0


if __name__ == "__main__":
    sys.exit(main())
