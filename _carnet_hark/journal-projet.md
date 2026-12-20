# Projet : Dépôt GitHub DG-777

## But
Aider Palolo sur son dépôt public https://github.com/Palolo875/DG-777 (système "Design Governance"). Langue de travail : français.

## Branches connues (vu le 2026-12-20)
- main et DG-SCRATCH : identiques (README + Design_Governance_V1_GITHUB_R2026-11-15k.zip).
- carnet-hark : ajoute _carnet_hark (carnet de travail, hors DG).
- claude/chat-session-bfv0no : la plus riche (zip R2026-11-25k + claude/suivi avec Run9–Run26, archives, V1.8.0).
Toujours considérer toutes les branches, pas seulement main (demande explicite de l'utilisateur).

## Règles
- Lecture : git clone public (l'API GitHub non authentifiée est souvent rate-limitée).
- Écriture (commits/push) : seulement si GitHub est connecté, et après validation de l'utilisateur.

## Carnet Hark
- Branche carnet-hark, _carnet_hark/carnet.md : carnet de décisions sur l'amélioration de DG (tenu par Hark, hors DG). L'utilisateur y est appelé « Junior ». Lire ce fichier pour reprendre le fil.
- État au 2026-12-20 04h31 : reste en phase 1 les lignes par étape du cœur, les asserts écrits par l'agent, l'index compressé concret ; banc 3 bras (sans DG / V1.8 / DG amélioré) reporté à la fin.

## Fils ouverts
- Copie du carnet envoyée le 2026-12-20 ; proposé de reprendre un des sujets restants de la phase 1.

## Méthode convenue (2026-12-20 11h)
- Discussion sans précipitation, un sujet à la fois, vérifier dans le paquet avant d'affirmer.
- Carte d'ensemble avant toute nouvelle décision : pour chaque partie de DG → idéal (tiré de la promesse, écrit AVANT de regarder les autres, contre la fixation) / effet observé dans les runs / coût / cible / références (impeccable, taste-skill, ui-ux-pro-max, frontend-design) / recherche / écart. L'innovation vient des écarts non couverts.
- Étape 1 (idéal I1-I8 + questions I9, ordre juste>coût>désirable) envoyée 2026-12-20 11h10, fichier carte/ideal.md ; en attente des retours. Étape 2 : colonnes effet observé (carnet) / coût / cible / références / recherche (recherche-2026.md) / écart.
- 2026-12-20 ~11h30 : idéal adopté (« Ça me va », ordre juste > coût > désirable ; I9 ouvert). Carte (étape 2) envoyée, fichier carte/carte.md. 3 écarts ouverts : (1) niveau visé jamais montré (I3) ; (2) poids mort : routes non lues, gouvernance (I6-I7) ; (3) compréhension du brief non mesurée (I1). Proposé de commencer par l'écart 1.
- Le zip cible (docs/01-03, EX-01..20) n'est PAS dans le dépôt : demander à l'utilisateur s'il faut vérifier un EX.
- Sources clés du dépôt (branche claude/chat-session-bfv0no) : claude/suivi/Lecture_systeme.md, Cartographie/carte.md, Pistes_innovantes.md, Convergences_observees.md.
- 2026-12-20 ~11h15 : l'utilisateur a fourni le zip cible (files/cible/design-system-cible : REPRISE.md, docs/01-04, 4 arbitrages « verrouillés », Phase 0, 0 code) et un PDF « First Principles Thinking » (méthode adoptée comme grille). Avis Hark envoyé : faits vs hypothèses ; croyance porteuse « DG bat le modèle seul » jamais testée ; cible solide mais arbitrages = hypothèses gelées, conflits avec décisions du carnet (exemplaires, seuils réduction, contre-versions) ; fusionner carnet + cible en une source ; partir du minimum. Proposé : micro-test maintenant (modèle seul sur brief Run 26 vs Run 26 existant, à l'aveugle). En attente.
- 11h16 DÉCISION : micro-test (modèle seul vs Run 26) reste À LA FIN.
- Avis détaillé sur le zip cible envoyé. Fait nouveau : atelier/mini-run-01 (Presse Kéro) et mini-run-02 (Pic du Midi) [corrigé 20/12 13h42 : inversé auparavant] ont le même squelette (surtitre mono, titre 3 lignes à gauche, 2 boutons, 3 chiffres mono, carte à droite) = nouvelle modale, marqueur mono 2026. Verdict : cible = meilleure analyse, solution encore hypothèse ; réservoir d'exigences. Proposé : fusionner carnet + cible en un seul document de décisions, conflits tranchés un par un. En attente.
- 11h20 : fusion lancée. Registre unique = carte/decisions.md (D0-D16 + conflits C1-C6 ; base carnet, cible en apport, chaque décision avec son test de réfutation). Conflit 1 (exemplaires) proposé : refs par brief seule source visuelle ; mesures Reverse_2 en indices seulement, recalculées sur les refs du brief ; garder les 6 planches STATE ; pas de dossier privé. En attente.
- 11h23 DÉCISION C1 (exemplaires) : « Ça me va » → D2 mis à jour. Suivant : C2 checkpoint.
- 11h25 C2 proposé : checkpoint = livraison non bloquante + 3 arrêts préalables cible ; création ouverte avec personne présente : arrêt court après 1er écran brut + planche ; app/outil : aucun arrêt. En attente.
- 11h25 DÉCISION C2 (checkpoint) : « Ça me va » → D11 mis à jour. Suivant : C3 classement.
- 11h27 C3 proposé : questions but + portée (support = web par défaut) ; mode DÉDUIT (retouche → léger ; créer outil/texte → moyen ; créer vitrine/affiche/identité → complet), affiché au checkpoint, corrigeable. En attente.
- 11h35 Vérif C3 faite (carte/verif-C3.md) : proposition tient + 3 ajouts (système, protection de niveau, hybrides). En attente.
- 11h31 DÉCISION C3 (classement) : OUI + 3 ajouts → D12. Suivant : C4 seuils de réduction.
- 11h40 C4 vérifié (carte/verif-C4.md), proposition envoyée. En attente.
- 11h37 C4 avis : adopter + 2 réglages (refs choisies par l'agent → alerte plafonnée aux seuils 5/4 ; contre-version réduite comptée dans le max 2, premier écran seulement). En attente de validation.
- 11h35 DÉCISION C4 : OUI avec 2 réglages → D16. Suivant : C5 ampleur du banc.
- 11h40 C5 proposé : banc en 2 paliers (P1 : briefs app Run 26 + atelier vélo, micro-runs P6, modèle moins cher + 1 paire de confirmation, arrêt anticipé, aveugle avec égalité/les deux mauvais, coût relevé ; règle écrite d'avance. P2 : retouche + refonte B5 + 1 run complet par bras gagnant). Toujours À LA FIN. En attente.
- 11h38 DÉCISION C5 : « Ça me va » → D6. Suivant : C6 périmètre médiums.
- 11h42 C6 proposé : cœur garde question support (web défaut) + règle d'honnêteté V1.8 ; garder l'épreuve logo ; aucune règle par support avant palier 1, puis le plus demandé. Question posée : quel support après le web ? En attente.
- 11h50 Recherche C6 faite (carte/recherche-C6.md). Proposé : ordre après web = écrans d'app mobile, puis slides/visuels réseaux, puis identité/affiche ; CLI en dernier. En attente.
- 11h55 Vérif C6 dans V1.8 faite : ordre révisé proposé (web + écrans mobiles + pages commerce/prix, aujourd'hui hors périmètre ; puis formats fixes slides/visuels ; identité = outil existant ; natif/CLI plus tard).
- 11h45 DÉCISION C6 : OUI → D17. Les 6 conflits carnet/cible sont tranchés. Restent : écart 3 (compréhension du brief, I1), écart 2 (poids mort), phase 1 (lignes par étape du cœur, asserts auto-écrits, index compressé), I9.
- ~12h Écart 3 vérifié + recherche (carte/ecart3-brief.md), proposition « hypothèse porteuse » envoyée. En attente.
- 11h50 DÉCISION écart 3 : « Ça me va » → D18 (hypothèse porteuse). Suivant proposé : écart 2 (poids mort).
- ~12h05 Écart 2 mesuré (carte/ecart2-poids.md), proposition 3 paniers envoyée. En attente.
- 11h55 Junior veut des recherches ciblées et à jour, croisements, comparaisons. Règle convenue : rechercher pour UNE décision précise ; ouvrir la source d'origine et la dater ; faits de nos runs avant avis externes ; chercher des mécanismes, pas copier. Appliqué : hooks Claude Code (additionalContext après outil, hooks dans la skill) → panier 2 mécanisable. Écart 2 (3 paniers) en attente de validation.
- 11h56 DÉCISION écart 2 : OUI → D19 (3 paniers). Restent phase 1 : asserts écrits par l'agent, lignes par étape du cœur, index compressé ; I9.
- ~12h15 Asserts vérifiés + recherche (carte/asserts.md), proposition envoyée. En attente.
- 12h15 Exemple Run 21 (8 graisses, 60 €) vérifié dans protocole.md : correct.
- 12h00 DÉCISION asserts : « Ça me va » + élargir → D20 avec contrôle de réalité (Run 22 a livré l'erreur d'arrondissement du brief). Junior : penser large, vérifier, rassurer, pas juste affirmer. Restent : lignes par étape du cœur, index compressé, I9.
- ~12h10 Lignes par étape proposées (carte/etapes.md) : 6 étapes, 1 ligne chacune liée à un échec observé. En attente.
- 12h06 DÉCISION étapes : « Ça me va » → D21. Suivant : index compressé concret, puis I9.
- 12h15 Index compressé : brouillon 1,26 Ko (carte/index-brouillon.txt) vs §10 8 k ; source Vercel vérifiée. En attente.
- 12h33 DÉCISION index : validé → D22. PHASE 1 BOUCLÉE. I9 : Junior dit OUI (apprendre des choix), demande mon avis.
- 12h40 I9 avis envoyé (carte/I9-apprendre.md) : oui, apprendre corrections + cadre, pas imposer le goût. En attente.
- 12h40 DÉCISION I9 : OUI → D23 (carnet de goût = juge caché accepté). Junior demande de sauvegarder nos travaux dans le dépôt (choix laissé à Hark) : branche carnet-hark, dossier _carnet_hark/carte/.
- 12h41 Sauvegarde prête : commit local 9ed7143 dans /tmp/dg branche carnet-hark (_carnet_hark/carte/ + journal-projet.md), non poussé ; carte de connexion GitHub présentée. Après connexion : recopier carte/ (fichiers peut-être modifiés depuis), commit, push origin carnet-hark. /tmp peut être effacé : recloner si besoin.
- 13h38 Relecture externe reçue (4 points : anti-gadget, œil séparé complaisant, granularité de l'index, inversion mini-runs). Les 4 vérifiés vrais (Run 25 trace + capture ; V1.8 read_route.py --sommaire ; capture-390 mini-run-01). Trouvé en plus : 27/30 codes de l'index brouillon échouent (préfixes manquants).
- 13h42 DÉCISION : « Ça me va » → D24 (décor retiré), D25 (3 défauts localisés avant verdict), D26 (index codes complets + sous-sections, carte/index-v2.txt, 33/33 OK), D27 (mini-run-01 fixture porte D10). Journal corrigé (01 = Kéro, 02 = Pic du Midi). Suivant : micro-test modèle seul vs Run 26 (proposé avant d'écrire le cœur), puis écriture du cœur.
- 13h47 2e relecture externe (5 points + ITER) : tous vérifiés (Run 26 crème #F4F0E8 + terracotta #B4492A ; Pic du Midi mono + → ; verifier déjà sortie 0/1 ; D15 sans réfs ; α = accord entre juges).
- 13h49 DÉCISION : « Oui » → D28 (≥2 juges sur le désirable), D29 (calibration D3 sur Run 26 + mini-runs), D30 (porte dans l'outil, hook optionnel), D31 (rotation des réfs), D32 (local vs externe), D6 amendé (retouche au palier 1). Suivant : micro-test modèle seul vs Run 26, puis écriture du cœur.
- 13h50-14h03 MICRO-TEST (modèle seul vs Run 26). Bras « sans DG » : sous-agent neuf, brief Run 26 seul (« Conçois l'écran d'accueil d'une application mobile de suivi de dépenses pour un jeune couple. »), aucun accès au dépôt ni au paquet ; ~3 min, ~11 appels, 3 captures. Bras V1.8 = Run 26 existant (197 tours, 47,8 M cache, 21 images, 20 min). Captures 390 px (Playwright 390×844 @2x) anonymisées X = sans DG, Y = Run 26.
  - Jugement de Junior à l'aveugle (14h03) : « Y est plus propre mais X possède plus de fonctionnalités. Style différent. » → mixte, finition pour V1.8.
  - Faits : les deux bras ont choisi seuls fond crème + terracotta + serif ET les prénoms Léa & Malik → a priori du modèle, pas un effet de DG ; V1.8 ne l'a pas corrigé. Sans DG : icônes emoji, carte sombre à halo (marqueurs modale IA en app). Écart de coût ≈ 18× en tours, ≈ 7× en temps, très au-delà de D5 (STANDARD ≤ 1,5×).
  - Réserves : modèle du bras sans DG = celui de Hark, peut-être différent de Run 26 ; prompt de Run 26 non archivé, reconstitué ; 1 paire = indice, pas preuve.
  - Lecture Hark : V1.8 apporte de la finition, mais à un coût hors plafond et sans corriger la palette par défaut du modèle. Cible du DG amélioré : la finition de Y au coût proche de X, avec D29 (calibration marqueurs) prioritaire.
- 14h04-15h21 DISCUSSION DU CŒUR ouverte (4 sujets : finition de Y, budget par étape, palette par défaut, planche en app). 14h06 Junior montre ses widgets de référence (radio 088.5, to-do) : le cœur peut-il atteindre ce niveau ? Hark : plausible, non prouvé. 15h16 « Pas de brief », rappel que Hark a un navigateur → proposition : le cœur lit peu, rend, capture, mesure. 15h21 fiche « Le cœur de DG amélioré » envoyée (6 étapes, V1.8 vs amélioré, mieux = coût probable, rendu non prouvé → banc).
- 15h38 3e relecture externe (4 points) : (1) Hark avait rendu bloquants des choix de style (contredit D3, D16) — vrai ; (2) 390 px seul = angle mort desktop — vrai ; (3) D5 ≤1,5× tenable ? — à moitié : le modèle seul rend et capture déjà (~11 appels), le surcoût = œil séparé + tours de porte → sujet 2 ; (4) « écarts vérifiés / NON VÉRIFIÉS » à l'étape 6 — vrai.
- 15h42 DÉCISION sujet 1 : « Oui » → D33 (bloquant mécanique / alerte de style, 390 + 1440 hors mobile, écarts vérifiés / NON VÉRIFIÉS). Suivant : sujet 2, budget D5 et œil séparé en STANDARD.
- 15h43 Sujet 2 proposé par Hark : A = amender D14 (œil séparé conditionnel en STANDARD), B = garder D14 et monter D5 à 2×.
- 15h45 DÉCISION sujet 2 : A avec 2 ajustements de Junior → D34 (bloquant mécanique corrigé en direct sans œil ; œil sur ≥2 alertes ou flux sensible D12 ; systématique en DIRECTION ; « non déclenché » dit à l'étape 6 ; limite plate mesurée au banc, sinon D5 → 2×). Suivant : sujet 3, palette par défaut.
- 15h46 Sujet 3 proposé par Hark (nommer l'a priori comme alerte) sans l'étape 4 du workflow. 15h56 Junior renvoie le PDF du workflow. Étape 4 faite : la proposition est réfutée par nos propres faits (V1.8 nommait déjà la vague 2 ; Run 26 l'a mesurée et gardée, jugée par l'agent lui-même). Nouvelle proposition : contre-version tirée des réfs quand le marqueur n'y est pas.
- 16h00 DÉCISION sujet 3 → D35, avec renversement de Junior : la version alignée sur les réfs devient la principale, la version au marqueur la contre-version ; absence du marqueur mesurée sur les réfs capturées. D29 aligné sur D33 (« bloquant » → alerte → contre-version). Fait outil : V1.8 mesure déjà les réfs `--url` (refs.json : tailles, couleurs de texte…) mais pas fond, polices ni marqueurs → à ajouter. Suivant : sujet 4, planche en app.
- 16h02 Sujet 4 : étape 4 faite (journal Run 26 : planche ~5 min, vérification ~8 min — Hark s'était trompé en disant la planche la plus chère ; Stitch déc. 2026 ; MDPI mars 2026). Proposé : STANDARD = 3 directions écrites, 1 rendue ; DIRECTION garde la planche.
- 16h10 DÉCISION sujet 4 → D36 avec 2 garde-fous de Junior (champ charpente / mise en page ; piste rendue par défaut = convention du genre tirée des réfs, D1 + D24, les 2 autres en 1 ligne au checkpoint). LES 4 SUJETS DU CŒUR SONT TRANCHÉS (D33-D36). Suivant : écrire le cœur.
- 16h18 Feu vert de Junior : brouillon du cœur dans _carnet_hark/coeur/ (version annotée + version agent nue + index). D29 déjà aligné sur D33 à 16h00 (ec5350d).
- ~16h40 Brouillon 1 écrit : coeur/SKILL.md (version agent, 5,56 Ko index compris, 25/25 codes de l'index vérifiés par read_route.py sur V1.8 R2026-11-25k), coeur/coeur-annote.md (chaque ligne avec ses D et l'échec évité ; liste « à outiller » ; incohérence D3 restante ; 2 questions du banc), coeur/index.txt (= carte/index-v2.txt). En attente de relecture.
- 16h25 Relecture du brouillon 1 par Junior. DÉCISION : D3 aligné sur D33/D35 (marqueurs = alerte → contre-version, renversement D35). Ajouts appliqués : bloquant persistant après 3 tours → NON RÉSOLU en tête du checkpoint ; coût signalé s'il dépasse le budget du mode. Ordre d'outillage retenu : 3 → 2 → 1 → 4 → 5. En discussion : « accents décoratifs multiples » (Junior) vs accents sans rôle déclaré (Hark) ; date de relevé sur la ligne d'habitude.
- 16h27 DÉCISION : « accents sans rôle déclaré (personne, statut, donnée) » (vérifiable par l'outil) et ligne d'habitude datée « relevée 12-2026 ». Brouillon 1.2 figé pour test. Suivant : outillage point 3 (bloquant / alerte dans verifier), puis test gratuit sur mini-run-01 (D27).
- 16h28 Feu vert outillage point 3. HTML de mini-run-01 introuvable (zip cible : captures seulement ; aucune branche) → piège reconstitué (3 débordements). Playwright + Chromium installés dans le bac à sable.
- ~16h55 porte.py écrit et testé (coeur/outils/RESULTATS.md) : piège 3/3 débordements → exit 1, NON RÉSOLU au 3e tour ; piège corrigé → exit 0 ; Run 26 → 0 bloquant, 3 alertes ; sans DG → contraste bloquant. Constat : check_render V1.8 n'isole qu'un débordement par tour. Ouvert : convention data-role pour les accents.
- 16h39 Relecture de porte.py par Junior (4 correctifs + convention). DÉCISION : convention data-accent-role="personne|statut|donnee" (liste fermée) ajoutée au cœur étape 4 ; SKILL.md étape 5 cite porte.py. porte.py brouillon 2 : couleurs par canvas, NON VÉRIFIÉ au lieu de silence, toutes largeurs, un lancement, temp nettoyé. Tests repassés.
- 16h45 Feu vert outillage point 1 (mesure des réfs) avec 2 garde-fous de Junior (rendu réel ; réf illisible = NON VÉRIFIÉ). ~17h05 refs.py écrit et testé : Run 26 contre ses 3 réfs → crème, terracotta, serif absents des 3 → D35 aurait inversé ; réf illisible → pas d'inversion ; témoin positif → passe. Faille police non classée corrigée. porte.py chemin d'erreur testé (code 2). SKILL.md étape 3 cite refs.py. Reste : 4 (déclencheur œil, partiel dans porte), 5 (compteur d'appels), rayons emboîtés, médiane D16.
- ~17h00 Junior demande une sauvegarde pour reprise : REPRISE.md ajouté (état, fichiers, méthode, relance des outils, suite) + microtest/ copié.
- 18h20-18h35 OUTILLAGE (Hark, relecture externe de refs.py 50a5c45 transmise par Junior) : refs.py brouillon 2 (mono None, code 2 sur marqueur du rendu non classé) ; porte.py brouillon 3 (rayons emboîtés, alerte) ; compteur.py (D5). Tests et constats dans coeur/outils/RESULTATS.md. Ouvert : fond lu à 390 px, lecture de LITE ~1×, médiane D16.
- 18h31-18h45 Junior tranche : fond de refs.py d'abord (html/body ou conteneur ≥ 80 %, grille en repli) ; LITE 1,2× provisoire ; banc en .jsonl contre .jsonl (D5 amendé). refs.py brouillon 3 fait et testé (RESULTATS.md).
- 18h37-19h00 medianes.py (D16) écrit et testé avec les 3 garde-fous de Junior ; porte.py --seuils. Ouvert : unifier l'instrument tailles/couleurs porte/medianes ; axes page entière (landing vs app).
- 18h43-19h10 Junior tranche : un seul instrument, premier écran. mesure.py partagé par porte.py (brouillon 4) et medianes.py (brouillon 2) ; écart avec mesures_page V1.8 chiffré ; garde-fou axes (médiane < 2 → non comparables). Correction : rayons sans DG = 9 éléments, 4 défauts distincts (pas « 9/9 »).
- 18h55-19h20 Junior : mode économe (quotas). Palier 1 étape 1 = 1 run DG amélioré STANDARD, brief Run 26. banc/palier1/preparer.sh (installe cœur + outils + savoir V1.8, testé) et protocole.md (prompt mot pour mot, mesures après run). porte.py trouve check_render.py à côté de lui une fois installé.
- 19h09-19h20 Test de fumée exécuté dans Hark (sous-agent neuf, ~3 min, 12 appels déclarés) : D34/D35/D36 déclenchés comme prévu, porte 0/0, refs 0 marqueur, medianes 1 alerte (4 couleurs > 3). Écarts : pas de .jsonl, contexte Cameroun fuité (FCFA), aveugle imparfait. Planche X/Y/Z envoyée à Junior. banc/palier1/dg-hark/RESULTATS.md.
- 19h25 Verdict aveugle Z > X >> Y (Z = DG amélioré, X = Run 26, Y = sans DG). 9375 confirmé (fr-FR ne groupe pas 4 chiffres) ; écart d'arrondi de X réfuté (341,09 exact). 1 juge seulement (D28).
- 22h16-22h35 Lot Phase 0 + tri V1.8 lot 1 (design/savoir/, 4 fichiers). Cœur : rayons emboîtés faux, medianes.py à l'étape 5, compteur.py et « non mesuré sans témoin » à l'étape 6, LITE ≤1,2× provisoire, ligne montants. porte.py brouillon 5 : milliers (bloquant si hétérogène, alerte si séparateur < 0,12 em). CORRECTION : « 9375 » de Z = U+202F de Manrope à 0,09 em, pas fr-FR (qui groupe dans Chromium 161) ; useGrouping inutile. Contre-relecture du tri : carte/tri-v18.md (8 routes du cœur touchées). En attente de Junior.
- 22h29 DÉCISION Junior « Oui » : garder porte.py brouillon 5 + unités et exclusions de sa version → brouillon 5.1 (fixtures/milliers-unites.html). Bloquant / alerte du brouillon 5 conservés.
- 22h40 preparer.sh copie aussi medianes.py et compteur.py (cités par le cœur depuis la Phase 0 ; oubli relevé à la relecture du tri de Junior).
