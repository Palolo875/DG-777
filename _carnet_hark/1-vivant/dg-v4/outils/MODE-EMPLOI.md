# Outils — mode d'emploi (lis ceci, pas le code)
Depuis le dossier de la skill (DG_JOURNAL=… si demandé). Code : 0 ok, 1 à corriger, 2 NON VÉRIFIÉ.
- `controle.py DOSSIER --etape E [--mode studio|retouche|simple] [--avant PAGE] [--zone Z] [--declare F]` (D85) : le tribunal machine. Porte (états compris), détecteur, vérité, portée (retouche), sujet --page (studio), fini, contrat, fidélité → tribunal.json et tribunal.md (introduit / préexistant / disparu). Sain = zéro bloquant, gardé dans rendus/sain/ ; bloquant au 3e tour de l'étape → retour au sain. Après le tour 3, un seul passage de vérification (D94) ; ensuite refus (3) et retrait des changements non vérifiés (rendus/non-verifie-E/). Statut comparé à la même étape ou à --base (D91) ; heure figée (D93). Plus de `--reset`.
- `oeil.py preparer PAGE --brief "…" --sortie DOSSIER [--tribunal tribunal.json]`, puis `figer`, puis `clore` : œil neuf en deux appels (D86). `duel.py poser|trancher|choix|trancher-choix` (`--statut`, `--palier`) : duel croisé, deux agents (D105, D114, D115).
- `finition.py DOSSIER debut|lot|trancher|revenir` : finition par lots bornés (D87, D105).
- `note.py DOSSIER [--sortie bulletin.md]` : note de livraison générée avec palier et étiquette du juge (D87, D114).
- Scripts du paquet V1.8 (hors ce dossier, décompressés par preparer.sh depuis le zip V1.8) : check_render.py (appelé par porte.py) et parcours.py ; read_route.py --trouver laissé (D103).
Aide : `--help`.
- `detecteur.py PAGE.html` (D62) : alertes « personne n'a choisi », jamais bloquant ; par défaut marge latérale < 16 px à 390 px ; `--essai` ajoute faux gras, image < 2×, filets partout, valeurs de kit (recette : RECETTE-DETECTEUR.md).
- `detecteur.py` : `--mode site` ajoute les métadonnées (title, description, og:image, favicon).

- `refs.py` (D95) : en sommeil, hors du tribunal (controle.py ne l'appelle pas) ; à réveiller seulement si un défaut réel le demande (D81 limite déjà à deux références). Format des exemples de la jurisprudence : FORMAT-EXEMPLE.md.
