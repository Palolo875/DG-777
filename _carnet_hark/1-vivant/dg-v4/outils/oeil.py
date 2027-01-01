#!/usr/bin/env python3
"""oeil.py — l'œil neuf (règle 6, pièce 8, D86). Prépare ; n'appelle aucun modèle. 0 jeton.

Deux appels garantis par le harnais : d'abord le regard libre, ensuite seulement les questions de la machine.

  oeil.py preparer PAGE --brief "…" --sortie DIR [--mode critique|choix] [--tribunal tribunal.json]
                   [--refs R1 [R2]] [--esquisses DOSSIER/esquisses] [--temoin]
      Crée DIR/libre/ : tranches d'écran (390×844 et 1440×900, 10 % de chevauchement, 8 au plus par largeur),
      vignette du premier écran 390 à 25 % (couleur | gris), premier écran sans texte (390 et 1440), 0 à 2 références,
      consigne-libre.md. Rien d'autre. Les gros plans (endroits marqués ALERTE ou QUESTION par le tribunal, sans la
      raison) et consigne-questions.md attendent dans DIR.reserve/, hors du dossier de l'agent.
      --mode choix : la planche X, Y, Z et le premier écran de chaque lettre (esquisses/planche.png, cle.txt) ; pas de
      questions. --temoin : la même chose pour l'auto-critique (l'auteur ; la consigne le lui dit) : juge SAME-AUTHOR.
  oeil.py figer DIR      Après l'appel 1 : vérifie libre/libre.json, le fige (empreinte) et dépose DIR/questions/.
                         Un second gel est refusé (code 4).
  oeil.py clore DIR      Après l'appel 2 : refuse un libre.json changé (code 4) ; écrit DIR/oeil.json et DIR/oeil.md :
                         défauts du regard libre et défauts ajoutés aux questions comptés à part, « livrerais-tu ça ? »,
                         REVIEWER-RELATION, REVIEW-EXPOSURE = BLIND, « goût NON VÉRIFIÉ ».
Codes : 0 ; 1 usage ; 2 panne (NON VÉRIFIÉ) ; 4 libre.json réécrit après le gel.
Les duels (deux ordres, deux agents) sont dans duel.py.
"""
import argparse, hashlib, io, json, re, shutil, sys
from pathlib import Path
from PIL import Image, ImageOps

LARGEURS = ((390, 844), (1440, 900))
MAX_TRANCHES = 8
SANS_TEXTE = "*,*::before,*::after{color:transparent!important;text-shadow:none!important;-webkit-text-fill-color:transparent!important}svg text,svg tspan,svg textPath{fill:transparent!important;stroke:transparent!important}"
MOTS_VIDES = "« propre », « premium », « moderne », « élégant », « cohérent »"

CONSIGNE_LIBRE = """Tu es directeur artistique senior. Tu ne vois que les images de ce dossier et ce texte ; tu n'as pas construit {objet}. N'ouvre aucun autre fichier, ne lance pas de sous-agent.

Demande : « {brief} »
{refs}
Images : {images}
Les tranches `t-LARGEUR-NN.png` sont la page de haut en bas, une hauteur d'écran chacune, avec un peu de chevauchement.{partiel}

{taches}

Le texte cuit dans une photo ou un dessin vectorisé reste visible sur `sans-texte` : il fait partie de l'image.

Règle de langue : {mots} ne concluent rien seuls ; nomme la relation visible qui les fonde ou qui manque (proportion, contraste, rythme, alignement, matière).

Écris ta réponse dans `libre.json`, et rien d'autre :
{gabarit}
"""

TACHES_CRITIQUE = """1. Sur `sans-texte` et `vignette` seulement, avant les tranches : quelle idée se lit en une seconde (une phrase, ou « aucune ») ? Où tombe la masse principale ? Qu'est-ce qui se confond en gris ?
2. Qu'est-ce qui est propre à ce sujet, ici ? (une ou deux phrases ; « rien » est une réponse)
3. Qu'enlèverais-tu ?
4. Au plus 3 défauts. Chacun : où (tranche ou zone), à quelle largeur, ce qu'on voit, ce qu'on doit voir après correction. « Rien à signaler » est permis : ne remplis pas pour remplir.
5. Ce qu'il ne faut pas toucher.
6. Livrerais-tu ça ? oui ou non."""

GABARIT_CRITIQUE = """{"une_seconde": {"idee": "", "masse": "", "en_gris": ""}, "propre_au_sujet": "", "a_enlever": "", "defauts": [{"ou": "", "largeur": 390, "on_voit": "", "on_doit_voir": ""}], "ne_pas_toucher": "", "livrer": "oui|non"}"""

TACHES_CHOIX = """1. L'idée de chaque écran (X, Y, Z) en une phrase.
2. Pour chacun : interchangeable avec 50 autres produits ? oui, en partie ou non, et ce qui le rend propre au sujet.
3. Deux écrans portent-ils la même idée ? Lesquels, ou aucun.
4. L'écran qui sert le mieux ce sujet, avec une raison observable."""

GABARIT_CHOIX = """{"idees": {"X": "", "Y": "", "Z": ""}, "interchangeable": {"X": "oui|en partie|non", "Y": "", "Z": ""}, "meme_idee": [], "meilleur": "X|Y|Z", "raison": ""}"""

CONSIGNE_QUESTIONS = """Ta réponse libre est figée : ne réécris pas `../libre/libre.json`.

Voici maintenant des gros plans d'endroits que la machine a marqués, sans te dire pourquoi. Pour chacun : y vois-tu un défaut ? Si oui, décris-le comme avant (où, largeur, ce qu'on voit, ce qu'on doit voir). Un endroit sans défaut se dit « rien ».
{items}

Puis, sur les tranches `t-390-01` et `t-1440-01` (le premier écran) : l'élément qui porte l'idée de la page se voit-il dès le premier écran ? Réponds oui, en partie ou non, et ce qui le cache, le réduit ou le repousse plus bas (D97).

Enfin, sans connaître la phrase d'idée de l'auteur (L15) : en une phrase, quelle idée singulière vois-tu portée par cette page (ou « aucune ») ?

Écris ta réponse dans `questions.json`, et rien d'autre :
{{"gros_plans": [{{"image": "", "defaut": false, "ou": "", "largeur": 390, "on_voit": "", "on_doit_voir": ""}}], "premier_ecran": {{"porte_idee": "oui|en partie|non", "pourquoi": ""}}, "idee_vue": "", "livrer": "oui|non"}}
`livrer` : ta réponse après ces gros plans, qu'elle change ou non.
"""


def _nav(p, w, h, page, css=None):
    pg = p.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
    pg.goto(Path(page).resolve().as_uri(), wait_until="load"); pg.wait_for_timeout(1200)
    if css:
        pg.add_style_tag(content=css); pg.wait_for_timeout(150)
    return pg


def tranches(b, page, dest, prefixe="t", maxn=MAX_TRANCHES):
    """Découpe la page entière en tranches d'écran. Rend {largeur: (n_tranches, partiel)}."""
    res = {}
    for w, h in LARGEURS:
        pg = _nav(b, w, h, page)
        im = Image.open(io.BytesIO(pg.screenshot(full_page=True))).convert("RGB"); pg.close()
        pas, y, n = int(h * 0.9), 0, 0
        while y < im.height and n < maxn:
            n += 1
            im.crop((0, y, w, min(y + h, im.height))).save(dest / f"{prefixe}-{w}-{n:02d}.png")
            if y + h >= im.height:
                break
            y += pas
        res[w] = (n, y + h < im.height)
    return res


def premiers(b, page, dest, prefixe):
    for w, h in LARGEURS:
        pg = _nav(b, w, h, page)
        Image.open(io.BytesIO(pg.screenshot())).save(dest / f"{prefixe}-{w}.png"); pg.close()


def vignette_et_sans_texte(b, page, dest):
    pg = _nav(b, 390, 844, page)
    im = Image.open(io.BytesIO(pg.screenshot())).convert("RGB"); pg.close()
    petit = im.resize((98, 211), Image.LANCZOS); gris = ImageOps.grayscale(petit).convert("RGB")
    v = Image.new("RGB", (98 * 2 + 12, 211), "white"); v.paste(petit, (0, 0)); v.paste(gris, (110, 0))
    v.save(dest / "vignette-390.png")
    for w, h in LARGEURS:
        pg = _nav(b, w, h, page, SANS_TEXTE)
        Image.open(io.BytesIO(pg.screenshot())).save(dest / f"sans-texte-{w}.png"); pg.close()


def selecteurs(txt):
    return [s for s in re.findall(r"(?<![\w-])(?:[a-z][a-z0-9]*)?(?:[#.][A-Za-z_][\w-]*)+|\b(?:h[1-6]|nav|header|footer|main|section|button|img|svg|figure|table|form)\b(?:[#.:][\w-]+)*", txt or "")]


def gros_plans(b, page, tribunal, dest):
    """Un gros plan par endroit marqué ALERTE ou QUESTION (sans la raison). Rend la liste (image, question)."""
    try:
        t = json.loads(Path(tribunal).read_text(encoding="utf-8"))
    except Exception:
        return []
    vus, out = set(), []
    for c in t.get("constats", []):
        if c.get("niveau") not in ("ALERTE", "QUESTION"):
            continue
        sels = selecteurs(c.get("ou", ""))
        ws = c.get("largeur") or [390, 1440]
        ws = ws if isinstance(ws, list) else [ws]
        for w in ws:
            h = dict(LARGEURS).get(w, 900)
            for s in sels[:1]:
                if (s, w) in vus:
                    continue
                vus.add((s, w))
                pg = _nav(b, w, h, page)
                try:
                    el = pg.query_selector(s)
                    bb = el.bounding_box() if el else None
                    if bb and bb["width"] > 2 and bb["height"] > 2:
                        x0, y0 = max(0, bb["x"] - 48), max(0, bb["y"] - 48)
                        clip = {"x": x0, "y": y0, "width": min(w - x0, bb["width"] + 96), "height": min(1400, bb["height"] + 96)}
                        nom = f"g-{len(out) + 1:02d}-{w}.png"
                        pg.screenshot(path=str(dest / nom), clip=clip, full_page=True)
                        q = c["ou"] if c["niveau"] == "QUESTION" else ""
                        out.append((nom, q))
                except Exception:
                    pass
                pg.close()
    return out


def preparer(a):
    from playwright.sync_api import sync_playwright
    D = Path(a.sortie); L = D / "libre"; R = Path(str(D) + ".reserve")
    for x in (D, R):
        shutil.rmtree(x, ignore_errors=True)
    L.mkdir(parents=True); R.mkdir(parents=True)
    refs = ""
    for i, r in enumerate((a.refs or [])[:2], 1):
        ext = Path(r).suffix or ".png"
        shutil.copy(r, L / f"reference-{i}{ext}")
        refs += f"Référence {i} (choisie par la personne : son principe, jamais son effet ni sa mise en page) : `reference-{i}{ext}`\n"
    partiel = ""
    try:
        with sync_playwright() as p:
            b = p.chromium.launch()
            if a.mode == "choix":
                E = Path(a.esquisses)
                shutil.copy(E / "planche.png", L / "planche.png")
                cle = dict(l.strip().split("=") for l in (E / "cle.txt").read_text().splitlines() if "=" in l)
                for lettre, fichier in sorted(cle.items()):
                    premiers(b, E / fichier, L, f"ecran-{lettre}")
                objet, taches, gabarit = "ces écrans", TACHES_CHOIX, GABARIT_CHOIX
            else:
                n = tranches(b, a.page, L)
                vignette_et_sans_texte(b, a.page, L)
                if any(v[1] for v in n.values()):
                    partiel = f"\nPage longue : tu en vois les {MAX_TRANCHES} premières hauteurs d'écran ; dis-le si cela t'empêche de juger."
                objet, taches, gabarit = "cette page", TACHES_CRITIQUE, GABARIT_CRITIQUE
                items = gros_plans(b, a.page, a.tribunal, R) if a.tribunal else []
                lignes = [f"- `{nom}`" + (f" : la machine pose cette question : {q}" if q else "") for nom, q in items] or ["- (aucun endroit marqué : réponds seulement `livrer`)"]
                (R / "consigne-questions.md").write_text(CONSIGNE_QUESTIONS.format(items="\n".join(lignes)), encoding="utf-8")
            b.close()
    except Exception as e:
        print(f"ŒIL : PANNE ({type(e).__name__}: {e}) : NON VÉRIFIÉ"); return 2
    if a.temoin:
        objet = "cette page" if a.mode != "choix" else "ces écrans"
        consigne = CONSIGNE_LIBRE.replace("tu n'as pas construit {objet}", "tu as construit {objet} toi-même ; critique-la")
    else:
        consigne = CONSIGNE_LIBRE
    images = ", ".join(sorted(x.name for x in L.iterdir() if x.suffix in (".png", ".jpg", ".jpeg", ".webp")))
    (L / "consigne-libre.md").write_text(consigne.format(objet=objet, brief=a.brief, refs=refs, images=images, partiel=partiel,
                                                         taches=taches, mots=MOTS_VIDES, gabarit=gabarit), encoding="utf-8")
    meta = {"mode": a.mode, "relation": "SAME-AUTHOR" if a.temoin else "UNINVOLVED", "page": str(a.page), "brief": a.brief}
    (R / "meta.json").write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
    print(f"ŒIL : appel 1 → agent neuf, dossier {L}, seul message : {L / 'consigne-libre.md'}\n"
          f"Puis : oeil.py figer {D}")
    return 0


def _empreinte(f):
    return hashlib.sha256(Path(f).read_bytes()).hexdigest()


def figer(D):
    D = Path(D); R = Path(str(D) + ".reserve"); f = D / "libre" / "libre.json"
    if (R / "libre.sha256").exists():
        print("ŒIL : déjà figé : un second gel est refusé (la réponse libre ne se réécrit pas)"); return 4
    try:
        json.loads(f.read_text(encoding="utf-8"))
    except Exception:
        print(f"ŒIL : {f} absent ou illisible : appel 1 NON VÉRIFIÉ"); return 2
    (R / "libre.sha256").write_text(_empreinte(f))
    Q = D / "questions"; shutil.rmtree(Q, ignore_errors=True); Q.mkdir()
    for x in R.iterdir():
        if x.name.startswith("g-") or x.name == "consigne-questions.md":
            shutil.copy(x, Q / x.name)
    meta = json.loads((R / "meta.json").read_text(encoding="utf-8"))
    if meta["mode"] == "choix" or not (Q / "consigne-questions.md").exists():
        print("ŒIL : regard libre figé ; pas de questions dans ce mode. Puis : oeil.py clore", D); return 0
    print(f"ŒIL : regard libre figé. Appel 2 → le même agent, message : {Q / 'consigne-questions.md'}\nPuis : oeil.py clore {D}")
    return 0


def clore(D):
    D = Path(D); R = Path(str(D) + ".reserve"); f = D / "libre" / "libre.json"
    if not (R / "libre.sha256").exists():
        print("ŒIL : jamais figé : lance d'abord oeil.py figer"); return 1
    if not f.exists() or _empreinte(f) != (R / "libre.sha256").read_text():
        print("ŒIL : libre.json réécrit après le gel : critique refusée, NON VÉRIFIÉ"); return 4
    meta = json.loads((R / "meta.json").read_text(encoding="utf-8"))
    libre = json.loads(f.read_text(encoding="utf-8"))
    q = {}
    if (D / "questions" / "consigne-questions.md").exists():
        try:
            q = json.loads((D / "questions" / "questions.json").read_text(encoding="utf-8"))
        except Exception:
            q = {"panne": "questions.json absent ou illisible"}
    out = {"mode": meta["mode"], "relation": meta["relation"], "exposure": "BLIND", "gout": "NON VÉRIFIÉ"}
    if meta["mode"] == "choix":
        out |= {"meilleur": libre.get("meilleur"), "meme_idee": libre.get("meme_idee", []), "idees": libre.get("idees", {})}
    else:
        dl = [d for d in libre.get("defauts", []) if (d.get("on_voit") or "").strip()][:3]
        dq = [g for g in q.get("gros_plans", []) if g.get("defaut")]
        out |= {"defauts_libre": dl, "defauts_questions": dq, "livrer_libre": libre.get("livrer"),
                "livrer_final": q.get("livrer", libre.get("livrer")), "trop_de_defauts": len(libre.get("defauts", [])) > 3,
                "panne_questions": q.get("panne"), "premier_ecran": q.get("premier_ecran"), "idee_vue": q.get("idee_vue") or (libre.get("une_seconde") or {}).get("idee") or ""}
    (D / "oeil.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    L = [f"# Œil neuf · {out['mode']} · REVIEWER-RELATION {out['relation']} · REVIEW-EXPOSURE BLIND · goût NON VÉRIFIÉ"]
    if meta["mode"] == "choix":
        L.append(f"Écran désigné : {out['meilleur']} ; même idée : {out['meme_idee'] or 'aucune'}")
    else:
        L.append(f"Regard libre : {len(out['defauts_libre'])} défaut(s) · après les gros plans : {len(out['defauts_questions'])} de plus · livrer : {out['livrer_libre']} → {out['livrer_final']}")
        L += [f"- [libre] {d.get('largeur', '')} px · {d.get('ou', '')} : {d.get('on_voit', '')} → {d.get('on_doit_voir', '')}" for d in out["defauts_libre"]]
        L += [f"- [question] {d.get('largeur', '')} px · {d.get('ou', '')} : {d.get('on_voit', '')} → {d.get('on_doit_voir', '')}" for d in out["defauts_questions"]]
        pe = out.get("premier_ecran") or {}
        if pe.get("porte_idee"):
            L.append(f"Premier écran, l'élément qui porte l'idée se voit : {pe.get('porte_idee')}" + (f" ({pe.get('pourquoi')})" if pe.get("pourquoi") else ""))
        if out.get("idee_vue"):
            L.append(f"Idée vue par l'œil en aveugle (L15) : {out['idee_vue']}")
        if out["panne_questions"]:
            L.append(f"Questions : NON VÉRIFIÉ ({out['panne_questions']})")
    (D / "oeil.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L)); return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    s = ap.add_subparsers(dest="cmd", required=True)
    p = s.add_parser("preparer"); p.add_argument("page", nargs="?"); p.add_argument("--brief", required=True)
    p.add_argument("--sortie", required=True); p.add_argument("--mode", choices=["critique", "choix"], default="critique")
    p.add_argument("--tribunal"); p.add_argument("--refs", nargs="*"); p.add_argument("--esquisses"); p.add_argument("--temoin", action="store_true")
    for c in ("figer", "clore"):
        s.add_parser(c).add_argument("dossier")
    a = ap.parse_args()
    if a.cmd == "preparer":
        if a.mode == "critique" and not a.page:
            ap.error("PAGE requise en mode critique")
        if a.mode == "choix" and not a.esquisses:
            ap.error("--esquisses requis en mode choix")
        return preparer(a)
    return figer(a.dossier) if a.cmd == "figer" else clore(a.dossier)


if __name__ == "__main__":
    sys.exit(main())
