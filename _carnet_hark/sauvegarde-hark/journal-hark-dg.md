- 18:10 User asked if Hark can access repo DG-777 (all branches). Cloned it; offered to resume from carnet-hark REPRISE.md (remaining tooling, then bench D6).
- 18:12 Reviewed the workflow PDF: judged solid; flagged it's stale (D23 vs D36, coeur already written), cost-priority not in the promise, and suggested mini-benches every ~10 decisions. Offered to update it.
- 18:14 Reviewed design-system-cible.zip and a first-principles PDF; offered to tag D0-D36 fact vs hypothesis.
- 18:35 Applied external review of refs.py, added nested radii to porte.py and compteur.py (D5); pushed 988b76f to carnet-hark. Asked Junior: fix 390px background first? LITE 1.2x provisional.
- 18:45 refs.py background fix pushed (f7d5547), D5 amended. Offered D16 refs median next.
- 19:00 medianes.py (D16) pushed 809738a. Offered to unify measurement instrument before bench.
- 19:10 mesure.py shared instrument pushed eeda1f7; tooling complete; corrected radii figure (4 distinct defects, not 9/9). Next: bench palier 1.
- 19:20 Prepared palier 1 smoke test (d86c71e), gave Junior the launch message for Claude Code.
- 19:20 Ran smoke test in Hark subagent, measured, sent blind X/Y/Z board (key: X Run26, Y sans DG, Z DG amélioré). Awaiting verdict.
- 19:30 Revealed blind key, verified judge's defects, offered témoin run in Hark.
# 2026-12-21

- 08:15 Phase 0 de DG-777 appliquée (ordre de Junior du 20/12 20:54) : `coeur/SKILL.md` — « rayons non emboîtés » → « rayons emboîtés », `medianes.py` et `compteur.py` cités, « dans le budget » → « non mesuré sans témoin », LITE ≤1,2× provisoire, nombres `useGrouping: 'always'` ; `porte.py` brouillon 5 avec contrôle FINITION des milliers/décimales (D20), testé (`fixtures/nombres.html`) ; D20 amendé. Commit local 6af5770 sur carnet-hark, non poussé (GitHub déconnecté).
- 08:30 Tri critique indépendant de V1.8 écrit dans `_carnet_hark/carte/tri-v18.md` (17,6 Ko) : challenge du tri de Junior (CFT-01/02/04a/06, États pertinents, COMP-TITRE-LIGNE), tri des fichiers non ouverts (direction, agent, formes, guides, scripts), découverte du noyau compilé (`build_core.py`, `NOYAU`, `COMMON` 37 blocs), piste I3 « 1 geste + 1 preuve », 5 décisions à trancher. Pistes externes vérifiées à la source (adamholter 2026-07-09, Taste Skill 2.6 2026-12-17, AUV-Bench 2026-09-28, 24,7 % = diagnostic fin).
- 18:46 Point sur le dépôt DG-777 pour Junior : carnet-hark à 2c0432b, 7 fiches restantes ; clone local resynchronisé.
- 19:10 donnees-micro v2 poussée ; question D48 (A/B) posée à Junior.
- 19:18 typo.md v2 poussée ; D48 appliqué ; question à Junior sur 3 ajouts typo et suite etats-formulaire.
- 19:55 etats-formulaire v2 poussée (c517d73) ; question à Junior sur le rebranchement de l'index vers les fiches.

---
### Mon 2026-12-21 8:17 PM WAT (UTC+01:00)

- 19:55 D49 consigné : un seul propriétaire par règle — micro-libellés dans `typo.md` (hypothèse ajoutée : ≥12 px à 390 px, contraste 4,5:1, raccourcir plutôt que rétrécir) ; troncature et contenu long dans `etats-formulaire.md`. Cette fiche v2 couvre 7 sections : états, accueil vide, troncature, saisie/erreur, clavier/focus, engagement, mobile ; `fiches.py` au vert, 2 tests. Ajouts Etalons retenus : boîte de dialogue avec focus trap/Échap/restauration, onglets/radiogroup au clavier, labels et erreurs accessibles, saisie conservée, confirmation d’action irréversible, cibles tactiles, chargement stable, tableaux mobiles.
- 19:55 Test agent neuf : aucun bloquant dans le périmètre de la fiche, mais trou systémique relevé : l’index du cœur pointe vers les codes V1.8 et jamais vers `coeur/fiches/`, ce qui empêche un agent neuf de trouver les fiches. À décider : rebrancher l’index maintenant ou après les 12 fiches. Reste 4 fiches : `techniques`, `media-image`, `atelier-finition`, `identite`.
- 20:20 techniques.md v2 poussée (29dd056) ; D51 proposé en attente de Junior.
- 20:36 media-image.md v2 poussée (c8ce770) ; D51 validée ; reste atelier-finition et identite.

---
### Mon 2026-12-21 9:26 PM WAT (UTC+01:00)

- 20:35 Sauvegarde durable poussée sur `carnet-hark` : commit `31b869b`, tag `sauvegarde-2026-12-21-soir`, branche `sauvegarde-6af5770`. Ajout de `_carnet_hark/sauvegarde-hark/` (1,3 Mo) avec rapports bruts des tests, tri V1.8, planches du jugement aveugle, notes projet et `LISEZMOI.md`. `REPRISE.md` commence désormais par un bloc « État actuel » ; `coeur/SKILL.md` reste gelé à 6 994 o. À corriger plus tard : affirmation erronée « 9375 FCFA sans espace » dans `banc/palier1/dg-hark/RESULTATS.md`.
- 00:10 DG-777 : étape 5, A5 mesuré (10/12), commit 2d49430 ; en attente de Junior : exception d'espacement (#11) et composition de l'opacité (#13) avant P5.

---
### Wed 2026-12-23 2:25 AM WAT (UTC+01:00)

- 01:10 : sauvegarde complète poussée sur `carnet-hark`, commit `6e87457`, tag vérifié `sauvegarde-2026-12-23`. `REPRISE.md` réécrit avec un bloc « État actuel » et instructions de reprise ; ajout de `sauvegarde-hark/bancs-locaux-2026-12-23/a5` (prompt, trace, données, harnais) et mémoire projet rafraîchie.
- Chantier B poussé dans `76f8211` : `direction#diverger` impose 2 dimensions distinctes parmi 7 ; inventaire V1.8 exhaustif (164 fichiers) ; greffon `references_timeout.py` à 15 s ; proposition étape 6 vitrine Kola & Fils, sans run. En attente : décision sur D57, `references/recettes.md`, garde-fous icônes/mouvement et feu vert étape 6.
# 2026-12-24
- 12:30 WAT: GitHub reconnecté. Dépôt DG-777 vérifié : aucun changement depuis d8abb3f (02:11 WAT, banc 7 consignes figées). Clone local remis à jour (fast-forward 41 commits), rien de non poussé ; 6af5770 déjà sur la branche sauvegarde-6af5770. PR #1 toujours ouverte, non fusionnée, inchangée depuis le 26/11. Banc 7 lot 1 attend le message de Junior après la remise du quota 13h30 WAT.

---
### Fri 2026-12-25 2:38 AM WAT (UTC+01:00)

# 2026-12-25
- 00:50 WAT : Lot 1 du banc 7 jugé et révélé. Verdict aveugle Junior : K > L > M ; clé K = A7 (modèle seul), L = F7 (frontend-design), M = B7 (DG v4). A gagne, B = 0 victoire sur 1 lot. Porte : A 1 bloquant corrigé par P, F 2, B 0. Résultats, pages, relevés et clé poussés sur `carnet-hark` dans le commit `8669775`.
- 00:55 WAT : Contrôles détecteur 7 « barre de graphique ≠ valeur déclarée » et 8 « nombre/unité coupés » ajoutés en mode `--essai`, fixtures 4/4 et recette sur 28 pages ; commit `a1361f9`. Les contrôles restent en essai pour le lot 2 afin de ne pas modifier B entre les lots.
- 01:02–01:25 WAT : Lot 2 (vitrine atelier d’ébénisterie Essomba) lancé puis planche K/L/M produite. A : 200,9 s, 2 bloquants ; P : 157,6 s, 0 ; F : 326,7 s, 2 bloquants ; B : 286,5 s, 0. Tous sous 2× le coût d’A. Planche livrée à Junior en zip, clé `cle-lot2.txt` non révélée. Commit de sauvegarde `b033bf1`. Règle : si B ne gagne pas ce lot, arrêt et lot 3 économisé.
- 01:25 WAT : Lot 2 poussé avec REPRISE mise à jour ; verdicts attendus avant révélation. Quota vérifié : plan Hark Pro, état OK, 19 % quotidien utilisé.
- 02:03 WAT : clarification des modes : lot 1 B a tourné en STANDARD ; lot 2 B s’est classé DIRECTION pour la vitrine, mais les Coupes D62b ont empêché le rendu des 4 esquisses et l’œil séparé systématique. Le checkpoint note ces écarts, ainsi qu’un titre cassé en 5 lignes à 1440 px et un trait parasite non corrigés.
- 00:45 WAT : section « Tableaux de bord : 4 écrans fournis par Junior (25/12) » ajoutée dans `carte/reserve-composition-finition.md`, non sourcée et en hypothèses, commit `9c907ff`.
- 11h30 DG-777 : lot 2 révélé (F7 1er, B7 dernier), banc 7 arrêté, commit cc50580.
- 20h35 DG-777 : vérif réserves + brainstorm 7 pistes, attente choix Junior.
