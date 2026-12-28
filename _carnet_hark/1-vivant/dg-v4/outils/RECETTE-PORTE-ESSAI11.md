# Recette : porte 5.6 (28/12/2026), contrôles de l'essai 1 Terrific
Feu vert de Junior 28/12 15h37 (« réparer porte et son compteur »).

## Ajouts
- `--etape LABEL` : compteur de tours par page ET par étape (`.porte-<page>-<étape>.json`) ; un tour de remarques = une nouvelle étape ; plus de `--reset` dans le chemin studio. Sans `--etape`, comportement inchangé.
- Menu absent (site, BLOQUANT) : à une largeur, < 2 liens de navigation visibles au premier écran et aucun bouton d'ouverture (button, summary, aria-expanded, aria-controls, label dans header/nav), alors qu'une autre largeur en montre ≥ 2.
- Image agrandie (BLOQUANT si ×> 1,6 et ≥ 25 % de l'écran ; ALERTE si ×> 1,25) : taille rendue / taille naturelle (object-fit pris en compte), en px CSS ; images floutées exprès (filter: blur) exclues.
- Menu posé sur une photo (ALERTE) : lien de navigation du premier écran qui recouvre une photo ≥ 15 % de l'écran ; « pastille » ou « sans fond ». La porte ne voit pas les visages : l'œil tranche.

## Résultats (copies des rendus de l'essai 1, hors dépôt)
| Rendu | Attendu (vu par Junior) | Porte 5.6 |
|---|---|---|
| après phase 2 | menu sur la tête (1440), pas de menu mobile | menu absent 390 BLOQUANT ; menu sur photo ALERTE |
| après phase 3 | pas de menu mobile, photo floue | menu absent 390 BLOQUANT ; image ×1,83 BLOQUANT ; menu sur photo ALERTE |
| finale | corrigée | 0 bloquant (fond flouté exclu) ; menu sur photo ALERTE (voile en dégradé : à l'œil) |
- Compteur : `--etape remarques-9` → tours 1, 2, 3 puis refus du 4e ; une autre étape repart à 1.
- Non-régression : 61 fixtures, ancien et nouveau porte : 0 code de sortie différent. Nouveau bloquant « menu absent » sur 2 fixtures (portee-piege-l2, verite-piege-l2, dérivées de la page A7 du lot 2 : nav masquée à 390 sans bouton) : vrai défaut, déjà bloquées pour autre chose.

## Non couvert
« côte à côte » faux une fois empilé (phrase contredite par la mise en page) : relève de l'œil, pas de la porte.
