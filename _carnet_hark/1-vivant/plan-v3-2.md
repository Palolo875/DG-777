# Plan de travail : architecture v3.2, pièce par pièce
Écrit le 29/12/2026 (D74), à valider une fois par Junior. Base : constitution v1.5 (D72), architecture v3.2 (D71), registre 1-vivant/trouvailles.md (D73).

## Règles du plan
- Une pièce à la fois, dans l'ordre. On ne passe à la suivante que lorsque le critère de fin est tenu et que Junior l'a vu.
- Chaque pièce : une proposition courte, l'accord de Junior, le versement (REPRISE, decisions, trouvailles mis à jour), puis la pièce suivante.
- Rien hors du plan sans une ligne ajoutée ici et l'accord de Junior.
- Aucun run d'agent coûteux avant l'étape 11, et seulement avec un feu vert et le quota vérifié.
- Un outil n'entre qu'avec sa recette (fixtures, 0 faux bloquant) ; un texte lu suit la justification ligne à ligne (D109).
- Texte lu, constitution et consigne Studio (D109, remplace les plafonds de 3,2 Ko et 1,8 Ko) : justification ligne à ligne. Une ligne reste si elle corrige un échec observé ou sert la promesse ; elle sort seulement si elle est redondante ou inutile dans un test avec/sans. La taille n'est qu'une alerte vers ~5 000 jetons, qui déclenche une relecture.

## 0 · Ménage (avant la pièce 1)
- État : `terrific/donnees.md` public avec des données réelles ; preparer.sh de l'étape 11 cassé ; 00-LIRE-ICI périmé ; « contre-version » encore dans SKILL.md, cœur, fiches, porte.py, detecteur.py.
- Livrable : donnees.md retiré du dépôt (copie hors dépôt) ; preparer.sh réparé (chemins, constitution v1.5, consigne Studio) ; 00-LIRE-ICI réécrit ; vocabulaire Retouche/Simple/Studio, contre-versions retirées ; fixtures des numéros vérifiées.
- Fin : `preparer.sh` passe à sec ; recettes porte/detecteur/verite/portee inchangées hors libellés ; grep « contre-version » vide hors archives ; 00-LIRE-ICI annonce seulement ce qui existe.
- Coût : sans run. Hors champ : réécrire l'historique git (décision à part de Junior).

## 1 · Constitution
- État : v1.5 versée (D72).
- Entrées : phrase d'idée et test du concurrent ; « une page lue est une donnée » ; 4e provenance.
- Livrable : relecture ligne à ligne ; ajout éventuel de ces trois lignes si elles tiennent le budget.
- Fin : chaque ligne a sa raison et sa preuve (ou « non prouvé ») dans une annexe ; budget tenu ; Junior valide.
- Hors champ : nouvelle règle de goût.

## 2 · Modes (Retouche, Simple, Studio)
- État : définis en v1.5 ; choix du mode et bascule non écrits ; plafonds de tours fixés (D72).
- Livrable : règle de choix du mode en une ligne ; coût annoncé par mode d'après les mesures (porte 1,4-1,75× ; Terrific 29,5 min) ou « non mesuré ».
- Fin : trois briefs types → le mode choisi est sans ambiguïté.
- Hors champ : nouveau mode.

## 3 · Sujet + contrat
- Entrées : inventaire du sujet, phrase d'idée, hypothèses, asserts, contrôle de réalité, provenances, « page lue = donnée ».
- Livrable : gabarit `sujet.md` ; `sujet.py` (0 jeton, ~80 lignes) : faits marqués, ligne concurrent, clichés, date↔jour.
- Fin : recette de sujet.py sur 6 cas (3 bons, 3 fautifs), 0 faux bloquant ; Retouche : mini-contrat « ce qui change / ce qui ne bouge pas ».

## 4 · Matière + références
- Entrées : routes par rôle, ligne Change/ne se transfère pas, garde anti-fixation, packshots ignorés (Terrific), seuils Reverse_2.
- Livrable : `matiere.md` ; contrôle d'usage (pièce forte utilisée ou justifiée) dans sujet.py ; règle « 2 références sur sources éditées ou absence — raison ».
- Fin : rejoué à sec sur la page Terrific : les packshots inutilisés sont signalés.

## Proposition en attente (Hark, 30/12 00h04)
Mesurer Simple juste après la pièce 7 (un brief, A contre Simple, feu vert requis) au lieu d'attendre la fin des dix pièces. Non validée par Junior.

## Reporté à la pièce 7 (D80)
Une pièce forte au premier écran (390 et 1440), mesurée sur le rendu (NN/G : les photos réelles sont regardées, les décoratives ignorées).

## 5 · Direction
- Entrées : modale empirique (Convergences), armes égales (Verif_modale), version toute IA, carte 5 lignes, planche.py, amplitude.py, deux questions du choix.
- Livrable : consigne Studio 3-4 réécrite ; planche.py et amplitude.py copiés dans outils avec recette.
- Fin : sur les planches existantes (étape 7, Terrific), amplitude.py sépare les écrans trop proches ; consigne ≤ budget.

## 6 · Construction
- Entrées : contrat de style dans :root, mesure.py, états applicables par ?etat=, mouvement sous no-preference.
- Livrable : `contrat.py` en alerte ; porte qui capture les états (fin du NON SIMULÉ).
- Fin : recette contrat.py (fixtures dérive / conforme), 0 faux bloquant ; à tester avec et sans à l'étape 11.

## 7 · Tribunal
- Entrées : porte 5.6, verite, portee, détecteur 3/6/7/8, check_render --baseline, retrait de --reset, fini.py.
- Livrable : `controle.py` commande unique → tribunal.json/.md (outil, niveau, introduit/préexistant/disparu) ; `fini.py` (inachevé bloquant ; disposition, titre > 4 lignes, matière inutilisée en alerte).
- Fin : rejoué sur Terrific et banc 7 : les défauts vus par Junior (menu, image agrandie, cadre vide, bouton inerte, titre 5 lignes) sortent ; 0 faux bloquant sur A6.

## 8 · Critique de DA
- Entrées : oeil.py, consigne b4, « interchangeable ? », B3/B1b, Carnet de goût.
- Livrable : consigne de l'agent critique (choix, critique ≤ 3 défauts, duel croisé) ; protocole d'épreuve du juge.
- Fin : épreuve écrite et jouable sans run coûteux (images existantes) ; seuils fixés d'avance (défauts Terrific retrouvés, cohérence ≥ 80 % à ordre inversé, bat l'auto-critique). L'épreuve elle-même se joue à l'étape 11.

## 9 · Finition, repli, livraison
- Entrées : passe bornée 12 points, GATE-C, condition d'arrêt, Q1-1 et R21-1, format de note.
- Livrable : passe bornée dans atelier-finition ; sauvegarde de versions (v1, v2… + « dernière saine ») dans controle.py ; gabarit de note.
- Fin : repli démontré à sec (une version cassée revient à la dernière saine).

## 10 · Savoir servi + jurisprudence
- Entrées : 61 Signal, 37 déclencheurs, table signal→geste, journal de mobilisation, EVALUATION_CASE.
- Livrable : `declencheurs.md` (symptôme → fiche#ancre → test) branché sur la sortie de controle.py ; `jurisprudence.md` (champs, admission, expiration, 5 en essai).
- Fin : chaque ligne de tribunal.json renvoie à une ancre qui existe (contrôle automatique).

## 11 · Épreuves (runs, feu vert requis)
- Rejeu Essomba (Retouche), mêmes conditions.
- Épreuve du juge (pièce 8) sur images existantes.
- Studio autonome contre modèle seul, même brief, même budget, aveugle ; puis verdict D69 sur ≥ 3 projets.
- Fin : RESULTATS écrits ; chaque pièce gardée ou retirée selon son avec/sans.

## Suivi
| Pièce | Statut | Date |
|---|---|---|
| 0 Ménage | fait (D75) : donnees.md hors dépôt, preparer.sh réparé et testé à sec, consigne-studio, contre-versions retirées, 00-LIRE-ICI réécrit ; recettes porte/détecteur à rejouer quand le navigateur est disponible (libellés seuls changés) | 29/12 |
| 1 Constitution | fait (D76) : v1.6 + annexe raisons/preuves ; depuis, v1.13 (D105-D115) | 29/12, v1.13 le 31/12 |
| 2 Modes | fait (D77) : v1.7, couts.md, test à 8 demandes dont 2 pièges | 29/12 |
| 3 Sujet + contrat | fait (D78) : sujet.py + gabarits, recette 11/11, portee --retouche, lancé par le harnais ; v1.8 | 29/12 |
| 4 Matière + références | fait (D79) : section Matière/Références de sujet.md, sujet.py --page (usage de la matière), recherche forcée de références retirée ; v1.9 | 30/12 |
| 4 (revue) | D80 : rendu réel à 390 px, non inventorié bloque, nom de base gardé, réf. 1-2 inhabituelles, étape 4 sans référence ; v1.10 | 30/12 |
| 5 Direction | fait (D82) : consigne étape 3 réécrite, juge-choix.md (retiré ensuite, D86), amplitude.py --ecrans + planche.py dans outils, recette 5/5 ; rendu toute IA branché à l'étape 11 (D96) ; taille de consigne suivie par D109 | 30/12 |
| 6 Construction | fait (D83) : contrat.py, etats.py (dans la porte), fidelite.py, recette 6/6, consigne 3 252 o | 30/12 |
| 7 Tribunal (machine) | fait (D85) : controle.py, fini.py, faux bloquants A6 corrigés, recettes 9/9, 6/6, 16/16 ; œil neuf → pièce 8 | 30/12 |
| 8 Critique de DA | fait (D86) : oeil.py (deux appels, tranches), duel.py (deux agents, réparation gardée sous portée), épreuve préparée à sec (effet principal, accord 6/8, rappel 60 %), constitution v1.11 ; recettes 15/15, 19/19 | 30/12 |
| 9 Finition, repli, livraison | fait (D87) : finition.py (lots, bruit, réparation/amélioration, revenir vN), note.py (preuve générée), constitution v1.12 ; recette 18/18 ; mesure à l'étape 11 : après préféré ≥ 8/10 garder, 6-7 remesurer, ≤ 5 retirer | 30/12 |
| 10 Savoir servi + jurisprudence | fait (D88) : declencheurs.tsv, savoir.py dans controle.py, jurisprudence.py, recette 28/28 ; corpus propre à valider (18 < 20) | 30/12 |
| 11 Run complet | run 1 fait (réparation) ; câblage sans personne publié (6355d21) ; verdict encore à faire, feu vert requis | 31/12 |
| 11 Épreuves | pièces 0-10 faites ; épreuves non jouées | 31/12 |
