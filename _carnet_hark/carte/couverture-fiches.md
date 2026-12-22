# Couverture des micro-fiches (D42) — état au 2026-12-21

Règle : chaque ancre de l'index et chaque règle gardée par le tri (lots 1-4) a UN propriétaire (une fiche, un outil, le cœur), et une source V1.8 (fichier · section). Contrôle : `python3 coeur/outils/couverture.py` (code 0 = complet, 1 = trou).
Fiches prévues (coeur/fiches/, ≤ 2 Ko par section lisible seule) : brief, direction, charpente, i3-studio, sequence-sections, donnees-micro, typo, etats-formulaire, techniques, media-image, atelier-finition, identite (12).
Destinations hors fiche : cœur ; porte (porte.py + note D10) ; oeil.py ; refs.py (CONVERGENCE = données) ; outil V1.8 (parcours.py, read_route.py).

## A. Ancres de l'index → propriétaire

| Ancre (code V1.8) | Source V1.8 | Propriétaire |
|---|---|---|
| DIRECTION/EXTERNAL-START | direction/cadrer.md | brief |
| DIRECTION/FIRST-OBJECT | direction/premier-objet.md | brief |
| parcours.py references | scripts/parcours.py | outil V1.8 |
| BIBLIOTHEQUE/SELECT/Signaux | formes/choisir.md · Signaux + Test de trame | charpente |
| SAVOIR/CRAFT/CFT-01/Inventaire | savoir/qualite-creative.md · CFT-01 | i3-studio |
| DIRECTION/CREATIVE-BOOT (ancien code, redirigé, voir R) | direction/diriger.md | direction |
| DIRECTION/VISUAL_TARGET (ancien code, redirigé, voir R) | direction/diriger.md | direction |
| DIRECTION/DIVERGENCE | direction/diriger.md | direction |
| SAVOIR/TOOLS/CONVERGENCE | savoir/gout-et-tendances.md | refs.py |
| SAVOIR/IDENTITY | savoir/identite.md | identite |
| parcours identite | scripts/parcours.py | outil V1.8 |
| SAVOIR/TYPE | savoir/typographie.md | typo |
| SAVOIR/TYPE-VOIX | savoir/typographie.md | typo |
| SAVOIR/CRAFT/CFT-05 | savoir/qualite-creative.md · CFT-05 | donnees-micro |
| SAVOIR/CRAFT/CFT-03 | savoir/qualite-creative.md · CFT-03 (TXI-01) | media-image |
| BIBLIOTHEQUE/SEQUENCE | formes/catalogue.md | sequence-sections |
| BIBLIOTHEQUE/SECTIONS | formes/catalogue.md | sequence-sections |
| BIBLIOTHEQUE/MICRO | formes/catalogue.md | donnees-micro |
| SAVOIR/CONTEXT/Accessibilité | savoir/contexte.md | etats-formulaire |
| parcours recette controles | references/recettes.md | outil V1.8 |
| parcours recette reponse-courriel | references/recettes.md | outil V1.8 |
| SAVOIR/TECH/Adapter | savoir/techniques.md | techniques |
| ACTION/UI-UX-REALITY | produit/interface.md | etats-formulaire |
| SAVOIR/SOURCE/Routes | savoir/images-et-sources.md | media-image |
| DIRECTION/ASSET-ROUTE | direction/diriger.md | media-image |
| SAVOIR/STATE/États | savoir/composition.md | etats-formulaire |
| SAVOIR/TECH/Mettre | savoir/techniques.md | techniques |
| ACTION/ATELIER-EDITION | produit/finition.md | atelier-finition |
| parcours verifier | scripts/parcours.py | outil V1.8 |
| outils/oeil.py | _carnet_hark | oeil.py |
| SAVOIR/STATE/Vocabulaire | savoir/composition.md (13,5 Ko lus si appelée entière) | atelier-finition |
| SAVOIR/TECH/Traduire | savoir/techniques.md | techniques |

## R. Anciens codes de l'index → route actuelle (rebranchement final, 2026-12-22)

| Ancien code (index V1.8) | Sort au tri | Route actuelle |
|---|---|---|
| DIRECTION/CREATIVE-BOOT | prose coupée ; MODAL (1 ligne) et HON-03 gardés (tri l. 56-57) | direction#modale |
| DIRECTION/VISUAL_TARGET | coupé avec CADRES, SPECCED, RUN_CARD (tri l. 58) | direction#modale, direction#diverger (« direction ouverte ») |
| SAVOIR/STATE/Jugement | coupé, sans geste ; « finition » redirigé vers Vocabulaire (tri l. 23) | atelier-finition#passe |

Un agent qui trouve un de ces codes (read_route.py, ancienne trace) lit la route actuelle, pas la prose V1.8.

## B. Règles gardées par le tri → propriétaire unique

| Règle (ligne de tri-v18.md) | Source V1.8 | Propriétaire |
|---|---|---|
| CFT-00 revue sur capture, 4 questions (l. 8) | qualite-creative · CFT-00 | oeil.py |
| Substance, retenue ≠ vide (l. 10) | qualite-creative · CFT-00 | i3-studio |
| Inventaire + test du concurrent (l. 11) | qualite-creative · CFT-01 | i3-studio |
| CFT-02 : « un changement de couleur seul ne teste pas la structure » (l. 14) | qualite-creative · CFT-02 | direction |
| Cohérence ≠ harmonie, échelle et champ calme (l. 15) | qualite-creative · CFT-03 | i3-studio |
| Texte sur image, 3 lignes (l. 16) | qualite-creative · CFT-03 | media-image |
| Premier contact (l. 18) | qualite-creative · CFT-04a | etats-formulaire |
| Variable visuelle (l. 19) | qualite-creative · CFT-05 | donnees-micro |
| Valeur d'abord, fonds voisins, accent (l. 20) | qualite-creative · CFT-05 | donnees-micro |
| Écriture : concurrent, la page ne commente pas son design, budget de titre (l. 22) | qualite-creative · CFT-06 | typo |
| Silhouette, Élément de caractère, Partie ordinaire, Chiffres, Typo fine (l. 24) | composition · Vocabulaire | cœur |
| Surface (l. 25) | composition | atelier-finition |
| Marques de démonstration (l. 26) | composition | atelier-finition |
| Habillage de gabarit (l. 27) | composition | porte |
| Rayon, retenue du système, accent (l. 28) | composition | porte |
| États pertinents + RCV-01 (l. 30) | composition · États | etats-formulaire |
| TYPE-VOIX (l. 32) | typographie | typo |
| Garde-fou tnum, condition « colonnes et compteurs, pas en phrase » (l. 33) | typographie l. 15 | donnees-micro |
| Grand texte, équilibre d'un titre, lecture, échelle restreinte (l. 34) | typographie | typo |
| CONVERGENCE (l. 36) | gout-et-tendances | refs.py |
| Tenue d'un marqueur gardé (l. 37) | gout-et-tendances | atelier-finition |
| MOYENS (l. 38) | gout-et-tendances | cœur |
| DIVERGENCE 3 règles, sans % ni rangs (l. 53) | diriger | direction |
| « À armes égales » (l. 54) | diriger | direction |
| HON-03, atteindre avant de déclarer + accord et coût d'une génération (l. 56) | diriger · CREATIVE-BOOT | direction |
| Champ MODAL, 1 ligne (l. 57) | diriger · CREATIVE-BOOT | direction |
| ANCHOR-RESERVE, 1 phrase (l. 60) | diriger | media-image |
| ASSET-ROUTE, coût 3-4 générations (l. 61) | diriger | media-image |
| Calibration locale (l. 62) | diriger · DIVERGENCE | direction |
| Déclaration vue / non vue (l. 63) | diriger | direction |
| Vérité de la scène, artefact fictif dit (l. 64) | diriger · DIRECTION-ATELIER | media-image |
| Boucle d'édition, 6 signaux de réouverture (l. 65) | boucle | direction |
| Preuve d'état + effet de bord (l. 66) | boucle | etats-formulaire |
| Test de résilience visuelle (l. 67) | boucle | porte |
| FIRST-OBJECT réduit (l. 69) | premier-objet | brief |
| EXD-01 données cohérentes (l. 70) | premier-objet | donnees-micro |
| CTA honnête (l. 71) | premier-objet | etats-formulaire |
| REUSE, où lire l'antécédent (l. 73) | premier-objet | cœur |
| EXTERNAL-START (l. 74) | cadrer | brief |
| Prise de brief, contexte personnel sous accord (l. 75) | cadrer · BRIEF | cœur |
| CNT-01 contenu d'exemple (l. 76) | cadrer | brief |
| POSTURE : un vrai produit d'abord, pousser le geste (l. 78) | standard | i3-studio |
| Accessibilité « ce qui se décide en concevant » (l. 95) | contexte | etats-formulaire |
| Contextes à fort enjeu (l. 96) | contexte | brief |
| Identité (l. 97) | identite | identite |
| Adapter, Mettre, Traduire (l. 98) | techniques | techniques |
| Socle Chromium seul (l. 99) | techniques | porte |
| Chercher une méthode (l. 100) | techniques | techniques |
| Routes par rôle + calibration culturelle (l. 101) | images-et-sources | media-image |
| Provenance d'un asset généré (l. 102) | images-et-sources | media-image |
| Diriger une génération (l. 103) | images-et-sources | media-image |
| Vocabulaire observable (l. 107) | styles | i3-studio |
| Singularité, classique et expressif (l. 109) | fondements | i3-studio |
| SUPPORT/GRID/SCENE + filtre + DERIVE + pointeurs grille-* (l. 128, 142, 145) | catalogue, choisir | charpente |
| Test de support, test de scène (l. 129) | catalogue | oeil.py |
| SEQUENCE entière (l. 131) | catalogue | sequence-sections |
| SECTIONS (l. 132) | catalogue | sequence-sections |
| Objet du métier (l. 133) | catalogue l. 349 | i3-studio |
| MICRO (l. 134) | catalogue | donnees-micro |
| Parties ordinaires : intensité suit le moment + test logo masqué (l. 137) | catalogue · COMPONENTS | atelier-finition |
| Signaux + Test de trame (l. 138) | choisir | charpente |
| Table des 12 caractères (l. 139) | choisir · READ | i3-studio |
| SIGNATURE : pas de direction nouvelle sans écart nommable (l. 141) | choisir | direction |
| Thèse : structure tenue hors contenu idéal (l. 141) | choisir | porte |
| Non-généricité, silhouette (l. 148) | structure · GATE | oeil.py |
| Liste d'états (l. 148) | structure · GATE | porte |
| Atelier complet en DIRECTION seulement, intensification dans le max 2 de D3 ; STANDARD : défaut dominant corrigé et recapturé (lot 5) | finition · ATELIER-EDITION | atelier-finition |
| Variante typo : une voix qui a du caractère, pas une voix neutre facile à battre (lot 5) | finition · Garder se décide à l'atelier | direction |
| Matière observée, seulement si une matière est déclarée (lot 5) | finition · Matière observée | media-image |
| Passe de finition : ordre des lots + « un relevé vide ne prouve pas la réussite » (lot 5) | finition · Passe de finition | atelier-finition |
| Table C1-C6 réduite à défaut → geste (lot 5) | finition · GATE-C | atelier-finition |
| Démo remplie marquée exemple / état vide conçu = accueil au premier usage (lot 5) | interface · UI-UX-REALITY | etats-formulaire |
| Flux d'engagement (lot 5) | interface · UI-UX-REALITY | etats-formulaire |
| Hors web : médium réel → capacité → preuve propre → repli (lot 5) | interface · CAPACITY | techniques |
| DIRECTION : chaque esquisse tient le niveau au premier écran (lot 5) | premier-rendu · FIRST-RENDER | direction |
| HON-07 : une capture prouve le rendu, pas l'indépendance du jugement ni une tâche réussie (lot 5) | preuve-visuelle | porte |
| Profils de surface (quels contrôles selon le mode) (lot 5) | plancher · CONTROLES | porte |
| Contrôles non mesurés : saisie redondante, aide cohérente, authentification, glisser (lot 5) | plancher · CONTROLES | etats-formulaire |
| Contraste calculé, jamais à l'œil (lot 5) | plancher · POLICIES | porte |
| Nouvelle dépendance dans le livrable = accord (lot 5) | plancher · Inspection | techniques |

## C. Non trié
Lots 1-5 couvrent design/savoir, design/direction, design/formes, design/produit et gouvernance/structure.md. Hors lot (aucune ancre du cœur, décision de Junior 21/12 08h53) : agent/ (chemins 43 Ko, repondre 8,7 Ko), supports/ (~10 Ko). references/recettes.md est servi par parcours.py. Le reste de gouvernance/, maintenance/ et guides/ = atelier hors run (D19).

## D. Dépendance à V1.8
porte.py, oeil.py et l'index (parcours references, verifier, identite, recettes) exigent encore V1.8 dézippée (--v18). Le bras « DG amélioré » du banc embarque donc les scripts de V1.8, pas sa prose. À décider : garder ces scripts comme moteur, ou les extraire à leur tour.
