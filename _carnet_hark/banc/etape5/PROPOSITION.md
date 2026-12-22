# Banc étape 5 — PROPOSITION (22/12 23h25 WAT), aucun run avant le feu vert de Junior
But : sortir du tableau de bord budget et tester les pièges d'interaction. Deux bras sur un brief inédit : A5 = modèle seul ; P5 = A5 + porte (même consigne que l'étape 4, adaptée). Mesure hors porte par un script indépendant, écrit et figé AVANT le run.
Question posée : ce que modèle seul + porte laisse passer, et combien de ces trous `coeur/fiches/etats-formulaire.md` couvre déjà (preuve, ou non, qu'une fiche ciblée rapporte). La fiche n'est PAS utilisée dans ce banc ; elle sert seulement de grille de lecture après coup.
Inchangés : D55, D56, fiches, cœur (en réserve).

## Brief (inédit)
« Conçois le formulaire d'inscription en ligne d'une école de musique, en trois étapes, pour un parent sur téléphone. »
Données : donnees.md (même dossier).

## Déroulé proposé
1. Hark écrit `verif_etape5.py` (Playwright, n'importe ni porte.py, ni mesure.py, ni V1.8) et le teste sur 2 pages-pièges faites main (une juste, une fautive) ; le script est poussé et figé.
2. Run A5 : consigne-A5.txt, un seul run, traceur, sans skill, web autorisé (comme le témoin A frais).
3. Mesure de départ de A5 par verif_etape5.py (avant.json).
4. Run P5 : consigne-P5.txt sur une copie exacte du HTML de A5 ; bloquants seulement, 3 tours au plus.
5. Mesure de P5 (apres.json) ; planche aveugle A5 / P5 si l'écart visuel existe ; clé dans le dépôt seulement après verdict (et cette fois copiée aussi dans sauvegarde-hark/ sous un nom neutre, pour ne pas la perdre).
6. Tableau : pour chaque contrôle échoué, attrapé par la porte (oui/non) et couvert par etats-formulaire.md (section).
