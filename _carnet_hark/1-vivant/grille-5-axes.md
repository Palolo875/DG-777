# Grille unique de contre-relecture — 5 axes (fusion Hark + Junior, 22/12)
Pour une fiche, un outil ou un lot. Une ligne par axe : OK, ou la phrase ou la ligne exacte en cause et la correction en une ligne. Bloquant seulement si l'artefact change.
1. Fidélité et propriétaire unique : chaque phrase dit le sens de V1.8 R2026-11-25k ou porte sa décision (Dxx), fiches.py à 0 ; la règle n'existe qu'ici (couverture-fiches.md), ailleurs un renvoi d'une ligne.
2. Cohérence croisée : aucune contradiction avec le cœur, une autre fiche, les décisions D0-Dn ou les outils (même seuil, même mot, même mode).
3. Effets de bord dans les outils : un changement de porte.py, oeil.py, refs.py ou preparer.sh garde les fixtures au même verdict (sauf celle qui teste le changement) ; rien d'écrit dans la page ni dans V1.8 ; mesure ratée → NON VÉRIFIÉ, jamais un silence.
4. Autonomie réelle et cas limites : chaque section se lit seule et donne une issue quand l'outil, le réseau, la source ou la personne manquent ; commandes complètes avec leur chemin ; seuils chiffrés ou dits « point de départ ».
5. Plafonds et câblage : cœur ≤ 7 Ko, section ≤ 2 Ko, contre-versions ≤ 2 (D3), budget D5 ; chaque renvoi FICHE#section existe (preparer.sh, couverture.py) ; l'outil cité est copié dans le paquet de run.
