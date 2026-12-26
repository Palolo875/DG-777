# DG cible — classement en trois couches, v0 papier (26/12/2026 01h15 WAT, zéro run)
Sources classées : V1.8 R2026-11-25k (164 fichiers, statuts de carte/inventaire-v18.md), DG v4 (coeur/), coeur/reserve-v18.md, carte/reserve-composition-finition.md. Proposition de Hark validée par Junior (D64, 26/12 01h31). Rien n'entre dans une couche active sans banc gagnant (règle des réserves).

## Couche 1 — Contrôle (toujours, ≤ 2× ; D63)
- DG v4 actif : outils/porte.py, detecteur.py, controle.py, carte/asserts.md (tests tirés du brief, D20), refs.py (alerte seulement), compteur.py + mesure.py + medianes.py (mesure du coût).
- V1.8 : scripts/check_render.py (outil gardé), scripts/read_route.py (trace de lecture des routes), gouvernance/statuts.md (PASS / NON VÉRIFIÉ, à réduire à quelques lignes), produit/preuve-visuelle.md.
- Réserve → candidats détecteur (alerte d'abord) : 1.4.11 contraste non textuel ; demi-pixels, padding asymétrique, zone cliquable < taille visible ; cibles ≥ 24 px ; anti-exemples tableaux de bord (barre 0 % > 6 %, total ≠ somme, unité d'axe contraire, hausse contredite) = candidats 9 (ordre des barres) et 10 (total ≠ somme), écrits en essai le 26/12 ; 7 (barre ≠ valeur) et 8 (coupe) existent déjà en essai.
- Essai (detecteur --essai) : faux gras/italique, image < 2×, filets partout, valeurs de kit.

## Couche 2 — Savoir (servi par tâche, sans style imposé)
- DG v4 fiches : brief (hypothèses D18), identite, typo, donnees-micro, etats-formulaire, techniques, media-image.
- V1.8 « or » (lu si la tâche le demande) : savoir/identite, contexte, typographie, gout-et-tendances, composition, images-et-sources, techniques, systeme-de-design ; produit/interface, plancher.
- V1.8 lourd, par extrait seulement : formes/catalogue + choisir (73 Ko), savoir/fondements, connexions, styles (garde D2 : pas de style prescrit).
- Recettes : references/recettes.md (53 Ko, « à exploiter ») + 15 recettes de reserve-v18 ; une à la fois, quand on bute.
- Réserve à router ici : écriture d'interface explicite ; SVG (viewBox, currentColor…) ; font-display + licence Fontshare FFL ; pièges de composants ; hypothèses tableaux de bord (à faire → état → tendance → détail ; chiffre avec sa base) ; parcours.py polices (à la demande).

## Couche 3 — Pistes et finition (sur demande, prix annoncé ; D63)
- DG v4 fiches : direction, i3-studio, atelier-finition ; outil oeil.py (niveaux de gris).
- V1.8 : direction/diriger (CREATIVE-BOOT, MODAL/PARTI), cadrer, premier-objet, boucle (à inverser : esquisses puis finition), standard ; produit/finition, premier-rendu ; savoir/qualite-creative (49 Ko, par extrait) ; scripts/planche.py (planches aveugles = jugement hors agent), principes.py + 6 PNG (exemples annotés), regard.py, parcours.py mouvement.
- Réserve : ordre intention → tension → foyer → … → retenue ; point de vue par sacrifice ; tension assumée ; surface achevée ; test de trame, capture sans texte, prompt voisin ; modale + diverger sur ≥ 2 des 7 dimensions ; contrat de style vérifié au rendu ; alignement optique, trait parasite, détail signature ; leviers de polish image seulement.
- Apprentissage (D23 / I9) : carte/corrections-junior.md devient la mémoire de goût.

## Tranché (D64, Junior 26/12 01h31)
- charpente et sequence-sections : la règle de structure en couche 2, la divergence de charpente en couche 3.
- Mode simple : la couche 3 est optionnelle ; sans elle, une seule piste, sans esquisses.

## Hors run (gardé, consultable)
- V1.8 : SKILL.md, agent/chemins.md, agent/repondre.md (couvert par SKILL §6), gouvernance/* (principes, structure, travail, pipeline, verification, cloture, integrite, schémas, validateurs), guides/*, maintenance/*, references/* sauf recettes, scripts de test et de construction, supports/*, licences et métadonnées.
- Réserve : tirage externe, amplitude, D57, toasts / RTL / sombre, et la liste « Écartés ».
