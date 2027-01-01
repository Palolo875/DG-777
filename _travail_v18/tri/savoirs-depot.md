# Savoirs du dépôt utiles au tri de DG V1.8

Écrit le 1/1/2027 (heure de Douala). Lecture seule : rien n'a été modifié dans `/workspace/pub-plafond/_carnet_hark/` (HEAD 1a07b69, 1/1/2027 09:57), rien poussé, aucun run.
But : partir de ce que le dépôt sait déjà avant toute recherche fraîche. Les chemins sont relatifs à `_carnet_hark/`.

Solidité : **mesuré** (banc ou mesure sur plusieurs cas) · **n=1** (un run, un brief) · **lecture** (analyse de texte, jugement argumenté) · **opinion** (piste, intention) · **source externe** (recherche ou page tierce déjà lue et notée dans le dépôt).
Lots : 1 = lectures obligatoires (SKILL, tronc, étapes) · 2 = vérité et finition de livraison · 3 = idée et divergence · 4 = outils · 5 = savoir à la demande · 6 = sortie du paquet agent.

## 1. Vue d'ensemble et registres

| Document | Ce qu'il établit | Solidité | Sert à |
|---|---|---|---|
| `00-LIRE-ICI.md` | Carte du dépôt ; base actuelle = constitution v1.13 + architecture v3.2. | lecture | repérage |
| `1-vivant/trouvailles.md` | Registre unique (D73) : chaque trouvaille avec preuve et statut REPRIS / À REPRENDRE / LAISSÉ. Lignes clés : emplacement-photo LAISSÉ (contredit v1.5, D72, l. 40) ; tirage LAISSÉ (B7d, 3,93×, l. 55) ; tirage « produit l'idée propre » REPRIS en partie (D82, l. 47) ; regard.py carte d'attention LAISSÉ (D97, l. 77) ; runs lisent 11 routes sur 96 (l. 109) ; sujet.py vérifie la forme, pas la fouille (l. 129) ; NN/g photos → seuil 120 px (D80, l. 139). | mélange, chaque ligne cite sa preuve | lots 2, 3, 4 |
| `1-vivant/decisions.md` (D1-D128) | D37 : rangs retirés (« le rang déclaré se trompe »). D41 : SEQUENCE gardée entière, index « formulaire » corrigé. D58 : marqueurs actifs seulement avec groupe témoin. D72 : contenu absent → composer sans, manques en tête de note. D80 : photo affichée ≥ 120 px. D85 : fini.py. D95 : planches V1.8 = format des exemples de jurisprudence ; seuils de sobriété laissés. D97 : regard.py laissé. D111 : budget 2× / 3×, arrêt si un tour n'améliore pas. D128 : bras V1.8 sur Kola. | décisions, preuves citées | tous lots |
| `1-vivant/corrections-junior.md` | Corrections de Junior : « l'optimisation ne doit pas dégrader le rendu » ; invariants apportés le 24/12 (surface achevée, jamais cadre vide). | opinion (Junior) | lot 2 |
| `1-vivant/jurisprudence.md` | J001 : « Photo à fournir » et cadres vides visibles (Terrific essai 1), attrapés par aucun contrôle → fini.py en place (D85). J002 : barre aplatie. | n=1 par cas | lot 2 |
| `1-vivant/couts.md` | Studio « non mesuré en autonome » : périmé depuis le test 1 (3,14×). | périmé | — |
| `1-vivant/critere-reussite.md`, `ideal.md` | DG réussit s'il bat V1.8 et le modèle seul à coût tenu ; idéaux I1-I8. | opinion | critère du tri |
| `1-vivant/travaux-hark/discussion-trouvailles-2026-12-31.md` | Revue section par section ; biais du témoin A corrigés (D96) ; juge du choix (duel.py) non éprouvé. | lecture | méthode de banc |

## 2. Lectures et tris de V1.8 (2-sources)

| Document | Ce qu'il établit | Solidité | Sert à |
|---|---|---|---|
| `2-sources/tri-v18.md`, `inventaire-v18.md` | Ancien tri, lots 1-5 ; inventaire-v18 classe SKILL.md « hors run » (erreur relevée le 29/12). Portent sur le zip GITHUB 164, pas le LOCAL 158. | lecture | tous lots (colonne « ancien tri ») |
| `2-sources/inventaire-reste-23-12.md` | Reste V1.8 (gouvernance, scripts, recettes). Commandes : tirage et chantier « Hors run » (profil STYLE tiré au hasard, hors références) ; leviers hors run (doublon) ; icones hors run (60,7 Mo, Lucide marqueur). Pépites de gouvernance : pipeline l. 61 et 91, structure 2 tests. | lecture + essais d'outils locaux | lots 3, 4, 6 |
| `2-sources/lectures-2026-12-27/v18-savoir.md` | L'or de V1.8 est petit : moteur anti-convergence (inventaire, phrase d'idée, test du concurrent, modale au second degré et défendue, source par piste, test de trame) et catalogues de tics. Estime ≈ 15 k lus d'avance contre 144 k. Range le classement par rang dans l'or (§2.1), contredit ensuite par D37. | lecture, tailles estimées | lot 1, lot 3 |
| `2-sources/lectures-2026-12-27/v18-systeme.md` | La valeur est dans ~5 500 lignes de Python qui regardent le rendu ; check_render = la porte ; signal → geste de finition ; contraste sur fond réel de regard ; critique = graine de l'évaluateur séparé ; gouvernance = processus d'équipe, rien pour un agent seul ; coût déclaré 116-208 tours, 14-27 min ; « Efficacité : NOT-VERIFIED ». | lecture | lots 1, 2, 4, 6 |
| `2-sources/lectures-2026-12-27/dg-v4.md` | porte.py = seule pièce prouvée (1,4× ét. 4, 1,75× ét. 6, 1,54× banc 7 lot 1, 0 bloquant) ; discipline de fixtures du détecteur ; savoir vérifiable des fiches. Faiblesses v4 : banc 7 perdu sur la qualité à coût tenu ; B7 lot 2 « visuellement inachevée » (3 cadres « Photo à fournir ») ; Design Theater des 3 directions écrites. | lecture sur bancs | greffes v4 |
| `2-sources/lectures-2026-12-27/sources.md` | Contradictions C1-C13 entre documents (seuils de contraste, longueur de ligne, budget de titre, couverture contre D0, statut de chemins.md, personnalisation). | lecture | cohérence |
| `2-sources/contre-verification-2026-12-23.md` | Rien d'oublié dans le hors run, sauf research_brief (« décision changée »). | lecture | lot 6 |
| `2-sources/audit-sources-2026-12-23.md` | Sources de tendance : un signe ne vaut que contre un groupe témoin ; verdicts sur les recettes (15 gardées, 2 rayées). | source externe vérifiée | lot 5 (convergence) |
| `2-sources/revue-convergence-2026-12.md` | Revue des marqueurs de convergence. | lecture | lot 5 |
| `2-sources/recherche-2026.md` | Décisions confrontées à l'état de l'art : cœur court (< 500 lignes, < 5 000 jetons, Agent Skills) ; porte bloquante ; signaux de goût jamais interdits ; DesignPref α = 0,25. | source externe | lot 1 (taille du cœur) |
| `2-sources/recherche-da-polish-2026-12-23.md` | Recherche direction artistique et polish ; test du prompt voisin. | source externe | lot 3 |
| `2-sources/discussion-pipeline-composition-2026-12-23.md` | Seule la porte est prouvée ; références 29-42 % du temps et contrôles en 3 tours ~40 % coûtent sans gain de DA mesuré ; tables SUPPORT/GRID/SCENE = vocabulaire de classement, presque rien pour construire ; étape 6 : cadre photo vide perdu, matière honnête gagnée. | lecture sur bancs | lots 1, 2, 4 |
| `2-sources/reserve-composition-finition.md` | Réserve non routée : ordre de composition (chemins l. 133), invariants de Junior, « surface achevée (jamais … cadre vide) ». | opinion | lot 2, lot 5 |
| `2-sources/sources-junior/*.txt` | Textes de Junior sur la composition (3 piliers, 4 lois, 4 leviers de polish). | opinion | lot 5 |
| `2-sources/vercel-command-2026-12-23.md` | Guide Vercel classé : la plupart couvert par check_render + porte ; « lien d'évitement » mesurable, non relevé. | source externe | lot 2 (lien d'évitement Kola) |
| `2-sources/I3-studio.md` | Du propre au niveau studio : inventaire sans rang ni %, modale défendue esquissée, 1-2 dimensions poussées. | opinion, hypothèse | lot 3 |
| `2-sources/I9-apprendre.md` | Apprendre des corrections de la personne ; risques de personnalisation. | source externe | hors tri V1.8 |
| `2-sources/notes-integrite.md` | Extraits d'integrite.md gardés en note, hors run. | lecture | lot 6 |
| `2-sources/references/LISEZMOI.md` | Les images de référence ont été retirées du dépôt. | fait | lot 5 |
| `2-sources/sources-comparatif-2026-12-27.md` | Tailles de la carte V1.8 ; skills concurrents (frontend-design ~9,4 Ko) ; mesures Rams ; WebGen-Agent : garder le meilleur. | source externe | lot 1 |
| `2-sources/v18-plafond/` | Copie mot pour mot de recettes, finition, catalogue, choisir, images-et-sources ; planches = « références montrées ». Rien d'actif. | copie | lot 5 |

## 3. Suivi Claude (2-sources/claude-suivi/)

| Document | Ce qu'il établit | Solidité | Sert à |
|---|---|---|---|
| `Convergences_observees.md` | Même idée revenue 3-4 fois sur le même brief par des agents indépendants ; run 22e : « rang 3 » déclaré pour une idée convergente → « le rang déclaré se trompe ». | mesuré (observation sur plusieurs runs) | lot 1 §4, lot 3 |
| `Reverse_1_runs_23_24.md` | Le tirage a produit l'idée gardée aux runs 23-24, mais a été absorbé par la modale au run 22 ; probabilités, rangs et défense de la modale sans effet visible ; voix comparée sur le vrai titre et signaux de verifier = causes nettes ; recettes presque jamais lues (1 en 3 runs). Causes « probables ». | n≈3, probable | lot 3 (tirage), lot 1 §4 |
| `Verif_modale_esquissee.md` | Modale moins construite aux runs 10 et 12, loyale aux 14 et 16 ; le concurrent le plus difficile n'est jamais esquissé ; choix en vignette. | mesuré sur 4 runs | lot 3 |
| `Exploration_systeme.md` | Runs 21-24 : noyau + tronc + 11 routes sur 96 ; composition, STATE, STYLE, CFT jamais lus ; l'agent compose de mémoire. Antérieur aux étapes ESQUISSES/CONSTRUCTION de V1.8. | mesuré (journaux) | lot 1 |
| `Reverse_2_references_reelles.md` | Références haut de gamme : peu de tailles, familles, couleurs ; nos rendus multiplient les décisions. Seuils tirés de là réfutés plus tard (seuils-references). | mesuré, puis réfuté comme seuil | lot 1 §6, lot 5 |
| `Registre_des_runs.md` | Runs 9-16 : paquets, briefs, coûts (≈17-21 min). | mesuré | coût |
| `carte.md` (R2026-11-15o) | Poids dans le savoir, usage dans la procédure ; gouvernance lourde et peu utilisée. | mesuré | lot 6 |
| `Pistes_innovantes.md`, `Pistes_25_novembre.md`, `Lot_20_Propositions.md` | Pistes (noyau index, œil délégué, modale empirique, budgets) ; propositions de construction. Rien d'intégré à l'époque. | opinion | lot 3 |
| `Carnet_de_gout.md` | Jugements de Junior à l'aveugle ; run 25 : idée devenue objet-concept littéral, « gadget ». | opinion (Junior) | lot 3 |

## 4. Analyses, propositions, plafond (1-vivant)

| Document | Ce qu'il établit | Solidité | Sert à |
|---|---|---|---|
| `travaux-analyse/pepites-v18.md` | 39 pépites : 15 intégrées, 13 partielles, 3 réservées, 2 absentes, 6 écartées. #2 rangs écartés (D37) ; #21 planches réservées, effet non mesuré ; #22 regard séparé partiel ; #28 emplacement-photo écarté (D72) ; §7 : gouvernance, routage lourd, guides, prose générique à ne pas prendre. LOCAL 158 et GITHUB 164 identiques sauf README. | lecture vérifiée | tous lots |
| `travaux-analyse/recherche-web.md` (31/12) | 28 sources externes auditées (24 vérifiées). Rang auto-déclaré non calibré → écartement D37 confirmé ; auto-correction sans signal externe plafonne (Self-Refine, Huang) ; juges sensibles à l'ordre. | source externe | lot 1 §4, §8 |
| `travaux-analyse/00-synthese.md` | Écrit avant le test 1 : aucune version n'avait battu le modèle seul ; priorités (recettes en réserve, planche). | lecture, daté | contexte |
| `travaux-hark/lecture-v18-pour-v3-2-2026-12-29.md` | 5 utiles non repris : check_render --baseline, déclaration de direction « vue ou non vue », B1b + B3, EVALUATION_CASE, statuts de source. À ne pas reprendre : RUN_CARD, lecture d'office 144 k, rangs, tirage/chantier/leviers/icones, recettes qui prescrivent une apparence. Écarts tri / V1.8 réelle. | lecture | lots 2, 4, 6 |
| `travaux-hark/inventaire-pieces-*`, `revues/` | Inventaires et revues des pièces v4. | lecture | greffes v4 |
| `plafond/chantier-plafond.md` | P1-P7 : plancher / plafond séparés ; P3 ~30 idées écrites, élimination par tests ; P6 trois choix (aboutie, juste, meilleure base), plancher élargi aux traces de chantier ; P7 bloc idée Kola : F, B, puis rien. | décisions | lot 3 |
| `plafond/carte-plafond.md` | Moyens de viser surtout hors du chemin (tirage, rapprochement, recettes de moyens, CFT-00) ; C3 le choix favorise le fini ; C6 seuils de sobriété réfutés ; C8 matière codée peu outillée ; faits Kola V1.8. | lecture | lot 3 |
| `plafond/leviers-plafond.md` | L1-L15. L3 : tirage, preuves mêlées (Reverse_1 probable ; Google Labs ~3× variété, préférence 35,3 → 38,8 %) ; §5 : aucun trou comblé par le web. | lecture + source externe | lot 3 |
| `plafond/recherche-plafond.md` | Recherches et concurrents sur l'idée et le désir ; diversité, fixation sur les premières idées ; juges. | source externe | lot 3 |
| `plafond/grille-plafond.md`, `essai-grille-kola.md`, `bloc-idee-kola.md` | Grille validée (9 critères) ; essai sur Kola (contaminé) ; 38 idées, 7 gardées. | lecture, papier | lot 3 |
| `propositions/constitution-v1.13.md` | Règle 1 : manque un avis, un prix ou une photo → composer sans, signaler dans la note. Règle 5 : vérifier avant de livrer et après chaque correction, revenir à la dernière version saine. Règle 8 : livrer une page finie, note avec ## Manque. | règles décidées | lots 1, 2 |
| `propositions/` (architectures, pièces 6-10) | Conceptions v4 successives. | opinion | greffes v4 |
| `dg-v4/fiches/brief.md` l. 26-29 | « Compose sans l'élément manquant … sans emplacement vide ni “à fournir” visible (D72) » ; source cadrer.md CNT-01, remplacé par D72. | règle décidée | lot 2 |
| `dg-v4/fiches/media-image.md` | Routes d'image ; génération d'atmosphère seulement (D72). | règle | lot 2 |
| `dg-v4/fiches/sequence-sections.md` l. 20 | Mobile : la séquence se recompose au lieu de se comprimer ; source SEQUENCE. | lecture | lot 1 SEQUENCE |
| `dg-v4/outils/fini.py` | Bloquant : mot d'inachevé visible (« à fournir »…), image cassée ; alertes : lien sans effet, bloc vide ≥ 120 px. | outil, J001 | lot 2 |
| `dg-v4/outils/porte.py` | Texte masqué sous un élément fixe ; focus masqué ; reflow 320. | mesuré (bancs 4, 6, 7) | lot 2 |
| `dg-v4/outils/sujet.py` | --page : photo fournie affichée ≥ 120 px à 390 (D80). | outil | lot 2 (photo 112 px) |
| `dg-v4/outils/RESULTATS.md` | Essais de porte, refs, compteur, médianes ; check_render n'isole qu'un débordement à la fois. | mesuré sur fixtures | lot 4 |
| `dg-v4/reserve-v18.md` | Recettes V1.8 gardées en réserve, non routées ; recettes rayées (D58). | lecture | lot 5 |

## 5. Preuves (3-preuves)

| Document | Ce qu'il établit | Solidité | Sert à |
|---|---|---|---|
| `RESULTATS-bancs.md` | Synthèse : modèle seul ou frontend-design battent DG v4 ; seule la porte tient le coût. | mesuré | critère |
| `bancs/etape2/RESULTATS.md` | DG ≈ 4,6× en appels ; faux positif habillage_gabarit. | n=1 | lot 4 |
| `bancs/etape3/RESULTATS.md` | Nouveau B > B étape 2 > A (Junior, aveugle) ; coût 6,5×. | n=1 | coût |
| `bancs/etape4/VERDICT.md` | Modèle seul + porte : 2 bloquants corrigés, 1,4× ; « la porte devient le socle ». | n=1, aveugle | lot 2 |
| `bancs/etape6/VERDICT.md` | A6 > B6 ; « son cadre photo vide pèse contre lui » ; B6 4,76× ; A6 + porte 1,75×. | n=1 | lot 2 (photo) |
| `bancs/etape7/lot1…/RESULTATS.md` | A > F > B ; justesse (barres exactes) décide. | n=1 | lot 2 |
| `bancs/etape7/lot2…/RESULTATS.md` | F > A > B ; B7 « visuellement inachevée (3 cadres gris “Photo à fournir”) ». | n=1 | lot 2 (photo) |
| `bancs/etape8/PROPOSITION.md` | Bras G « or » V1.8 (identite, contexte, typographie, goût, finition, recettes à la demande) préparé, aucun run. | non mesuré | lot 5 |
| `bancs/etape10-premier-run/RESULTATS.md` | Effet plancher : le modèle seul n'invente pas non plus ; C laisse des emplacements vides visibles. | n=1 | lot 2 |
| `bancs/etape11-chemin-studio/run1/RESULTATS.md` | Terrific : verite.py trop strict sur la forme ; goût NON VÉRIFIÉ. | n=1 | greffes v4 |
| `bancs/palier1/` | Z+I3 > Z (inventaire du sujet sans rang). | n=1 | lot 3 |
| `bancs/routage/test-routage.md` | Agent neuf trouve la bonne fiche 6/6 à partir de l'index seul. | n=1 | lot 1 §10 |
| `test-logo/RESULTATS.md` | Test « interchangeable » : prédit 3 signaux tranchés sur 3, muet sur 5. | mesuré, 1 évaluateur | lot 3 |
| `microtest/seuils-references/RESULTATS.md` | Sobriété mesurée réfutée comme seuil : la perdante est la plus sobre. | mesuré, 2 lots | lot 1, lot 5 |
| `bancs/test1-studio-autonome/run-1/kola/RESULTAT.md` | v4 perd Kola ; 45,97 min, 3,14× ; B 0 bloquant mais titres abîmés non vus. | n=1 | greffes v4 |
| `bancs/test1-studio-autonome/run-1/kola-v18/RESULTAT.md` + `verdict/verdict-junior.md` | V1.8 : « la plus juste des trois et la meilleure base, mais pas livrable » ; « Photo à fournir », photo 112 px, WhatsApp absent de l'en-tête mobile, lien d'évitement 2 px ; « sans idée forte » ; 16,27 min. | n=1, avis informé | tous lots |
| `bancs/test1-studio-autonome/run-1/kola-v18/gardes/tribunal.md` | 2 bloquants : texte masqué sous un fixe à 390 ; « à fournir » (fini). | mesuré sur la page | lot 2 |
| `bancs/test1-studio-autonome/run-1/kola-v18/trace.md` | « idée : rang 3 ; structure GRID/HIERARCHICAL, profil STYLE/EDITORIAL_PRECISION ». | n=1 | lot 1 §4, lot 3 |
| `bancs/test1-studio-autonome/run-1/defauts-harnais.md` | 9 défauts du harnais ; n°7 : trois défauts mobiles V1.8 vus par Junior, par aucun contrôle. | n=1 | lot 2 |

## 6. Archives (4-archives)

| Document | Ce qu'il établit | Solidité | Sert à |
|---|---|---|---|
| `4-archives/carte/propositions-apres-etape6.md` | « Cadre photo vide “Photo à fournir” : jugé maquette inachevée par les deux juges ; les sachets illustrés d'A6 ont mieux résolu l'absence de photo, sans tricher. » Références 42 % du temps, contrôles 40 %. | n=1 | lot 2 (photo) |
| `4-archives/carte/` (coupes, tests agent neuf, verif-*) | Traces de construction des fiches v4. | lecture | greffes v4 |
| `4-archives/historique/` | Copies anciennes (tri-v18, carnets), bancs locaux bruts. Doublons des documents vivants. | — | rien de neuf |
| `4-archives/v4/couverture-fiches.md`, `phrases-dxx.md` | Correspondance règles V1.8 → fiches v4. | lecture | greffes v4 |

## 7. Ce que le dépôt tranche déjà pour le tri

1. **Photo manquante** : D72, trouvailles l. 40, pepites #28, brief.md, J001, étape 6, banc 7 lot 2, propositions-apres-etape6 → composer sans, noter à part. Défaut retenu, révisable.
2. **Rangs** : D37, Convergences_observees, Reverse_1, recherche-web #2 → retirer.
3. **Gouvernance** : v18-systeme §4, pepites §7, lecture 29/12 → hors agent.
4. **Porte** : seule pièce prouvée (dg-v4 lecture, étapes 4 et 6).
5. **Seuils de sobriété** : réfutés (seuils-references, D95).
6. **Tirage** : preuves mêlées (Reverse_1 contre B7d et inventaire-reste) ; à Kola, l'esquisse du tirage (RAW_BRUTALISM) n'est pas la direction gardée (EDITORIAL_PRECISION). Non tranché.
7. **Défauts mobiles de Kola** : aucun contrôle ne les voit, v4 comprise (defauts-harnais n°7).

---

# Mise à jour du 1/1/2027 15h30 — clone /workspace/dg777, commit f7e2d43

Les chemins restent relatifs à `_carnet_hark/`, désormais dans `/workspace/dg777`.

## Nouveaux documents

| Document | Ce qu'il établit | Solidité | Sert à |
|---|---|---|---|
| `1-vivant/decisions.md` D129-D135 | Idées conditionnelles ; idée choisie sur texte + repli ; registre demandes.md ; coût toute-IA compté ; idee_vue ; fiche de direction en 7 lignes ; honnêteté de la matière dessinée ; correction du duel d'idée. | décisions, non prouvées par un rendu | greffes, lot 3 |
| `3-preuves/.../run-1/defauts-harnais.md` | État des 9 défauts : 8 corrigés (n°1 partiel), n°5 tranché (D132). n°7 : trois alertes mobiles de fini.py sortent sur Kola V1.8. n°6 : contrat.py signale 2 titres de Kola B. | tests sur fixtures + pages Kola | lot 2 |
| `1-vivant/REPRISE.md` POINT 15h00 | 16 tests sur 17 passent ; test_sans_personne.py non relancé seul ; direction.py contrôle en fin de phase 1 ; chemin sans humain non câblé de bout en bout. | fait | greffes |
| `1-vivant/plafond/protections-plafond.md` | L12, L13, L15 : causes sur Kola ; portee.py : 11 bloquants dont 2 jetons :root ; fidelite.py aveugle à la perte d'une section. | lecture + rejeu local | lot 3, lot 2 |
| `1-vivant/plafond/direction-plafond.md` | Direction L6-L11 ; fiche en 7 lignes ; contradiction diriger.md l. 44 contre constitution l. 37 ; rien de prouvé. | papier | lot 1 §4, lot 3 |
| `1-vivant/plafond/essai-transposition-kola.md`, `bloc-idee-kola.md` (section transposition) | 14 idées par transposition, 4 survivantes ; Junior : E, B, puis rien ; D en réserve. | papier, n=1 brief | lot 3 |
| `2-sources/sources-junior/plafond-source-idee-2027-01-01.txt` | Junior : le test « fait → dispositif » produit surtout de l'usage ; rapprochement réduit à une juxtaposition interne ; nom et culture du lieu ; fait singulier absent. | opinion (Junior) | lot 3 |
| `2-sources/sources-junior/plafond-classement-transposition-2027-01-01.txt` | Classement de Junior sur la transposition. | opinion (Junior) | lot 3 |
| `1-vivant/plafond/essais-protections/` | Cause du défaut n°6 : Noto Serif Display 700 perd ses traits fins ; rejeu de portee.py. | mesuré localement | lot 2 |
| `1-vivant/dg-v4/outils/direction.py` | Vérifie que les 7 lignes de la fiche sont remplies ; contrôle de forme. | outil testé (test_direction.py) | greffe |
| `1-vivant/dg-v4/fiches/direction.md` fiche-direction | Contenu des sept lignes. | règle décidée | greffe |

## Correction

- §7 point 7 (« Défauts mobiles de Kola : aucun contrôle ne les voit, v4 comprise ») est **faux depuis 3b15b40** : fini.py les signale en alerte.
