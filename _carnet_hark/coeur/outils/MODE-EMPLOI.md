# Outils — mode d'emploi (lis ceci, pas le code)
Depuis le dossier de la skill (DG_JOURNAL=… si demandé). Code : 0 ok, 1 à corriger, 2 NON VÉRIFIÉ.
- `controle.py PAGE --mode app|site [--niveau lite|standard|direction] [--ref URL]… [--assert EXPR]… [--reset]` : porte, refs, médianes, traces ; 1 tour sur 3, 4e refusé (3) ; `--reset` : nouvelle page.
- Traces hors LITE, `traces.md` près de la page (`controle.py --traces FICHIER`) : « Références : URL ; URL », « Typo : police — raison », « Capture : x.png — constat concret », ou « absence — raison » (sauf Typo). Manquante = bloquant.
- `--assert "document.body.innerText.includes('312 500')"` : faux = bloquant.
- `read_route.py FICHE#section` : lit une section ; `--trouver TERME` : cherche.
- `parcours.py typo PAGE --corriger` : typo, avant le contrôle.
- `oeil.py PAGE --mode app|site --brief "…" --sortie DOSSIER` : œil séparé.
- Captures : `check_render.py PAGE --widths 390[,1440] --captures DOSSIER`.
Aide : `--help`.
- `detecteur.py PAGE.html` (D62) : alertes « personne n'a choisi », jamais bloquant ; par défaut marge latérale < 16 px à 390 px ; `--essai` ajoute faux gras, image < 2×, filets partout, valeurs de kit (recette : RECETTE-DETECTEUR.md).
- `detecteur.py` : `--mode site` ajoute les métadonnées (title, description, og:image, favicon).
