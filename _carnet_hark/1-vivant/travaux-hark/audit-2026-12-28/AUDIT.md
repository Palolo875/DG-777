# Audit du tri, des archives, de V1.8 et de DG v4 (28/12/2026 16h18, lecture seule)
Demandé par Junior le 28/12 16h14. Trois lectures parallèles ; aucun fichier du dépôt modifié. Une partie des constats a été traitée depuis (pièces 6 à 10, D83-D94) : voir « Depuis ».

## Tri et retri
- Tri du 27/12 (e77e79a) : 598 fichiers déplacés, aucun perdu (593 identiques, 5 scripts retouchés pour les chemins, 3 ajouts).
- Retri du 28/12 (425ebcb) : appliqué comme décidé ; seule perte voulue : les 9 images de 2-sources/references/ (c3669f1), copie hors dépôt.
- 4-archives/historique/sauvegarde-hark : 46 fichiers uniques (prompts A4/A5, consignes A6/B6, test_shots.py…) et 39 copies exactes (hachage md5 : hash-4-archives.tsv, script hash.py). Ne rien retirer.
- dg_carnet/ : entièrement redondant avec l'historique git (retrait possible, seulement avec l'accord de Junior).

## V1.8
- Le savoir est gardé : les fichiers les plus utiles au rendu vivent dans les 12 fiches de dg-v4 ; finition, images-et-sources, formes, 6 planches et 25 recettes dans 2-sources/v18-plafond.
- Les outils non : check_render, parcours, regard, read_route seulement dans le zip (MISE-EN-ROUTE.sh les dézippe dans /tmp/v18).
- Manquaient : table symptôme → geste (composition.md l. 50-70), liste des signaux de finition, format avant/après pour la jurisprudence, systeme-de-design.md (tokens).
- Doublons : 15 recettes dans reserve-v18 et v18-plafond ; lumiere-verre et details-composants (rayées par D58) présentes dans plafond sans mention.

## DG v4
- Tests : vérité, portée, contrôle (9/9, 18/18), couverture 61/61 : verts à l'époque.
- Conflits relevés : MODE-EMPLOI périmé ; compteur.py garde les budgets D5/D56 ; porte consomme un tour en panne ; preparer.sh prend les références hors dépôt.

## Depuis (31/12)
- Table symptôme → geste, signaux, journal servie : declencheurs.tsv + savoir.py (D88, D94).
- Format avant/après, registre : jurisprudence.py (D88).
- MODE-EMPLOI mis à jour en partie (D94) ; 00-LIRE-ICI mis à jour (31/12).
- Restent ouverts : outils V1.8 hors du dépôt (dépendance au zip) ; recettes en double ; compteur.py budgets ; dg_carnet.
