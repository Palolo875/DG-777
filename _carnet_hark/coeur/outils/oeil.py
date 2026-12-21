#!/usr/bin/env python3
"""oeil.py — prépare le regard séparé (D34, I3) en branchant `parcours.py critique` de V1.8 sans le modifier.

Ajout I3 (20/12/2026) : à 390 px, une réduite à 25 % et sa version en gris (la réduite de V1.8 fait 360 px de large,
soit 25 % à 1440 mais 92 % à 390). En mode app, les vues bureau sont retirées : l'œil regarde l'écran tel qu'il est utilisé.
La consigne suit le cœur : questions fermées sur la vignette, 3 défauts localisés, vocabulaire observable, verdict fermé.

Usage : python3 oeil.py PAGE.html --brief "demande telle quelle" [--mode app|site] [--refs DOSSIER] [--v18 /tmp/v18z/scripts]
        python3 oeil.py PAGE.html --vignette-seule   (21/12 : vignette 390 à 25 %, couleur et gris, seule ; ni parcours.py,
        ni consigne, ni œil séparé : test en gris de donnees-micro.md, utilisable en STANDARD sans sortir de D34)
Aucun appel de modèle ici : le script prépare des images et une consigne pour un agent neuf.
"""
import argparse, shutil, subprocess, sys
from pathlib import Path
from PIL import Image, ImageOps

M, H_APP = 390, 844

CONSIGNE = """Tu es directeur artistique senior. On te montre un rendu, et seulement des images ; tu ne connais ni l'intention de son auteur ni ses justifications, et c'est voulu.

La demande était : « {brief} »

Images, dans ce dossier : {images}
Regarde-les dans cet ordre, en écrivant ta réponse à chaque étape avant d'ouvrir l'image suivante :
{etapes}

Ne lis aucun autre fichier du disque que ces images. Tu peux regarder deux ou trois vraies références du même type d'objet pour situer le niveau (en app : de vraies captures de produits, pas des pages d'accueil) ; dis lesquelles, et ce qui vient de ta mémoire.

Règle de langue : « propre », « premium », « moderne », « élégant », « cohérent » ne concluent rien seuls. Chaque fois, nomme la relation visible qui le fonde ou qui manque (proportion, contraste, rythme, alignement, matière).

Ta réponse (en français, une page au plus) :
- Les réponses aux questions de chaque étape, dans l'ordre.
- Trois défauts, chacun localisé (où, à quelle largeur) et vérifiable sur capture : ce qu'on voit, ce qu'on devrait voir après correction.
- Ce qu'il ne faut surtout pas toucher.
- Un verdict, un seul mot : LIVRER, CORRIGER (5 corrections au plus), REFAIRE (la direction ne tient pas) ou RECAPTURER (les images ne permettent pas de juger).

Écris ta réponse dans {sortie}, et rien d'autre.
"""

ETAPES_APP = """1. `1-sans-texte-390.png` (l'écran, texte masqué) : quelle idée se lit en une seconde, en une phrase ? Reste-t-il une décision de mise en page (oui/non) ? Sans image, données ni nom, cette structure pourrait-elle appartenir à 50 autres produits (oui/non, et ce qui la rend propre au sujet) ? Titre, sous-texte, bouton et image décorative alors que la tâche demande un outil : dis-le, c'est un échec.
2. `2-vignette-390.png` (le premier écran à 25 %, en couleur puis en gris) : où tombe la masse n° 1 ? Qu'est-ce qui s'écrase ou se confond en gris ? Au flou, la masse n° 1, l'ordre de lecture et les axes restent-ils lisibles (oui/non) ?
3. `3-ecran-390.png` (haute définition) : le texte confirme-t-il l'idée lue sans lui ?
4. `4-mouvement.png` : ce qui bouge, si cela sert l'idée, ou rien.{refs}"""

ETAPES_SITE = """1. `1-sans-texte-1440.png` (le premier écran au bureau, texte masqué) : quelle idée se lit en une seconde, en une phrase ? Reste-t-il une décision de mise en page (oui/non) ? Sans image, données ni nom, cette structure pourrait-elle appartenir à 50 autres produits (oui/non, et ce qui la rend propre au sujet) ? Titre, sous-texte, bouton et image décorative alors que la tâche demande un outil : dis-le, c'est un échec.
2. `2-reduite-1440.png` puis `2-vignette-390.png` (bureau réduit ; mobile à 25 %, en couleur puis en gris) : où tombe la masse n° 1 ? Qu'est-ce qui s'écrase ou se confond en gris ? Au flou, la masse n° 1, l'ordre de lecture et les axes restent-ils lisibles (oui/non) ?
3. `3-ecran-1440.png` et `4-ecran-390.png` (haute définition) : le texte confirme-t-il l'idée lue sans lui ?
4. `5-mouvement.png` : ce qui bouge, si cela sert l'idée, ou rien.{refs}"""


def vignette(page: Path, dest: Path):
    """Premier écran à 390 × 844, réduit à 25 %, en couleur et en gris côte à côte."""
    from playwright.sync_api import sync_playwright
    brut = dest.with_suffix(".brut.png")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": M, "height": H_APP}, device_scale_factor=1)
        pg.goto(page.resolve().as_uri()); pg.wait_for_timeout(1200)
        pg.screenshot(path=str(brut))
        b.close()
    im = Image.open(brut).convert("RGB")
    petit = im.resize((round(M / 4), round(H_APP / 4)), Image.LANCZOS)
    gris = ImageOps.grayscale(petit).convert("RGB")
    planche = Image.new("RGB", (petit.width * 2 + 12, petit.height), "white")
    planche.paste(petit, (0, 0)); planche.paste(gris, (petit.width + 12, 0))
    planche.save(dest); brut.unlink()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("page"); ap.add_argument("--brief")
    ap.add_argument("--vignette-seule", action="store_true", help="vignette 390 couleur + gris seule, sans œil séparé")
    ap.add_argument("--mode", choices=["app", "site"], default="site")
    ap.add_argument("--refs"); ap.add_argument("--sortie")
    ap.add_argument("--v18", default="/tmp/v18z/scripts")
    a = ap.parse_args()
    page = Path(a.page)
    if a.vignette_seule:
        dest = Path(a.sortie) if a.sortie else page.parent / f"vignette-{page.stem}.png"
        vignette(page, dest)
        print(f"Vignette (couleur | gris) : {dest} — à regarder soi-même ; ce n'est pas l'œil séparé.")
        return 0
    if not a.brief:
        ap.error("--brief est requis hors --vignette-seule")
    sortie = Path(a.sortie) if a.sortie else page.parent / f"oeil-{page.stem}"
    v18 = Path(a.v18)
    cmd = [sys.executable, str(v18 / "parcours.py"), "critique", str(page), "--brief", a.brief, "--sortie", str(sortie)]
    if a.refs:
        cmd += ["--refs", a.refs]
    if subprocess.run(cmd, capture_output=True, text=True).returncode != 0:
        print("parcours.py critique (V1.8) n'a pas abouti ; relance-le seul pour voir l'erreur.", file=sys.stderr); return 1
    img = sortie / "images"
    vignette(page, img / "2-vignette-390.png")
    refs = "\n5. `6-contre-references.png` : le rendu à côté des références, à la même hauteur ; situe le niveau dessus." if (img / "6-contre-references.png").exists() else ""
    if a.mode == "app":
        tmp = sortie / ".regard390"
        subprocess.run([sys.executable, str(v18 / "regard.py"), str(page), "--largeurs", str(M), "--hauteur", str(H_APP), "--sortie", str(tmp)],
                       capture_output=True, text=True)
        sans = tmp / f"sans-texte-{M}.png"
        if sans.exists():
            shutil.copy(sans, img / "1-sans-texte-390.png")
        shutil.rmtree(tmp, ignore_errors=True)
        for vieux in ("1-sans-texte-1440.png", "2-reduite-1440.png", "3-ecran-1440.png"):
            (img / vieux).unlink(missing_ok=True)
        (img / "4-ecran-390.png").rename(img / "3-ecran-390.png")
        (img / "5-mouvement.png").rename(img / "4-mouvement.png")
        etapes = ETAPES_APP.format(refs=refs)
    else:
        etapes = ETAPES_SITE.format(refs=refs)
    (sortie / "consigne.md").write_text(CONSIGNE.format(brief=a.brief, images=img.resolve(), etapes=etapes,
                                                        sortie=(sortie / "critique.md").resolve()), encoding="utf-8")
    print(f"Consigne : {sortie / 'consigne.md'}\nImages : {sorted(x.name for x in img.iterdir())}\n"
          "Lance un agent neuf avec la consigne pour seul message ; juge ensuite sa critique sur capture.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
