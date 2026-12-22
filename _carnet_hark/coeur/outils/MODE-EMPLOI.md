# Outils — mode d'emploi (lis ceci, pas le code)
Depuis le dossier de la skill ; préfixe DG_JOURNAL=… si demandé. Code : 0 ok, 1 à corriger, 2 NON VÉRIFIÉ.
- `controle.py PAGE --mode app|site [--ref URL]… [--assert EXPR]… [--reset]` : porte + refs + médianes en un appel. 1 tour sur 3 ; `--reset` pour une nouvelle page. 3 = 4e tour refusé.
- `--assert "document.body.innerText.includes('312 500')"` : test littéral JS, faux = bloquant.
- `read_route.py FICHE#section` : lit une section de fiche ; `--trouver TERME` : cherche.
- `parcours.py typo PAGE --corriger` : typo française, avant le contrôle.
- `oeil.py PAGE --mode app|site --brief "…" --sortie DOSSIER` : consigne + images pour l'œil séparé.
- Captures pleine page : `check_render.py PAGE --widths 390[,1440] --captures DOSSIER`.
Chaque outil : `--help`.
