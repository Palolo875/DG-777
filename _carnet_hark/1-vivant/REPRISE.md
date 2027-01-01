## POINT 1/1/2027 16h30 — travaux base V1.8 sauvegardés dans _travail_v18/ (branche travail-v18)
Fait : copie de sauvegarde de la base V1.8 et de son historique, des fichiers de tri et de l'état des décisions. Depuis le 1/1 à 15h26, le travail se concentre sur V1.8. Les points précédents sont conservés ci-dessous.
Reprise : [../../_travail_v18/REPRISE-V18.md](../../_travail_v18/REPRISE-V18.md).
Prochaine action : décision 3, fiche de direction (9 lignes de V1.8 ou 7 de D133) ; aucun run payant sans l'accord de Junior.

## POINT 1/1/2027 15h00 — sauvegarde : état des tests et notes de Junior
carnet-hark contient le plafond en entier : les décisions P1 à P13 (1-vivant/plafond/chantier-plafond.md ; D129 à D135 dans decisions.md), la grille, le bloc idée, les protections, la direction et leurs essais (plafond/essais-protections/). Les deux notes PDF de Junior du 1/1 sont dans 2-sources/sources-junior/plafond-*.pdf, avec leur texte.
Tests à 9e10faa, lancés dans l'ordre : 16 fichiers sur 17 passent. test_sans_personne.py a dépassé 10 min sans sortie, alors qu'une autre copie tournait en parallèle. Il n'a pas été relancé seul, à la demande de Junior. À relancer seul d'abord (cd _carnet_hark ; python3 -u 3-preuves/bancs/etape11-chemin-studio/test_sans_personne.py).
Limites connues : direction.py contrôle la fiche en fin de phase 1, après les premiers écrans, pas avant (P12) ; le chemin sans humain (sans-personne.py) n'automatise pas encore le choix sur texte, la fiche et le repli.
Prochaine action : relancer test_sans_personne.py seul, câbler le chemin sans humain, puis une preuve sur un brief réel ; aucun run payant sans l'accord de Junior.

## POINT 1/1/2027 12h40 — direction (P12, P13) appliquée en local, correction du duel d'idée (D133-D135), branche locale direction, zéro run
Fait : P12 et P13 de Junior appliquées dans DG v4 : fiche de direction en sept lignes dans idee.md avant le premier rendu, à la place de la carte A, B, C ; style d'abord pour la matière dessinée. Nouvel outil direction.py, appelé par verifier-phase.sh en fin de phase 1 quand idee.md existe. Correction d'application de P9 : le duel d'idée ne recale plus une idée visible et sans défaut parce que les deux juges préfèrent l'ordinaire (test écrit avant la correction). Dossier 1-vivant/plafond/ : chantier à jour, direction-plafond.md et sources-direction/.
Reste : le harnais autonome (sans-personne.py) prépare encore le choix entre les esquisses A, B, C ; le choix sur texte, la fiche de direction et le repli ne sont pas automatisés de bout en bout. Le contrôle de la fiche a lieu en fin de phase 1, après les premiers écrans de I et A, pas avant eux. Rien n'est poussé.
Prochaine action : revue par Junior de la branche direction, puis preuve à l'écran sur un brief réel ; aucun lancement payant sans l'accord de Junior.

## POINT 1/1/2027 11h15 — protections de l'idée et correction du harnais (D129-D132), branche locale protections, zéro run
Fait : décisions P8 à P11 de Junior ; DG v4 et ses outils appliquent le choix de l'idée sur texte, les idées conditionnelles et le repli (D129, D130 ; P9 amende D82), le registre demandes.md et la portée à l'écran (D131), le coût toute-IA et la question finale à l'œil (D132). Défauts 1, 2, 3, 4, 6, 7, 8, 9 corrigés ; défaut 5 tranché sans code (3-preuves/bancs/test1-studio-autonome/run-1/defauts-harnais.md). Dossier 1-vivant/plafond/ mis à jour.
Reste : le chemin autonome du banc garde aussi l'ancien choix entre les esquisses A, B, C (consigne-studio.md, phase 2) ; le choix sur texte et le repli ne sont pas automatisés de bout en bout dans sans-personne.py. Rien n'est poussé.
Prochaine action : revue par Junior de la branche protections, puis direction (L6 à L11) et preuve sur un brief réel ; aucun lancement payant sans l'accord de Junior.

## POINT 1/1/2027 09h56 — chantier plafond publié (papier, zéro run)
Dossier 1-vivant/plafond/ (LISEZMOI.md d'abord) : carte, recherche, grille validée (9 critères, trois choix), 14 leviers, essai de la grille sur Kola, bloc idée sur papier (Junior : F, B, puis rien ; même F « prometteuse, pas encore propre à Kola »). Décisions P1 à P7 dans chantier-plafond.md.
Prochaine action : protections (L12, L13, L15) avec correction des 9 défauts du harnais, puis direction (L6 à L11), puis une preuve sur un brief réel ; aucun lancement payant sans l'accord de Junior.

## POINT 1/1/2027 01h48 — bras V1.8 sur Kola
Run V1.8 mode DIRECTION décidé par Junior (01h12 lecture à sec, 01h17 run sans génération d'images) : 16,27 min écoulées, ~36 tours, ≈ 1,11× A (indicatif) ; 2 bloquants, 6 alertes (D128).
Aveugle levé : P = A (modèle seul), Q = V18 ; les deux juges machines préfèrent A, V18 ne gagne pas. Junior (avis informé, pas aveugle) trouve V18 la plus juste des trois, mais non livrable.
Leçon (n = 1, rien de prouvé) : ni v4 ni V1.8 ne bat le modèle seul sur le désir ; il manque la matière et l'idée. Piste : direction V1.8 + règles d'honnêteté et de finition de la v4.
Prochaine action : corriger les 9 défauts de run-1/defauts-harnais.md avant tout autre test ; aucun lancement payant sans l'accord de Junior. Détails : 3-preuves/bancs/test1-studio-autonome/run-1/kola-v18/RESULTAT.md.

## POINT 1/1/2027 01h06 — Kola tranché
Verdict aveugle de Junior : la page crème gagne nettement ; aucune des deux pages n'est au niveau studio. Aveugle levé : X = B (DG), Y = A (modèle seul) ; les deux juges machines préfèrent aussi Y (accord 1/1).
DG perd Kola ; garde de coût déjà échouée (3,14× > 3). Test 1 clos à 0/1 brief (arrêt D126, D127).
Prochaine action : corriger les 6 défauts de run-1/defauts-harnais.md, dont la nouvelle épreuve de rendu des titres, et réduire le coût avant tout autre test ; aucun lancement payant sans l'accord de Junior. Détails : 3-preuves/bancs/test1-studio-autonome/run-1/kola/RESULTAT.md.

## POINT 31/12/2026 23h59 — test 1 arrêté après Kola (D125, D126), branche carnet-hark
Fait : lectures à sec 1 et 2 (D123, D124), répétition à blanc, bras A en page complète (D125, protocole v4), puis le test sur Kola & Fils seul. B fini (phases 1-4, 0 bloquant) ; A : 4 bloquants d'accessibilité ; coût B 45,97 min contre A 14,64 min = 3,14× (garde 3× manquée, Kola non gagnable par DG). Arrêt décidé par Junior après Kola (D126). Juges machine du verdict rendus ; verdict aveugle de Junior en attente. Travaux d'analyse (branche revue/v1-13) regroupés ici.
Prochaine action : verdict aveugle de Junior sur Kola, puis publier pages, clé et avis dans run-1/ ; corriger les 5 défauts de run-1/defauts-harnais.md avant tout autre test. Détails : 3-preuves/bancs/test1-studio-autonome/run-1/REPRENDRE.md.

## POINT 31/12/2026 — travaux d'analyse sauvegardés, zéro run
Fait : travaux d'analyse sauvegardés dans 1-vivant/travaux-analyse/ (synthèse, inventaire vérifié des 39 pépites V1.8 réf. 164 fichiers, audit des sources + recherche web) ; rien appliqué au code.
Prochaine action : reprendre par 00-synthese.md.

## POINT 31/12 — corrections du protocole du test 1, avant tout jeu, branche revue/hygiene, zéro run
Fait : version 2 du protocole. Terrific retiré. Briefs : Kola & Fils, l'atelier, tableau de bord (étape 7, lot 1), chacun avec « Niveau Studio demandé. ». Garde de coût : durée et jetons, B ≤ 3× A ; lancements pour information seulement. D117 et D119 corrigées sur place, note datée.
Prochaine action : lecture à sec de la consigne Studio par un agent neuf (2 essais au plus), puis le test, seulement avec le feu vert de Junior et le quota vérifié.

## POINT 31/12 — protocole pré-enregistré du test 1 (D116-D122), branche revue/hygiene, zéro run
Fait : protocole du premier test « DG Studio autonome contre modèle seul » dans 3-preuves/bancs/test1-studio-autonome/PROTOCOLE.md, briefs d'une ligne dans briefs/. PROTOCOLE de l'étape 11 renvoie à ce texte et dit que « trois juges » ne vaut pas pour le test 1.
Prochaine action : lecture à sec de la consigne Studio par un agent neuf (2 essais au plus), puis le test, seulement avec le feu vert de Junior et le quota vérifié. Retrouver donnees.md et les photos de Terrific hors dépôt avant de jouer ce brief.

## POINT 31/12 — D112-D115 et câblage du mode sans personne (branche revue/v1-13, zéro run)
Fait : D112-D113 (Simple demandé explicitement vs choisi par l'agent) ; D114 (4 paliers de juge dont sans-juge « design non jugé ») ; D115 (juge recalé ne choisit jamais). Mode sans personne câblé : `preparer.sh --presence`, `sans-personne.py` + `test_sans_personne.py` (17/17), `verifier-phase.sh` (gardes et empreintes), `duel.py` (22/22), `finition.py`, `note.py` (`test_note.py` 5/5), `sujet.py` + gabarit (3 phrases d'idée), `MODE-EMPLOI.md` (0 écart), `PROTOCOLE.md` (section orchestrateur).
Prochaine action : revue et publication de `revue/v1-13` ; avant tout run, accord de Junior et quota vérifié.

## POINT 31/12 — constitution v1.13 (D105-D111), branche revue/v1-13, zéro run
Fait : règle unique du juge « choisir n'est pas certifier » (D105) ; règle 6 (D106) ; montée Simple → Studio (D107) ; règle 2 en hypothèse (D108) ; plafonds de taille remplacés (D109) ; trois lignes rendues (D110) ; budget de coût et arrêt (D111). Consigne Studio et PROTOCOLE alignés ; annexe-constitution-v1.13.md. preparer.sh sert v1.13.
Prochaine action : câbler le mode sans personne (harnais : oeil.py, duel.py, remarques sans personne) et aligner duel.py, finition.py, note.py sur D105. Rien sans accord. Pas encore fusionné dans carnet-hark.

## POINT 31/12 12h45 — D104 (Méthode 2-4) : revue de trouvailles terminée, zéro run
Prochaine action (feu vert et quota requis) : test agent neuf de la consigne studio (2 tests au plus), puis épreuve du juge (~94 appels), puis run 2. Rien sans accord.

## POINT 31/12 12h40 — D103 (section 10 de trouvailles, texte), zéro run
Sections 3-10 revues. Prochaine action : Méthode, bancs, coût (points 2-4, à sec).

## POINT 31/12 12h30 — D102 (arrêt du polish : pas de plancher), zéro run
Prochaine action : section 10 de trouvailles.

## POINT 31/12 12h25 — D101 (section 9 de trouvailles, texte), zéro run
Ouvert : plancher de bruit de l'arrêt du polish (bruit 0,0 % au run 1). Prochaine action : section 10 de trouvailles.

## POINT 31/12 12h00 — D100 (masque sans-texte couvre le SVG), zéro run
12/12 recettes vertes. Prochaine action : section 9 de trouvailles.

## POINT 31/12 10h10 — D99 (tâche « une seconde » de l'œil), section 8 close, zéro run
Reste : masque sans-texte qui laisse le texte dessiné dans les images/SVG ; test_savoir à relancer seul (n'a pas fini en 20 min). Prochaine action : section 9 de trouvailles.

## POINT 31/12 09h30 — D98 (section 8 : Carnet de goût LAISSÉ), zéro run
Restent en section 8 : aligner « cohérence ≥ 80 % » sur D86 (6/8 dans les deux ordres) ; comparer la consigne d'œil archivée b4 à oeil.py (à sec).
Prochaine action : ces deux points, puis section 9.

## POINT 31/12 04h40 — D97 (section 7, tribunal), zéro run
Fait : panne sans bloquant ne compte plus comme tour ; question « premier écran » à l'œil ; compteur.py hors de la boîte B. Recettes contrôle, œil, réparations, finition réussies.
Prochaine action : section 8 de trouvailles (critique de DA), puis 9, 10, puis Méthode 2-4.

## POINT 31/12 04h20 — D95 et D96 versés, zéro run
Fait : section 4 de trouvailles (D95 : sorte de référence, FORMAT-EXEMPLE.md, refs.py en sommeil ; seuils de sobriété réfutés à sec) ; sections 5-6 déjà couvertes (D82-D83) ; Méthode point 1 (D96 : toute IA indépendant, bras à l'aveugle aveugle.py, trois juges, naïfs prioritaires, brief.md commun).
À savoir : preparer.sh exige désormais SOURCE/brief.md (le dossier Terrific hors dépôt n'en a pas).
Prochaine action : Méthode points 2 (protocole agent neuf : 5 questions), 3 (biais restants du protocole), 4 (liste avant lancement) ; piste c de la section 3 attend un feu vert.

## POINT 31/12 04h00 — sauvegarde des travaux de Hark, zéro run
Fait : travaux-hark/audit-2026-12-28/ (audit du 28/12) et discussion-trouvailles-2026-12-31.md versés ; trouvailles.md : 24 statuts revus (pièces 6-10) ; 00-LIRE-ICI à jour (D1-D94, constitution v1.12, « Reprendre vite »). Test à sec piste b (fait utilisé) : réfuté (microtest/fait-utilise).
Discussion en cours : trouvailles.md section par section ; section 3 faite ; décision attendue : test de la piste c (œil, feu vert) ou section 4.
Prochaine action : selon Junior.

## POINT 31/12 03h15 — correctifs du run 1 tous versés (D89-D94), zéro run
Fait : 9 (servie par constat) et 3 (un passage de vérification après le tour 3, retouche non vérifiée retirée d'office). Toutes les recettes réussies.
Restent (de Junior) : valider le corpus propre (18 < 20) ; choisir 2 références ; quota mensuel ; réécriture de l'historique git. Preuves (feu vert + billing_status) : épreuve de l'œil, verdict A contre B (D69), mesure « après préféré ». Ménage : fiche atelier-finition ; 00-LIRE-ICI.
Prochaine action : run 2 (étape 11) pour vérifier les correctifs, ou l'épreuve de l'œil — à Junior.

## POINT 31/12 02h50 — correctif 2 versé (D93, avec réparation de D91), zéro run
Fait : heure figée pour tous les rendus (horloge.py) ; vérité classe « dépend de l'heure » en NON VÉRIFIÉ ; savoir servi remesure le geste d'une étape à l'autre (régression D91 réparée). Toutes les recettes réussies, finition et savoir comprises.
Restent à discuter : 3 plafond de 3 tours, 9 compte « servie » ; le reste comme au POINT 01h15.
Prochaine action : correctif 9 (servie compté par constat) en revue ; le 3 touche une règle de Junior.

## POINT 31/12 02h20 — correctif 8 versé (D92), zéro run
Fait : sujet.py accepte unité convertie et ordinal en lettres ; recettes sujet, contrôle, réparations réussies.
Restent à discuter : 2 heure affichée, 3 plafond de 3 tours, 9 compte « servie » ; le reste comme au POINT 01h15.
Prochaine action : correctif 2 (heure affichée) en revue.

## POINT 31/12 02h10 — correctif 4 versé (D91), zéro run
Fait : controle.py compare le statut à la même étape, --base au 1er tour, sinon « sans référence » ; finition.py et duel.py suivent. Recettes contrôle, duel, réparations, finition réussies.
Restent à discuter : 2 heure affichée, 3 plafond de 3 tours, 8 sujet.py « 1 kg »/« 1er », 9 compte « servie » ; le reste comme au POINT 01h15.
Prochaine action : correctif 8 (sujet.py, faux bloquants) en revue, puis 2, 3, 9.

## POINT 31/12 01h55 — correctif 1 versé (D90), zéro run
Fait : verite.py compare les dates comme faits, ne colle plus les cellules, lit l'unité sur la même ligne ; recette verite étendue (2 fixtures). Recettes vertes sauf finition et savoir, non conclues (coupées à 400 s).
Restent : 4 statut préexistant (prochain en revue) ; à discuter 2, 3, 8, 9 ; le reste comme au POINT 01h15.
Prochaine action : correctif 4 en revue.

## POINT 31/12 01h15 — ce qui reste (liste complète), zéro run
1. Correctifs du run 1 à proposer en revue : 1 verite.py compare le fait, pas la forme ; 4 « préexistant » comparé à la même étape. À discuter : 2 heure affichée, 3 plafond de 3 tours, 8 sujet.py « 1 kg »/« 1er », 9 compte « servie ».
2. À Junior : valider le corpus propre (18 < 20) ; choisir 2 références ; quota mensuel ; réécriture de l'historique git.
3. Preuves (feu vert + billing_status) : épreuve de l'œil (~94 appels) ; verdict A contre B (D69) sur ≥ 3 projets avec témoin ; mesures « après préféré ≥ 8/10 » et tirage du savoir servi.
4. Ménage : réduire la fiche atelier-finition.
Prochaine action : correctif 1 en revue. Bac à sable neuf : bash _carnet_hark/1-vivant/MISE-EN-ROUTE.sh. Run 1 hors dépôt : /workspace/work/e11/run1-B.

## POINT 31/12 01h00 — correctifs 5, 6, 7 du run 1 (D89), zéro run
Fait : sujet.py lit notes-agent.md ; note.py garde « NON VÉRIFIÉ » ; harnais : premier rendu complet et cout.txt. Artefacts sans donnée tierce du run dans run1/.
Restent (à proposer à Junior, rien fait) : 1 verite.py compare le fait et non la forme (dates, cellules voisines, unité par case) ; 4 statut préexistant comparé à la même étape ; 2 heure affichée ; 3 plafond de 3 tours ; 8 faux bloquants de sujet.py ; 9 compte « servie » par constat et non par tour.
Prochaine action : proposer 1 et 4 en revue.

## POINT 31/12 00h45 — run 1 complet fait (bras B seul, Terrific), zéro correctif versé
Résultats : 3-preuves/bancs/etape11-chemin-studio/run1/RESULTATS.md (12 cassures, les plus graves : verite.py trop strict sur la forme, contenu dépendant de l'heure, plafond de 3 tours, statut préexistant faux, sujet.py lit bulletin.md au lieu de notes-agent.md, note.py retire « NON VÉRIFIÉ »). Dossier du run hors dépôt : /workspace/work/e11/run1-B.
Prochaine action : proposer à Junior les correctifs 1, 5, 6, 10 (petits, sûrs) ; rien versé avant accord.

## POINT 31/12 00h05 — pièce 10 close (D88) ; PIÈCES ARRÊTÉES (Junior 30/12 23h38), zéro run
Fait : declencheurs.tsv + savoir.py (route et geste sur chaque constat, journal servie/suivie/efficace, tirage par règle et par run), jurisprudence.py (J001 Terrific, J002 D65 rejoué), recette 28/28.
Décision de Junior : plus de pièce. La suite utile est un run complet sur un vrai projet, qui montrera où le fil casse. L'archive lui est envoyée avant ce run.
Restent : corpus propre à valider (18 candidats < 20) ; fiche atelier-finition à réduire ; épreuve de l'œil.
Bac à sable neuf : bash _carnet_hark/1-vivant/MISE-EN-ROUTE.sh, puis recettes.
Prochaine action : run complet (étape 11) sur un vrai projet, seulement avec le feu vert de Junior et le quota vérifié (billing_status).

## POINT 30/12 23h20 — pièce 9 close (D87), zéro run
Fait : finition.py (lots bornés, bruit, réparation vérifiée, amélioration en proposition avant l'épreuve), note.py (preuve générée, version livrée seulement), constitution v1.12, harnais phase 4 → note.py ; recette 18/18. Dépendances : playwright + chromium, numpy (parcours.py V1.8), /tmp/v18 = zip de main dézippé.
Restent : réduire la fiche atelier-finition (vocabulaire, chemins) ; épreuve de l'œil ; mesure « après préféré » à l'étape 11 (≥ 8/10 garder, 6-7 remesurer, ≤ 5 retirer).
Prochaine action : pièce 10 (savoir servi + jurisprudence) en revue ; base travaux-hark/inventaire-pieces-9-10. Rien versé avant accord.

## POINT 30/12 15h45 — pièce 8 close (D86), zéro run
Fait : oeil.py (libre puis questions, gel), duel.py (deux agents par ordre ; réparation gardée si dans sa zone et sans bloquant), juge-choix.md retiré, constitution v1.11 ; épreuve du juge préparée à sec dans 3-preuves/bancs/etape11-chemin-studio/epreuve-oeil/ (dossiers hors dépôt : /workspace/work/e11/epreuve-oeil). Recettes toutes vertes.
Restent : jouer l'épreuve (≈ 94 appels, 18 pages à marquer et 12 comparaisons pour Junior ; accord d'abord) ; prix affiché après un clic non vu ; toute-ia/ à déposer.
Prochaine action : pièce 9 (finition, repli) en revue ; rien versé avant accord.

## POINT 30/12 09h15 — pièce 7 close (D85), zéro run
Fait : controle.py (tribunal unique, retour au sain), fini.py, porte (SVG, en-tête collant, --reset retiré, --sortie), vérité (date dérivée, ::before), harnais branché sur controle.py ; recettes vertes.
Prochaine action : pièce 8 (critique de DA, œil neuf) en revue ; base travaux-hark/inventaire-pieces-7-8 (sections œil et C). Rien versé avant accord.

## POINT 30/12 08h40 — banc étape 11 réparé (D84), zéro run
Fait : réparations de Junior + 3 corrections ; recettes 16/16 et 6/6 ; consigne 3 239 o.
Restent ouverts : duel du juge non scripté ; prix affiché après un clic non vu ; toute-ia/ à déposer avant la phase 1 (bras B).
Prochaine action : pièce 7 (tribunal) en revue ; puis feu vert run (billing_status d'abord).

## POINT 30/12 01h45 — pièce 6 close (D83), zéro run
Fait : contrat.py, etats.py (porte : fin du NON SIMULÉ), fidelite.py, recette 6/6 ; consigne Studio 3 252 o. check_render V1.8 : extrait du zip de main vers /tmp/v18s (DG_V18_SCRIPTS=/tmp/v18s/scripts).
Prochaine action : pièce 7 (tribunal : controle.py commande unique, fini.py) envoyée en revue, rien versé avant accord ; base travaux-hark/inventaire-pieces-7-8.

## POINT 30/12 01h05 — pièce 5 close (D82), zéro run
Fait : direction (toute IA rendue, juge séparé avec brief, règle « au moins aussi fini ET plus distinctif, deux ordres », amplitude.py --ecrans recette 5/5, planche.py copié). Navigateur installé dans l'espace de travail : recettes de rendu à nouveau possibles.
À faire : réduire consigne-studio (3 270 o) ; brancher le rendu toute IA au harnais. Prochaine action : pièce 6 (construction) envoyée en revue, rien versé avant accord ; base travaux-hark/inventaire-pieces-5-6 § pièce 6.

## POINT 30/12 01h00 — sauvegarde : travaux de Hark copiés dans 1-vivant/travaux-hark/ ; pièce 4 close (D79-D81, v1.10), zéro run
Pour reprendre en 5 min : 00-LIRE-ICI.md → ce POINT → plan-v3-2.md (tableau Suivi) → decisions.md (D78-D81) → trouvailles.md → travaux-hark/inventaire-pieces-5-6 pour la pièce 5.
Règles de travail : une pièce à la fois ; chaque pièce est d'abord ENVOYÉE EN REVUE (rôle, apport, attendu, gains, pourquoi, alternatives, avis franc + recherche externe si utile), rien versé avant l'accord de Junior ; zéro run avant l'étape 11.
Références : 2 par brief au plus, choisies par Junior, aux deux bras (D81). En attente : mesure de Simple après la pièce 7. Prochaine action : pièce 5 (direction), envoyée en revue avec avis, rien versé avant accord. Page Terrific réelle introuvable : le test l'a reproduite.

## POINT 30/12 00h25 — pièce 4 faite : matière dans sujet.md, sujet.py --page, constitution v1.9 (D79), zéro run
En attente : la mesure de Simple après la pièce 7 (proposée, non validée). Prochaine action : pièce 5 (direction), avec avis.

## POINT 30/12 00h15 — pièce 3 faite : sujet.py, gabarits, portee --retouche, constitution v1.8 (D78), zéro run
Prochaine action : pièce 4 du plan (matière + références : matiere.md, contrôle d'usage de la matière, règle des 2 références).

## POINT 30/12 00h00 — pièce 2 faite : constitution v1.7 + couts.md (D77), zéro run
Prochaine action : pièce 3 du plan (sujet + contrat : gabarit sujet.md, sujet.py et sa recette, mini-contrat de Retouche).

## POINT 29/12 23h55 — pièce 1 faite : constitution v1.6 (D76), zéro run
v1.6 + annexe des preuves (propositions/). Corrections de Junior intégrées. preparer.sh lit la v1.6.
Prochaine action : pièce 2 du plan (modes : règle de choix en une ligne, coût par mode).

## POINT 29/12 23h55 — étape 0 du plan faite (D75), zéro run
donnees.md hors dépôt ; preparer.sh réparé et testé à sec ; consigne-studio.md ; contre-versions retirées ; 00-LIRE-ICI réécrit. Recettes porte/détecteur à rejouer quand un navigateur est disponible (libellés seuls changés).
Prochaine action : pièce 1 du plan (relecture de la constitution v1.5 ligne à ligne, raisons et preuves en annexe).

## POINT 29/12 23h40 — plan de travail v3.2 (D74), zéro run
1-vivant/plan-v3-2.md : étapes 0 (ménage) à 11 (épreuves). En attente de la validation de Junior. Prochaine action : étape 0 (ménage), puis pièce 1.

## POINT 29/12 23h35 — registre des trouvailles (D73), zéro run
1-vivant/trouvailles.md : tout ce qui sert DG, pièce par pièce (où, preuve, statut). 2-sources/claude-suivi/ : 15 extraits de la branche Claude (Carnet de goût, Convergences, Reverse 1-2, Lot 20, Exploration, Pistes, Registre des runs, noms interdits, carte). Règle : chaque trouvaille entre le jour même.
Prochaine action : vocabulaire contre-version (D72 point 10), puis les lignes À REPRENDRE dans l'ordre des pièces, en commençant par la consigne de l'agent critique et son épreuve sur le Carnet de goût.

## POINT 29/12 23h20 — arbitrages D72, constitution v1.5, fiches alignées, zéro run
Inventaire des pièces 3 à 10 fait (sous-agents, lecture seule ; synthèse envoyée à Junior). Junior a délégué les 12 conflits (23h10) : tranchés dans 1-vivant/propositions/arbitrages-conflits-2026-12-29.md (D72). Constitution v1.5 (texte lu ≈ 3,0 Ko + Studio 1,5 Ko). Fiches alignées sur « compose sans » et l'image générée d'atmosphère : brief, media-image, direction, identite, sequence-sections (fiches.py : 0 défaut) ; consigne-pistes étape 11.
Branche claude/chat-session-bfv0no : à reprendre Carnet_de_gout (corpus pour juger l'œil), Convergences_observees, Verif_modale_esquissee, Reverse_1/2 (decompose.py), Lot_20, Exploration_systeme, Pistes_innovantes, Pistes_25_novembre (Q1-1, R21-1), Registre_des_runs, noms_interdits. Risque public : archives/Top20_references/*.jpg.
Reste à faire (D72 point 10) : vocabulaire contre-version dans SKILL.md, coeur-annote, atelier-finition, typo, porte.py, detecteur.py. Toujours en attente : retrait de terrific/donnees.md du dépôt public ; preparer.sh étape 11 ; 00-LIRE-ICI à réécrire. Outils proposés à écrire : sujet.py, contrat.py, fini.py, controle.py unique (tribunal.json), consigne de l'agent critique (3 modes) et son épreuve sur le Carnet de goût.

## POINT 28/12 23h55 — constitution v1.4 + architecture v3.2 (D71), zéro run
DG termine seul ; Pistes → Studio autonome (consigne Studio à part) ; critique sans personne par agent séparé, goût NON VÉRIFIÉ ; matière nommée par écran ; page finie + note (manques en tête). Fichiers : 1-vivant/propositions/constitution-v1.4.md, architecture-v3-2-2026-12-28.md (dessin v3.1 à redessiner).
Revue pièce par pièce : 1 constitution et 2 modes faites. Suite : 3 sujet + contrat.
À trancher : le test autonome s'ajoute-t-il au verdict A contre B de D69 ou le remplace-t-il ? À écrire : agent critique séparé. Runs (rejeu Essomba, Studio autonome) après feu vert et quota (remise 29/12 03h32).

## POINT 28/12 23h40 — constitution v1.3 (D70), zéro run
Revue de l'architecture v3.1 pièce par pièce avec Junior (rôle, apport, attendu, gains, pourquoi ce choix, alternatives). Pièce 1 (constitution) validée avec corrections → 1-vivant/propositions/constitution-v1.3.md (D70). Ablation règle par règle abandonnée.
Prochaine action : pièce 2, les trois modes (puis sujet + contrat, matière + références, direction, construction, tribunal, critique de DA, finition/contrôle final/repli/livraison, savoir servi + jurisprudence). Rejeu Essomba à lancer après feu vert et quota (remise 29/12 03h32).

## POINT 28/12 15h55 — porte 5.6 (réparations 1-2 de l'essai 1), zéro run d'agent
Feu vert de Junior 15h37. porte.py : --etape (compteur par page et par étape), menu absent (bloquant), image agrandie (bloquant > ×1,6 sur grande image, alerte > ×1,25), menu posé sur une photo (alerte). Recette : 1-vivant/dg-v4/outils/RECETTE-PORTE-ESSAI11.md (attrape les 3 défauts vus par Junior, finale à 0 bloquant ; 61 fixtures sans changement de code). consigne-pistes.md : porte avec --etape phase-N, jamais --reset. Non couvert : phrase de disposition fausse (œil).
Prochaine action (Junior tranche) : projets du verdict A contre B (≥ 3 entreprises, second juge) ou autre réparation (matière sous-utilisée en phase 1).

## POINT 28/12 15h35 — essai 1 Terrific JOUÉ (bras B seul, 4 phases), RESULTATS écrit
Feu vert de Junior 14h35. 29,5 min mesurées (~95 appels déclarés ; le bulletin déclare 85 min : coût déclaré non fiable). Vérité tenue (0 invention, 50 faits). Où ça casse : porte aveugle au menu sur visage / menu mobile absent / phrase de disposition fausse / image sur-agrandie ; compteur de tours de porte inadapté aux tours de remarques (2 --reset) ; matière sous-utilisée en phase 1 ; écarts de protocole sur les remarques. Détail : 3-preuves/bancs/etape11-chemin-studio/terrific/RESULTATS.md. Hors dépôt : /workspace/work/e11/b/ (captures, livrable). Le hors-dépôt e11 a été reconstruit le 28/12 14h35 depuis terrificcoffee.net et l'historique (425ebcb).
Prochaine action (Junior tranche) : réparations 1-2 (contrôles porte, compteur par phase) avant les projets du verdict A contre B ; second juge.

## POINT 28/12 14h15 — sauvegarde des travaux du 27/12 restés hors dépôt, zéro run
Versés (feu vert de Junior 27/12 15h58) : 2-sources/lectures-2026-12-27/ (4 lectures critiques : 2-sources, DG v4, V1.8 savoir, V1.8 système) et 3-preuves/test-logo/ (test d'échange sur 21 pages masquées : RESULTATS, masque.py, clé, verdicts, captures). Chacun a son LISEZMOI. Copie dézippée de V1.8 non versée (le zip est dans 2-sources).
Rien d'autre ne change : la reprise reste le point ci-dessous (essai 1 Terrific Coffee).

## POINT 28/12 11h40 (fin de séance) — REPRENDRE ICI
- Fait aujourd'hui : v3.1 figée (D68) ; verite.py et portee.py versés (recettes réussies) ; étape 11 préparée (D69) ; essai 1 = Terrific Coffee, préparé à sec.
- Hors dépôt (dépôt public), dans l'espace de travail Hark : /workspace/work/e11/terrific/ (photos, page actuelle) ; /workspace/work/e11/references-junior/ (les 9 références, retirées du dépôt le 28/12, encore dans l'historique git).
- Prochaine action, après feu vert de Junior et quota remis à zéro : bash 3-preuves/bancs/etape11-chemin-studio/preparer.sh /workspace/work/e11/terrific /workspace/work/e11/b B setter-marque.jpg arab-daily-affiche.jpg nexora-landing.jpg peloton-inscription.jpg, puis phase 1 (voir PROTOCOLE.md).

## POINT 28/12 12h00 — essai 1 préparé : Terrific Coffee, zéro run
Entreprise choisie par Junior (11h27) : Terrific Coffee. 3-preuves/bancs/etape11-chemin-studio/terrific/ : donnees.md + PREPARATION.md. Photos et page actuelle hors dépôt (dépôt public) : /workspace/work/e11/terrific/. verite.py corrigé (une fausse année passait en NON VÉRIFIÉ) ; page réelle 0 bloquant, faux prix et fausse année bloquent.
À signaler : le dépôt est public ; les 9 références de Junior (2-sources/references/) y sont, licences non vérifiées.
Prochaine action : run de l'essai 1 (bras B seul, 4 phases) après feu vert de Junior et remise à zéro du quota (29/12 03h32).

## POINT 28/12 11h40 — étape 11 (chemin studio) préparée à sec, D69, zéro run
3-preuves/bancs/etape11-chemin-studio/ : PROTOCOLE.md, consigne-pistes.md (2 035 o), consigne-temoin-A.md, preparer.sh, verifier-phase.sh (essai à sec du preparer réussi). D69 : essai 1 = réparation, bras B seul ; verdict sur ≥ 3 projets A contre B, même déroulé pour A, aveugle avec une personne qui n'a rien vu.
Quota (billing 11h17) : journalier 72 % (remise 29/12 03h32), mensuel 14 % (remise 28/01/2027) → runs à partir du 29/12.
En attente de Junior : choix de l'entreprise (Douala, bonnes photos publiques) ; second juge pour les projets du verdict ; feu vert du run.

## POINT 28/12 11h30 — portee.py versé (D68), recette réussie, zéro run
1-vivant/dg-v4/outils/portee.py + test_portee.py + 3 fixtures + RECETTE-PORTEE.md. Hors zone non déclaré = bloquant, déclaré = alerte. Étape 10 : L1 A et L2 A propres ; L2 C : 19 changements hors zone, 15 reliés au bulletin, 4 décrits en mots seulement (footer) → bloquants. À ajouter au mini-contrat de Retouche (proposition) : déclarer chaque changement hors zone avec son sélecteur ou sa valeur.
Suite fixée : 3) un seul essai du chemin studio sur une vraie entreprise avec photos.

## POINT 28/12 11h05 — verite.py versé (D68), recette réussie, zéro run
1-vivant/dg-v4/outils/verite.py (brouillon 2 : valeur liée à son unité) + test_verite.py + fixtures/verite-piege-l2.html + RECETTE-VERITE.md. Piège : 8 bloquants sur 10 inventions, les 2 autres (citation, nom) en NON VÉRIFIÉ ; 0 faux bloquant sur 6 pages réelles.
Suite fixée avec Junior (une chose à la fois) : 2) contrôle de portée en retouche ; 3) un seul essai du chemin studio sur une vraie entreprise avec photos.

## POINT 28/12 10h50 — architecture v3.1 FIGÉE (D68), zéro run
Base : 1-vivant/propositions/architecture-v3-1-figee-2026-12-28.md + architecture-v3-1.png / .py ; constitution-v1.2.md. Corrections de Junior avant gel (10h40) intégrées : machine après chaque tour de DA et dernière version saine ; « juste » jamais expiré, retest à chaque nouveau modèle ; sans personne, tours de DA sautés et goût NON VÉRIFIÉ ; ≤ 2× visé, à mesurer ; pages de studio = boussole ; règle 1 : pas d'image générée présentée comme photo.
Prochaine action possible : resserrer verite.py et le verser ; écrire le contrôle de portée ; fiches de référence ; liste des déclencheurs du savoir servi.

## POINT 28/12 10h30 — cible élargie au plafond, retri appliqué (projet Hark « Architecture v3 retouche »), zéro run
Cible (Junior 10h09) : rendus de haut niveau (DA, créativité, polish, fini), pas seulement vrais ou basiques. Discussion : le plancher (vérité, pas de casse) est construit ; le plafond vient de la matière, de références montrées, d'un choix sur rendu, de la critique de DA et du budget. Pistes devient le chemin « studio » ; Simple et Retouche restent économes ; pas de 4e mode. Plafond de coût à lever pour Pistes seulement (à acter).
Décidé par Junior (09h56) : la v3 reste ; entrent dans la boîte Machine le contrôle de vérité (chaque prix, chiffre, nom ou avis retrouvé dans le brief ou une source, jamais dans un fichier de l'agent ; reformulé = NON VÉRIFIÉ) et le contrôle de portée en retouche (avant/après). Contrat de style : à tester, tenu dans les variables CSS, avec et sans. Traces : seulement celles qu'on lit. Texte lu de la constitution v1.1 = 2 424 o (pas 3,5 Ko).
Brouillon verite.py écrit et essayé hors dépôt (étape 10 : 0 faux bloquant ; page piège : 5 bloquants, 3 non vérifiés ; trou : valeur comparée sans contexte). Non versé.
Retri appliqué (feu vert 10h27, tag avant-retri-2026-12-28) : voir propositions/retri-sources-archives-2026-12-27.md (correction : sauvegarde-hark n'est pas un doublon). Ajouts : 2-sources/references/ (9 références de Junior + lecture), 2-sources/v18-plafond/.
Prochaine action possible : resserrer verite.py (unité / mot voisin) puis le verser dans dg-v4/outils ; fiches de référence ; premier test d'une recette (Volta ou Nexora).

## POINT 28/12 03h30 — premier run réel fait : égalité sur la vérité (effet plancher), arrêt
4 retouches piégées (A modèle seul / C constitution + machine) sur les pages A7 des lots 1-2 du banc 7 : 0 fait inventé partout. Règle d'arrêt atteinte. Seul écart : Essomba C ~6 min contre ~1 min et retouche élargie (2 défauts préexistants corrigés), contre sa propre règle « change le minimum ». Détail : 3-preuves/bancs/etape10-premier-run/RESULTATS.md. Verdict visuel aveugle non fait.
Leçon : en retouche, le modèle seul n'invente déjà pas ; il faut des pièges plus forts (ou une autre mesure) avant de payer d'autres runs. Réserve mensuelle Hark à ~10 % jusqu'au 20/01/2027.

## POINT 28/12 01h40 — architecture v3 FIGÉE, premier run à décider (zéro run)
Base : 1-vivant/propositions/architecture-v3-figee-2026-12-28.md (+ architecture-v3-figee.png / .py). Trois modes (Retouche / Simple / Pistes), repli et sortie ÉCHEC, règle de fond « chaque pièce avec et sans elle, modèle seul témoin de l'ensemble » (D67).
En attente de Junior : (1) premier run proposé : modèle seul vs constitution + machine, 6 retouches avec piège de fait, 12 runs, pages des bancs 6-7 ; (2) amender D66 en « deux piliers, la vérité prime » ; (3) retri sources / archives (propositions/retri-sources-archives-2026-12-27.md, rien déplacé) ; (4) banc 9 : questions ouvertes (placebo, effet plancher, 24 runs), désormais après le premier run.
Prochaine action : feu vert de Junior → billing_status → choisir les 6 pages et écrire les pièges → run.

## POINT 27/12 22h30 — constitution v1.1 + banc 9 préparé à sec (zéro run)
Base actuelle : 1-vivant/propositions/constitution-v1.1.md (Junior v1 22h18 + retouches 22h26 + demi-phrase Retouche 22h30). Banc 9 : 3-preuves/bancs/etape9-constitution/PROTOCOLE.md (bras A / C / P placebo, 6 briefs, ablation par groupes). Discussion complète : 1-vivant/propositions/architecture-ideale-2026-12-27-soir.md. Junior : niveau visé haut (DA, craft, polish), pas un rendu de base.
Prochaine action : écrire le placebo, figer les 6 briefs, recetter le relevé des faits inventés ; run seulement sur feu vert après billing_status.

## POINT 27/12 20h05 — discussion « architecture idéale » (projet Hark « Architecture DG »), zéro run
Tout est dans 1-vivant/propositions/architecture-ideale-2026-12-27-soir.md (consignes de Junior, lecture de la promesse, D66, pièces 1-2, comparatif, idées neuves). D66 ajoutée à decisions.md : deux piliers égaux, Gouvernance + Design ; DG ne sert pas le goût personnel de Junior. Sources externes : 2-sources/sources-comparatif-2026-12-27.md ; carte V1.8 de Junior : 2-sources/carte-DG-V1.8-R2026-11-25k.html.
Pièce 2 figée avec les retouches de Junior (20h02). Pièce 3 figée avec les retouches de Junior (20h14) ; pièce 4 (tribunal) figée (20h21) ; pièces 5 et 6 figées (20h36, 21h15) ; constitution v1.1 (1-vivant/propositions/constitution-v1.1.md, retouches de Junior 22h26 : ambition haut niveau DA / craft / polish, coût d'après mesures fournies, règle 7 page neuve + élément portant l'idée, ablation par groupes) = base actuelle sur « dès la première proposition » et « bon studio » ; puis assembler l'architecture complète. Non tranchés : réécriture de la promesse, « désirable » en 3 étages, constitution à revalider avec D66.

## POINT 27/12 13h20 — tri du dépôt + sauvegarde (projet Hark « Inventaire du dépôt DG »)
Dépôt trié en 4 tas (e77e79a, validé par Junior 13h14) : 1-vivant (ex-coeur/ → 1-vivant/dg-v4/), 2-sources (zip V1.8 LOCAL R2026-11-25k copié de claude/livraison), 3-preuves (ex-banc/ → 3-preuves/bancs/, RESULTATS-bancs.md), 4-archives. Index : _carnet_hark/00-LIRE-ICI.md. Les chemins cités plus bas dans ce fichier sont les ANCIENS : lire avec la table de 00-LIRE-ICI.
Discussion d'architecture du jour : 1-vivant/propositions/architecture-2026-12-27.md + schéma (non tranchée, mise de côté).
Mis de côté par Junior : banc 8, planche K/L/M (lot 2d), relecture de DG cible v0, schéma du 27/12.
Hors dépôt (espace Hark) : detecteur-B7d-scelle.txt seul, volontairement non versé (scellé jusqu'au verdict lot 2d) ; cle-lot2d.txt perdue, reconstructible depuis 3-preuves/bancs/etape7/lot2-atelier/resultats-B7d/.
Petite dette : couches-v0.md dit encore « 7–8 » pour les anti-exemples (lire 9-10).
Pour reprendre : lire 00-LIRE-ICI.md, puis ce point, puis 1-vivant/decisions.md (D63-D65).

## POINT 26/12 02h15 — D65 : détecteur 7 et 8 par défaut, 9-10 en essai (délégué par Junior)

## POINT 26/12 02h10 — détecteur : contrôles 9-10 en essai, 7-8 à trancher
9 ordre des barres et 10 total ≠ somme écrits (essai), fixtures 4/4 ; corpus 40 pages : 0 alerte. 7 : 2 défauts réels, 0 faux positif ; 8 : B7 lot 1 + 3 pages à retours réels. Proposition : 7 et 8 par défaut. Page B7d : résultat scellé hors dépôt (/workspace/work/e7/hors-depot/detecteur-B7d-scelle.txt) jusqu'aux verdicts lot 2d. Junior tranche.

## POINT 26/12 01h45 — DG cible v0 (projet Hark séparé, zéro run)
D64 : trois couches validées par Junior (carte/couches-v0.md) ; charpente/séquence : règle en couche 2, divergence en couche 3 ; mode simple = couches 1 + 2. DG cible v0 écrit : carte/dg-cible-v0.md (deux modes, déroulé en 8 étapes, budget de lecture, bancs qui décident). Prochaine action : Junior relit DG cible v0 ; bancs possibles : banc 8 (couche 2), verdict lot 2d (pistes), détecteur 7-8 sans run de modèle.

## POINT 25/12 23h30 — discussion « architecture idéale » (projet Hark séparé)
Lot 2d et banc 8 (prêt à sec, cffd5b7) mis de côté par Junior. D63 : promesse révisée (carte/decisions.md). Suite : classer V1.8, réserves et DG v4 en 3 couches (contrôle / savoir servi par tâche / bibliothèque), puis « DG cible » v0. Aucun run.

## POINT 25/12 22h00 — REPRENDRE ICI (sauvegarde complète, tag sauvegarde-2026-12-25-soir)
État : banc 7 arrêté après le lot 2 (B 0 victoire sur 2 : lot 1 A > F > B ; lot 2 F > A > B, verdict final ; second avis A > F > B). Lot 3 économisé. Résultats : banc/etape7/lot1-tableau-de-bord/resultats/ et lot2-atelier/resultats/ (pages, captures, traces, relevés, clé).
En cours : lot 2 rejoué par B7d en DIRECTION complète, sans coupes (proposition de Junior 25/12 20h44). 790 s = 3,93× A7 ; porte 0 bloquant ; 4 esquisses rendues, œil 2 tours. Planche re-lettrée K/L/M (A7, F7, B7d) envoyée, NON JUGÉE ; clé hors dépôt (/workspace/work/e7/hors-depot/cle-lot2d.txt), reconstructible par comparaison avec lot2-atelier/resultats-B7d/ si l'espace de Hark est perdu. Consigne : lot2-atelier/consigne-B7d.txt.
Prochaine action : verdicts sur la planche lot 2d → révéler → lot2-atelier/resultats-B7d/RESULTATS.md. Question : la DIRECTION complète change-t-elle le classement de B, et à quel coût (> 3×) ?
Ouvert (Junior tranche) : réduction de DG à porte + détecteur refusée pour l'instant (25/12 11h27) ; D62 (3)(4) options A et B mises dans B7 et perdantes → retrait prévu par D62, ou resserrer « jamais de cadre vide » ; router 6 entrées des réserves (surface achevée, écriture d'interface, trait parasite, détail signature, recette graphique, contrat de style) ; copie de reserve-v18.md dans le dossier skill par banc/palier1/preparer.sh l.20 (garder ou retirer) ; contrôles 7-8 du détecteur : défaut ou essai.
Inédits restants (carnet relu 25/12) : F + porte, contrat de style vérifié au rendu, détail signature au checkpoint.
Sandbox : playwright, numpy, pillow à réinstaller si absents ; porte : DG_V18_SCRIPTS=<scripts V1.8 dézippés du zip R2026-11-25k> ; mesurer la porte sur une COPIE de la page (le compteur de tours est dans le dossier du livrable).
Détail du rejeu : Proposition de Junior 20h44, feu vert « Lance » 20h46. Consigne : banc/etape7/lot2-atelier/consigne-B7d.txt (skill B7 identique octet pour octet). Non inédit (brief déjà jugé ; juges ont vu A7 et F7).
B7d : 790,0 s = 3,93× A7 (200,9 s) → au-dessus de 2× (D56) et de 3× (critère DIRECTION) ; 59 appels déclarés / 36 tracés ; DIRECTION faite : 4 esquisses rendues (esquisses-planche.png), œil séparé 2 tours, porte 2 tours. Porte (mesure sur copie) : 0 bloquant, 1 alerte (6 tailles au 1er écran 1440). Détecteur (figé lot 1) : 1 alerte (og:image) ; --essai 2 (filets ol.etapes, og:image).
Incident : ma première mesure de porte sur le livrable a compté un tour (compteur .porte-accueil.json 2 → 3) ; mesure refaite sur copie hors dépôt.
Planche re-lettrée K/L/M (A7, F7, B7d) envoyée ; clé hors dépôt cle-lot2d.txt non lue. Relevés : /workspace/work/e7/hors-depot/lot2d/.

## POINT 25/12 01h25 — lot 2 du banc 7 joué
- Lot 2 (atelier d'ébénisterie) joué A, P (2 bloquants sur A), F, B. Planche K/L/M envoyée ; clé et relevés hors dépôt jusqu'aux verdicts. Contrôles 7-8 en essai, détecteur de B figé au lot 1.
- Règle : si B ne remporte pas ce lot (2 juges sur 3), arrêt, lot 3 économisé.

## POINT 25/12 00h50 — lot 1 du banc 7 jugé et révélé
- Verdict Junior (aveugle) K > L > M ; clé K = A7, L = F7, M = B7 : le modèle seul gagne, frontend-design 2e, DG v4 dernier. B : 0 lot sur 1.
- La porte donnait B7 à 0 bloquant : elle ne voit ni les barres fausses (flex-shrink), ni les unités coupées, ni les cartes orphelines. Détail : banc/etape7/lot1-tableau-de-bord/resultats/RESULTATS.md.
- Prochaine action : Junior décide du lot 2 (si B ne le gagne pas : arrêt) et de la piste « barre ∝ valeur / unité coupée ».

## POINT 24/12 12h52 — lot 1 du banc 7 joué
- Règle de victoire ajoutée (2 juges sur 3, sinon égalité ; pas une victoire de B) ; lot 3 non inédit (b4ab292).
- Lot 1 joué en séquentiel A, P (1 bloquant sur A), F, B. Planche K/L/M envoyée à Junior ; clé, relevés (porte, détecteur) et durées dans /workspace/work/e7/hors-depot/ (hors dépôt jusqu'aux verdicts ; copie de sécurité à faire après).
- Prochaine action : verdicts des 3 juges (temps 1 puis classement), révéler la clé, pousser lot1/RESULTATS.md ; lot 2 seulement sur feu vert.

## REPRISE RAPIDE (2026-12-24 03h00 WAT) — lire d'abord
1. État : branche carnet-hark, tag `sauvegarde-2026-12-24-nuit`. Retour avant D62 : tag `avant-d62`. main intouché ; SKILL.md 6 998 o.
2. Fait le 24/12 (D62, étapes 2 à 5) : porte.py 5.5 (focus 2.4.11 bloquant ; barres fixes opaques seulement) ; detecteur.py (marge < 16 px active, métadonnées en --mode site, 4 contrôles en --essai ; recette : coeur/outils/RECETTE-DETECTEUR.md) ; charpente v4 (ordre V1.8, contrat de style, prompt voisin, 4 invariants en hypothèses) ; écriture dans atelier-finition ; promesse D0 complétée ; réserve non routée carte/reserve-composition-finition.md. Détail : carte/decisions.md (sections « D62 étape … ») et fin de journal-projet.md.
3. En cours : banc 7 préparé à sec, AUCUN run (banc/etape7/GRILLE.md). 3 lots séquentiels A, F, B (+ P si bloquant sur A) : lot 1 tableau de bord, lot 2 ébénisterie, lot 3 finance mobile (seulement si B gagne au moins un des lots 1-2).
4. Prochaine action exacte : briefs et Coupes D62b validés, consignes figées (24/12 02h15). Attendre le message de Junior après la remise du quota (13h30 WAT) ; vérifier billing_status ; puis lot 1 (A, F, B en séquentiel ; P si bloquant sur A).
5. Lancer un lot : `bash _carnet_hark/banc/etape7/preparer.sh N`, puis un sous-agent neuf par consigne (A, puis F, puis B, jamais en parallèle) ; porte sur A ; `preparer.sh N --p` si bloquant ; `planche.py N …` (clé dans /workspace/work/e7/hors-depot, jamais poussée avant les verdicts).
6. À trancher aussi par Junior : valeurs de kit Tailwind sur A frais = défaut ? ; geste pour « 1 500 » (chiffres tabulaires ?) ; 1.4.11 contraste non textuel (pas encore fait).
7. Outils : V1.8 = `git show origin/claude/chat-session-bfv0no:Design_Governance_V1_GITHUB_R2026-11-25k.zip`, dézippé dans /tmp/v18z, symlink /tmp/v18 ; `pip install numpy pillow playwright scipy` ; `python3 -m playwright install --with-deps chromium`. Contrôles : fiches.py, couverture.py (61/61), banc des fixtures de la porte : sauvegarde-hark/banc_fixtures_porte.sh.
8. Copies de Hark : sauvegarde-hark/ (brief-projet-hark.md, journal-hark-dg.md, memoire-projet-hark.md, bancs locaux).

# REPRISE — DG amélioré (état au 23/12/2026 13h40 WAT)
## Reprendre en 5 minutes (n'importe quelle session)
1. `git clone` puis `git checkout carnet-hark` ; lire ce fichier, puis `carte/decisions.md` (D0-D61) et la fin de `journal-projet.md`.
2. Outils : `pip install numpy pillow playwright scipy` ; `python3 -m playwright install --with-deps chromium`.
3. V1.8 de référence : `git show origin/claude/chat-session-bfv0no:Design_Governance_V1_GITHUB_R2026-11-25k.zip > /tmp/v18.zip && unzip -q /tmp/v18.zip -d /tmp/v18z` (porte.py --v18 /tmp/v18z/scripts).
4. Dernier état : étape 6 jugée (banc/etape6/VERDICT.md) ; en attente de Junior : carte/propositions-apres-etape6.md (gel, D56). Gel des règles maintenu.
5. Copies de sécurité : tags `sauvegarde-2026-12-21`, `gel-etape6`, `sauvegarde-2026-12-23`, `sauvegarde-2026-12-23-etape6` ; dossier sauvegarde-hark/ (brief et mémoire Hark, bancs locaux bruts).
- 2026-12-23 17h20 : D62 — Junior délègue les décisions ; gel levé sous non-régression ; STANDARD = modèle + porte ; chantier dans l'ordre : routes media-image, porte 2.4.11 + backlog, détecteur v0 (5 alertes), puis banc 7 (prévenir Junior). Résumé : carte/resume-depuis-etape6-2026-12-23.md.
- 2026-12-23 16h45 : discussion qualité / détail / filets / exécution consignée (carte/discussion-pipeline-composition-2026-12-23.md, fin). File après gel : 1 focus non masqué 2.4.11 ; 2 détecteur « personne n'a choisi » (valeurs de kit, filets partout, longueur de ligne, veuve de titre, image agrandie, échelle d'espacement) + contrôle « foyer unique », gardés seulement s'ils séparent les planches ; 3 détail signature au checkpoint ; 4 mini-passe de finition STANDARD ; 5 choix composition A/B et pipeline à deux vitesses.
- 2026-12-23 16h50 : contre-vérification (carte/contre-verification-2026-12-23.md), discussion pipeline + composition (carte/discussion-pipeline-composition-2026-12-23.md), textes de Junior vérifiés (carte/verif-composition-2026-12-23.md, sources dans carte/sources-junior/). Rien appliqué (gel). File proposée après gel : focus non masqué 2.4.11 ; contrôle « foyer unique » ; choix composition A/B et pipeline à deux vitesses.
- 2026-12-23 13h30 : ÉTAPE 6 FAITE. A6 (modèle seul) > B6 (DG amélioré) en DA, unanime ; B6 échoue D56 (4,76×) ; A6 + porte = 1,75×. Voir banc/etape6/VERDICT.md et carte/propositions-apres-etape6.md (gel et coût : choix de Junior attendu). Gel maintenu.
Tout le travail est sur la branche carnet-hark, dossier _carnet_hark/. DG (main, V1.8) n'est pas modifié. Sauvegardes figées : tags `sauvegarde-2026-12-21`, `-matin`, `-soir`, `sauvegarde-2026-12-22`, `sauvegarde-2026-12-22-soir`, `sauvegarde-2026-12-23`. Copie de l'espace de travail de Hark : `sauvegarde-hark/` (mémoire projet, bancs locaux, tests bruts).

## Point du 23/12 09h55 — lot de clôture, GEL
- GEL jusqu'au résultat de l'étape 6 : aucune règle, alerte ni audit nouveau (Junior 23/12 09h37). SKILL.md 6 998 o.
- D59 : porte.py 4 alertes (saut de titre, justifié, invisible au repos, décalage au survol), +2,1 s. D60 : banc/etape6/releves.py + recette 24/24.
- Manques notés, sans fiche : écriture d'interface ; Design Theater (défini par Junior le 23/12, voir D61).
- Suivant : run de l'étape 6 (A6, B6) seulement sur feu vert de Junior.

## Point du 23/12 02h05 — D58 appliquée
- Audit avec groupe témoin (carte/audit-sources-2026-12-23.md) appliqué : convergence.md révisée et sourcée ; refs.py (lucide_defaut, surtitre_capitales ; verre retiré) ; porte.py « page vide sans JavaScript » (bloquant site, alerte app) ; coeur/reserve-v18.md (6 pépites, 15 recettes, non routée) ; icones hors run ; carte/notes-integrite.md ; étape 6 : « Livrerais-tu ça ? ».
- Suivant (Junior) : script de relevés neutres de l'étape 6 (Kola & Fils), écrit et recetté avant tout run.

## État actuel (lire d'abord, 23/12 01h10)
- Cap (Junior 22/12 23h17) : porte.py = socle ; fiches, D55, D56 et outils de parcours en réserve, à prouver par un gain mesuré.
- Bancs : étape 4 (modèle seul + porte) réussie, Q > P aveugle ; étape 5 (formulaire 3 étapes) close sans P5 : A5 = 12/12, porte 0 bloquant, aucune preuve pour la fiche etats-formulaire sur un motif GOV.UK.
- Chantier B fait (76f8211) : diverger 7 dimensions ; inventaire V1.8 exhaustif (carte/inventaire-v18.md) ; greffon délai references 15 s.
- En attente de Junior : D57 (charges fixes / loyer) ; sort de references/recettes.md (17 recettes non citées) et de integrite.md (fichiers bruts envoyés à Junior 00h51) ; 11 pépites et garde-fous icones / mouvement ; étape 6 (vitrine Kola & Fils, banc/etape6/) → ensuite écrire et recetter le script de relevés neutres AVANT tout run.
- Reprendre : git fetch ; lire ce bloc puis le dernier point ; outils : `pip install playwright numpy pillow scipy && python3 -m playwright install --with-deps chromium` ; V1.8 : dézipper le paquet de la branche claude/chat-session-bfv0no.

## Point du 23/12 00h55 — chantier B (sans run) et proposition étape 6
- direction#diverger : règle des 2 dimensions sur 7 (composition, matière, représentation, époque et culture, densité, interaction, voix), V1.8 diriger l. 221, D46 ; 2 044 o ; fiches.py 0, couverture 61/61.
- Inventaire exhaustif de V1.8 : carte/inventaire-v18.md (164 fichiers : 110 hors run avec raison, 45 triés, 7 outils gardés, 1 déjà couvert, 1 à exploiter = references/recettes.md, 17 recettes non citées). Détail et pépites : carte/inventaire-reste-23-12.md. parcours.py : polices gardée ; icones et mouvement avec garde-fou (à écrire dans une fiche) ; leviers, tirage, chantier hors run (tirage et chantier imposent un profil STYLE tiré au sort, contre D2). Aucune n'est appelée par le cœur.
- Greffon coeur/outils/references_timeout.py (preparer.sh 2e) : délai par adresse 15 s (5-20, DG_REF_TIMEOUT) au lieu de 30 ; mesuré sur un serveur lent local : 15,7 s contre 30,7 s ; V1.8 intact.
- D57 proposé (charges fixes / loyer dans une projection de rythme), en attente de Junior.
- banc/etape6/ proposé, sans run : vitrine de marque de café (Kola & Fils), A6 modèle seul / B6 DG amélioré, P6 seulement si bloquant ; critère : aveugle à 2 juges dont Junior + relevés neutres (script à écrire et recetter avant run) + coût ≤ 2×.

## Point du 23/12 00h25 — étape 5 close sans P5
- Instrument corrigé (#11 espacement WCAG, #13 opacité composée), recette réussie. A5 remesuré : 12/12. porte.py sur A5 : 0 bloquant → P5 non lancé (règle de Junior). Fiche etats-formulaire : seuil ≥ 3 échecs non atteint (0). Détail : banc/etape5/A5/RESULTATS.md.
- Ouvert : choisir un brief plus discriminant (moins proche d'un modèle public) ou un autre levier, sur décision de Junior.

## Point du 23/12 00h10 — run A5 mesuré : 10 réussis, 1 échec (cibles, strict), 1 non vérifié (opacité) ; 2 décisions à Junior avant P5 (banc/etape5/A5/RESULTATS.md)

## Point du 22/12 23h55 — 3 et 10 hors score (Junior), heuristiques resserrées, recette réussie avec la page faux-positifs ; consignes figées ; run A5 lancé

## Point du 22/12 23h40 — instrument de l'étape 5 recetté (aucun run d'agent)
- banc/etape5/verif_etape5.py (Playwright, indépendant de porte/mesure/V1.8) : 15 contrôles, 14 comptés (14 = double envoi, fiche seule, relevé). Panne ou élément introuvable = NON VÉRIFIÉ, code 2.
- Recette test_verif_etape5.py RÉUSSIE (2 min 52) : propre.html et propre-variante.html 15/15 ; piege.html 15/15 ÉCHEC ; panne-sans-telephone.html code 2 sans ÉCHEC inventé ; fichier absent code 2. La variante a attrapé un faux positif du focus visible, corrigé.
- Équité : table d'origine dans CRITERE.md ; 3 et 10 = pratique courante, pas WCAG strict (Junior tranche) ; 11 sans l'exception d'espacement.
- Attente : relecture du script et de la consigne par Junior, puis feu vert du run A5.

## Point du 22/12 23h25 — verdict étape 4, proposition étape 5
- Verdict étape 4 : Q > P (Junior, aveugle), P = Q (autre relecteur, non aveugle) ; P = M avant, Q = M corrigé ; aucune régression (banc/etape4/VERDICT.md ; clé reconstruite depuis les HTML, fichier local perdu).
- Cap (Junior 23h17) : la porte est le socle ; fiches, D55, D56, outils de parcours en réserve, à prouver par un gain mesuré.
- Proposé, sans run : banc/etape5/ (formulaire d'inscription en 3 étapes, école de musique) : PROPOSITION.md, donnees.md, consigne-A5.txt, consigne-P5.txt, CRITERE.md (15 contrôles hors porte, lus ensuite contre etats-formulaire.md). Attente : feu vert de Junior ; puis écrire verif_etape5.py et le tester sur 2 pages-pièges avant tout run.

## Point du 22/12 23h15 — sauvegarde
- Copie de sécurité : sauvegarde-hark/bancs-locaux-2026-12-22/ + brief et journal de Hark ; tag sauvegarde-2026-12-22-soir.
- Reprise exacte : 1) attendre le classement P/Q de Junior (banc/etape4/aveugle/) ; 2) pousser la clé (locale : /workspace/work/d4/cle-planche-etape4.txt) et le verdict ; 3) Junior tranche la suite (porte seule vs skill, alertes de goût, backlog projection et outils).

## Point du 22/12 22h45 — étape 4, modèle seul + porte
- Critère réussi : 2 bloquants corrigés (vérif hors porte), palette et composition intactes, 59,7 s, 10 appels ; A frais + porte = 1,4× (< 2×). Planche P/Q, clé locale jusqu'au verdict. Détail : banc/etape4/RESULTATS.md.

## Point du 22/12 22h25 — planche M/N
- Verdict non aveugle de Junior : M (témoin A frais) > N (nouveau B). Gain de qualité de la skill non établi ; coût en échec (3,2×). Base retenue : M corrigé. Clé et verdict : banc/etape3/aveugle-A-frais/. Prochain : proposition du bras « modèle seul + porte » (bloquants seulement), sans run avant feu vert.

## Point du 22/12 20h56 — témoin A frais
- Un run (consigne-temoin-A.txt, web autorisé, sans skill) : 19 appels, 2,43 min. Nouveau B / A frais = 3,2× en durée → échec sur le coût (D56), au lieu de 6,5×. Biais : 11 appels de A sur 19 hors traceur. Aucune autre modification. Prochain : Junior tranche (leviers de coût, plafond D56, traceur à étendre ?).

## Point du 22/12 15h50 — banc étape 3
- Un run du nouveau B (consigne reconstruite, web autorisé) : verdict aveugle Z > Y > X, soit nouveau B > B étape 2 > A. Coût : 7,85 min / 1,2 min = 6,5× → échec sur le coût (conditions approchées). Répartition : références 29 % (91 s perdus sur parcours.py references), captures et contrôle 25 %, HTML 19 %, œil séparé par le même agent 13 %. Détail : banc/etape3/RESULTATS.md. Ouvert : pistes de coût à trancher ; témoin A frais web autorisé.

## Point du 22/12 15h10 — D55, D56, étape 1 (sans run)
- D55 plancher de désirabilité (hors LITE) : traces.md (Références / Typo / Capture), existence vérifiée par controle.py (`--niveau`, `--traces`) ; manquante sans explication = bloquant ; absence annoncée = passe, affichée. Tests : coeur/outils/test_controle_traces.py 15/15 (fixtures/traces/), test_controle_pannes.py 9/9, branchés dans preparer.sh.
- D56 coût : STANDARD ≤ 2× la durée du témoin (compteur.py : durée bloquante, tours/appels/octets en contrôle ; « ÉCHEC SUR LE COÛT (D56) »). Remesure B (2,4 / 1,2 min) = 2,00× pile, à la limite.
- Contre-relecture 15h20 intégrée : constat concret (« RAS »/« propre » refusés), cas sans --niveau, tokens entrée/sortie en contrôle (compteur.py). Bugs 78e7455 vérifiés corrigés (porte : conteneur-transparent 2 bloquants, barre-pleine 0, flottant-58/62 bloquent ; pannes 9/9). test_controle_traces 18/18.
- Cœur 6 998 o (raccourcis listés dans journal-projet 22/12 15h10 et 15h20) ; MODE-EMPLOI ≤ 1 Ko.
- Feu vert de Junior (15h07) pour l'étape 2. Bloqué : la consigne de l'étape 2 « mot pour mot » n'est consignée nulle part (ni dépôt, ni historique de cette conversation) → texte demandé à Junior avant tout run ; à l'avenir, consigner chaque prompt de bras dans banc/<étape>/consigne.md.
- Backlog outils (contre-relecture 15h07, sans bloquer l'étape 2, aucune correction avant les verdicts) : porte.py barre() accepte tout background-image ≠ none (dégradé transparent, image cassée) ; alpha() ne lit pas hsla() à virgules (renvoie 1) ; opacité et alpha testés séparément (0,9 × 0,9 = 0,81 passe) ; controle.py : code 1 avec en-tête valide jamais classé en panne (normal) ; filtre de constat vague limité à Capture.
- Backlog produit (Junior, 22/12 20h51) : la projection de rythme doit séparer les charges fixes (loyer) des dépenses variables, ou ne pas projeter. Aucune correction faite.
- (avant) En attente : contre-relecture de Junior, puis feu vert pour l'étape 2 (un seul run de B, consigne étape 2 mot pour mot, web autorisé, même traceur ; planche A / B étape 2 / nouveau B mélangée ; clé après verdicts ; au-delà de 2× : « échec sur le coût »).
- Remesure B (c313585, 09h43) : 9 appels, 2,4 min, 0 référence lue (consigne du harnais), capture non regardée ; biais dans banc/etape2/remesure-B/RESULTATS.md.

## Point du 22/12 04h35 — banc étape 2
- Fait (03h35-03h41) : 1 brief (Run 26, STANDARD) + données identiques (banc/etape2/donnees.md : Douala, FCFA, Aïcha et Serge), 2 bras, sous-agents Hark, traceur t.sh. Résultats : banc/etape2/RESULTATS.md ; planches et pages anonymes dans banc/etape2/ ; dossiers A/ et B/ après levée de l'aveugle.
- Verdict de Junior (04h00, aveugle strict) : **B > A** ; clé : A = modèle seul, B = DG amélioré (1806e58). B gagne sur le métier (rythme du mois), l'honnêteté (calculs et exemples marqués), la tenue ; défaut : bouton flottant qui masque des montants au premier écran.
- Mesures : A 7 appels / 1,2 min, 1 bloquant + 6 alertes ; B 32 appels / 5,7 min, 0 bloquant + 1 alerte. Coût ≈ 4,6× (plafond STANDARD D5 : 1,5×) ; répartition : banc/etape2/repartition-appels-B.md (7 appels gaspillés, ≈ 3,6× après purge).
- Corrigé après le banc : refs.py habillage_gabarit ignore les A · B · C de métadonnées (chiffre, date, mois) ; porte.py : texte masqué au premier écran (scroll 0) sous un élément fixe ou flottant = BLOQUANT, aide de --assert ; read_route.py lit FICHE#section (greffon coeur/outils/read_route_fiches.py, injecté par preparer.sh) ; preparer.sh installe scipy (cause de l'échec d'oeil.py).
- D5 non touché : resserrer d'abord, trancher sur un chiffre mesuré.
- 04h40-05h05 (sans run) : porte.py, exemption réservée aux barres pleine largeur collées au bord (fixtures flottant-62, flottant-58, barre-pleine) ; C2 `controle.py` (porte + refs + médianes) ; C3 `MODE-EMPLOI.md` + `verif_mode_emploi.py` (dans preparer.sh). Cœur 6 996 o. C1 (contre-version sur signal fort) EN ATTENTE ; témoin inchangé.
- 09h40-10h05 (sans run) : 2 bugs de 78e7455 corrigés : porte.py exemption = bande opaque et visible (fixture conteneur-transparent bloque) ; controle.py panne de sous-outil = NON VÉRIFIÉ code 2 avec stderr (test_controle_pannes.py 9/9, dans preparer.sh).

## Reprendre en 5 minutes (22/12 04h35)
1. `git fetch && git checkout carnet-hark` ; lire ce fichier puis `journal-projet.md` (fin).
2. V1.8 de référence : R2026-11-25k, zip sur la branche `claude/chat-session-bfv0no` → dézipper dans /tmp/v18z (symlink /tmp/v18).
3. Contrôles : `python3 coeur/outils/fiches.py` (0 défaut), `python3 coeur/outils/couverture.py` (61/61 + 3 redirections, code 0), `bash preparer.sh <dossier>` (s'arrête si convergence.md manque).
4. État : décisions D0–D56 (`carte/decisions.md`) ; 12/12 fiches closes (`coeur/fiches/`) ; cœur `coeur/SKILL.md` 6 996 o (plafond 7 Ko) ; index rebranché FICHE#section ; routage 6/6 ; porte.py 5.4 (320 px bloquant) ; refs.py brouillon 4 + `coeur/convergence.md` [VEILLE 2026-12], échéance 2027-04 ; accent_terre resserré (a892ade).
5. Ouvert : routage à re-tester (6 cas, sur demande) ; proposition STANDARD → 1,5× à trancher (carte/proposition-standard-1-5x.md) ; remesure du bras B seul après corrections, sur feu vert.
6. Règles : un lot à la fois, Junior tranche, pas de push ni de run sans feu vert, ne jamais toucher main ni ouvrir Carnet_de_gout.md.

## Ancien état (21/12, historique)
## État actuel (lire d'abord)
- Décisions : D0 à D51 dans `carte/decisions.md`.
- Cœur : `coeur/SKILL.md` gelé à 6 994 o ; `coeur/index.txt` route encore vers les codes V1.8. Il sera rebranché vers `coeur/fiches/<fiche>.md#<section>` en une seule passe, après les 12 fiches (D50). Garder `read_route.py --trouver` (recherche plein texte V1.8, appelée par techniques.md#methode).
- Fiches closes (12/12) : brief, direction, i3-studio, charpente, sequence-sections, donnees-micro, typo, etats-formulaire, techniques, media-image. Reste : atelier-finition, identite.
- Méthode d'une fiche : v0 → `outils/fiches.py` à 0 défaut → 2 tests d'agent neuf au plus (v0 fiche entière, v1 sections lues seules) → v2 → `carte/coupes-<fiche>.md` + `carte/test-agent-neuf-<fiche>.md` → Junior valide.
- Outils : `coeur/outils/` (porte.py avec marque par teinte OKLCH ±15°, refs, mesure, medianes, compteur, oeil --vignette-seule, fiches, couverture).
- Règles : pas de run créatif sans témoin (D47) et pas de run avant la fin des fiches ; ne jamais ouvrir Carnet_de_gout.md ; ne jamais modifier main ni V1.8.
- À corriger : `banc/palier1/dg-hark/RESULTATS.md` affirme encore « 9375 FCFA sans espace » (faux : espace fine U+202F trop étroite dans Manrope).
- Ensuite : 3 fiches → rebranchement de l'index → revue CONVERGENCE (avant 2027-01) → banc étape 2 (témoin modèle seul, trace .jsonl), sur décision de Junior.

## Historique des points

## Point du 22/12 01h10
- D54 validée. refs.py : accent_terre resserré (teinte 10-32°, saturation 0,3-0,9) : #c0392b, rouges d'erreur et carmin n'y entrent plus ; terracotta #D97757, rouille #B4492A, #C1440E, brun #8B4513 oui ; fixture refs-terre.html. À surveiller au premier vrai run : habillage_gabarit sur des métadonnées légitimes (« Douala · 22 déc · 10 min ») ou un fil d'Ariane. Banc étape 2 : trace .jsonl avec témoin (critère 3), sur feu vert de Junior.

## Point du 22/12 01h00
- D54 : revue CONVERGENCE appliquée. coeur/convergence.md [VEILLE 2026-12], échéance 2027-04 ; refs.py brouillon 4 (liste lue, absente → NON VÉRIFIÉ ; police_defaut, accent_terre, mot_accentue, habillage_gabarit, quasi_noir_acide, verre_depoli en signal) ; fixtures refs-neutre, refs-mot-accentue, refs-quasi-noir ; preparer.sh copie la liste et s'arrête sans elle.

## Point du 22/12 00h45
- SKILL.md : « photo introuvable » ajouté à media-image#routes (6 969 o). Revue CONVERGENCE proposée : carte/revue-convergence-2026-12.md (fusions, promotion « mise en page journal », remplacement du signal par « quasi-noir + accent acide », candidats 12-2026), rien de modifié, feu vert de Junior attendu.

## Point du 22/12 00h30 (suite)
- 5 corrections de relecture appliquées (627decc). Test de routage : 6/6 (banc/routage/test-routage.md), 6 hésitations d'index notées, non corrigées. Suivant : revue CONVERGENCE (avant 2027-01), puis banc étape 2 sur décision de Junior.

## Point du 22/12 00h30
- Relecture des 129 phrases hors D44 : carte/relecture-129.md, 5 doutes (seuil grand texte 18 vs 24 px ; contraste des micro-libellés bloquant ; D48 « deux valeurs » ; route précédente du vrai client ; choix de l'agent borné par D35/D11), corrections proposées, non appliquées. Suivant : test de routage.

## Point du 22/12 00h20
- 320 px passe bloquant (Junior) : contenu réel ; conteneur en overflow-x auto/scroll exclu (coupe()), fixture reflow-tableau.html à 0 ; resilience.html devient code 1 (attendu). etats-formulaire#mobile aligné.

## Point du 22/12 00h15
- 6 trous comblés : porte.py 5.4 (résilience D10 en alertes : texte doublé + images retirées, 320 px ; ligne NON SIMULÉ ; portée HON-07 ; fixture resilience.html ; 14 fixtures sans régression) ; oeil.py (non-généricité, silhouette au flou, support et scène dans les étapes 1-2) ; etats-formulaire (aide cohérente, authentification, zoom 400 %, 1.4.12). Deux « trous » étaient des erreurs de ma vérif (déjà présents). Critère de réussite validé (+ coût non mesuré sans .jsonl) ; grille unique 5 axes fusionnée. Suivant : relire les 129 phrases hors D44, puis test de routage.

## Point du 22/12 00h05
- identite v3 close, D53 validée. Index du cœur rebranché vers coeur/fiches (D50) : SKILL.md 6 957 o, index.txt v3, preparer.sh copie fiches + oeil.py et vérifie les renvois ; couverture.py lit FICHE#section (60/60). Chemins des fiches : scripts/oeil.py.
- Vérification : carte/verif-extraction.md (6 trous réels sur 80 règles : résilience D10 et HON-07 côté porte ; non-généricité et support/scène côté oeil.py ; contrôles non mesurés et zoom 400 % / 1.4.12 côté etats-formulaire) ; carte/phrases-dxx.md (429 phrases, dont 129 hors D44 à relire d'abord).
- Filets proposés : carte/critere-reussite.md, carte/grille-5-axes.md, banc/routage/test-routage.md (préparé, non lancé).

## Point du 21/12 23h45
- identite.md v2 (6 sections : livrables, signe, diverger, epreuves, seuils, limites ; 2 tests ; fiches.py 0). D53 proposé (vrai client non validé = proposition) : attend Junior. 12/12 fiches écrites. Ensuite : rebranchement complet (SKILL.md ## Index + index.txt + preparer.sh), relecture des phrases (Dxx), vérification des 80 règles dans les fiches.

## Point du 21/12 23h40
- atelier-finition.md v3 close (relecture de Junior) ; D52 validée. Retouches : regard.py retiré, commande captures complète (paquet V1.8), oeil.py --vignette-seule en STANDARD (D34), rôles d'accent D48. Fiches closes 11/12. Reste : identite.

## Point du 21/12 23h25
- atelier-finition.md v2 (6 sections : tour, lecture, retrait, defaut-geste, passe, parties-ordinaires ; 2 tests ; fiches.py 0). D52 proposé (surtitre réflexe ; budget de contre-versions, retrait jamais montré) : attend Junior. Reste 1 fiche : identite. V1.8 de référence : R2026-11-25k (branche claude/chat-session-bfv0no).

## Point du 21/12 23h30
- media-image.md v3 close (contre-relecture de Junior) : routes précise que l'interdit d'image générée vise le vrai client, et qu'une démo fictive avec accord peut porter une image générée marquée (aligné sur brief.md, contenu-exemple) ; matiere : « paquet V1.8 » ajouté à `parcours.py recette matiere`. fiches.py 0 défaut, sans retest. Suivant : atelier-finition.md.

## Point du 21/12 20h35
- D51 validée (2 précisions). techniques.md v3 close (achat dans le périmètre depuis D17). media-image.md v2 (6 sections ; 2 tests). Reste 2 fiches : atelier-finition, identite.

## Point du 21/12 20h20
- etats-formulaire.md v3 close (4 resserrages de Junior). D50 (extraits Etalons pour techniques ; index rebranché à la fin). techniques.md v2 (7 sections ; 2 tests). D51 proposé (print, présentation) : attend Junior. Reste 3 fiches : media-image, atelier-finition, identite.

## Point du 21/12 19h55
- D49 (micro-libellés → typo, troncature → etats-formulaire, ajouts Etalons). etats-formulaire.md v2 (7 sections ; 2 tests ; fiches.py 0). Systémique relevé : l'index du cœur ne renvoie à aucune fiche (cœur gelé) → à trancher. Reste 4 fiches : techniques, media-image, atelier-finition, identite.

## Point du 21/12 19h40
- D48 amendé : porte.py regroupe « marque » par teinte OKLCH ±15° (fixture marque-contraste.html : orange vif + orange assombri pour 4,5:1 → 0 alerte ; marque.html vert + rouge → 1). typo.md v3 (capitales « un peu moins que 1,0 », police réellement chargée, U+202F). Cœur gelé à 6 994 o. Ouvert : plancher des micro-libellés et troncature (où ?). Suivant : etats-formulaire, sur feu vert de Junior.

## Point du 21/12 19h20 (suite)
- typo.md v2 (voix, titre, grand-texte, lecture-echelle, ecriture ; 2 tests ; fiches.py 0 défaut). Reste 5 fiches : etats-formulaire, techniques, media-image, atelier-finition, identite.

## Point du 21/12 19h20
- D48 (rôle marque, une teinte par page ; cœur 6 994 o ; porte.py + fixture marque.html). donnees-micro.md v3 close. oeil.py --vignette-seule (vignette grise sans œil séparé). Suivant : typo.md (2 tests au plus). Reste 6 fiches.

## Point du 21/12 19h10
- donnees-micro.md v2 (palette, valeur, accent, encodage, donnees-exemple ; 2 tests ; fiches.py 0 défaut). Seul point ouvert : D48 (rôle de la couleur de marque, A ou B), à trancher par Junior. Reste 6 fiches : typo, etats-formulaire, techniques, media-image, atelier-finition, identite.

## Point du 21/12 19h05
- sequence-sections.md v3 : contre-relecture de Junior (4 points vérifiés dans le texte et appliqués, sans retest, sans run) ; fiche close. Suivant : donnees-micro.md (2 tests au plus).

## Point du 21/12 15h00
- charpente.md v3 (contre-relecture de Junior, 6 points). sequence-sections.md v2 bouclée (5 sections, 2 tests). Reste 7 fiches : donnees-micro, typo, etats-formulaire, techniques, media-image, atelier-finition, identite.

## Point du 21/12 14h45
- charpente.md v2 bouclée (5 sections, 2 tests, carte/test-agent-neuf-charpente.md). fiches.py : contrôle par cellule de tableau, jargon par mot entier hors codes. Reste 8 fiches : sequence-sections, donnees-micro, typo, etats-formulaire, techniques, media-image, atelier-finition, identite.

## Point du 21/12 14h40
- D47 : micro-run Z + I3 jugé B > A (gain I3 sur la mécanique produit, pas encore niveau studio) ; T3 = radar, jamais juge seul ; porte.py refuse le 4e tour (code 3) ; cœur 6 952 o avec « modale » et « marqueur de vague » définis. Suivant : 9 fiches (charpente d'abord), pépites clavier/mouvement/optique gardées pour etats-formulaire, techniques, atelier-finition ; revue CONVERGENCE avant 2027-01.

## Point du 21/12 14h00
- D46 (direction.md v2 validée ; cœur l. 17/21 alignés, 6,9 Ko). i3-studio.md v2 bouclée (2 tests, carte/test-agent-neuf-i3-studio.md). Suivant : micro-run unique Z vs Z + I3 (option B) avant les 9 fiches restantes. Relevé 2 fois : « modale » et « marqueur de vague » non définis dans le cœur pour un agent neuf.

## Point du 21/12 09h45
- D44 (fidélité au sens, pas au jargon), D45 (statut inconnu → état prudent ; règle d'arrêt des tests). brief.md v3 = modèle (4 tests, carte/test-agent-neuf-brief.md). Outil coeur/outils/fiches.py (fidélité, jargon, forme, taille, source). Suivant : direction.md, 2 tests au plus.

## Point du 21/12 09h20
- D43 : lot 5 (design/produit/) clos. couverture.py au vert (0 ancre orpheline, 0 non trié). Fiches : 12, dont atelier-finition (ex garde-fous-visuels). Prochaine étape : fiche pilote brief.md (D42, garde-fous 1-8), jugée par Junior. agent/ et supports/ hors lot.

## Point du 21/12 09h00
- D42 : extraction sous 8 garde-fous. Table de couverture : carte/couverture-fiches.md ; contrôle : python3 coeur/outils/couverture.py (32/32 ancres couvertes, 66 règles tracées, 12 fiches à écrire). Trou : design/produit/, agent/, supports/ jamais triés (2 ancres du cœur : ATELIER-EDITION, UI-UX-REALITY). Prochaine étape : lot 5 (design/produit/) ou fiche pilote brief.md, au choix de Junior.

## Point du 21/12 08h30
- D41 : lot 4 (BIBLIOTHEQUE) clos, tri documentaire de V1.8 TERMINÉ. Index du cœur corrigé (formulaire → SAVOIR/CONTEXT/Accessibilité + recettes controles, reponse-courriel ; + SECTIONS, MICRO). Cœur 6,87 Ko.
- Suite : extraire les micro-fiches dans coeur/fiches/ (d'abord i3-studio.md avec la table des caractères) ; revue CONVERGENCE avant 2027-01 ; trou D10 (liste d'états prête) à la passe d'outillage ; banc sur demande.

## Point du 21/12 00h10 ( la suite de ce fichier est l'état du 20/12 19h10)
- Décisions : carte/decisions.md, D0 à D40. Tri V1.8 terminé : savoir (D37, D39), direction (D38), tableau dans carte/tri-v18.md.
- Fiche I3 (du « propre » au « niveau studio ») : carte/I3-studio.md v2, validée (D40).
- Outils : porte.py 5.3 (+ gabarit et typo fine de V1.8 lus, + collisions texte-contrôle) ; oeil.py (œil séparé : parcours critique V1.8 + vignette 390 à 25 % couleur et gris). Prérequis : numpy pillow playwright scipy, V1.8 dézippée (--v18).
- Cœur : coeur/SKILL.md 6,67 Ko ; garde-fou ~6,5-7 Ko, le nouveau savoir va en micro-fiches ou dans les outils.
- Suite : trou D10 (états critiques, contenus d'exemple dans la porte) ; extraction réelle des micro-fiches ; revue CONVERGENCE avant 2027-01 ; banc palier 1 (3 bras, ≥ 2 juges, .jsonl), seulement sur demande de Junior.
- Archive : archive/ (carnet de Hark hors dépôt, notes de recherche, première fusion du lot 1, brief de projet de Hark).
- Méthode : un lot à la fois ; vérifier dans le paquet avant d'affirmer ; Junior tranche ; consigner (journal-projet + fichier du lot) puis pousser ; pas de run sans demande.


## Où en est-on
- Registre de décisions : carte/decisions.md, D0 à D36 (D3 et D29 alignés sur D33/D35). Une décision = source + test de réfutation.
- Journal daté : journal-projet.md ; récit : carnet.md.
- Cœur écrit (brouillon 1.2 + convention data-accent-role) : coeur/SKILL.md (version agent, ~5,9 Ko, index compris, 25/25 codes vérifiés), coeur/coeur-annote.md (version relecture avec les Dxx), coeur/index.txt.
- Outils (coeur/outils/, testés, voir RESULTATS.md) :
  - porte.py : porte de fin, bloquant mécanique / alerte de style, tous les débordements, --mode app (390) | site (390+1440), compteur 3 tours → NON RÉSOLU, code 0/1/2.
  - refs.py : marqueurs de vague du rendu contre les références (D35), rendu réel (fond opaque, police rendue), référence illisible = NON VÉRIFIÉ.
  - porte.py brouillon 3 : + rayons emboîtés (alerte, R intérieur ≈ R extérieur − écart).
  - refs.py brouillon 3 : mono inconnu → None ; marqueur du rendu non classé → code 2 ; fond de page = conteneur ≥ 80 % du viewport, grille dense en repli/contrôle (Run 26 lu crème à 390 et 1440).
  - compteur.py : coût réel (tours, appels, minutes, cache) face au témoin et au plafond D5 (LITE 1,2× / STANDARD 1,5× / DIRECTION 3×), code 0/1/2.
  - mesure.py : instrument unique au premier écran (tailles px entiers, couleurs converties, axes règle decompose), partagé par porte.py et medianes.py.
  - medianes.py : médiane des références (D16) au premier écran (mesure.py), axes non comparables si médiane < 2, --origine-refs agent (plafond 5/4) | humain, référence illisible → médiane partielle + code 2, repli 5/4 ; porte.py --seuils T,C.
  - fixtures/ : piège mini-run-01 (3 débordements) + corrigé, accents.html, rayons.html, trace-run/trace-temoin.jsonl.
- Micro-test (14h03) : microtest/ (X = sans DG, Y = Run 26 ; jugé « Y plus propre, X plus de fonctionnalités »).

## Méthode (workflow de Junior)
Un sujet à la fois ; vérifier dans le paquet, les runs et toutes les branches avant d'affirmer ; recherche ciblée datée ; proposer avec un test de réfutation ; Junior tranche ; consigner (decisions.md + journal + carnet) et pousser sur carnet-hark.

## Pour relancer les outils
1. V1.8 : dézipper Design_Governance_V1_GITHUB_R2026-11-25k.zip (branche claude/chat-session-bfv0no) dans /tmp/v18 (ou --v18 CHEMIN / DG_V18_SCRIPTS).
2. pip install playwright ; python3 -m playwright install chromium ; python3 -m playwright install-deps chromium.
3. Derrière un proxy : refs.py lit HTTPS_PROXY (identifiants compris) et ignore les erreurs de certificat.
5. Exemples : python3 porte.py fixtures/piege-mini-run-01.html --mode site ; python3 refs.py PAGE.html --ref https://... --ref https://...

## Prochaines étapes
1. Outillage complet (instrument unique au premier écran). LITE = 1,2× provisoire (D5). Pour les briefs d'app, préférer des références d'app (captures) aux landings : axes non comparables sur landings centrées.
2. Banc final D6, 3 bras (sans DG / V1.8 / DG amélioré), palier 1 : brief Run 26 + atelier vélo + un petit brief de retouche ; paires anonymisées, ≥2 juges sur le désirable (D28). Biais à noter : références landing 1440 px face à un écran d'app 390 px. Coût : trace .jsonl contre trace .jsonl pour chaque bras, y compris sans DG.
3. Les deux questions que seul le banc tranche : STANDARD tient-il ≤1,5× (D5) avec D34-D36 ? D36 bride-t-il une idée forte hors convention (« la ligne » de Run 26) ?
