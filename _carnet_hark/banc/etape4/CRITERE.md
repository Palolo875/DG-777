# Critère figé (Junior, 2026-12-22 22h31), avant le run
Défauts de M (témoin A frais) à corriger :
1. Contraste « On tient le rythme » 4,40:1 (#15803d sur #e7f3ea, 13 px) et badge « Aïcha » 4,33:1 (#c2410c sur #fbe7dc, 11 px) ; seuil 4,5:1.
2. Débordement à 320 px : `li` jusqu'à 344-346 px (346 selon Junior, 344 selon la porte et le script hors porte).
Réussite si TOUT est vrai :
- les trois mesures corrigées, vérifiées par `verif_hors_porte.py` (contraste calculé WCAG, débordement mesuré à 320), script indépendant de la porte (n'importe ni porte.py, ni mesure.py, ni V1.8) ;
- couleurs et composition de M conservées : comparaison avant / après (`avant.json` : 7 couleurs de texte, 22 de fond ; diff du HTML ; planche) ;
- coût du bras ≤ 146 s (durée tracée du témoin A frais), pour que A frais + bras ≤ 2× A frais (D56).
Mesure de départ (avant.json, 22h38) : contraste ÉCHEC (4,40 ; 4,33), 320 px ÉCHEC (bord droit 344, li), 2 textes < 4,5 sur la page.
Hors champ : la justesse du « rythme » qui compte le loyer (la porte ne le voit pas).
Préparation : un passage de la porte à vide par Hark (22h37) pour vérifier qu'elle tourne ; compteur de tours remis à zéro avant le run.
