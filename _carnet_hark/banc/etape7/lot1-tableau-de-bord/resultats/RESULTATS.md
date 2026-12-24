# Banc 7, lot 1 (tableau de bord d'exploitation, Mbolo Express) — RÉSULTATS (clé révélée 25/12 00h45 WAT)
Clé : K = A7 (modèle seul), L = F7 (frontend-design), M = B7 (DG amélioré v4). P7 (A + porte) hors planche.

## Verdict (Junior, aveugle, « verdict final » 25/12 00h43) : K > L > M
- K = A7, 1er, livrable après petites retouches : seules barres semaine exactes (SVG 0,874 / 0,937 / 1,000 / 0,233), données justes, actions hiérarchisées. Retouches : filtres Akwa/Bonabéri masqués à 390 px, graphe semaine serré sur mobile. Faiblesse : DA SaaS classique.
- L = F7, 2e, pas livrable : meilleure DA et lisibilité métier (titre-synthèse, frise horaire, 38 motos, rail d'actions) ; barres aplaties par flex-shrink, blocs 912/247/125 non proportionnels sur mobile, Encaissements hors nav à 390 px, 5 boutons « Prendre en charge », phrase inventée (« Les motos ne peuvent plus charger normalement. »).
- M = B7, 3e, pas livrable : mentions d'honnêteté et échelles explicites, bons libellés d'action ; même bug flex-shrink (contredit sa légende « échelle 4 000 »), coupures « 18 / h » et « objectif < 5 / % », carte Livreurs orpheline à 390 px.
- Par rôle (premier message de Junior, 00h36) : studio L > K > M ; ingénieur K > M > L ; produit K > L > M. Ordre retenu : juste > coût > désirable. Aucune au niveau studio mondial.
- Juges : un seul verdict transmis, déclaré final par Junior ; règle 2/3 (GRILLE) non vérifiable séparément — à noter.

## Règle de victoire
Lot 1 remporté par A (modèle seul). B : 0 victoire sur 1 lot. Si B ne remporte pas le lot 2 → arrêt, lot 3 économisé (GRILLE).

## Mesures (durée départ → dernier livrable ; appels déclarés / tracés)
| Bras | Durée | Ratio / A | Appels | Porte (site) | Détecteur défaut / essai |
|---|---|---|---|---|---|
| A7 | 203,7 s | 1 | 16 / 5 | 1 bloquant (contraste #6b7178 sur #f4f3ef 4,44:1), 7 alertes | 2 / 3 |
| P7 | +110,3 s (A+P 314 s) | 1,54 | 8 / 8 | 0 bloquant (une ligne : --ink-3 → #696f76) | 2 / 3 |
| F7 | 257,8 s | 1,27 | 21 / 8 | 2 bloquants (contraste 4,42:1 ; texte sur dégradé 3,12:1) | 2 / 3 |
| B7 | 307,1 s | 1,51 | 20 / 10 | 0 bloquant, 2 alertes | 1 / 2 |
Coût D56 (≤ 2×) : tous dans le plafond.

## Ce que la porte n'a pas vu (constat, rien appliqué)
La porte donnait B7 à 0 bloquant et A7 à 1 ; les juges classent B7 dernier pour des défauts que ni la porte ni le détecteur ne mesurent : barres de graphique aplaties (flex-shrink) contraires aux valeurs et à la légende ; texte coupé en unités (« 18 / h ») ; carte orpheline et onglet hors nav à 390 px ; affirmation inventée ; libellés d'action répétés. Rejoint les anti-exemples de la réserve (section Tableaux de bord, 25/12). Piste à proposer à Junior : contrôle « hauteur rendue d'une barre ∝ valeur affichée » et « unité coupée ».

Relevés bruts : releves/ (porte-*.txt, detecteur-*.txt, horodatages de départ). Pages et captures : A7/, F7/, B7/, P7/.
