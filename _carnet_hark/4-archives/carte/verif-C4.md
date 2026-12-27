# Vérif C4 (seuils de réduction), 2026-12-20 11h40
- Reverse_2 (25 nov) : 10 sites choisis par les AGENTS (runs 22-24), pas par Junior. Studios/culture : 1-4 tailles, 1-4 couleurs ; commerciaux : Vélo Bordeaux 7/7, Brooklyn 12/12. Runs 22-24 : 5-10 tailles, 4-6 couleurs, 9-11 axes. Reverse_2 : « le bon nombre dépend du niveau d'expression ».
- Cible EX-08 1-4 / 1-3 / 1-4 axes = registre studio généralisé.
- V1.8 parcours.py l.1341-1360 : verifier --refs compare déjà tailles, couleurs, échelle, mots 1er écran à la MÉDIANE des refs, alerte si ≥ 2×. Pas d'alignements. --refs utilisé aux runs 21,22,24,25,26 (pas 23).
- Seuils fixes V1.8 l.531 : tailles 6, couleurs_texte 5 ; décidé 04h31 : 5/4.
