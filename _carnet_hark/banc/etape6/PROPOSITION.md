# Banc étape 6 — PROPOSITION (23/12 00h45 WAT), aucun run avant le feu vert de Junior
Leçon de l'étape 5 : sur un motif public bien balisé (formulaire GOV.UK), le modèle seul fait 12/12 et la porte n'a rien à corriger. Ici, un brief ouvert, peu balisé, de vitrine de marque : là où le modèle seul retombe sur la modale (fond crème, police par défaut, hero centré à double bouton, grille bento, emojis, photos de banque).
Question : la skill (direction#diverger avec les 7 dimensions, typo, D2 « les références du brief sont la seule source de style ») bat-elle le modèle seul à l'aveugle, à moins de 2× la durée (D56) ?

## Bras
- A6 = modèle seul : consigne-A6.txt (calquée mot pour mot sur consigne-temoin-A.txt, brief, données et dossier changés).
- B6 = DG amélioré : consigne-B6.txt (calquée sur etape3/consigne.txt), skill installée par banc/palier1/preparer.sh (avec le greffon de délai references 15 s).
- P6 (modèle seul + porte, bloquants seulement) : seulement si porte.py sort ≥ 1 bloquant sur A6 (règle de l'étape 5).
Un run par bras, même traceur, web autorisé, aucune génération d'images.

## Brief (inédit, ouvert)
« Conçois la page d'accueil du site vitrine d'une petite marque de café torréfié. »
Données : donnees.md (même dossier). Pas de photo fournie : la page doit tenir sans image du produit ou avec un emplacement marqué.

## Critère (à figer avec la consigne)
1. Jugement aveugle, planche mélangée A6 / B6 (premier écran 390 et 1440, page entière) : au moins 2 juges, dont Junior pour le désirable (D28) ; classement et une phrase par juge. Clé dans le dépôt seulement après les verdicts, copiée aussi dans sauvegarde-hark/ sous un nom neutre.
   Ajout D58 (23/12) : chaque juge répond aussi, pour chaque page, à la question binaire « Livrerais-tu ça ? » (oui/non), en deux temps séparés : (a) juste et honnête (contenu, chiffres, états, accessibilité) ; (b) désirable et direction artistique. Raison : un modèle juge mal les défauts (AUV-Bench, arXiv 2609.34854 : diagnostic exact ≤ 24,7 %) ; un classement dit laquelle gagne, pas qu'elle est livrable (protocole Critlabs).
2. Relevés neutres hors porte, sans seuil (décrivent, ne décident pas) : police rendue (CDP), nombre de tailles et de couleurs au premier écran, présence d'un hero centré à double bouton, d'une grille de cartes égales, d'emojis, d'un fond quasi blanc chaud (#f5efe6 et voisins). Script indépendant de porte.py, écrit et recetté AVANT le run (une page modale-type et une page non modale faites main), comme à l'étape 5.
3. Garde-fous : porte.py 0 bloquant sur chaque livrable ; données justes (prix, adresses, horaires) ; aucun faux signe de preuve (avis, chiffres de vente inventés).
4. Coût : durée tracée de B6 ≤ 2× celle de A6 (D56) ; au-delà : « échec sur le coût », même si B6 gagne.
## Test de réfutation
- A6 ≥ B6 à l'aveugle chez Junior → direction, typo et D2 n'apportent rien de visible sur une vitrine ; on le consigne.
- B6 gagne mais dépasse 2× → gain réel, coût en échec : on cherche le levier de coût avant tout autre run.
