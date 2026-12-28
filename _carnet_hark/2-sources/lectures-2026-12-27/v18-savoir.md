# DG V1.8 : lecture critique de la moitié « savoir »

Périmètre : `SKILL.md`, `README.md`, `agent/`, `design/` (direction, formes, principes + 6 PNG, produit, savoir), `references/`. Tout le texte de ce périmètre a été lu **en entier** (≈ 584 000 octets de Markdown, wc), et les 6 planches ont été regardées. `gouvernance/`, `guides/`, `maintenance/`, `scripts/` et `supports/` sont hors de ma part : je ne les cite que par les renvois qui y pointent.

Mesure faite (`scripts/read_route.py`) : un run DIRECTION lit `SKILL.md` (31,8 k caractères), puis le tronc (40,3 k), puis l’étape ESQUISSES (32,7 k), puis l’étape CONSTRUCTION (39,7 k), soit **≈ 144 k caractères avant le premier build de la direction gardée**. Ça confirme le chiffre de ~138 k. LITE lit 10,2 k et STANDARD 8,8 k en plus du noyau.

Chemins relatifs à `work/v18/`. « l. » renvoie aux numéros de ligne du fichier.

---

## 0. Avis en une page

1. **L’or existe, et il est petit.** À mon estimation, 35 à 45 k caractères de prose vraiment opératoire, plus 52 k de recettes de code servies à la demande. Le reste du savoir sert surtout la gouvernance : propriétés, statuts, formulaires, renvois croisés. Pour mesurer ce poids : dans ma moitié, `RUN_CARD` revient 53 fois, `N/A-JUSTIFIED` 49 fois, `NOT-VERIFIED` 46 fois, « jamais » 145 fois et « ne prouve » 36 fois. Un agent qui lit ça apprend surtout à **ne pas affirmer**. Il apprend peu à **faire mieux**.
2. **Le meilleur de DG, c’est un moteur anti-convergence, pas une bibliothèque de design.** Il tient en quatre étapes : inventaire du sujet classé par rang d’évidence, idée tirée d’un fait de rang ≥ 2, modale *défendue* puis esquissée à armes égales, choix sur la planche. Une IA ne fait pas ça seule. Tout le reste (typographie, couleur, grilles, a11y), le modèle le sait déjà à 80 % : DG le reformule plus qu’il ne l’enseigne.
3. **Le deuxième trésor, ce sont les listes de tics observés sur des rendus d’agents**, datées et concrètes : habillage de gabarit, marques de démonstration, vagues de marqueurs, polices « anti-slop » devenues slop, formules de titre, « la page commente son design ». Je les suppose nées des corrections de Junior. **C’est le jeu de calibration de la boucle de goût, déjà à moitié écrit.**
4. **La boucle de justesse que tu proposes existe déjà en germe.** `check_render.py` imprime, sous chaque défaut, la route de savoir qui le traite (`design/produit/plancher.md` l. 88). La table symptôme → geste → réinspection de `SAVOIR/STATE` (`design/savoir/composition.md` l. 50-70) a exactement la forme d’un « savoir servi au symptôme ». Il manque seulement la décision radicale : **ne servir que ça**, et arrêter de lire 144 k en amont.
5. **L’évaluateur séparé existe aussi, mais il est facultatif.** C’est le « Regard séparé » (`design/produit/finition.md` l. 55) : critique sur images seules par un agent qui ne lit ni la direction ni la trace. Dans DG il est optionnel et non calibré. Dans ta boucle 2, il devient le cœur.
6. **DG viole sa propre constitution** : « Une règle supplémentaire doit remplacer une règle existante. Une constitution où tout est absolu ne priorise rien » (`design/direction/standard.md` l. 44). Le système a pourtant grossi jusqu’à 570 k. Il proclame aussi « aucun quota » (l. 99) tout en imposant des quotas chiffrés (voir § 5).
7. Sur la défaite de v4 face au modèle seul, **je ne peux pas trancher** depuis le texte. Deux hypothèses sont compatibles avec ce que j’ai lu :
   - (a) v4 a coupé l’or avec la bureaucratie ;
   - (b) le gain de V1.8 ne vient pas du texte mais de la boucle outillée (captures, planche, verifier).

   Un banc par ablation trancherait (voir § 7).

---

## 1. Carte de la moitié savoir

### Racine
- **`SKILL.md`** (32 k) : le noyau compilé (`build_core.py`) depuis des blocs `<!-- noyau -->` dispersés dans les sources. Il contient le rôle et la posture, 5 absolus, la règle de vitesse, la prise de brief, la divergence, la déclaration de direction, la boucle, la réponse en 4 rubriques, la trace en 6 lignes et une table de 40 signaux → routes. C’est presque entièrement une **duplication** des sources, voulue par construction.
- **`README.md`** (13 k) : présentation humaine, installation, coût mesuré (116 à 208 tours, 13 à 29 images par run DIRECTION, l. 75), les 5 règles (3e copie) et les limites. Rien pour l’agent.

### `agent/`
- **`chemins.md`** (43 k) : `DIRECTION/START` (arbre en 5 modes, protection de niveau, frontière LITE/ITER), `CHARGE` (la seule liste de chargement : la cellule DIRECTION fait à elle seule ≈ 3 k), la table des signaux (2e copie), les `RUN-*` par mode, `FAST-PATH` (4 questions), `SAVOIR/READ` et les tags d’autorité. C’est un **routeur**, pas du savoir.
- **`repondre.md`** (9 k) : handoff, réponse visible en 4 rubriques et coût (2e copie), trace légère en 6 lignes (2e copie), quatre registres de trace (observation, interprétation, décision, persistance), condition d’arrêt de lecture.

### `design/direction/`
- **`cadrer.md`** (9 k) : `EXTERNAL-START` avec la grille RUN-PRIORITY (TRUTH > DIRECTION > FIRST-OBJECT > FINISH, plus NO-GO), prise de brief en 3 demandes maximum, **CNT-01 « destination réelle sans contenu »**, traduction humaine, `DOMAIN-FRAME` (16 champs).
- **`diriger.md`** (41 k, le plus lourd) : `CREATIVE-BOOT` (12 champs), « atteindre avant de déclarer », « pas de figuratif de mémoire », `VISUAL_TARGET` (10 champs), **`CADRES`** (une table qui fait correspondre la même notion dans 7 vues), `ASSET-ROUTE` (6 routes), `ANCHOR-RESERVE`, `DIRECTION-ATELIER`, `TRUTH/*`, puis **`DIVERGENCE`** (le cœur créatif) et la **déclaration de direction** en 9 lignes.
- **`premier-objet.md`** (10 k) : chaîne promesse → objet de preuve → geste, action au premier écran, **EXD-01 données d’exemple cohérentes**, CTA honnête, contrat positif du premier objet (8 dimensions), formulaires `GROUNDING` et `REUSE` (six champs d’antécédent).
- **`boucle.md`** (10 k) : la boucle d’édition, le « one-shot », la table diagnostic → suite, les signaux de réouverture, le test de résilience.
- **`standard.md`** (21 k) : rôle, posture (« Première idée », « Piège de conformité », **« Un vrai produit d’abord »**, **« Pousser le geste »**), les 5 absolus développés, voies d’ancrage, jalons de budget, invariants (« convergence de genre ≠ slop »).

### `design/produit/`
- **`premier-rendu.md`** (2 k) : qualité attendue au premier rendu, par mode.
- **`plancher.md`** (22 k) : Gate A (contrat de portée, méthodes), **14 contrôles applicables avec profils de surface**, mode d’emploi complet de `check_render.py`, politique de contraste. Bon contenu, mais c’est de la doc d’outil.
- **`finition.md`** (12 k) : Gate C (C1 à C6 avec « geste si absent »), anti-slop, **`ATELIER-EDITION`** (lecture sans le texte, test de retrait, intensification, matière observée, « garder se décide à l’atelier », **regard séparé**, passe de finition).
- **`preuve-visuelle.md`** (2 k) : quelle capture prouve quoi.
- **`interface.md`** (6 k) : `UI-UX-REALITY` (états, **état vide = accueil réel**), **flux d’engagement et dark patterns**, `CAPACITY` par médium.

### `design/formes/`
- **`choisir.md`** (33 k) : chaîne support → grille → scène → objet → primitive, **caractère → leviers → piège réflexe** (12 pôles), axes de tension, signature, types de preuve, `SELECT`, `DERIVE` (contrat de 15 lignes), **signaux de convergence structurelle**, **test de trame**, test de sortie en 9 questions.
- **`catalogue.md`** (41 k) : SUPPORT (4), GRID (6, chacune renvoyant à une recette), SCENE (6, explicitement « surtout du B2B », l. 162), **SEQUENCE** (arc, série, fil, fin ; recomposer en mobile), **SECTIONS ordinaires** (7 sections avec réflexe, leviers et contrôle sur capture), OBJECT (dont **« objet du métier »**), MICRO (7), MODIFIER, COMPONENTS (dont **« parties ordinaires »**), COMPAT (matrice).

### `design/principes/` (6 PNG, 1600×900)
Des avant/après sur contenu neutre, propres et lisibles :
- accent de foyer (accent partout ou action seule) ;
- chiffres (proportionnels à gauche ou tabulaires à droite) ;
- fonds voisins (teinte seule ou écart de luminosité, avec bande en niveaux de gris) ;
- grand titre (interligne 1,5 ou interligne proche de 1 et approche resserrée) ;
- masse visuelle (le décor pèse ou la preuve pèse) ;
- rayons (même rayon ou rayon intérieur = extérieur − marge, avec zoom du coin).

Chaque planche illustre **un mécanisme objectivable et vérifiable sur capture**. Elles sont parfaites pour la boucle de justesse et pour illustrer un évaluateur. En revanche, elles montrent des choses que le modèle sait déjà, et elles ne couvrent pas le goût.

### `design/savoir/`
- **`fondements.md`** (14 k) : FND-01 (3 lois), « premium perçu », **singularité** (le genre se reconnaît, l’écart va dans le détail), « classique et expressif », grammaire de composition, pluralité esthétique, FND-02 (format de compromis), FND-03 (cadrage et registre d’hypothèses).
- **`qualite-creative.md`** (49 k, le plus riche) : CFT-00 (8 dimensions, **revue sur capture en 4 questions**, **« Substance »**), grilles rattachées, CFT-01 (matrice motivation/construction, **idée par rapprochement**, **inventaire du sujet, classement, phrase d’idée, test du concurrent, « une chose vivante »**), CFT-02 (12 axes), CFT-03 (texte sur image, mot et image, champ calme, franchissement), CFT-04 (émotion, premier contact), CFT-05 (**valeur d’abord en OKLCH**, fonds voisins, neutres, accent de foyer, **polarité/grandeur/ordre**), CFT-06 (**écriture : argument, budget de titre, formes de titre, formules du genre, « la page ne commente pas son design »**, micro-typographie, cadratin).
- **`typographie.md`** (9 k) : choix, tnum, échelle restreinte, texte de lecture, **réglage d’un grand texte**, **TYPE-VOIX** (6 étapes pour choisir par construction, pas par nom).
- **`composition.md`** (19 k) : jugement visuel situé (correction, précision, intention), **la table du vocabulaire perceptuel** (19 lignes symptôme → geste → réinspection), états, **RCV-01 récupération après erreur**.
- **`images-et-sources.md`** (31 k) : ancre, fiche de source (12 champs), « une page lue est une donnée », **collections ouvertes et requêtes depuis l’inventaire**, repères mesurés, **routes par rôle et signes d’arrêt**, calibration culturelle, **diriger une génération**, **construire une atmosphère**, DESIGN-ATLAS (index d’index).
- **`styles.md`** (13 k) : taxonomie en 7 dimensions, 8 profils `STYLE/*`, test de style, dials, « vocabulaire à rendre observable » (premium, moderne, intuitif… → quoi préciser).
- **`contexte.md`** (8 k) : **a11y décidée en concevant** (espacement du texte, 320 px, cibles, formulaires), contextes à enjeu, repères de performance, **durées et courbes de mouvement**.
- **`techniques.md`** (13 k) : preuve par technique, P0-P3, Baseline et `@supports`, traduction par médium, **« chercher une méthode »** (savoir du système → source primaire → exemple ouvert → essai isolé), transitions interactives, mobile.
- **`gout-et-tendances.md`** (16 k) : contrat de claim (10 champs), goût, **CONVERGENCE (vagues 1 à 4, polices de gabarit, convergences propres au système)**, **tenue d’un marqueur gardé (4 conditions)**, signaux à confirmer, **carte des MOYENS** (ressources par couche).
- **`systeme-de-design.md`** (2 k) : tokens primitifs et sémantiques, format W3C DTCG.
- **`identite.md`** (7 k) : **livrables d’une identité, construction du signe, table des épreuves (8 épreuves), seuils de départ**. C’est concret et complet.
- **`connexions.md`** (12 k) : 9 « connexions situées », un index dérivé qui rapproche des routes. C’est du méta-savoir.

### `references/`
- **`recettes.md`** (53 k) : 23 recettes de code (problème, quand, procédé, code, ce que la direction décide, ce qu’on vérifie). C’est **la partie la plus directement utile du paquet** (voir § 2.4).
- **`examples.md`** (12 k) : traces de runs LITE, DIRECTION (brief flou, scène identitaire, style) et SYSTÈME, avec des crochets à remplir pour ne pas être recopiées.
- **`machine_projection.md`** (8 k) : `RUN_CARD` en YAML. Hors run.
- **`canonical_minimum.md`** (2 k) et **`flow.md`** (2 k) : aide-mémoire et vue de lecture. Négligeables.
- **`README.md`** : index **périmé**. Il annonce 5 recettes, le fichier en contient 23 (`references/README.md` l. 10).

---

## 2. L’or

Classé par valeur pour un agent, de la plus forte à la plus faible.

### 2.1 Le moteur anti-convergence (le seul savoir que le modèle n’a pas)
- **Inventaire du sujet classé par rang** (`design/savoir/qualite-creative.md` l. 104-106) : 8 à 12 faits propres au sujet et à aucun voisin (nom, rue, nombres du brief, contrainte de vie, matières, rituels, objets imprimés de son monde), puis classés du plus évident au moins évident. « Des agents qui lisent le même brief dressent le même inventaire, et le premier rang les fait converger. » L’idée part d’un fait de rang ≥ 2. Ce diagnostic du mécanisme de convergence est juste, et il s’opérationnalise.
- **Phrase d’idée et test du concurrent** (l. 108-110) : « Sur cette page, [élément de l’inventaire] devient [dispositif]. » Puis on remplace le sujet par son voisin : si la phrase tient encore, l’idée appartient à la catégorie. C’est court, vérifiable et sans coût.
- **« Ta première idée astucieuse est la modale au second degré »** (`design/direction/diriger.md` l. 216). C’est l’intuition la plus fine du paquet : l’agent ne voit pas sa propre modale, d’où une source par piste et des esquisses à armes égales.
- **La modale défendue** (l. 224) : « défends la modale en une ligne, ce qu’elle ferait de mieux pour ce sujet, et esquisse-la sous cet angle : une modale bâclée est une victoire facile. Une esquisse ne l’emporte que si elle bat à la vue la modale ainsi défendue. » La planche juge deux questions : est-ce que ça passe pour un produit fini de son genre, et est-ce que ça s’en distingue sans cesser de l’être. C’est **le meilleur garde-fou contre la nouveauté gratuite** que j’ai lu.
- **Une source par piste** (l. 220) : chercher les références depuis le fait, pas depuis la catégorie, et au moins une fois hors du domaine. Pour un boulanger : un carnet de fournées, un ticket de pesée, plutôt qu’une autre boulangerie. Les références de calibration donnent le niveau, pas l’idée.
- **« Une piste se traduit en marque, en contenu ou en détail, jamais en costume de l’objet »** (l. 219) et **« Un vrai produit d’abord »** (`standard.md` l. 25) : le rendu doit passer pour ce qu’un bon studio livrerait. Le genre est tenu parfaitement, et l’idée vit dans la marque, le contenu et le détail. Une métaphore qui déguise tout l’objet est un gadget. Cette correction vise le défaut type des agents « créatifs » (la page déguisée en ticket ou en document).
- **Test de trame** (`design/formes/choisir.md` l. 256) et **trame sur toute la page** (`catalogue.md` l. 249) : écrire en une ligne l’ordre de sections que toute IA produirait, puis le rompre ou le garder pour une raison de tâche. Renommer ne suffit pas. Et une page qui rompt la trame en haut puis empile cartes, tarifs et FAQ y retombe.

### 2.2 Les catalogues de tics observés (matière première de l’évaluateur de goût)
- **Habillage de gabarit** (`design/savoir/composition.md` l. 68) : capitales espacées au-dessus de chaque titre, points médians, flèche ajoutée aux boutons, numéros 01/02/03, libellés « MOT — fragment », un mot mis en couleur dans le titre. Garder seulement ce qui encode une information. **C’est en grande partie détectable par script.**
- **Marques de démonstration** (l. 69) : chasse fixe décorative, kraft simulé, tampons, « N° 0412 », écriture machine, blocs inclinés, mentions d’exemple répétées. Garder une seule marque, sur l’idée.
- **Vagues de marqueurs datées** (`design/savoir/gout-et-tendances.md` l. 56) : vagues 1 à 4, et surtout **« Fraunces, Instrument Serif, Young Serif, Playfair Display, Bricolage Grotesque, Space Grotesk, Space Mono ; recommandées par les consignes "anti-slop" de 2025, elles sont devenues des signes de page générée »**. Une observation précieuse qui périme vite (revue avant 2027-01).
- **Tenue d’un marqueur gardé** (l. 60) : quatre conditions (une dose, une limite, un lien, une exécution exacte). Avec « employé une fois, sur l’élément qui porte l’idée, un marqueur est un moyen » (l. 51), c’est la bonne règle : ni interdit, ni licence.
- **Formules du genre et formes de titre** (`qualite-creative.md` l. 325, 331) : « la plateforme X pour équipes modernes », le tricolon, la correction « pas seulement un outil, un… », « libérez », « propulsez », « fluide », « tout-en-un », « notes de terrain », « Scroll ». Avec le test « une autre entreprise pourrait-elle imprimer la phrase telle quelle ? » (l. 327).
- **« La page ne commente pas son design »** (l. 333) : un tic d’agent très réel, rarement nommé ailleurs.
- **Signaux de convergence structurelle** (`choisir.md` l. 236-245) : trois cartes sous un titre centré, split 50/50 sans mécanisme, plinthe de logos avant la preuve, grain repris d’un brief à l’autre, schéma comme objet principal d’un sujet qui vit d’envie.
- **« Substance. La retenue n’est pas le vide »** (`qualite-creative.md` l. 48) : le contre-défaut de la surcorrection anti-slop (écran presque vide, texte gris et petit partout, page qui a perdu ses motifs sans rien gagner). Il est rare et précieux, parce qu’il équilibre toutes les autres listes.
- **Convergences propres au système** (`gout-et-tendances.md` l. 56) : donnée calculée devenue image principale, grotesque condensée en titre, didone sur crème pour « haut de gamme », fiche à filets et capitales espacées, même objet central d’un run à l’autre. **Ce sont les empreintes digitales de DG lui-même** (voir § 5.3). Une donnée d’évaluation de premier ordre.

### 2.3 Savoir de justesse bien formé (symptôme → geste → contrôle)
- **La table du vocabulaire perceptuel** (`composition.md` l. 50-70) : rayon, masse, retenue du système, vide, silhouette, surface, chiffres, accent, détail révélateur, texte secondaire, états, alignement optique, image intégrée, mouvement, élément de caractère, partie ordinaire, habillage, marques de démo, typographie fine. Chaque ligne donne un signal, un geste conditionnel et une réinspection. **C’est le format cible de la boucle 1.** La ligne « Retenue du système » (6 tailles de texte ou plus, 5 couleurs de texte ou plus) est mesurable sur le DOM.
- **Gate C avec « geste si absent »** (`design/produit/finition.md` l. 15-22) : critère, signal de retour, puis geste et route. Même forme, plus sémantique.
- **Couleur, la valeur d’abord** (`qualite-creative.md` l. 289) : fixer L en OKLCH avant H ; ΔL ≈ 0,30-0,33 donne 3:1 et ΔL ≈ 0,37-0,43 donne 4,5:1 pour des neutres. Un accent a trois usages, d’où souvent deux valeurs. C’est un vrai savoir chiffré, peu connu du modèle sous cette forme.
- **Fonds voisins en niveaux de gris, neutres teintés à chroma 0,005-0,02, accent de marque ≠ accent de foyer, fond sombre** (l. 293-299). Deux planches les accompagnent.
- **Polarité, grandeur, ordre** (l. 309-311) : « une baisse qui est une bonne nouvelle ne prend pas la couleur d’alerte » ; « une rampe rouge-orange-jaune sur des catégories sans ordre invente un ordre ». C’est concret et souvent raté.
- **EXD-01, données d’exemple cohérentes** (`design/direction/premier-objet.md` l. 19) : totaux, pourcentages et unités se recoupent ; un « +32 % » sans référence se situe ou se retire ; un encodage se calcule depuis la valeur ; une somme affichée se prouve avec `--assert` (exemple prêt dans `plancher.md` l. 119). **C’est un contrôle mécanisable, à garder tel quel.**
- **CNT-01, destination réelle sans contenu** (`cadrer.md` l. 95, puis l. 98) : un contenu plausible marqué « exemple » plutôt qu’un gabarit vide ; l’action principale reste fonctionnelle avec une valeur d’exemple ; une photo manquante devient un emplacement conçu pour elle, jamais un objet codé qui la remplace. Cette règle résout un dilemme réel.
- **Pas de figuratif de mémoire** (`diriger.md` l. 44) et **construire une atmosphère** (`design/savoir/images-et-sources.md` l. 135) : ce qui se code se code ; un sujet figuratif vient d’un asset, d’une source ouverte, d’une génération ou d’un emplacement. Une atmosphère en plans (lointain clair, premier plan sombre et flou, lumière orientée, jamais des cercles réguliers) est crédible parce que le flou cache l’absence de détail.
- **Routes par rôle et signes d’arrêt** (`images-et-sources.md` l. 74-92) : pour chaque rôle d’asset, l’ordre des routes et le « jamais ». La génération répond mal à la matière fine ; elle sert un environnement ou un objet petit dans le cadre (l. 94).
- **Diriger une génération** (l. 122-131) : prompt depuis la direction, zone calme réservée, à éviter : la modale. 3 ou 4 variantes, choix sur planche, rejet des défauts même séduisants.
- **Calibration culturelle** (l. 96) : des références nommées et locales, jamais « africain » ou « asiatique ». C’est pertinent pour un utilisateur au Cameroun, et rarement écrit.
- **Écriture** (`qualite-creative.md` l. 319-329) : l’argument avant la page (qui lit, ce que c’est dit à un ami, ce qu’on doit croire, ce qui le fait croire, ce qu’on fait ensuite, puis la page comme une suite d’affirmations prouvées) ; budget d’un titre mesuré sur la police (2 lignes maximum en mobile) ; bouton nommé par son objet ; preuve jamais inventée.
- **Réglage d’un grand texte et TYPE-VOIX** (`design/savoir/typographie.md` l. 36, l. 40-48) : choisir une voix *par construction* (contraste, largeur, axe, empattements, hauteur d’x) et la comparer sur le vrai titre. Une ligne par candidat : ce qu’il fait, ce qu’il coûte.
- **Sections ordinaires** (`design/formes/catalogue.md` l. 263-341) : fonctionnalités, preuve, tarifs, FAQ, contact, inscription, pied de page. Pour chacune : ce que la personne cherche, le réflexe, les leviers, le contrôle sur capture. **C’est la meilleure page du catalogue**, et c’est là que les pages d’agents retombent dans le générique.
- **Parties ordinaires** (l. 527) : chaque contrôle emprunte *une* propriété à la direction sans changer de comportement. Test : logo et titre masqués, la navigation appartient-elle encore à la page ?
- **Objet du métier** (l. 349) : les trois façons dont il tient (il est l’objet de la tâche ; on emprunte sa convention avec une vraie donnée, comme le tableau des marées pour un bar de plage ; un de ses attributs structure la page).
- **Recomposer une idée en mobile** (l. 257) : changer d’axe, recadrer sur le détail qui porte la preuve, simplifier par décision et non par compression ; une seule colonne pour toute la page aplatit le rythme.
- **Caractère → leviers → piège réflexe** (`choisir.md` l. 31-44) : pour chaque pôle (calme, tension, intimité, monumentalité…), deux ou trois leviers chiffrés et la version réflexe à éviter. C’est utile pour traduire un adjectif de brief en construction.
- **RCV-01, récupération après erreur** (`composition.md` l. 86), **a11y décidée en concevant** (`design/savoir/contexte.md` l. 15-19), **durées et courbes** (l. 61), **flux d’engagement et dark patterns** (`design/produit/interface.md` l. 80), **état vide = accueil réel** (l. 60).
- **Identité de marque** (`design/savoir/identite.md` l. 99-142) : livrables, signe dessiné en noir d’abord, 8 épreuves, seuils (lu à 24 px, reconnu à 16 px), « simplifier le maître, pas réduire ». C’est autonome et complet.
- **Chercher une méthode** (`design/savoir/techniques.md` l. 48-55) : savoir du système, puis source primaire datée, puis exemple ouvert, puis essai isolé capturé. Une bonne discipline pour les techniques fragiles.

### 2.4 Les recettes (`references/recettes.md`) : du savoir déjà sous forme exécutable
Format exemplaire : problème, quand et pas quand, procédé, code minimal, « la direction décide », « vérifier ». Les meilleures, parce qu’elles fixent un **comportement** et pas une apparence :
- `grand-chiffre` (l. 45) : tnum, largeur réservée en `ch`, taille bornée par `cqi` ;
- `graphique` (l. 7) : marques à l’échelle et texte en HTML ; on éclaircit les étiquettes sous 420 px mais on garde la valeur clé et les extrêmes ;
- `focus` (l. 105) : double contour, l’un des deux contraste toujours ;
- `controles` (l. 125) : natif d’abord, avec flèches dans les onglets et erreur liée ;
- `reponse-courriel` (l. 253) : mailto honnête, jamais « envoyé », message prêt à copier si rien ne s’ouvre ;
- `agenda` (l. 302) : .ics avec UTC, pliage à 75 octets, échappement ;
- `matiere` (l. 175) : regarder deux photos, écrire trois observations, coder en couches lentes → fines, puis un seul accident ;
- `objet-en-scene` (l. 340) : deux ombres teintées, point d’intérêt par largeur ;
- `emplacement-photo` (l. 369) ;
- `police-variable` (l. 203) ;
- `mouvement-interface` (l. 710) : durées par rôle, échelonnement borné.

Les lignes **« Vérifier »** sont des contrôles prêts à brancher dans la boucle 1.

---

## 3. Le bruit

Ce qui n’aide pas un agent à mieux construire.

1. **L’auto-gouvernance infuse dans le savoir.** Presque chaque section rappelle qui est propriétaire de quoi : « ACTION reste propriétaire de la preuve… », « DIRECTION ne fait ici que router… », « SAVOIR n’en tient pas de seconde liste ». Voir par exemple `agent/chemins.md` l. 9, 100, 170, 248-250, 293 ; `diriger.md` l. 26, 157-159 ; `design/savoir/systeme-de-design.md` l. 78-88. C’est utile au mainteneur, inutile à l’agent qui construit.
2. **Une même notion dans sept formulaires.** `DIRECTION/CADRES` (`diriger.md` l. 73-91) fait correspondre la promesse, l’objet, le geste, le modal, l’ancre et le défaut dans la cible, la déclaration, le cadrage du noyau, le Creative Boot, l’atelier, la trace légère et la RUN_CARD. Cette table avoue le problème : CREATIVE-BOOT (12 champs), VISUAL_TARGET (10), déclaration (9), atelier (4), cadrage du premier objet (7), DOMAIN-FRAME (16), GROUNDING, REUSE, SIGNATURE, DERIVE (15), contrat de grille (avec 7 familles `MOBILE-*`), contrat d’objet, contrat de composant, BRAND_GRAMMAR (15). **Un seul formulaire suffit : la déclaration** (voir § 4.2).
3. **Le vocabulaire de statut** (`N/A-JUSTIFIED`, `NOT-OBSERVED`, `EXPLORATORY`, `B1b`, `DECISION-CHANGE`…) occupe la prose du savoir alors qu’il n’a de sens qu’en trace complète, soit une minorité des runs. Exemple : l’ancre (absolu 2) ne concerne que *l’acceptation*, or le run par défaut ne livre jamais d’acceptation (`SKILL.md` l. 138). Des pages entières de `standard.md` (l. 64-89) traitent donc d’un cas rare.
4. **Disclaimers épistémiques répétés** : « ne prouve ni l’usage, ni l’accessibilité… », « une capture ne prouve pas… ». Il y en a 36 occurrences de « ne prouve » dans ma moitié. Une fois, c’est sain. Trente-six fois, c’est du bruit qui pousse l’agent vers la prudence plutôt que vers le geste.
5. **La bibliothèque de formes nommées** (`catalogue.md`) : `SCENE/OPERATING_GRID`, `OBJECT/NAV_CONTEXT_CAPSULE`, `MICRO/QUERY_HEALTH`, la matrice COMPAT (l. 546-557), les contrats d’objet, de micro et de composant. C’est surtout B2B (l. 162), et le modèle n’a pas besoin d’un nom pour faire un split ou un dashboard. Seuls SEQUENCE, SECTIONS, l’objet du métier et les parties ordinaires méritent leur place. Les GRID ne valent que par leurs recettes.
6. **Les index d’index** : DESIGN-ATLAS (`images-et-sources.md` l. 137-179), `connexions.md` en entier, `SAVOIR/READ` et `ROUTING`, la table des signaux (2 copies), les « Rattachement des grilles » (`qualite-creative.md` l. 58-71, qui fait correspondre 6 grilles entre elles).
7. **Du savoir générique que le modèle connaît déjà** : CFT-04 émotion (viscéral, comportemental, réflexif), FND-01 « premium perçu », les 8 profils `STYLE/*` (`styles.md` l. 52-61), les dials, la taxonomie, CFT-02 (12 axes), les jalons de budget, la typologie des preuves (`choisir.md` l. 111-122), les P0-P3.
8. **Les duplications** : les 5 absolus (`SKILL.md`, `README.md`, `standard.md`) ; la réponse visible et la trace (`SKILL.md` et `repondre.md`) ; la typographie fine (`composition.md` l. 70 et `qualite-creative.md` l. 335) ; « premium » (deux endroits, plus un pointeur) ; le test d’utilité de l’ancre (deux endroits, plus un pointeur) ; le paragraphe sur le cadratin (`qualite-creative.md` l. 337-339, 2 paragraphes pour dire « ponctue juste »).
9. **La doc d’outil dans le savoir** : `ACTION/RECETTE-RENDU` (`plancher.md` l. 84-137) décrit le comportement interne de `check_render.py` (5e/95e centiles, `background-clip: text`…). C’est utile quand un résultat de l’outil doit être interprété, et ça devrait être servi *par l’outil*, à côté de son résultat.
10. **La veille de longue traîne** : AI Act et règlement 2026/1744 (`images-et-sources.md` l. 108), « sanctions au milliard » (`interface.md` l. 80), statuts Baseline. Vrais, mais périssables et rarement décisifs.

---

## 4. Ventilation selon ton hypothèse à deux boucles

### 4.1 Boucle 1 (justesse) : le modèle construit, les contrôles pointent, le savoir est servi au symptôme, au plus deux fois
**Les contrôles, déjà là ou faciles à écrire :**
- Tout `check_render` / `verifier` : débordement, contraste sur fond réel, cibles, focus et contraste du focus, chevauchement et troncature, CLS, mouvement réduit, images, noms. Plus `--in-frame` sur l’action du premier écran (`premier-objet.md` l. 11) et `--assert` sur les sommes (EXD-01).
- Des contrôles nouveaux mais mécanisables, tirés du texte :
  - « Retenue du système » : nombre de tailles et de couleurs de texte (`composition.md` l. 54) ;
  - habillage de gabarit : eyebrows en capitales espacées, 01/02/03, flèches, mot coloré dans le titre (l. 68) ;
  - fonds voisins indistincts en niveaux de gris (`qualite-creative.md` l. 293) ;
  - micro-typographie française (`parcours.py typo --corriger` existe) ;
  - CTA sans objet (« En savoir plus », « Commencer ») ;
  - formules du genre (liste l. 331) ;
  - phrases méta (« ce bloc… », l. 333) ;
  - « +x % » sans référence ;
  - polices de gabarit et marqueurs de vague (`regard.py` le fait déjà) ;
  - liens morts et réseaux inexistants en pied de page ;
  - poids des images et des polices (`contexte.md` l. 55).

**Le savoir à servir au symptôme** (fragments de 0,5 à 2 k, indexés par identifiant de contrôle) :
- les lignes de la table `SAVOIR/STATE` et de Gate C ;
- les recettes (focus, controles, grand-chiffre, graphique, objet-en-scene, emplacement-photo, matiere, reponse-courriel, agenda, police-variable, mouvement-interface) ;
- CFT-05 « valeur d’abord » et « polarité/grandeur/ordre » ;
- TXI-01 texte sur image ; TIT-01 et « réglage d’un grand texte » ; RCV-01 ; les bullets a11y de CONTEXT ; EXD-01 ; CNT-01 ;
- les 6 planches PNG, à servir à l’agent qui corrige *avec* la capture fautive.

**Le mécanisme existe déjà :** `check_render` imprime « → savoir : … » (`plancher.md` l. 88). Il suffit d’inverser la logique : aujourd’hui l’agent lit tout avant et l’outil pointe en plus ; demain l’agent ne lit rien avant et l’outil sert le fragment.

### 4.2 Boucle 2 (goût) : un contrat de style écrit avant, puis un évaluateur séparé calibré sur les corrections de Junior
**Le contrat, presque écrit :** la **déclaration de direction** (`diriger.md` l. 243-251). DIRECTION (un nom tiré du sujet), VISION, REGISTRE (base, modificateur et deux marqueurs visibles), NIVEAU (un test vérifiable sur capture, et l’expression sobre, affirmée ou expressive), ASSET, COMPOSANT, FINITION, MOUVEMENT, MOBILE. Tout en « mots qui se vérifient sur la capture », avec la règle « après la capture, chaque ligne est vue ou non vue ; une ligne non vue se corrige ou se retire, jamais ne se garde par une phrase » (l. 254). **C’est le meilleur artefact formel du paquet, et il rend un évaluateur possible.** J’y ajouterais trois choses et je retirerais tout le reste :
- la **phrase d’idée et son test du concurrent** (`qualite-creative.md` l. 108-110) ;
- la **modale nommée et la trame modale** en une ligne ;
- le **rang du fait** qui porte l’idée.

C’est la fusion de CREATIVE-BOOT, VISUAL_TARGET, ATELIER et FIRST-OBJECT : un seul formulaire, quinze lignes au plus.

**L’évaluateur :**
- *Base* : le « Regard séparé » (`finition.md` l. 55), un agent qui juge sur images seules sans lire la trace.
- *Questions* : la revue sur capture en 4 questions (`qualite-creative.md` l. 43) ; la lecture sans le texte (« nomme la catégorie, la marque, le niveau de preuve, l’idée lue en une seconde ; si elle ne concorde pas avec la direction, c’est l’idée qui se reprend, pas le nom » ; « si l’idée a besoin d’une légende, c’est un diagramme », `finition.md` l. 47) ; le test du produit fini ; le contrat ligne à ligne (vu ou non vu).
- *Grille de défauts* : habillage de gabarit, marques de démonstration, vagues et polices de gabarit, formules du genre, signaux de convergence structurelle, « Substance », plus les **convergences propres au système** (§ 5.3).
- *Comparaisons* : test de retrait et d’intensification, et modale défendue sur la même planche. L’intensification ne gagne que si l’idée s’y lit mieux, pas parce qu’elle est plus forte (`finition.md` l. 47).
- *Calibration* : à mon avis, les règles les plus « idiosyncrasiques » du paquet sont des corrections de Junior cristallisées. C’est mon inférence, à vérifier avec lui : « Un vrai produit d’abord », marques de démo, « la page ne commente pas », « Substance », « une chose vivante », « Pousser le geste », la planéité qui se *choisit* contre une matière codée. Il faut les extraire en paires (capture avant, correction, capture après) : c’est ton jeu de calibration. **Le texte de DG est une compression avec perte de ces paires ; l’évaluateur devrait voir les paires elles-mêmes.**
- *Divergence* (inventaire, 5 directions, 3 esquisses, planche) : je la mettrais **dans la boucle de goût payante**, déclenchée seulement quand le contrat est faible (test du concurrent raté, ou évaluateur qui lit « générique »). Pas par défaut.

### 4.3 Hors run (outils, maintenance, humains)
- Tout l’appareil de statut et de clôture : RUN_CARD, handoff, CLOSE-PACKAGE, B1b, axes V/U/A/T, `references/machine_projection.md`, `canonical_minimum.md`, `flow.md`, les tags d’autorité (`chemins.md` l. 276-287), CADRES, DOMAIN-FRAME, GROUNDING, REUSE (sauf les six champs d’antécédent, qui iraient à l’outil `regard.py --antecedent`), DERIVE, COMPAT, les contrats d’objet, de grille, de composant et de BRAND_GRAMMAR.
- Les index : table des signaux, CHARGE, SAVOIR/READ et ROUTING, DESIGN-ATLAS, `connexions.md`, « rattachement des grilles ».
- La **veille** (vagues, polices, signaux à confirmer, repères mesurés) devient **une donnée de `regard.py` et de l’évaluateur**, pas de la prose lue par le constructeur.
- La **carte des MOYENS** (`gout-et-tendances.md` l. 71-85) devient de la configuration d’outils (`parcours.py polices`, `icones`, `references`). L’agent n’a besoin que de « telle couche : appelle tel outil ».
- La doc de `check_render` est servie par l’outil avec son résultat.
- `README.md`, profils `STYLE/*`, CFT-04, CFT-02, FND-01 et FND-02 : pour les humains.

---

## 5. Contradictions et tensions

### 5.1 La constitution contre le corpus
- « Une règle supplémentaire doit remplacer une règle existante » (`standard.md` l. 44), contre 570 k.
- « Ne charge jamais l’ensemble de SAVOIR par réflexe… typiquement zéro à deux routes » (`agent/chemins.md` l. 258), contre un run DIRECTION qui charge de force environ 16 routes et 144 k (CHARGE, cellule DIRECTION).
- « Lis la route en entier… plutôt que de t’en remettre à ta mémoire » (`SKILL.md` l. 150), ce qui va à l’opposé d’un savoir servi au symptôme.
- « Le budget est une suite de jalons, pas un nombre d’appels ; la réponse en dit le coût réel, sans plafond » (`standard.md` l. 105) : DG refuse explicitement le plafond de coût que ton hypothèse impose (« ≤ 2× »). Mesuré : 116 à 208 tours (`README.md` l. 75).

### 5.2 « Aucun quota », mais des quotas partout
On lit « Aucun quota de retraits, de variantes ou de différences n’est imposé » (`standard.md` l. 99), et la même idée dans `diriger.md` l. 172 et 201, `qualite-creative.md` l. 144. Pourtant la divergence impose :
- exactement 5 directions et 3 esquisses, dont 1 issue de `parcours.py tirage` ;
- 2 dimensions de registre minimum ;
- 1 recherche hors domaine par piste ;
- 2 ou 3 références de calibration ;
- 3 ou 4 générations par image ;
- une intensification « toujours » (`finition.md` l. 47) ;
- 2 photos pour la matière ;
- et un inventaire de 8 à 12 éléments.

Ce sont des quotas. Ils sont peut-être bons, mais le texte les nie.

### 5.3 Le système fabrique la convergence qu’il combat
- Il pousse vers la matière codée : « au niveau haut, la planéité se choisit : une matière codée (grain, trame, papier…) s’essaie contre l’aplat » (`diriger.md` l. 44). Gate C C1 renvoie même un « aplat gardé sans essai de matière » sur surface DIRECTION (`finition.md` l. 17).
- Or la liste des vagues compte « tramage », « dithering », « hachures » et « imperfection simulée posée partout (grain, rature, papier) » (`gout-et-tendances.md` l. 56). Les signaux de convergence relèvent « grain, trame ou texture repris d’un brief à l’autre » (`choisir.md` l. 244).
- Il pousse aussi vers l’objet de preuve **codé** (« de préférence codé », `premier-objet.md` l. 14 ; la donnée comme objet), et la veille relève « une donnée calculée devenue l’image principale » et « même objet central d’un run à l’autre » comme convergences *observées sur les essais du système*. Pareil pour la « précision » (filets, chiffres tabulaires, capitales espacées), qui produit « fiche de données en petit tableau à filets et libellés en capitales espacées ».
- **Conclusion :** une partie de la liste de convergences, ce sont les empreintes de DG, le résultat de ses propres préférences écrites. C’est un argument fort pour un **évaluateur externe calibré** plutôt que des préférences dans le prompt du constructeur : toute préférence écrite devient une modale.

### 5.4 Les recettes contre leur charte
- La charte dit : « Chaque recette règle un comportement ou un procédé, jamais une apparence… Si deux rendus en sortent avec la même apparence, elle impose un style » (`references/recettes.md` l. 3-5). Elle dit aussi qu’une recette n’entre ici « que si plusieurs rendus ont achoppé sur la même difficulté ».
- Pourtant :
  - `lumiere-verre` (l. 805) est du verre dépoli avec halo, soit exactement le signal « verre et transparence façon plateforme mobile » de la veille (`gout-et-tendances.md` l. 62), avec des couleurs codées en dur (#7aa7ff, #ffb46b) ;
  - `details-composants` (l. 674) impose une ombre à deux couches, des coins en superellipse et un focus bleu #1a5cff ;
  - `donnees-detail` (l. 757) impose un orange hachuré et une puce verte ;
  - les `grille-*` et `fond-perdu`, `grille-rompue`, `superposition` et `decoupe-masque` sont des **mises en page**, pas des procédés qui ont fait achopper un rendu.

  Ces recettes sont utiles comme gabarits structurels, mais elles contredisent la charte et risquent de devenir de nouvelles modales.
- L’index des références annonce 5 recettes, il y en a 23 (`references/README.md` l. 10).

### 5.5 La trace « légère en six lignes » qui ne l’est pas
- Le principe : six lignes au plus (`SKILL.md` l. 132).
- Mais la ligne « modal, trame et parti » doit contenir : les directions, leurs probabilités, les rangs de fait, la source de chaque esquisse, la défense de la modale, les marqueurs relevés, la planche, le choix, qui l’a fait et pourquoi, la branche gardée (`diriger.md` l. 232). La ligne plafond, elle, doit contenir les essais par couche.
- L’exemple (`references/examples.md` l. 43-48) montre des « lignes » de 300 à 500 caractères. La trace légère, c’est en réalité de la RUN_CARD en prose.

### 5.6 La singularité « dans le détail », contre la divergence par défaut
- D’un côté : « le genre se reconnaît au premier regard ; la singularité se joue d’abord dans l’objet, la donnée, la voix, la matière ou le détail » (`fondements.md` l. 58-67), « la convention bien exécutée est la cible » en STANDARD (`chemins.md` l. 208), et « Un vrai produit d’abord ».
- De l’autre : DIRECTION impose trois esquisses *moins probables*, une intensification « toujours », « pousser le geste jusqu’au bout ».
- La planche avec modale défendue arbitre bien la tension. Mais le classement de mode (identité ou premier contact = DIRECTION) envoie *toute landing page* dans la branche divergente coûteuse, y compris un site d’atelier vélo. C’est l’exemple canonique (`examples.md` l. 30).

### 5.7 Petites incohérences
- Repères de coin : un marqueur de vague (vague 3) que CFT-03 propose pourtant comme geste, « franchissement et ancrage » (`qualite-creative.md` l. 206). C’est assumé avec un test de retrait, mais ça envoie un signal mixte.
- « La première proposition vaut checkpoint », le « build dans le même tour » et « aucune réponse attendue avant le build » (`SKILL.md` l. 57-58, 116), contre « Montre la déclaration à la personne dès qu’elle est fixée si elle suit le run » (`diriger.md` l. 258). La planche est aussi « jointe pour réorienter » : un deuxième point de contact implicite.
- Gate C : « obligatoire en DIRECTION » en trace complète, « sans verdict » en trace légère, mais ses gestes restent dus. Trois régimes pour un même contrôle (`finition.md` l. 7, 26).

---

## 6. Ce que je garderais pour une V suivante (estimation de taille)

| Bloc | Source | Taille estimée | Boucle |
|---|---|---|---|
| Inventaire classé, phrase d’idée, test du concurrent | `qualite-creative.md` l. 104-112 | ~3 k | Goût (contrat) |
| Déclaration de direction (fusionnée) | `diriger.md` l. 243-258 | ~2,5 k | Goût (contrat) |
| Divergence : modale au second degré, modale défendue, armes égales, source par piste | `diriger.md` l. 215-228 | ~4 k | Goût (payant, à la demande) |
| Posture : vrai produit d’abord, pousser le geste, substance | `standard.md` l. 25-27 ; `qualite-creative.md` l. 48 | ~1,5 k | Goût (évaluateur) |
| Tics : habillage, marques de démo, vagues, formules, page méta, convergences structurelles et propres au système | divers (§ 2.2) | ~6 k, mieux en données | Goût (évaluateur) et justesse (détecteurs) |
| Test de trame, séquence, sections ordinaires, parties ordinaires | `choisir.md` l. 256 ; `catalogue.md` l. 236-341, 527 | ~7 k | Constructeur (court) et évaluateur |
| Table SAVOIR/STATE et Gate C | `composition.md` l. 50-70 ; `finition.md` l. 15-22 | ~7 k, servi ligne par ligne | Justesse |
| Couleur (valeur d’abord, polarité), titre, voix, écriture | CFT-05, CFT-06, TYPE | ~8 k, servi au symptôme | Justesse |
| CNT-01, EXD-01, figuratif, atmosphère, routes d’asset | divers | ~5 k | Constructeur (règles courtes) et justesse |
| Recettes | `recettes.md` | 52 k, à la demande | Justesse |
| Planches PNG | `design/principes/` | 6 images | Justesse et évaluateur |

Soit ≈ 15 k lus d’avance par le constructeur, ≈ 25 k servis au symptôme et ≈ 10 k en données pour l’évaluateur, contre 144 k aujourd’hui. Ces chiffres sont des **estimations de lecture**, pas des mesures.

---

## 7. Questions ouvertes et banc suggéré

- **Pourquoi v4 a-t-elle perdu ?** Ma lecture ne permet pas de séparer (a) « v4 a jeté l’or » de (b) « le gain vient des outils et de la boucle visuelle, pas du texte ». Banc d’ablation proposé, sur les mêmes briefs :
  1. modèle seul ;
  2. modèle + contrat de style (§ 4.2) ;
  3. modèle + boucle 1 (contrôles et fragments) ;
  4. 2 + 3 ;
  5. 4 + évaluateur séparé ;
  6. V1.8 complète.

  On mesure la qualité jugée par Junior en aveugle, les tours et les caractères lus.
- **À faire confirmer par Junior :** quelles règles du § 4.2 viennent de ses corrections, et existe-t-il des paires avant/après archivées ? Si oui, c’est le jeu de calibration de l’évaluateur.
- **Le « tirage » de `parcours.py`** (une des trois esquisses en vient, `diriger.md` l. 217) est une injection de hasard contre la modale. Son contenu est dans `scripts/`, hors de ma part. Il mérite d’être lu par la personne qui fait la moitié outils : c’est peut-être un levier sous-estimé.
- **Le savoir chiffré qui serait à vérifier** avant de le réutiliser : les deltas OKLCH ΔL donnés pour 3:1 et 4,5:1 (`qualite-creative.md` l. 289), et les repères « 27 à 56 % de surface en image » mesurés sur seulement n = 5 pages (`images-et-sources.md` l. 61).

Note : aucun fichier de `v18/` n’a été modifié.
