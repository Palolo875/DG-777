# Travaux d'analyse (Analyse, assistant de Junior) — 31/12/2026

Copie de sauvegarde des travaux menés avec Junior le 31/12/2026 sur DG-777, pour reprendre facilement.
Lecture seule du dépôt au moment de l'analyse (revue/v1-13 à 34e488c puis 6355d21).

## Contenu du dossier
- `00-synthese.md` (ce fichier) : architecture, comparaison des versions, verdict, priorités, reprise.
- `pepites-v18.md` : inventaire vérifié des 39 pépites de la V1.8 (référence : 164 fichiers), statut dans v4, rapprochements avec trouvailles.md, retri-sources-archives, tri-v18, inventaire-reste-23-12, reserve-composition-finition, reserve-v18.
- `recherche-web.md` : audit des 28 sources externes citées dans le dépôt + recherche web qui confirme, nuance ou renforce chaque pépite et priorité.

## 1. Architecture
- `main` : README d'une ligne + ZIP V1 (`Design_Governance_V1_GITHUB_R2026-11-15k.zip`, 151 fichiers). En retard sur le travail réel.
- `carnet-hark` : carnet de travail, presque tout dans `_carnet_hark/` (1-vivant, 2-sources, 3-preuves, 4-archives) ; contient DG v4 (`1-vivant/dg-v4/`).
- `revue/v1-13` : un commit (puis D112-D115) au-dessus de carnet-hark ; constitution v1.13 (D105-D111 : le juge choisit toujours sans personne, seule l'étiquette dépend de son statut ; montée Simple→Studio ; justification ligne à ligne au lieu des plafonds ; budget de coût D111). Aucun code Python changé à ce stade.
- Pile : Python + Playwright/Chromium, fichiers locaux uniquement, pas de serveur ni base.

## 2. Versions de la skill
- V1 (ZIP de main, 15/11), V1.8 (référence = `Design_Governance_V1_GITHUB_R2026-11-25k.zip`, 164 fichiers, branche `claude/chat-session-bfv0no` ; la version LOCAL de 158 fichiers est identique sauf 6 fichiers de distribution et le README), DG v4 (`1-vivant/dg-v4/SKILL.md`, 7 Ko).
- Variantes d'essai : `3-preuves/bancs/etape7/bras-F`, `etape8/bras-G` ; ancien état v4 : `4-archives/v4/`.
- Constitution : 14 versions (v0 à v1.13). Architecture : v3, v3.1, v3.2.

## 3. Verdict
- Mesuré (bancs) : aucune version de la skill n'a encore battu le modèle seul. Banc 7 : DG v4 dernière sur les 2 lots ; étape 3 : modèle seul > DG ; étape 4 : modèle seul + porte gagne à l'aveugle pour 1,4×. V1.8 jamais lancée en vrai. Run Studio Terrific : goût NON VÉRIFIÉ, sans témoin.
- Architecture : v4 la plus saine (cœur 7 Ko, fiches à la demande, petits outils testés). Contenu : la V1.8 garde l'or (moteur anti-convergence, listes de tics, lien défaut→geste).
- Cible : squelette v4 + v1.13, nourri de l'or V1.8, allégé de la procédure. Verdict A contre B (D69) sur ≥ 3 projets avec second juge pour trancher.

## 4. Incohérences relevées dans v4
- Deux vocabulaires de modes : LITE/STANDARD/DIRECTION (SKILL.md) vs Retouche/Simple/Studio (constitution).
- Renvois vers des fichiers absents de dg-v4 : `parcours.py`, `read_route.py --trouver`, `scripts/MODE-EMPLOI.md` (le mode d'emploi est dans `outils/`).
- La règle du juge v1.13 n'est pas encore dans SKILL.md ; budget LITE ≤ 1,2× absent de D111.
- Pas de CI ; dépendances vers /tmp ; `MISE-EN-ROUTE.sh` extrait le ZIP V1 de main ; 9 images retirées restent dans l'historique Git public.

## 5. Priorités consolidées
1. Router les 15 recettes en réserve, en commençant par `mouvement-interface` (`prefers-reduced-motion: no-preference`).
2. États atteignables par `?etat=` dans `etats.py`.
3. Test de l'agent neuf sur la consigne Studio (avant run 2).
4. Les 5 pépites de réserve jamais entrées (pipeline L61 et L91, verification L72, repondre L27, evolution L142).
5. Signal « page plate » de `planche.py` V1.8, absent de `planche_ecrans.py`.
6. Contraste non textuel WCAG 1.4.11 (bordures de champs, icônes porteuses).
7. Supprimer la dépendance au zip V1.8 hors banc.
Renforcements issus de la recherche : choix du juge Studio par paires dans les deux ordres (VAB : 47 % sur 2 images → 7 % sur 4) ; accepter `U+202F` (CLDR fr) dans porte.py et la correction typo ; checklist par page tirée de sujet.md pour oeil.py ; test contre design-bench.

## 6. Écarts trouvés dans les registres
- trouvailles.md : 84 lignes, 78 confirmées, 5 partielles (L85, L111, L112, L120, L143), 1 fausse (L51 : `OUT/planche.py` n'est pas la planche V1.8). 15 lignes proposées à ajouter (voir pepites-v18.md).
- inventaire-v18.md : `principes.py` classé « outil gardé » alors que rien ne l'appelle ; raison donnée pour SKILL.md fausse.
- Sources : RefCraft citée « ICLR 2027 » alors que c'est un préprint (oct. 2026) ; WebWeaver « 45 % → 90 % » non vérifiable dans le résumé public.

## 7. Reprendre
Lire ce fichier, puis la section « Résumé » en tête de `pepites-v18.md`, puis `recherche-web.md` section B. Rien de ce dossier n'a été appliqué au code : ce sont des constats et des propositions, à trancher par Junior.

## 8. Note de mise à jour (Review, 31/12/2026 23h59, au regroupement sur carnet-hark)
Ce dossier a été écrit sur revue/v1-13 à 6355d21. Depuis, carnet-hark a avancé de 9 commits ; trois passages ci-dessus sont dépassés :
- Section 1 : « revue/v1-13 : un commit au-dessus de carnet-hark … Aucun code Python changé » — faux à présent : carnet-hark contient v1.13 et D112-D126, et du code a changé (D123-D124 : sans-personne.py, verifier-phase.sh, recette 19).
- Section 5, priorité 3 « Test de l'agent neuf sur la consigne Studio (avant run 2) » — fait deux fois (lectures à sec D123, D124).
- Section 3 « aucune version n'a encore battu le modèle seul » — reste vrai ; le test 1 (Kola) a de plus manqué la garde de coût (3,14× pour 3×, D126). Voir 3-preuves/bancs/test1-studio-autonome/run-1/.
Le reste (pépites, recherche web, priorités 1-2 et 4-7) n'a pas été revérifié à ce regroupement.
