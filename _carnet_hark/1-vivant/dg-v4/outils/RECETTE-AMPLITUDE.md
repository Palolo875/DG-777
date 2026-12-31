# Recette amplitude.py --ecrans (D82, 30/12/2026)
But : avant le choix, dire si deux des trois écrans sont trop proches, ET laisser passer deux écrans vraiment différents (exigence de Junior, 30/12 00h44).
Règle : TROP PROCHES si charpente (premier écran 390 px, gris, flouté) < 0,10, quelles que soient palette et police. ALERTE, jamais bloquant ; une reprise.
Recette (test_amplitude.py, pages du banc 7 lot 2, marques fictives) : RÉUSSIE 5/5.
| Paire | charpente | attendu | vu |
|---|---|---|---|
| A7 ↔ A7 cosmétique (couleurs + police changées) | 0,00 | proches | proches |
| A7 ↔ P7 (12 lignes de différence) | 0,00 | proches | proches |
| A7 ↔ B7 | 0,235 | distincts | distincts |
| A7 ↔ F7 | 0,562 | distincts | distincts |
| B7 ↔ F7 | 0,542 | distincts | distincts |
Valeurs de charpente : celles des captures 390 px enregistrées avec les pages (A7 ↔ B7 = 0,235). Un rendu actuel peut différer (ici A7 ↔ B7 = 0,445, A7 ↔ F7 = 0,303) parce que les polices de repli installées changent les retours à la ligne : A7 demande Iowan Old Style puis Georgia, rendues ici en Liberation Serif ; le corps en system-ui est rendu en Noto Sans ; B7 demande Helvetica Neue, rendue en Arimo. B7 ↔ F7 reste 0,542. La recette ne vérifie que le classement (proches / distincts) et le seuil 0,10, pas la valeur exacte.
Limites : seuil tiré de 5 paires d'un seul lot, non prouvé ailleurs ; un titre réécrit (retour à la ligne différent) donne 0,36 à 0,51 sur la même charpente : valable seulement pour des écrans au même contenu, comme en Studio. Palette et police ne comptent pas : une variante cosmétique n'est pas un autre écran. Corrigé en copiant : les paires portent le chemin entier (deux accueil.html se confondaient).
planche.py : copié tel quel de l'étape 7 (signal de page plate, une question, pas un verdict), recette sur Terrific à faire quand ses esquisses seront hors dépôt et lisibles.
