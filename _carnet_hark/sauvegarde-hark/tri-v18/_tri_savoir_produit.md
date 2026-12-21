# Tri V1.8 — savoir (9 fichiers), produit (6 fichiers), principes (6 images)

Lu en entier le 2026-12-20 : les 15 fichiers .md, les 6 .png (regardés), le cœur `/workspace/work/DG-777/_carnet_hark/coeur/SKILL.md` (55 lignes), et `porte.py` / `mesure.py` pour savoir ce qui est déjà mesuré. Tailles en Ko (octets / 1024). Lignes approximatives (± 2).
Cases : **GARDER** = garder/brancher · **I3** = extraire pour I3 · **REMPLACÉ** = déjà remplacé · **ARCHIVER** = archiver/couper.

## Le constat en premier (pour I3)

1. Le geste qui fait passer du « propre » au « studio » existe déjà dans V1.8 : la **variante qui intensifie** l'élément qui porte l'idée, et le **test du produit fini** (finition.md, ATELIER-EDITION, l.47). Mais le cœur n'y envoie que sur « défaut dominant » (index, ligne 5). Un rendu sage n'a pas de défaut dominant : **la route ne se déclenche jamais pour Z**. C'est le premier branchement à revoir.
2. La **passe de finition** (finition.md l.57) liste 10 gestes. Le cœur et porte.py n'en mesurent que 2 (rayons emboîtés, accent par rôle). Les autres sont mesurables et ne sont pas mesurés : chiffres alignés, gris hiérarchisés, icônes d'une seule famille, et le grand titre réglé (image grand-titre.png).
3. Conflit à trancher : accent-de-foyer.png met l'accent sur **l'action principale seule**, mais la liste fermée du cœur (`data-accent-role="personne|statut|donnee"`) n'a pas de rôle « action ». Un bouton principal en accent est donc soit signalé à tort, soit mal étiqueté.

## Tableau

| Fichier (Ko) | Section, lignes | Case | Justification |
|---|---|---|---|
| savoir/README.md (1,8) | tout, l.1-22 | ARCHIVER | Table des fichiers et liens vers la gouvernance ; le cœur a son propre index. |
| savoir/systeme-de-design.md (2,3) | SAVOIR/SYSTEM, l.5-21 | ARCHIVER | Tokens partagés, owner, migration, rollback : mode SYSTÈME, rien pour un rendu. |
| savoir/contexte.md (7,8) | Accessibilité en concevant, l.11-22 | GARDER | Déjà routé (`SAVOIR/CONTEXT/Accessibilité`) ; repères concrets : 320 px, cibles 24/44 px, étiquette visible. |
| | Contextes à fort enjeu, l.24-36 | REMPLACÉ | Le cœur, étape 1 : « Flux sensible (…) : jamais LITE ». |
| | Responsive et performance, l.38-55 | GARDER | Utile à la demande (image ×2, 2 familles / 4 fichiers de police) ; pas routé, pas prioritaire. |
| | Motion et espace, l.57-67 | GARDER | Durées et courbes concrètes ; l'index envoie « interaction » vers TECH/Mettre, pas ici : ajouter cette sous-route. |
| savoir/connexions.md (12,2) | C01-C09, l.5-139 | ARCHIVER | Méta-index de liaisons entre routes (« hypothèse d'orientation ») ; aucun geste de rendu propre. |
| savoir/fondements.md (13,6) | FND-01 principe et premium, l.7-31 | ARCHIVER | Prose de principe (« intention avant décoration ») ; aucun geste mesurable. |
| | SINGULARITE, l.33-51 | I3 (l.45) / REMPLACÉ (l.36-43) | l.45 « Classique et expressif » : garder la charpente du genre et porter l'écart sur 1 ou 2 dimensions. C'est la consigne qui manque à Z. l.36-43 : couvert par le test du voisin du cœur (étape 2 : « la divergence porte sur le détail »). |
| | COMPOSITION, l.53-69 | GARDER | Ordre intention → tension → foyer → masse → rythme ; pas routé, mais doublé par composition.md (déjà trié). |
| | Pluralité esthétique, l.71-79 | ARCHIVER | Revue de canon et regards externes : gouvernance. |
| | FND-02 compromis, l.81-92 | ARCHIVER | Format de trace ; le checkpoint du cœur (étape 6) le remplace. |
| | FND-03 cadrage, l.94-123 | REMPLACÉ | Le cœur, étape 1 : « 2-3 hypothèses (…) marque la porteuse ». Les champs RUN_CARD sont à archiver. |
| savoir/identite.md (6,8) | SAVOIR/IDENTITY, l.5-56 | GARDER | Déjà routé (étape 3 « identité ») ; épreuves concrètes (16/24/32 px, inversé, avatar). Hors écran d'app. |
| savoir/images-et-sources.md (30,5) | Ancre, utilité, fiche source, l.5-52 | ARCHIVER | Fiche de 12 champs, schéma machine, statut des ancres : gouvernance. Le « regarder » est dans le cœur, étape 2 + refs.py. |
| | Collections ouvertes, l.54-68 | GARDER | À la demande (photo introuvable) ; l.61 « repères mesurés » sert déjà à medianes.py. |
| | Routes par rôle, l.70-96 | GARDER | Déjà routé (`SAVOIR/SOURCE/Routes`) ; ligne utile en app : « Donnée, signal d'état → CODE-NATIVE ; jamais l'illustrer par une image ». |
| | Curer, traiter, générer, atmosphère, l.98-135 | GARDER | À la demande, surtout en DIRECTION ; pas de gain pour un écran d'app. |
| | DESIGN-ATLAS, l.137-181 | ARCHIVER | Index de familles et test de non-recyclage (champs de trace). |
| savoir/styles.md (12,9) | Règle de sélection et trace, l.5-32 | ARCHIVER | Champs PROFILE-DECISION et mapping ACTION : gouvernance. |
| | Taxonomie et 8 profils, l.34-61 | GARDER | Peut nourrir les 3 directions STANDARD (registre) ; pas routé, à brancher à l'étape 3 si besoin. |
| | Test de style, l.63-67 | REMPLACÉ | Proche du « test du décor retiré » du cœur, étape 3. |
| | Dials et styles multi-médias, l.69-81 | ARCHIVER | Renvois vers CFT-02 ; aucune valeur. |
| | Vocabulaire à rendre observable, l.83-97 | GARDER | « propre » doit se dire en « relation de forme, hiérarchie, rythme » : utile à l'œil séparé, qui juge Z « propre ». |
| savoir/techniques.md (13,2) | Preuves et P0-P3, l.5-21 | ARCHIVER | L'ordre est déjà dans le cœur (« juste, puis coût, puis désirable »). |
| | Socle Baseline, l.23-25 | GARDER | Daté (à revoir avant 2027-04). |
| | Traduire par médium, l.27-42 | GARDER | Déjà routé (étape 6 non-web). |
| | Sortir de la boîte, l.44 | I3 (secondaire) | Recettes `superposition`, `fond-perdu`, `grille-rompue` : les moyens concrets de la variante qui intensifie. |
| | Chercher une méthode, l.46-55 | GARDER | À la demande. |
| | Transition interactive, l.57-70 / Mobile, l.72-78 | GARDER | Déjà routés (`SAVOIR/TECH/Mettre`, `/Adapter`). |
| | Médium non web, l.80-96 | ARCHIVER | Champs de preuve ; Traduire (l.27-42) suffit. |
| produit/README.md (0,8) | tout, l.1-13 | ARCHIVER | Table des fichiers. |
| produit/premier-rendu.md (2,0) | FIRST-RENDER, l.5-17 | REMPLACÉ | Le cœur, l.7 : « Livre un rendu de niveau studio dès la première proposition ». |
| produit/preuve-visuelle.md (2,1) | VISUAL_PROOF, l.5-23 | REMPLACÉ | Le cœur, étape 5 (captures 390/1440 px, porte.py). Seule la « vue de masses » (l.16) manque : voir masse-visuelle.png. |
| produit/interface.md (6,2) | UI-UX-REALITY, §1, l.5-7 | GARDER | Déjà routé (achat, état manquant) ; « état vide = accueil du produit » vaut d'être lu. Les valeurs d'exemple marquées sont déjà dans le cœur, étape 4. |
| | Contrat CONTENT-MODEL…, statuts, l.9-25 et 29 | ARCHIVER | Gouvernance de couverture. |
| | Flux d'engagement, l.27 | GARDER | À brancher sur « flux sensible » (refuser aussi visible qu'accepter). |
| | DIRECTION/CAPACITY, l.31-50 | ARCHIVER | Le cœur dit déjà « Support : web par défaut ». |
| produit/plancher.md (21,8) | GATE-A portée, méthodes, preuves, l.5-47 | ARCHIVER | Gouvernance de conformité (8 champs, provenance RUN_CARD). |
| | CONTROLES et profils, l.49-78 | REMPLACÉ (en partie) / GARDER | Contraste, débordement, cibles : porte.py → check_render.py. Garder le tableau des profils (l.70-78) comme liste de contrôles à la demande. |
| | RECETTE-RENDU, l.84-137 | GARDER | Mode d'emploi de check_render.py, que porte.py appelle ; utile pour lire un résultat. `--assert` (l.119) = tests littéraux du cœur, étape 1. |
| | POLICIES, l.141-171 | ARCHIVER | APCA, sept champs de ressource, owner : gouvernance. « Ne valide jamais le contraste à l'œil » est déjà couvert par porte.py. |
| **produit/finition.md (11,6)** | GATE-C, l.5-26 | I3 (l.15-22, colonne « Geste si absent ») / ARCHIVER (le reste) | C3, C4 et C6 donnent des gestes concrets : nommer le foyer, regrouper par proximité, « trouve la difficulté réelle du cas ». Les verdicts et le périmètre (l.7-13, 24-26) sont à archiver. |
| | ANTI-SLOP, l.30-34 | ARCHIVER | Renvoi vers CFT-01, sans contenu propre. |
| | Ligne noyau atelier, l.40-42 | REMPLACÉ | Résumé de l.44-57. |
| | **Atelier : lecture sans texte, retrait, intensification, test du produit fini, l.47** | **I3 (priorité 1)** | La variante qui intensifie est poussée d'un cran net et comparée sur une planche. C'est exactement « propre → studio ». Elle n'est routée que sur « défaut dominant », donc jamais atteinte par un rendu sage. |
| | Matière observée, l.49 | GARDER | DIRECTION seulement. |
| | Garder se décide à l'atelier, l.53 | I3 | « une autre voix qui a du caractère, pas une voix neutre facile à battre » : règle des contre-versions face au marqueur serif (cœur, étape 3). |
| | Regard séparé, l.55 | REMPLACÉ | Le cœur, étape 5 « Œil séparé ». |
| | **Passe de finition, l.57** | **I3 (priorité 2)** | 10 gestes, corrigés par lots du plus visible au plus fin. porte.py ne mesure que les rayons et l'accent par rôle ; il manque chiffres alignés, gris hiérarchisés, icônes d'une seule famille, alignement optique. |
| principes/accent-de-foyer.png (29,0) | « Accent partout » / « Accent sur l'action seule » | REMPLACÉ (avec conflit) | porte.py : accents sans rôle et plafond de 4 couleurs. Conflit : la liste fermée du cœur n'a pas de rôle « action », alors que l'image met l'accent sur l'action principale. |
| principes/chiffres.png (27,6) | Montants : proportionnels à gauche / tabulaires à droite | I3 | Mesurable (`font-variant-numeric: tabular-nums` et alignement à droite sur une colonne de montants) et non mesuré aujourd'hui. |
| principes/fonds-voisins.png (23,0) | Teinte seule / écart de luminosité | I3 (secondaire) | Mesurable : écart de luminance entre deux fonds de sections voisines. Pèse plus sur un site que sur un écran d'app. |
| principes/grand-titre.png (29,7) | Interligne 1,5 / interligne près de 1, approche resserrée | I3 | Mesurable : texte ≥ ~40 px avec `line-height` > ~1,15 ou approche à 0 = alerte. Gain visible immédiat sur un titre. |
| principes/masse-visuelle.png (27,1) | Le décor pèse / la preuve pèse | I3 | Mesurable en partie : l'objet de preuve doit être la plus grande masse sombre du premier écran. C'est la « vue de masses » qui manque à l'étape 5. |
| principes/rayons.png (22,9) | Même rayon / rayon intérieur = extérieur − marge | REMPLACÉ | porte.py : « rayons emboîtés faux (…) rayon intérieur ≈ rayon extérieur − écart ». |

## 5 pépites (mot pour mot)

1. finition.md, ATELIER-EDITION, l.47 : « Fais aussi, toujours, la variante qui **intensifie** l’élément qui porte l’idée, au même niveau de finition : échelle, contraste, position, fond perdu, matière ou cadrage, poussés d’un cran net. »
2. finition.md, l.47 : « la version passe-t-elle pour un produit fini de son genre, livré par un bon studio, ou pour une démonstration de concept »
3. finition.md, Passe de finition, l.57 : « rayons emboîtés, gris hiérarchisés, un accent par rôle, chiffres alignés, états vrais, alignement optique, icônes d’une seule famille, recadrage, texte final »
4. principes/grand-titre.png : « Interligne près de 1, approche resserrée : les deux lignes forment un bloc. »
5. principes/masse-visuelle.png : « Le chiffre prend l’échelle et le contraste ; le décor recule, clair et petit. »

(Juste après la limite : fondements.md l.45, « porte l’écart sur une ou deux dimensions choisies (matière, typographie, couleur, échelle) ».)

## Bilan par case (taille)
- I3 : finition.md l.15-22, 47, 53, 57 ; fondements.md l.45 ; techniques.md l.44 ; chiffres, grand-titre, masse-visuelle, fonds-voisins (.png).
- REMPLACÉ : premier-rendu.md, preuve-visuelle.md, rayons.png, accent-de-foyer.png (avec conflit), et des sections de fondements, styles, plancher, finition et contexte.
- GARDER : identite.md, et une partie de contexte, images-et-sources, techniques, interface, plancher (RECETTE-RENDU).
- ARCHIVER : savoir/README, produit/README, systeme-de-design.md, connexions.md, et environ la moitié de plancher, images-et-sources, styles et fondements.
