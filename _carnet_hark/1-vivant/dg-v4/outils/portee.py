#!/usr/bin/env python3
"""portee.py - controle de portee en retouche (D68, brouillon 1, 28/12/2026).

Compare la page d'avant et la page d'apres. Tout changement hors de la zone
demandee doit etre declare dans le bulletin de l'agent, avec sa raison.

Usage :
  python3 portee.py AVANT.html APRES.html [--zone "#avis" ...] [--declare checkpoint.md] [--retouche retouche.md] [--ecran] [--json]

--ecran (défaut n°1, P10) : juge les règles CSS (:root, sélecteurs sans #id/.classe) sur les éléments réellement
atteints à l'écran dans la page rendue, plutôt que sur le seul nom du sélecteur.

--retouche (D78) : le contrat de Retouche écrit avant le changement. Les id (#…) de sa section
« Change » deviennent des zones ; le fichier entier sert de bulletin. Un changement imprévu
s'y ajoute (section Change) avec sa raison, sinon il bloque.

Zone : les blocs donnes par --zone (id ou classe) ; sans --zone, les blocs nouveaux
et les blocs dont l'ancien contenu reste entier (ajout pur). Un bloc = enfant de
<main> (ou de <body>), plus <header> et <footer>.
CSS : une regle nouvelle, ou une regle dont le selecteur ne vise que la zone, est dans la zone.
Classement :
  BLOQUANT  changement hors zone non declare
  ALERTE    changement hors zone declare (un de ses reperes figure dans le bulletin :
            ancienne ou nouvelle valeur, propriete, variable, selecteur, id, ou mot-cle du type)
  ZONE      changement dans la zone (information)
Codes : 0 rien de bloquant, 1 au moins un bloquant, 2 panne.
Limite : comparaison du source HTML/CSS, sans rendu ; le JavaScript n'est pas execute.
"""
import argparse, json, re, sys, unicodedata
from html.parser import HTMLParser

VIDES = {"br", "img", "input", "meta", "link", "hr", "source", "wbr", "area", "base", "col", "embed", "param", "track"}


class Noeud:
    def __init__(self, tag, attrs, parent=None):
        self.tag, self.attrs, self.parent, self.enfants = tag, dict(attrs), parent, []

    def texte(self):
        return "".join(e if isinstance(e, str) else e.texte() for e in self.enfants)

    def balisage(self):
        a = " ".join('%s="%s"' % (k, v or "") for k, v in sorted(self.attrs.items()))
        inner = "".join(e if isinstance(e, str) else e.balisage() for e in self.enfants)
        return "<%s %s>%s</%s>" % (self.tag, a, inner, self.tag)

    def cherche(self, tag):
        for e in self.enfants:
            if isinstance(e, Noeud):
                if e.tag == tag:
                    return e
                r = e.cherche(tag)
                if r:
                    return r
        return None

    def reperes(self):
        out = set()
        if self.attrs.get("id"):
            out.add("#" + self.attrs["id"])
        for c in (self.attrs.get("class") or "").split():
            out.add("." + c)
        for e in self.enfants:
            if isinstance(e, Noeud):
                out |= e.reperes()
        return out


class Arbre(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.racine = Noeud("#doc", [])
        self.cur, self.css = self.racine, []
        self.dans_style = False

    def handle_starttag(self, tag, attrs):
        n = Noeud(tag, attrs, self.cur)
        self.cur.enfants.append(n)
        if tag == "style":
            self.dans_style = True
        if tag not in VIDES:
            self.cur = n

    def handle_endtag(self, tag):
        if tag == "style":
            self.dans_style = False
        n = self.cur
        while n is not self.racine and n.tag != tag:
            n = n.parent
        if n is not self.racine:
            self.cur = n.parent

    def handle_data(self, d):
        if self.dans_style:
            self.css.append(d)
        elif self.cur.tag not in ("script",):
            self.cur.enfants.append(d)


def lire(chemin):
    a = Arbre()
    a.feed(open(chemin, encoding="utf-8").read())
    return a


def blocs(a):
    body = a.racine.cherche("body") or a.racine
    main = body.cherche("main")
    sources = [e for e in body.enfants if isinstance(e, Noeud) and e.tag not in ("script", "style", "main")]
    if main:
        sources += [e for e in main.enfants if isinstance(e, Noeud) and e.tag not in ("script", "style")]
    return sources


def titre(n):
    for t in ("h1", "h2", "h3"):
        h = n.cherche(t)
        if h:
            return norm(h.texte())
    return norm(n.texte())[:40]


def signature(n):
    return n.attrs.get("id") and "#" + n.attrs["id"] or n.tag + "|" + compact(titre(n)).lower()


def apparier(la, lp):
    """Aligne les blocs d'avant et d'apres (ids d'abord, puis titres, puis ordre)."""
    import difflib
    sa, sp = [signature(n) for n in la], [signature(n) for n in lp]
    paires = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=sa, b=sp, autojunk=False).get_opcodes():
        if op == "equal" or (op == "replace" and i2 - i1 == j2 - j1):
            paires += list(zip(la[i1:i2], lp[j1:j2]))
        else:
            paires += [(n, None) for n in la[i1:i2]] + [(None, n) for n in lp[j1:j2]]
    out, vus = [], {}
    for a, p in paires:
        n = p if p is not None else a
        cle = ("#" + n.attrs["id"]) if n.attrs.get("id") else "%s « %s »" % (n.tag, titre(n)[:22])
        out.append((cle, a, p))
    return out


def norm(s):
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", s)).strip()


def compact(s):
    return re.sub(r"[\s\u00a0\u202f\u2009]+", "", s)


def regles(css):
    """{(media, selecteur, propriete): valeur}"""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    out = {}

    def bloc(txt, media):
        i = 0
        while i < len(txt):
            j = txt.find("{", i)
            if j < 0:
                break
            sel = norm(txt[i:j])
            depth, k = 1, j + 1
            while k < len(txt) and depth:
                depth += {"{": 1, "}": -1}.get(txt[k], 0)
                k += 1
            corps = txt[j + 1:k - 1]
            if sel.startswith("@media") or sel.startswith("@supports"):
                bloc(corps, sel)
            elif not sel.startswith("@"):
                for d in corps.split(";"):
                    if ":" in d:
                        p, v = d.split(":", 1)
                        out[(media, sel, norm(p))] = norm(v)
            i = k
    bloc(css, "")
    return out


def sous_suite(a, b):
    """a (liste de mots) est-il une sous-suite de b ?"""
    it = iter(b)
    return all(m in it for m in a)



def analyser_ecran(avant, apres, zones, regles_hors_zone):
    """Évalue à l'écran (défaut n°1, P10) quelles règles CSS hors sélecteur ne touchent que la zone ou un contraste sain."""
    if not zones or not regles_hors_zone:
        return set()
    from pathlib import Path
    from playwright.sync_api import sync_playwright
    JS_SEL = r"""([sels, zones]) => {
      const inZone = el => zones.some(z => { try { return !!(el.matches(z) || el.closest(z)); } catch (e) { return false; } });
      const res = {};
      for (const s of sels) {
        try {
          const els = [...document.querySelectorAll(s)];
          res[s] = [els.length, els.every(inZone)];
        } catch (e) { res[s] = [0, false]; }
      }
      return res;
    }"""
    JS_HORS = r"""(zones) => {
      const inZone = el => zones.some(z => { try { return !!(el.matches(z) || el.closest(z)); } catch (e) { return false; } });
      const lum = c => {
        const m = (c || '').match(/[\d.]+/g);
        if (!m || m.length < 3) return null;
        const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; };
        return 0.2126 * f(+m[0]) + 0.7152 * f(+m[1]) + 0.0722 * f(+m[2]);
      };
      const bgOf = el => {
        for (let x = el; x; x = x.parentElement) {
          const bg = getComputedStyle(x).backgroundColor;
          if (bg && bg !== 'rgba(0, 0, 0, 0)' && bg !== 'transparent') return bg;
        }
        return 'rgb(255, 255, 255)';
      };
      const out = [];
      for (const el of document.querySelectorAll('body, body *')) {
        if (inZone(el)) continue;
        const r = el.getBoundingClientRect();
        if (r.width === 0 && r.height === 0) continue;
        const s = getComputedStyle(el);
        out.push({
          tag: el.tagName,
          txt: (el.innerText || '').trim().slice(0, 30),
          geom: [Math.round(r.width), Math.round(r.height), s.fontSize, s.padding, s.margin, s.display],
          col: s.color, bg: bgOf(el),
          lumCol: lum(s.color), lumBg: lum(bgOf(el)),
          brd: s.borderTopColor
        });
      }
      return out;
    }"""
    def cr(l1, l2):
        if l1 is None or l2 is None: return 1.0
        a, b = max(l1, l2), min(l1, l2)
        return (a + 0.05) / (b + 0.05)
    sels = sorted({sel for _, sel, prop, _, _ in regles_hors_zone if sel != ":root"})
    root_vars = [(k, va, vp) for k, sel, prop, va, vp in regles_hors_zone if sel == ":root" and prop.startswith("--")]
    COUL_RE = re.compile(r"^(?:#[0-9a-fA-F]{3,8}|(?:rgba?|hsla?|oklch|oklab|lab|lch|hwb|color)\([^)]*\))$")
    ok_keys = set()
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        try:
            pgA = b.new_page(viewport={"width": 1440, "height": 900})
            pgP = b.new_page(viewport={"width": 1440, "height": 900})
            pgA.goto(Path(avant).resolve().as_uri(), wait_until="load"); pgA.wait_for_timeout(300)
            pgP.goto(Path(apres).resolve().as_uri(), wait_until="load"); pgP.wait_for_timeout(300)
            mA = pgA.evaluate(JS_SEL, [sels, zones]) if sels else {}
            mP = pgP.evaluate(JS_SEL, [sels, zones]) if sels else {}
            for k, sel, prop, va, vp in regles_hors_zone:
                if sel == ":root": continue
                nA, zA = mA.get(sel, [0, False])
                nP, zP = mP.get(sel, [0, False])
                if (nA + nP) > 0 and zA and zP:
                    ok_keys.add(k)
            if root_vars:
                hA = pgA.evaluate(JS_HORS, zones)
                hP = pgP.evaluate(JS_HORS, zones)
                # Compare non-zone elements by (tag, txt)
                mapA = {}
                for x in hA: mapA.setdefault((x["tag"], x["txt"]), []).append(x)
                geom_changed = False
                contrast_worsened = False
                for x in hP:
                    cand = mapA.get((x["tag"], x["txt"]))
                    if not cand: continue
                    y = cand[0]
                    if x["geom"] != y["geom"]:
                        geom_changed = True
                    if x["col"] != y["col"] or x["bg"] != y["bg"]:
                        if cr(x["lumCol"], x["lumBg"]) + 0.05 < cr(y["lumCol"], y["lumBg"]):
                            contrast_worsened = True
                for k, va, vp in root_vars:
                    est_coul = bool(va and vp and COUL_RE.match(va.strip()) and COUL_RE.match(vp.strip()))
                    if est_coul and not contrast_worsened:
                        ok_keys.add(k)
                    elif not est_coul and not geom_changed:
                        ok_keys.add(k)
            pgA.close(); pgP.close()
        finally:
            b.close()
    return ok_keys


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("avant")
    ap.add_argument("apres")
    ap.add_argument("--zone", action="append", default=[])
    ap.add_argument("--declare")
    ap.add_argument("--retouche")
    ap.add_argument("--ecran", action="store_true")
    ap.add_argument("--json", action="store_true")
    o = ap.parse_args()
    try:
        A, P = lire(o.avant), lire(o.apres)
        decl = norm(open(o.declare, encoding="utf-8").read()).lower() if o.declare else ""
        if o.retouche:
            rt = open(o.retouche, encoding="utf-8").read()
            decl += "\n" + norm(rt).lower()
            m = re.search(r"^##\s*change\s*$(.*?)(?=^##\s|\Z)", rt, re.I | re.M | re.S)
            for z in re.findall(r"#[A-Za-z][\w-]*", m.group(1) if m else ""):
                if not re.fullmatch(r"#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})", z):
                    o.zone.append(z)
    except (OSError, UnicodeDecodeError) as e:
        print("PANNE : %s" % e, file=sys.stderr)
        return 2

    paires = apparier(blocs(A), blocs(P))
    changes = []  # (type, cle, detail, reperes)
    zone_reperes, zone_blocs = set(o.zone), set()
    for cle, a, p in paires:
        if p is None:  # D87 : un bloc retiré qui porte un repère de la zone est dans la zone
            if o.zone and set(o.zone) & (a.reperes() | {cle}):
                zone_blocs.add(cle)
            continue
        reps = p.reperes()
        if o.zone:
            if set(o.zone) & (reps | {cle}):
                zone_blocs.add(cle)
        elif a is None:
            zone_blocs.add(cle)
        elif p.balisage() != a.balisage():
            ma, mp = norm(a.texte()).split(), norm(p.texte()).split()
            if len(mp) > len(ma) and sous_suite(ma, mp) and a.reperes() <= reps:
                zone_blocs.add(cle)
    avant_reperes = set()
    for cle, a, p in paires:
        if a is not None:
            avant_reperes |= a.reperes()
        if cle in zone_blocs:
            zone_reperes |= (p or a).reperes() | ({cle} if cle.startswith("#") else set())

    for cle, a, p in paires:
        if a is not None and p is not None and a.balisage() == p.balisage():
            continue
        if p is None:
            changes.append(("bloc retiré", cle, norm(a.texte())[:70], {cle, titre(a)}))
            continue
        if a is None:
            changes.append(("bloc ajouté", cle, norm(p.texte())[:70], {cle} | p.reperes()))
            continue
        ra_, rp_ = a.texte(), p.texte()
        ta, tp = norm(ra_), norm(rp_)
        if ra_ != rp_ and compact(ra_) == compact(rp_):
            typ = "typographie (espaces)"
        elif ta != tp:
            typ = "texte"
        else:
            typ = "balisage ou attributs"
        wa, wp = ta.split(), tp.split()
        diff = [w for w in wp if w not in wa][:6] or [w for w in wa if w not in wp][:6]
        changes.append((typ, cle, " ".join(diff)[:70], {cle, titre(p)} | (p.reperes() ^ a.reperes())))

    ra, rp = regles("".join(A.css)), regles("".join(P.css))
    css_diffs = []
    for k in sorted(set(ra) | set(rp)):
        va, vp = ra.get(k), rp.get(k)
        if va == vp:
            continue
        media, sel, prop = k
        toks = set(re.findall(r"[#.][\w-]+", sel))
        nouveau = toks and not (toks & avant_reperes)
        dans_zone = nouveau or (toks and toks <= zone_reperes)
        css_diffs.append((k, media, sel, prop, va, vp, toks, dans_zone))
    ecran_ok = set()
    if o.ecran and o.zone:
        hors = [(k, sel, prop, va, vp) for k, _, sel, prop, va, vp, _, dz in css_diffs if not dz]
        ecran_ok = analyser_ecran(o.avant, o.apres, o.zone, hors)
    for k, media, sel, prop, va, vp, toks, dans_zone in css_diffs:
        dans_zone = dans_zone or (k in ecran_ok)
        detail = "%s%s { %s: %s → %s }" % ((media + " ") if media else "", sel, prop, va or "∅", vp or "∅")
        reps = {sel, va or "", vp or ""} | toks | ({prop} if prop.startswith("--") else set())
        changes.append(("css" if not dans_zone else "css (zone)", "css", detail, reps))

    mots_type = {"typographie (espaces)": ["insecable", "typo", "espace"], "bloc retire": ["retir", "supprim"]}
    GENERIQUES = {"auto", "none", "flex", "grid", "block", "center", "inherit", "initial", "100%", "normal", "column", "wrap"}

    def plat(t):
        t = unicodedata.normalize("NFKD", t.lower())
        return re.sub(r"[\u0300-\u036f\-]", "", t)
    dplat = plat(decl)

    def reperes_utiles(reps):
        out = []
        for r in reps:
            r = (r or "").strip()
            if not r or r.lower() in GENERIQUES:
                continue
            out.append(r)
            if r[:1] in "#." and len(r) >= 6:
                out.append(r[1:])
        return [r for r in out if len(r) >= 4]

    res = {"BLOQUANT": [], "ALERTE": [], "ZONE": []}
    for typ, cle, detail, reps in changes:
        if typ == "css (zone)" or cle in zone_blocs:
            res["ZONE"].append((typ.replace(" (zone)", ""), cle, detail))
            continue
        trouves = [r for r in reperes_utiles(reps) if plat(r) in dplat]
        trouves += [m for m in mots_type.get(plat(typ).replace("\u00e9", "e"), []) if m in dplat]
        (res["ALERTE"] if trouves else res["BLOQUANT"]).append(
            (typ, cle, detail + (("   [déclaré : %s]" % trouves[0]) if trouves else "")))

    if o.json:
        print(json.dumps(res, ensure_ascii=False, indent=1))
    else:
        for k in ("BLOQUANT", "ALERTE", "ZONE"):
            for typ, cle, d in res[k]:
                print("%-9s %-24s %-14s %s" % (k, typ, cle, d))
        print("Zone : %s" % (", ".join(sorted(zone_blocs)) or "aucune"))
        print("Bilan : %d bloquant(s), %d alerte(s), %d changement(s) dans la zone." %
              tuple(len(res[k]) for k in ("BLOQUANT", "ALERTE", "ZONE")))
        if not o.declare:
            print("Sans --declare : tout changement hors zone est compté non déclaré.")
    return 1 if res["BLOQUANT"] else 0


if __name__ == "__main__":
    sys.exit(main())
