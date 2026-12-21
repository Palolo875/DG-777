# charpente — étapes 2 et 3 (nommer la structure d'une direction)
Fiche v3 (D41, D42, D44, D46), sur le modèle de brief.md. Vocabulaire pour écrire la charpente des directions (cœur, étape 3), jamais une liste à piocher (D41). Trois niveaux d'une même charpente : le champ (où la page vit), la grille (comment l'œil circule), la route (comment la promesse devient page) (D44). Chaque section se lit seule. Une phrase absente de V1.8 porte sa décision (Dxx). Source : Design_Governance_V1_GITHUB_R2026-11-25k.

## filtre
**Signal.** Avant de nommer la charpente d'une direction, ou de lire une des tables de cette fiche (D41, D44).
**Geste.** Avant de lire une table, réponds : quelle décision la charpente doit changer ; quel plus petit changement suffit (une section, l'ordre, toute la page) ; quel premier objet la rendra visible ; quel résultat te ferait revenir à la convention (D44). Sans réponse, ne lis pas les tables : garde la convention du genre tirée des références (D44).
Test de trame : écris en une ligne l'ordre de sections que n'importe quelle IA produirait pour ce brief (pour un SaaS : promesse, logos, trois bénéfices, tarifs, FAQ), puis romps-le ou garde-le en le justifiant par ce que la personne doit voir, comprendre ou faire d'abord (D44). Rompre, c'est changer l'ordre, le point d'attention ou l'objet qui organise la page ; renommer ou restyler les sections ne suffit pas (D44). Un fil conducteur, un objet ou une matière qui revient et se transforme de section en section, est aussi une rupture recevable.
**Condition.** Les tables viennent surtout du produit logiciel et du B2B, outils pour artisans compris (D41, D44). Pour un lieu qui vend ou sert sur place, une boutique, une lecture ou un événement, pars de l'objet du métier (coeur/fiches/i3-studio.md, section « idee ») et des sections ordinaires (coeur/fiches/sequence-sections.md) (D44). Dérivation locale (adapter une route qui ne colle pas tout à fait, en retouche ou en réouverture ; pas pour écrire les 3 directions) : un seul élément changé à la fois (ordre, point d'attention, objet qui organise, rythme) ; aucune route nommée d'après une mode ou un habillage (« BENTO », « GLASS_HERO ») (D41, D44).
Source : design/formes/choisir.md · SELECT (l. 132), Test de trame (l. 256), DERIVE (l. 227) ; design/formes/catalogue.md (l. 158).

## signaux
**Signal.** Charpente écrite ou premier rendu : la composition ressemble à ce que toute IA produirait (D44).
**Geste.** Ces compositions sont des signaux d'enquête, pas des interdits stylistiques (D44) :
| Signal | Question de reprise |
|---|---|
| Trois cartes égales sous un titre centré | Quelle hiérarchie ou quel objet dominant la décision exige-t-elle réellement ? |
| Hero image avec double CTA générique | Quelle preuve, quel geste ou quelle conséquence l'image et les CTA remplacent-ils ? |
| Split 50/50 promesse / capture sans mécanisme | Quelle relation entre l'objet, l'état et l'action doit être rendue visible ? (D44) |
| Logos avant l'objet de preuve | Quelle preuve située est remplacée par un signal de réputation ? (D44) |
| Grille répétitive sans différence de priorité | Quelle rupture doit changer la lecture, la comparaison ou l'action ? |
| Grain ou trame repris d'un brief à l'autre | Que perd la page si on la retire ? (D44) |
**Condition.** Un signal déclenche une reprise de l'objet ou de la charpente ; il ne justifie pas l'ajout mécanique d'une nouvelle section (D44). Une ligne vaut aussi en partie (double bouton sans image) (D44). Garde la composition quand la question de reprise reçoit une réponse tirée du produit (D44). Table pensée pour les pages de présentation ; en app ou tableau de bord, les signaux sont plutôt des cartes blanches identiques empilées, une barre fixe trop haute, des jauges sans repère (coeur/fiches/i3-studio.md) (D44). La diversité crédible vient de la relation entre contenu réel, mécanisme de preuve, geste, contrainte et structure, et non d'un changement de nom ou de peau.
Source : design/formes/choisir.md · Signaux de convergence structurelle (l. 231-249).

## supports
**Signal.** Écrire où la page vit : le champ qui précède les composants (air, limites, navigation) (D44).
**Geste.** Choisis le champ par la tâche (D44) :
| Champ | Choisir lorsque | Éviter lorsque |
|---|---|---|
| `SUPPORT/FREE_FIELD` : grand champ sans châssis apparent (D44) | une promesse, une illustration ou un geste de marque doit prendre l'espace avant la preuve détaillée | comparaison dense, tâche opérationnelle ou contexte critique exigent des repères continus |
| `SUPPORT/ARCHITECTED_FRAME` : zone active encadrée dans un espace plus calme (D44) | des repères visibles (bordures, axes, filets) doivent ranger l'usage ou la preuve (D44) | la tâche exige spontanéité, intimité ou récit organique refroidi par un châssis (D44) |
| `SUPPORT/OPERATIONAL_CANVAS` : surface continue et instrumentée (D44) | le travail consiste à observer, analyser, comparer, administrer ou décider | projection émotionnelle, manifeste ou pièce média unique constitue la tâche dominante |
| `SUPPORT/COLLECTION_PLINTH` : pièces dans un vide généreux (D44) | collection, portfolio, cas d'usage ou média doivent se distinguer et être retenus comme pièces distinctes | les éléments doivent être comparés à grande vitesse ou manipulés avec forte densité |
**Condition.** Écris d'abord la charpente en mots simples depuis le brief ; les codes servent à la contrôler, pas à l'assembler (D44). En `DIRECTION`, chaque esquisse diffère de la modale et des autres par l'ordre ou l'objet qui organise la page ; changer seulement le nom du champ, de la grille ou de la route ne suffit pas (D1, D46). La modale prend le champ que le genre attend (D44). Test, sur la capture sans texte d'`oeil.py` après le rendu : si texte, données et images sont masqués, cadre, vide, axes et point d'attention indiquent encore un choix de composition (D44).
Source : design/formes/catalogue.md · SUPPORT (l. 5-48).

## grilles
**Signal.** Écrire comment le regard circule dans la page (D44).
**Geste.** Une grille est une infrastructure de lecture, jamais un overlay décoratif ajouté après les composants. Schéma, proportions et mobile : `python3 scripts/parcours.py recette NOM` (paquet V1.8) (D44).
| Grille | Choisir lorsque | Recette |
|---|---|---|
| `GRID/MODULAR` | collection, plans, cartes, dashboard, archive ou système avec plusieurs éléments de poids proche | grille-modulaire |
| `GRID/COLUMN` | lecture éditoriale, contenu dense, responsive ou guidage de plusieurs sections | grille-colonnes |
| `GRID/RADIAL` | choix, signal, communauté, produit ou action doivent devenir centre de gravité | grille-radiale |
| `GRID/HIERARCHICAL` | page narrative, annonce, pièce forte ou relation promesse/artefact/preuve | grille-hierarchique |
| `GRID/BASELINE` | lecture, langage type et précision éditoriale portent l'identité | grille-ligne-de-base |
| `GRID/AXIAL` | le produit ou la marque raconte une progression, un déplacement ou une force | grille-axiale |
**Condition.** Une grille principale par direction ; `GRID/BASELINE` n'est jamais seule pour ranger les zones : c'est la cadence du texte, ajoutée à une grille spatiale (D44). NOM = colonne Recette (D44). Les cellules créent rythme et priorité ; elles ne forment pas une galerie de boîtes équivalentes.
Source : design/formes/catalogue.md · GRID (l. 57-119).

## scenes
**Signal.** Écrire comment la promesse devient une page : relation entre promesse, contenu, média, preuve et action (D44).
**Geste.**
| Route | Choisir lorsque | Éviter lorsque |
|---|---|---|
| `SCENE/INSTRUMENT` | signaux, scores, états, risques ou décisions doivent être compris comme lecture concrète | l'image ne ferait qu'habiller une carte sans donnée, statut ou geste réel |
| `SCENE/EDITORIAL_FIELD` | projection émotionnelle ou culturelle précède une preuve produit ultérieure | prix, capacités ou données doivent être comparés immédiatement |
| `SCENE/FRAMED_PRODUCT` | qualité de produit, confiance ou expérience intégrée doivent être perçues avant l'explication | le châssis ne hiérarchise ni contenu ni interaction |
| `SCENE/OPERATING_GRID` | plusieurs modules de même rang (cellules nommées, métriques) doivent se lire côte à côte (D44) | sujet sensible, narratif ou singulier serait aplati par une grille bureaucratique |
| `SCENE/SPLIT_PROOF` | une idée peut être prouvée par un artefact concret unique | le produit exige démonstration large ou que le split force un 50/50 artificiel |
| `SCENE/PRODUCT_NARRATIVE` | interaction réelle (assistant, analyse, collaboration) constitue la preuve la plus forte (D44) | fenêtre générique, trop petite ou sans réponse au titre |
**Condition.** Écris d'abord la charpente en mots simples depuis le brief ; les codes servent à la contrôler, pas à l'assembler (D44). Quelle que soit la route, l'action principale reste au premier écran (coeur/fiches/brief.md, premier-objet) (D44). Une route se choisit pour ce qu'elle rend possible qu'une autre ne rend pas (D44). Deux directions qui ne diffèrent que par la route nommée, sans autre ordre ni autre objet, ne sont pas deux charpentes (D46).
Source : design/formes/catalogue.md · SCENE (l. 155-222).
