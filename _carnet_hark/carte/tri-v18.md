# Tri V1.8 — avis critique indépendant (21/12/2026)

But : challenger le tri de Junior (qualite-creative.md, composition.md, typographie.md, gout-et-tendances.md), terminer le tri des fichiers non encore ouverts, et challenger la piste I3. Lu en entier ou par sections : les 4 fichiers du tri de Junior, `design/direction/*` (boucle, cadrer, diriger, premier-objet, standard), `agent/chemins.md` (arbre + CHARGE + table des signaux), `agent/repondre.md`, `design/formes/choisir.md` et `catalogue.md` (seuils et tables), les README, `scripts/build_core.py`, `scripts/parcours.py` (commandes `leviers`, `references`, `verifier`). Les 3 pistes externes ont été rouvertes à la source (voir §4).

**Découverte de méthode, qui change le tri :** V1.8 compile déjà son propre noyau. `scripts/build_core.py` assemble les blocs `<!-- noyau:début ID -->` dans `SKILL.md`, avec un registre `NOYAU` et un noyau court `COMMUN` (37 blocs chargés à chaque run ; le reste est servi par sa route). Le cœur de DG amélioré est donc un **remplacement** de ce noyau, pas un ajout. Conséquence : la liste objective des « déjà noyau » est le registre `COMMUN`, et un tri qui extrait un bloc déjà `COMMUN` ne fait que retrouver le noyau existant ; un tri qui l'ignore rate la sélection que V1.8 a déjà faite. `python3 scripts/build_core.py --check` vérifie le budget (33 000 octets).

## 1. Challenge du tri de Junior

### qualite-creative.md (48 Ko)
Accord sur le fond : « Revue sur capture » (CFT-00) et « Cohérence ≠ Harmonie / Échelle et champ calme » (CFT-03) sont les deux meilleures extractions. `BOUCLE-CAPTURE-LIGNE` est déjà un bloc `noyau` (donc V1.8 le jugeait déjà central) ; `COMP-CONTROLES` et `COMP-COULEUR` aussi. La table de rattachement des 6 grilles et la prose « AI slop » peuvent partir : ce sont des méta-descriptions.

Ce qui a été coupé trop vite :
- **CFT-01 n'est pas à jeter, mais il est déjà routé** : le cœur contient `sujet,idée ouverte→SAVOIR/CRAFT/CFT-01/Inventaire`. Le vrai contenu utile n'est pas « Inventaire » seul : c'est la chaîne **inventaire classé (8-12 éléments, du plus évident au moins évident) → phrase d'idée « [élément] devient [dispositif] » → test du concurrent** (l.102-110). Le libellé de la route devrait le dire, sinon l'agent lit un inventaire sans conclure d'idée. Coût : une ligne d'index.
- **CFT-02 manque au cœur** : « fais varier **un axe situé à la fois** » (l.170) et la liste des 11 axes (structure, matière, voix, temporalité, densité, texte/image, rythme, contraste, mouvement, formalité, intensité, convention↔écart). C'est le remède direct à « propre mais sage » : un rendu sage n'a pas d'axe nommé. À ajouter à l'index (pas à extraire en entier).
- **CFT-04a vaut une ligne, CFT-04 non** : la table « objet de preuve tôt vs geste/promesse d'abord » (l.250-255) est une décision de premier écran, pas une couche décorative. La table des intentions émotionnelles (calme/énergie/confiance/luxe/sérieux) reste une hypothèse de perception : à archiver.
- **CFT-06 est le grand oubli** : « Budget d'un titre » (l.323), « un bouton nomme l'action » (l.327), « la page ne commente pas son design » (l.333). Pour un écran d'app, c'est aussi visible que la palette. Le cœur dit « Vrai texte » mais ne donne aucun budget. Une ligne d'index `titre, microcopie→SAVOIR/CRAFT/CFT-06` suffit.
- **« États pertinents » (composition.md l.79-86) : oui, à garder, mais en une ligne de finition** : focus clavier, empty, erreur, overflow, chargement, permission, image absente, valeur extrême, contenu long. Le cœur n'en couvre que deux (« état vide ou erreur »). À mettre dans la passe de finition, pas dans une route séparée.
- « Jugement visuel situé » (composition l.11-40) : la table est abstraite, mais les **3 niveaux Correction / Précision / Intention** sont un vocabulaire de verdict utile. À garder comme une ligne, pas comme table.

### composition.md (19 Ko)
Accord : les 4 lignes du Vocabulaire perceptuel (Silhouette, Élément de caractère, Partie ordinaire, Chiffres) + Typographie fine sont les bonnes. « Rayons » est bien déjà outillé (`porte.py`), « Retenue » est mesuré par `mesure.py` (tailles/couleurs), « Habillage de gabarit » et « Marques de démonstration » sont des pièges de démo, pas des gestes de produit. Ajout : **« Masse visuelle »** (l.53) n'est pas qu'une image (`masse-visuelle.png`) : c'est le seul geste qui dit « l'objet de preuve doit peser le plus au premier écran ». Le tri le classe I3 via l'image, mais le texte du geste est plus utile que l'image.

### typographie.md (9 Ko) et gout-et-tendances.md (16 Ko)
Accord : typographie en micro-fiche à la demande ; gout-et-tendances hors run. Deux nuances :
- `COMP-TITRE-LIGNE` est un bloc **noyau court** dans V1.8 (« équilibre d'un titre réglé sur le vrai texte, corrigé sur capture »). Le grand titre n'est donc pas seulement `grand-titre.png` : c'est déjà une ligne de noyau que le cœur n'a pas. À reprendre tel quel.
- `SAVOIR/TOOLS/CONVERGENCE` est déjà routé par le cœur (« modale à nommer »). Ce qui manque est la **liste de marqueurs datés** (crème/terracotta/serif, prénoms Léa & Malik) et la question « cette palette/police est-elle celle que le modèle prendrait sans brief ? ». Le cœur la nomme « modale » mais ne donne pas la question de convergence ; une ligne suffit.

## 2. Tri terminé — fichiers non encore ouverts

Cases : **GARDER** = lu à la demande · **I3** = extraire pour I3 · **REMPLACÉ** = déjà couvert par le cœur ou un outil · **ARCHIVER** = hors run.

| Fichier (Ko) | Section | Case | Justification |
|---|---|---|---|
| design/direction/boucle.md (10) | BOUCLE (noyau) | REMPLACÉ | Le cœur, étape 5, dit « corrige, recapture, remesure » ; il manque le mot **« défaut dominant »** et l'ordre « observer → isoler → modifier → réobserver → comparer ». |
| | Signaux de réouverture (l.47-60) | **I3** | « La signature devient générique », « le foyer est perdu », « l'objet de preuve est décoratif » : c'est le diagnostic exact de Z (« propre, sage »). Une ligne : *rendu propre mais interchangeable → rouvrir la direction, pas polir*. |
| | One-shot, résilience visuelle | GARDER | À la demande pour DIRECTION. |
| design/direction/cadrer.md (9) | BRIEF (noyau), CONTENU (noyau) | REMPLACÉ | Le cœur, étapes 1 et 4 : « 2-3 hypothèses » et « contenus d'exemple marqués ». Manque seulement « ≤ 3 demandes, un seul échange ». |
| | EXTERNAL-START / RUN-PRIORITY (l.9-25) | I3 (secondaire) | L'ordre **TRUTH → DIRECTION → FIRST-OBJECT → FINISH** pour un brief vague : une ligne d'index, déjà routée par `vague→DIRECTION/EXTERNAL-START`. |
| design/direction/diriger.md (40) | CREATIVE-BOOT, VISUAL_TARGET, CADRES | GARDER | Routés (`direction ouverte→CREATIVE-BOOT,VISUAL_TARGET,DIVERGENCE`) ; à lire en DIRECTION. |
| | **DIR-LEVIERS-LIGNE (noyau, l.208-210)** | **I3 (priorité 1)** | « Diverger sur image » : inventaire classé, 5 directions avec probabilité + rang du fait, 3 esquisses moins probables poussées, planche, modale défendue en une ligne. C'est le seul mécanisme de V1.8 qui produit une **idée** au lieu d'une peau. D36 l'a réduit à « 3 directions écrites, 1 rendue » (choix de Junior) : proposition de milieu, sans run supplémentaire : garder 3 directions écrites, mais ajouter **probabilité + rang du fait** et **défendre la modale en une ligne**. |
| | **DIR-DECLARATION-LIGNE (noyau, l.235-237)** | **I3** | La déclaration exige `REGISTRE` (base + modificateur pris dans ≥ 2 dimensions) et `NIVEAU` (sobre/affirmée/expressive). Le cœur, étape 3, ne demande que palette, typo, objet, charpente, refus. Deux lignes à ajouter. |
| | DIRECTION-ATELIER (l.150-197) | GARDER | À la demande ; « moment humain, tension, geste, position/exclusion » est un bon contrat de DIRECTION, pas de STANDARD. |
| | `parcours.py leviers` (outil) | **DÉJÀ OUTILLÉ** | Traduit 1-2 pôles de caractère en 2-3 leviers + piège réflexe + ordre de composition. Gratuit, local, déjà dans V1.8. C'est le chaînon manquant entre « caractère » et « geste ». |
| design/direction/premier-objet.md (10) | PREMIER-OBJET (noyau) | **I3** | La chaîne **promesse → objet de preuve → geste** (l.11) est la colonne vertébrale d'un premier écran. Le cœur dit « objet central » mais pas la chaîne. Une ligne. |
| | DONNEES-EXEMPLE (noyau) | **I3** | « Totaux, pourcentages, unités, dates et prix se recoupent ; une somme affichée se prouve avec `--assert` » (l.19). Le cœur dit « contenus marqués » sans cohérence. Une ligne + le test. |
| | Contrat positif du premier objet (l.26-43) | GARDER | Recoupe CFT-00 ; à lire en revue, pas à extraire. |
| design/direction/standard.md (21) | ROLE, POSTURE, ABSOLUS (noyau) | REMPLACÉ (partiel) | Le cœur reprend « juste, coût, désirable » et « le goût se discute ». **Manque « Pousser le geste »** (l.27) : « le geste qui porte l'idée se pousse jusqu'au bout ; la retenue porte sur le reste ». C'est la phrase qui manque à Z. **I3 priorité 1**, une ligne. |
| | « Première idée = hypothèse », « piège de conformité » | I3 (secondaire) | Le cœur a le « test du voisin » ; il manque « nomme ce qui est conventionnel, puis garde, infléchis ou remplace ». |
| agent/chemins.md (43) | TREE, CHARGE, CHARGE-DETAILS | GARDER | C'est **la source de l'index du cœur** : le cœur compresse 30+ signaux en 8 lignes. À garder comme référence de routage. |
| | Table des signaux (l.120-171) | **I3 (3 lignes)** | Signaux perdus qui comptent pour un écran d'app : (1) « revue créative après la première scène et après la repasse ; varier un axe situé à la fois » → CFT-00/CFT-02 ; (2) « après observation : défaut local, craft, direction faible, risque changé » → DOUBLE-LOOP ; (3) « fait, claim, terme métier, droit ou capacité réelle » → GROUNDING. Une ligne chacun. |
| | CHARGE-TABLE (l.102-110) | GARDER | Le tronc par mode ; le cœur a déjà la classe (LITE/STANDARD/DIRECTION), pas les troncs. |
| agent/repondre.md (9) | SORTIE (noyau), TRACE (noyau) | REMPLACÉ (adapté) | Le cœur, étape 6, a sa propre liste (hypothèse, écarts, vérifié/non vérifié, œil, contre-versions, coût). V1.8 ajoute « Ce qui manque pour la vraie version » et « 1-2 questions de critique » : utile au bench, pas au run. |
| design/formes/choisir.md (32) | STRUCT-LEVIERS (l.28-45) | **I3 (priorité 2)** | Table caractère → leviers concrets + piège réflexe (Calme, Tension, Intimité, Monumentalité, Précision, Spontanéité, Continuité, Rupture, Collection, Instrument, Retenue, Intensité). `parcours.py leviers` la sert déjà. Une ligne d'index : « caractère visé → 2-3 leviers, `parcours.py leviers` ». |
| | BIBLIOTHEQUE/TENSION (l.49-60) | I3 (secondaire) | 6 axes (densité, foyer, position de preuve, temporalité, matière, navigation) à déclarer avant de choisir une structure. Une ligne. |
| | STRUCT-TRAME-LIGNE (noyau) | REMPLACÉ | Le cœur a « trame, voisin→BIBLIOTHEQUE/SELECT/Signaux ». |
| design/formes/catalogue.md (40) | SUPPORT/GRID/SCENE/OBJECT… | GARDER | Structures lues à la demande par les routes `BIBLIOTHEQUE/*` ; aucun geste à extraire. |
| design/README, agent/README, design/*/README (5 fichiers) | tables des matières | ARCHIVER | Le cœur a son index ; les README servent la navigation humaine. |
| guides/1-utiliser, 2-comprendre, 3-maitriser, glossaire (79 Ko) | orientation humaine | ARCHIVER | Hors run agent ; `guides/reference.md` (23 Ko) est la référence générée des commandes, à garder comme doc outil. |
| scripts/* (build_core, read_route, parcours, planche, regard, check_render…) | outils | GARDER | Ce sont les instruments. `build_core.py` = compilation du noyau (le mécanisme à connaître) ; `parcours.py` = `leviers`, `references`, `verifier`, `critique`, `finition`, `mouvement`, `recette`. `porte.py` de DG amélioré enveloppe déjà `check_render.py`. |

## 3. Piste I3 — ce qui est fort, ce que je rejette, ce que je propose

**Ce qui est le plus fort** (et qui se tient en une seule mécanique) :
1. **« Élément de caractère » + « Pousser le geste » + « variante qui intensifie »** : c'est le même geste, dit trois fois à trois niveaux (vocabulaire, posture, atelier). C'est la réponse directe à « propre, sage, sans signature ».
2. **La revue sur capture en 4 questions** : la moins chère et la plus visuelle. Elle attrape « où va l'œil » sans run.
3. **La revue à quart de taille** (Taste Skill 2.6) : à 25 %, un rendu générique devient évident ; c'est un contrôle de silhouette, pas de détail. Bon marché : une capture réduite.
4. **`parcours.py leviers`** : transforme un caractère en gestes concrets, déjà écrit, zéro coût.

**Ce que je rejette ou simplifie** :
- **AUV-Bench comme guide** : le chiffre 24,7 % est un constat de limite (diagnostic fin), pas une méthode. À citer comme garde-fou : « ne pas croire un joli diagnostic ; lier chaque défaut à un geste mesurable ». Pas plus.
- **image-first pour le palier 1** : la source (adamholter, `frontend-from-generated-image`) est une skill d'**implémentation** : l'image générée est la cible, le code doit la copier, puis vérifier par captures jusqu'à correspondance. C'est puissant mais (a) il faut générer une image (coût + accord), (b) ça déplace le problème vers la qualité de l'image, (c) AUV-Bench montre que le jugement fin est faible : une image peut être jolie et fausse. Pour DG, je le garderais en **DIRECTION seulement, palier 2**, avec l'image marquée `ILLUSTRATIVE` et une seule image par direction.
- **Taste Skill 2.6 en bloc** : trop de surface (8 sections, 5 largeurs, etc.). On garde deux mécanismes : quart de taille + comparaison au plus faible vue d'un pair.

**Ma proposition pour I3, testable en 1 run sur Z** — « **1 geste + 1 preuve** » :
1. Déclarer le **caractère** (REGISTRE base + modificateur, 2 dimensions) et **l'écart** sur 1 axe de CFT-02, avec ce qu'il refuse.
2. `parcours.py leviers <pôles>` → 2-3 leviers concrets + le piège réflexe.
3. Pousser **un seul** élément qui porte l'idée (la variante qui intensifie), au niveau d'expression déclaré ; retenue sur le reste.
4. Preuve : capture **pleine + quart de taille** ; si à 25 % la page pourrait être n'importe quel concurrent, le geste n'y est pas.
5. Revue sur capture en 4 questions + « quelle section s'échangerait » ; si la réponse est « aucune », le geste tient.

C'est volontairement plus petit que « refonte I3 » : ça tient dans le cœur (4-5 lignes), ça n'ajoute aucun run, et ça se mesure sur la même planche X/Y/Z. Si ça ne bouge pas Z, alors le problème n'est pas le savoir mais le modèle, et le palier 2 (image-first, I9) devient le bon investissement.

## 4. Pistes externes — vérifiées à la source (21/12/2026)

- **adamholter — image-first** : dépôt `adamholter/hive-mind-landing-page`, skill `frontend-from-generated-image` (créé 2026-07-09) : « the generated or user-provided image is not a moodboard. It is the target… implement by copying layout, hierarchy, spacing, typography, color relationships… verify with screenshots and refine until the rendered result visibly matches ». Aussi `adamholter/frontend-skill` : lit les retours de design passés, et « n'est pas fini tant que les captures à 1440, 1024, 768 et 390 ne passent pas ». Verdict : réel, mais c'est de l'**implémentation** ; à adapter, pas à copier.
- **Taste Skill 2.6** : release `Leonxlnx/taste-skill` v2.6.0 du 2026-12-17. La phrase exacte : « Regroup scattered text at quarter size. Check type, crops and wording at full size. Compare the weakest view to a peer and fix it. » + captures 1440/390/1024/768/320 et comparaison à un rapport précédent. Verdict : réel ; « quart de taille » = contrôle de groupe/lecture, pas de détail.
- **AUV-Bench** : arXiv 2609.34854, 2026-09-28, 1 395 interfaces, 4 tâches. « exact diagnosis-chain success peaks at only 24.7 % » ; « models show moderate agreement with professional designers in holistic aesthetic scoring » ; « correct judgments do not consistently lead to successful repairs ». Verdict : le 24,7 % est bien le **diagnostic fin**, pas le score global ; à citer avec cette nuance.

## 5. Décisions à trancher (Junior)

1. **4 lignes au cœur, coût zéro** : « Pousser le geste » (standard) ; « rendu propre mais interchangeable → rouvrir la direction » (boucle) ; « promesse → objet de preuve → geste » (premier-objet) ; « totaux cohérents, `--assert` » (données d'exemple). Oui / non ?
2. **Étape 3 enrichie** : ajouter `REGISTRE` (base + modificateur) et `NIVEAU` (sobre/affirmée/expressive) + `parcours.py leviers`. Oui / non ?
3. **D36, milieu sans run** : garder 3 directions écrites, mais ajouter « probabilité + rang du fait » et « défendre la modale en une ligne ». Oui / non ?
4. **I3 = « 1 geste + 1 preuve »** (caractère → leviers → un élément poussé → capture pleine + quart → revue 4 questions) testé sur Z en 1 run. Oui / non ?
5. **image-first** : réservé à DIRECTION, palier 2, une image marquée par direction. Oui / non ?

Tant que Junior n'a pas tranché, rien de ce qui précède n'est appliqué au cœur : seules les 4 corrections de la Phase 0 (SKILL.md + contrôle des milliers) sont dans le commit de ce jour.
