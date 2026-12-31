# Outils — mode d'emploi (lis ceci, pas le code)
Depuis le dossier de la skill (DG_JOURNAL=… si demandé). Code : 0 ok, 1 à corriger, 2 NON VÉRIFIÉ.
- `controle.py DOSSIER --etape E [--mode studio|retouche|simple] [--avant PAGE] [--zone Z] [--declare F]` (D85) : le tribunal machine. Porte (états compris), détecteur, vérité, portée (retouche), sujet --page (studio), fini, contrat, fidélité → tribunal.json et tribunal.md (introduit / préexistant / disparu). Sain = zéro bloquant, gardé dans rendus/sain/ ; bloquant au 3e tour de l'étape → retour au sain. Après le tour 3, un seul passage de vérification (D94) ; ensuite refus (3) et retrait des changements non vérifiés (rendus/non-verifie-E/). Statut comparé à la même étape ou à --base (D91) ; heure figée (D93). Plus de `--reset`.
- Traces hors LITE, `traces.md` près de la page (`controle.py --traces FICHIER`) : « Références : URL ; URL », « Typo : police — raison », « Capture : x.png — constat concret », ou « absence — raison » (sauf Typo). Manquante = bloquant.
- `--assert "document.body.innerText.includes('312 500')"` : faux = bloquant.
- `read_route.py FICHE#section` : lit une section ; `--trouver TERME` : cherche.
- `parcours.py typo PAGE --corriger` : typo, avant le contrôle.
- `oeil.py preparer PAGE --brief "…" --sortie DOSSIER [--tribunal tribunal.json]`, puis `figer`, puis `clore` : œil neuf en deux appels (D86). `duel.py poser|trancher|choix|trancher-choix` : duel croisé, deux agents.
- Captures : `check_render.py PAGE --widths 390[,1440] --captures DOSSIER`.
Aide : `--help`.
- `detecteur.py PAGE.html` (D62) : alertes « personne n'a choisi », jamais bloquant ; par défaut marge latérale < 16 px à 390 px ; `--essai` ajoute faux gras, image < 2×, filets partout, valeurs de kit (recette : RECETTE-DETECTEUR.md).
- `detecteur.py` : `--mode site` ajoute les métadonnées (title, description, og:image, favicon).

- `refs.py` (D95) : en sommeil, hors du tribunal (controle.py ne l'appelle pas) ; à réveiller seulement si un défaut réel le demande (D81 limite déjà à deux références). Format des exemples de la jurisprudence : FORMAT-EXEMPLE.md.
