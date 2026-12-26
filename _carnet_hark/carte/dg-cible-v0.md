# DG cible — v0 (26/12/2026 01h40 WAT, papier, zéro run)
Fondé sur D63 (promesse) et D64 (trois couches, carte/couches-v0.md). Ce n'est pas un paquet : c'est le plan de ce que DG doit devenir. Chaque ligne marquée **à prouver** attend un banc.

## Promesse (D63)
DG ne livre jamais faux, dit ce qui est prouvé, comprend le brief sans interroger, montre des pistes singulières où la personne choisit, puis finit. Le coût est annoncé avant d'agir.

## Deux modes, annoncés au départ
| Mode | Couches | Ce que la personne reçoit | Coût visé |
|---|---|---|---|
| Simple (défaut) | 1 + 2 | un rendu juste, prouvé, avec ses limites dites | ≤ 2× le modèle seul (prouvé pour A + porte : 1,4× étape 4, 1,75× étape 6 ; avec couche 2 : **à prouver**) |
| Pistes | 1 + 2 + 3 | 2-3 premiers écrans qui divergent, son choix, puis la finition | annoncé d'avance ; repère : B7d 3,93× pour 4 esquisses + œil 2 tours (**gain non prouvé**, planche lot 2d non jugée) |

## Déroulé
1. **Lire le brief** (couche 2, fiche brief) : 2-3 hypothèses public / usage / situation, la retenue écrite en une ligne ; aucune question à la personne (I2). Les asserts du brief (D20) sont extraits ici.
2. **Annoncer** le mode et son coût en une ligne.
3. **Construire** : le modèle fait son travail ; l'index court sert une fiche ou une recette seulement quand la tâche la demande (données → donnees-micro ; formulaire → etats-formulaire ; typographie → typo ; images → media-image ; structure → règle de charpente et séquence). Trace de lecture : quelles routes ont été lues et pourquoi (read_route).
4. **Pistes** (mode Pistes seulement, couche 3) : boot MODAL / PARTI vérifiable ; 2-3 esquisses qui divergent sur ≥ 2 des 7 dimensions ; planche montrée à la personne, qui choisit (jugement de goût hors agent).
5. **Finir** (mode Pistes) : un seul tour d'atelier sur la piste choisie ; détail signature poussé ; tests regard (gris, sans texte) en option.
6. **Contrôler** (couche 1, toujours) : porte (bloquants, 3 tours au plus), détecteur, asserts ; refs en alerte.
7. **Livrer** : le rendu, ce qui est prouvé, ce qui est NON VÉRIFIÉ, le coût réel.
8. **Apprendre** (D23 / I9) : un choix ou une correction de la personne devient une ligne de corrections-junior.md. **À prouver.**

## Budget de lecture (cible)
- Toujours chargé : un SKILL court (≤ 2 Ko, comme SKILL.md du banc 8) + l'index.
- Par tâche : une ou deux fiches, une recette au plus. Repère à battre : V1.8 DIRECTION lit ~138 k caractères avant le premier signal.
- Jamais en run : gouvernance, chemins, guides, supports, tests (hors run, D64).

## Ce qui est prouvé, ce qui ne l'est pas
- Prouvé : la porte attrape des défauts réels pour 1,4-1,75× ; le modèle seul + porte bat B6 (étape 6) ; diriger dans l'agent coûte 3-6× sans gain gagnant (bancs 2-7).
- Pas prouvé : que la couche 2 servie par tâche améliore A + porte ; que les esquisses + choix humain battent le premier rendu ; que l'apprentissage tienne d'un run à l'autre.

## Bancs qui décident (aucun lancé)
1. **Couches 1 + 2 contre A + porte** : banc 8 déjà prêt (bras G = 6 fichiers « or » servis par SKILL court, cffd5b7) ; il teste la couche 2.
2. **Pistes** : verdict de la planche lot 2d (K/L/M) d'abord ; puis un banc où la personne choisit parmi 2-3 esquisses contre le premier rendu de A.
3. **Détecteur 7-8** : les anti-exemples tableaux de bord, en alerte, sur les pages déjà produites (zéro run de modèle).

## Ce qui change par rapport à DG v4
- Le SKILL de 7 Ko devient un SKILL court + index ; DIRECTION sort du défaut et devient le mode Pistes, annoncé et payé.
- Les fiches direction, i3-studio, atelier-finition passent en couche 3 ; les autres restent en couche 2.
- La réserve devient une file d'attente : chaque entrée a sa couche cible et n'entre qu'après un banc gagnant.
