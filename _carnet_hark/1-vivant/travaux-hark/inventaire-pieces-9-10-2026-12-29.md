# Inventaire pièces 9 (finition) et 10 (savoir servi + jurisprudence) — 29/12/2026, lecture seule

Chemins : `C/` = `DG-777/_carnet_hark/` (branche carnet-hark) ; `V/` = V1.8 dézippée (/tmp/v18, zip LOCAL R2026-11-25k). Rien n'a été modifié dans le dépôt.

## A. Éléments utiles

### Finition
1. Fiche atelier-finition, 6 sections (tour, lecture, retrait, defaut-geste, passe, parties-ordinaires) — `C/1-vivant/dg-v4/fiches/atelier-finition.md:4-39`. Preuve : test agent neuf v0/v1 (`C/4-archives/carte/test-agent-neuf-atelier-finition.md:2-9`), mais au banc 7 lot 2 B7 dernier (`C/3-preuves/bancs/etape7/lot2-atelier/resultats/RESULTATS.md:8,27`, sous coupes, atelier non joué). Gain NON PROUVÉ. ADAPTER : DIRECTION/STANDARD → Studio/Simple ; « au plus deux contre-versions » (l.19) à retirer.
2. Passe : « premier écran, objet de preuve, chaque section, par lots du plus visible au plus fin, recapture entre lots » ; « la passe n'ajoute aucune décision » ; « un relevé vide ne prouve pas la réussite » — `atelier-finition.md:30-31`. Non prouvé. PRENDRE comme ossature de la liste fixe.
3. Parties ordinaires : une seule propriété empruntée ; test logo et titre masqués ; bouton « action + canal » ; prix visible à un défilement près ; tu/vous tenu — `atelier-finition.md:36-38`. Non prouvé (correction Junior D62). PRENDRE.
4. GATE-C C1-C6 symptôme → geste — `V/design/produit/finition.md:15-22` ; « un critère absent déclenche son geste, puis une nouvelle capture ; aucun verdict » (l.26). Déjà réduit dans defaut-geste (l.24). PRENDRE via la fiche.
5. Table d'activation du craft, 19 lignes « signal → geste → réinspection » — `V/design/savoir/composition.md:48-70` (chaîne « signal visible → savoir → geste → modification → réinspection → garder/ajuster/retirer », l.48). Non mesuré. PRENDRE : source principale des déclencheurs.
6. `parcours.py finition` (signaux à seuils : rayons, familles, couleurs, teintes, chiffres non tabulaires, texte < 12 px, typo fine, gabarit, vide, contraste non textuel) — `V/scripts/parcours.py:551-607, 682-705`. Branché pour 2 gestes seulement (`C/…/outils/porte.py:561-574`). ADAPTER : remonter tous les signaux en alertes routées.
7. `parcours.py typo --corriger` — `V/scripts/parcours.py:2174-2204`. Mécanique. PRENDRE (déjà « à corriger », porte.py:649).
8. `check_render.py --baseline` : contrôle introduit / préexistant / disparu, « un défaut préexistant reste un défaut » — `V/scripts/check_render.py:25-29, 1234`. Codé, non branché. PRENDRE : socle du repli « dernière version saine » et de la Retouche.
9. Delta `verifier` « ce qui a changé depuis l'appel précédent » — `V/scripts/parcours.py:1868`. PRENDRE comme modèle de sortie entre deux lots.
10. Condition d'arrêt du polish (défaut dominant corrigé ou réservé ; une itération de plus ne changerait aucune relation visible) — `V/gouvernance/cloture.md:53-57`. PRENDRE comme borne.
11. Fraîcheur de la preuve : une preuve sur une version antérieure ne vaut pas pour la version livrée — `V/gouvernance/cloture.md:23-27`. PRENDRE pour la note.
12. Pièce 5 figée : signature jamais touchée sauf pour l'intensifier ; œil neuf nomme l'idée avant/après en gris et couleur ; lot qui casse = annulé ; passe courte « micro-copie et optique » — `C/1-vivant/propositions/architecture-ideale-2026-12-27-soir.md:84-91`. PRENDRE.
13. Défauts vus par les juges que la porte rate : cadres « Photo à fournir », dessins sans matière, bouton inerte qui paraît actif, titre cassé en 5 lignes — `RESULTATS.md:8,27,30`. Preuve : jugement aveugle (2 avis). PRENDRE comme déclencheurs visibles.
14. Pépite « Desktop et mobile : ratio, crop, point focal, zone sûre » — `C/1-vivant/dg-v4/reserve-v18.md:9`. PRENDRE (passe, recadrage).
15. Questions de critique en fin de livraison — `V/agent/repondre.md:27` (= `reserve-v18.md:11`). ADAPTER : optionnelles, en fin de note, sans attendre de réponse.
16. SOR-01 « Ce qui manque pour la vraie version… ce que la personne peut apporter » — `V/agent/repondre.md:24`. ADAPTER pour la tête de la note.
17. 4 leviers de polish (grain, halo, vignettage, noirs teintés) — `C/2-sources/sources-junior/polish-4-leviers-2026-12-23.txt:4-29`. LAISSER : marqueurs de convergence (D58, `C/2-sources/reserve-composition-finition.md:32,84`).
18. Recettes `lumiere-verre`, `details-composants` — `V/references/recettes.md:674,805`. LAISSER (prescrivent un aspect, D58).

### Savoir servi
19. Index du cœur (routes symptôme → fiche#section) — `C/1-vivant/dg-v4/index.txt:1-9`. Preuve : routage 6/6 (`C/3-preuves/bancs/routage/test-routage.md:13-19`). PRENDRE comme amorce ; manque les sorties machine.
20. 61 lignes « Signal. » des fiches — `C/1-vivant/dg-v4/fiches/*.md` (grep). Non prouvé un à un. ADAPTER : garder celles qui ont un symptôme observable (≈ 30) ; celles d'étape (« avant de choisir… ») vont au déroulé Studio.
21. Renvois déjà imprimés par la porte (« → etats-formulaire#mobile », « → typo#titre », « NON SIMULÉ → etats-formulaire#etats ») — `porte.py:478, 518, 525-527, 655`. PRENDRE et généraliser.
22. Gestes du détecteur (libellé + geste, sans fiche) — `C/…/outils/detecteur.py:224-233`. Preuve : contrôles 7 et 8, 2 défauts réels, 0 faux positif sur 40 pages (`RECETTE-DETECTEUR.md:30-43`, D65). ADAPTER : ajouter la fiche#section.
23. `ROUTES_SAVOIR` de check_render (« → savoir : … ») — `V/scripts/check_render.py:894-916` ; `plancher.md:88`. ADAPTER : traduire les codes SAVOIR/… en fiches (sinon renvoi mort).
24. `read_route.py --trouver` — `V/scripts/read_route.py:1070` ; greffon FICHE#section `C/…/outils/read_route_fiches.py`. PRENDRE comme recours quand aucun déclencheur ne correspond.
25. `journal_mobilisation.py` : « une route servie n'est pas une route lue, une route lue n'est pas appliquée » — `V/scripts/journal_mobilisation.py:9-11` (env DG_JOURNAL). PRENDRE : seul compteur possible pour « inutile en 20 runs ».
26. Hooks PostToolUse / additionalContext pour pousser une ligne au moment — `C/4-archives/carte/ecart2-poids.md:16-19`. Non vérifié hors Claude Code. ADAPTER (repli : sortie des outils).
27. Écart 2 : 57 routes jamais lues dont SOURCE alors que 2 runs ont raté leurs photos ; « non lu ≠ inutile » — `ecart2-poids.md:7,12`. PRENDRE comme argument du tirage au symptôme.
28. Recettes comportement (graphique, grand-chiffre, focus…) — `C/1-vivant/dg-v4/reserve-v18.md:16-480` ; 25 recettes `V/references/recettes.md`. ADAPTER : servies seulement par une ligne de déclencheur.

### Jurisprudence
29. Pièce 6 figée (cas, catégories, promotion, contrôle « cas caché + 0 faux positif », alerte d'abord, expiration, choix notés) — `architecture-ideale-2026-12-27-soir.md:93-100`. PRENDRE (plus précis que v3.1 l.37).
30. Précédent D65 : passage en alerte par défaut sur défaut réel + 0 faux positif ; retour en essai si alerte sur page propre — `C/1-vivant/decisions.md:133`. PRENDRE comme règle d'admission.
31. EVALUATION_CASE (brief, artefact, observations, corrections, final_limits, condition avec/sans, campaign.paired_case, evaluator.independence, blind, gain_claims) — `V/gouvernance/schemas/production_contracts.schema.json:9`. ADAPTER (champs, pas le schéma).
32. Contrat de gain réel (TASK, BASELINE, OBSERVATION, CONTEXT, LIMIT, OWNER, NEXT-REVIEW) — `V/maintenance/evolution.md:46-58` ; PILOT ≤ 5 à la fois (l.91) ; table « Retirer une section » (l.98-110). PRENDRE.
33. Réserve à 7 attributs (OWNER…EXIT-CONDITION) — `V/gouvernance/cloture.md:29-41`. ADAPTER (fusion avec 32).
34. I9 : apprendre ce que la personne corrige, pas ce qu'elle aime ; portée projet vs personne ; une contre-version au plus « selon vos choix » — `C/2-sources/I9-apprendre.md:12-16`. PRENDRE pour la catégorie goût.
35. Registre des corrections de Junior — `C/1-vivant/corrections-junior.md:3-12`. ADAPTER : amorce, ce sont surtout des corrections de méthode, à recatégoriser.
36. Corpus de 40 pages de bancs pour les faux positifs — `RECETTE-DETECTEUR.md:41`. PRENDRE comme « corpus propre » (à trier : pages jugées sans défaut).
37. Recherche : « retirer un composant par nouveau modèle » — `C/2-sources/recherche-2026.md:32`. PRENDRE (retest).

## B. Trous
1. Aucune copie de version : porte.py compte les tours (l.421) mais ne garde ni page ni mesure ; « dernière version saine » n'existe pas encore.
2. `--baseline` non branché : préexistant vs introduit invisible sur le rendu (portee.py compare la source).
3. Bouton ou lien inerte qui paraît actif, cadre vide visible, image de remplacement : aucun contrôle (B7).
4. Alertes porte sans route : tailles/couleurs, rayons, accents, collisions, milliers ; détecteur : aucune.
5. Codes SAVOIR/… de check_render non traduits en fiches.
6. Aucune section pour : métadonnées, cible ≥ 24 px, contraste non textuel 1.4.11 (« à faire », `reserve-composition-finition.md:25`).
7. Pas de journal de runs : « 20 runs », « servi », « utile » incomptables.
8. Pas de corpus « propre » validé ni de liste des modèles pour le retest.
9. Finition en Simple : v3.1 l.34 dit S et P, la fiche réserve la passe à DIRECTION.
10. Format de note absent (SKILL.md §6 décrit l'ancien checkpoint).
11. Juge du « meilleur » en repli non défini (règle 5 vs v3.1 l.35).

## C. Propositions — voir le reply (identiques).

## D. Conflits — voir le reply.
