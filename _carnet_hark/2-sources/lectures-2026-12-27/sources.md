# Lecture critique du dossier `2-sources/` (DG-777)

Lu le 27/12/2026 (Hark, sous-agent). Périmètre : les 13 `.md` et les 3 `sources-junior/*.txt` de `DG-777/_carnet_hark/2-sources/`, lus en entier (≈ 227 k caractères). Les deux `.zip` ont été ignorés, comme demandé. Rien n'a été modifié dans le dépôt.

Conventions de lecture :
- « A » = le modèle seul, « B » = DG amélioré, « A6/B6 » = les rendus de l'étape 6 du banc. Les chiffres de banc sont repris des fichiers. Je ne les ai pas revérifiés dans `banc/`.
- Les sources externes (arXiv 2609.x, 2610.x, EMNLP 2026, CHI 2026…) sont citées telles que les fichiers les rapportent. **Je ne les ai pas ouvertes.** `recherche-da-polish` dit lui-même n'en avoir ouvert que deux.
- « Hypothèse des deux boucles » : (1) justesse : construire, puis porte et détecteur qui pointent les défauts, savoir servi au symptôme, coût ≤ 2× ; (2) goût : contrat de style écrit avant, puis évaluateur séparé calibré sur les corrections de Junior, en option payante.

---

## Partie 1 : fichier par fichier

### 1. `I3-studio.md` (6,2 Ko, 20/12)
**Contenu.** Ce fichier tente de faire passer le rendu de « propre » au « niveau studio », après un test de fumée (Z > X >> Y, 1 juge). Thèse : convention du genre à la première seconde, écart poussé sur 1 ou 2 dimensions tirées du sujet, retenue sur le reste. Il liste les pépites V1.8 retenues, deux manques (image d'abord en DIRECTION, vignette 390 à 25 % couleur et gris) et trois tests de réfutation.

**Idées fortes.**
- La thèse : « l'écart se pousse à fond sur une ou deux dimensions tirées du sujet […] la retenue porte sur le reste ». C'est la meilleure formulation du corpus pour un « bon studio » qui ne fait pas « IA ». Elle recoupe Anthropic (« dépense ton audace à un seul endroit », `recherche-da-polish` §6).
- Vocabulaire observable : « "propre", "premium", "moderne" ne concluent rien sans la relation visible qui les fonde ». C'est indispensable pour que n'importe quel évaluateur, humain ou modèle, ne rende pas des verdicts mous.
- Honnêteté corrective : « Correction : sur Z, "19 000 FCFA restants" n'est pas une collision […] relève de l'œil, pas de la porte. » Le fichier sépare proprement ce qui se mesure de ce qui se regarde.
- Des tests T1-T3 écrits **avant** l'adoption, avec une condition d'échec : par exemple T2 « sinon, option manuelle seulement ».
- Garde-fou de Junior : la fiche n'est ouverte en STANDARD que sur signal de l'œil séparé ou de la personne, « jamais parce que l'agent juge seul son rendu "plat" ». Le savoir est donc servi au symptôme, et ce symptôme n'est pas auto-diagnostiqué.

**Faiblesses.**
- Le constat de départ repose sur **un seul juge** et trois rendus. La thèse est solide en théorie mais non prouvée, et le fichier le dit.
- T2 accepte l'image d'abord à « coût ≤ 3× ». Ce plafond contredit D5 (STANDARD ≤ 1,5×) et l'hypothèse actuelle (≤ 2×). Il y a trois plafonds de coût différents selon les fichiers.
- Rien ne prouve que le modèle sait lire une vignette de 98 × 211 px. Le risque est noté au §4 (T3), mais aucun résultat n'est rapporté.
- La règle « une source par piste », comme d'autres repris de V1.8, est classée « pépite » sur avis, sans banc.

### 2. `I9-apprendre.md` (2,2 Ko, 20/12)
**Contenu.** La question est d'apprendre des choix de la personne. Avis de Hark : apprendre ce que la personne **corrige** et le cadre, pas imposer un goût. Le fichier propose deux portées (projet ou marque, et façon de travailler de la personne), des notes datées et modifiables, et un banc P2.

**Idées fortes.**
- « Apprendre ce que la personne CORRIGE […] pas ce qu'elle "aime" en général. » C'est la bonne cible, et elle recoupe CHI 2026 (corrections de designers = donnée la plus rentable, `recherche-da-polish` §4).
- « Le goût esthétique ne passe jamais d'un projet à l'autre sans accord. »
- « Le goût appris n'impose rien : il peut produire au plus UNE des 2 contre-versions […] → la divergence reste. » C'est un garde-fou concret contre le rétrécissement des préférences.
- Les preuves sont honnêtement en tension : DesignPref (modèles personnalisés > agrégés) contre Hidden Costs of Personalization (complaisance +61,7 %, rétrécissement +41,7 %).

**Faiblesses.**
- Le carnet de goût privé existe mais n'a jamais été ouvert. Aucune donnée réelle sur le **volume** de corrections disponibles, alors que c'est la variable qui décide si un évaluateur calibré est faisable.
- D8 (public large : la personne n'est pas toujours Junior) est cité, mais le fichier ne règle pas la question centrale : un juge calibré sur Junior sert-il un autre client ? (voir partie 2, C1).

### 3. `couverture-fiches.md` (11,1 Ko, 21-22/12)
**Contenu.** Table de propriété : chaque ancre de l'index et chaque règle gardée par le tri (lots 1-5) a un propriétaire unique (une des 12 fiches, la porte, `oeil.py`, `refs.py` ou le cœur) et une source V1.8. `couverture.py` contrôle que la table est complète. Une section liste les anciens codes redirigés, une autre la dépendance restante aux scripts V1.8.

**Idées fortes.**
- « UN propriétaire » par règle : une bonne hygiène contre les doublons.
- La redirection des anciens codes : « Un agent qui trouve un de ces codes […] lit la route actuelle, pas la prose V1.8. »
- §D pose franchement une décision d'architecture encore ouverte : « garder ces scripts comme moteur, ou les extraire ».

**Faiblesses.**
- **La couverture mesure la conservation, pas l'utilité.** Un score de 61/61 prouve que chaque règle V1.8 a trouvé une maison. Il ne prouve pas qu'elle mérite d'en avoir une. Cela va à l'encontre de la clause D0 rappelée le 23/12 (« toute règle sans banc gagnant passe en réserve »). L'outil récompense l'exhaustivité, c'est-à-dire l'inflation.
- Une même fiche accumule beaucoup de rôles hétérogènes : `i3-studio` porte l'idée, la substance, l'objet du métier, la table des 12 caractères, le vocabulaire et la singularité. Le « propriétaire unique » ne dit rien du coût de lecture.
- La dépendance à V1.8 (`--v18`) signifie que le bras B du banc embarque un moteur de 3 038 lignes (`parcours.py`) et `check_render.py`. Les bancs mesurent donc « fiches + moteur V1.8 », pas les fiches seules.

### 4. `discussion-pipeline-composition-2026-12-23.md` (12,9 Ko)
**Contenu.** C'est le fichier le plus dense et le plus important. Il contient : le bilan du pipeline (seule la porte est prouvée ; les références et les contrôles en 3 tours coûtent sans gain), le diagnostic de la composition, la lecture des textes de Junior, et une série de propositions « après gel » (détecteur de valeurs par défaut, filets, exécution, polish, assets, choix des composants, DA). S'y ajoutent l'avis sur la promesse D0 et une règle de non-régression.

**Idées fortes.**
- Le chiffre fondateur : « seule la porte (étape 5) est prouvée ; références (29-42 % du temps) et contrôles en 3 tours (40 %) coûtent sans gain de DA mesuré. A + porte : 1,4× (ét. 4), 1,75× (ét. 6) ; pipeline complet 3,2-6,5×. »
- L'aveu clé : « étape 6 : A6 (modèle seul) > B6, unanime, aveugle […] Le goût vient surtout du modèle ; DG ne peut pas en ajouter, il peut : retirer la convergence, nourrir de matière, forcer de vraies alternatives, donner un œil pour choisir […] et ne pas voler au rendu le budget passé en processus (B6 4,76×). » C'est le paragraphe le plus utile de tout le dossier.
- La non-régression : « couper le processus (lectures, tours, références), jamais le temps et le budget du rendu ; une coupe qui perd un brief est annulée ».
- Le critère d'admission d'un contrôle : « garder seulement ce qui sépare les planches » (A6/B6, main/IA), « sinon abandonné ».
- Le bilan de D0 : juste = tenu ; désirable = **non tenu** ; coût = **non tenu** ; la clause « règle à un coût permis » est « la plus forte, pas appliquée ».
- Le trou d'« amplitude » proposé dans la promesse : « désirable et singulier d'un sujet à l'autre, mieux que le modèle seul ».
- Le choix d'un composant « ne se mesure pas ; il se justifie » : une ligne « choisi X plutôt que la convention Y, parce que […] ».
- La distinction M/R (mesurable / regard) appliquée aux assets : définition ≥ 2× (naturalWidth), faux gras (font-synthesis), cibles ≥ 24 px, hauteurs et rayons distincts.

**Faiblesses.**
- **Prolifération.** Le même après-midi où le fichier constate que le processus coûte sans gain, il propose une trentaine de nouveaux contrôles et règles « après gel » : demi-pixels, vector-effect, padding asymétrique, durées multiples, icônes, filets, 45-75 signes… Le critère « doit séparer les planches » les filtre en principe, mais c'est le même mouvement d'accumulation qui a produit V1.8.
- **Le critère d'admission est déjà mis en échec par ses propres données.** Sur les filets : « A6, B6 et P6 ont chacun 8 occurrences de border-top/bottom/hr ». Un compteur de filets ne sépare donc pas A6 de B6. Le fichier note « à mesurer au rendu » au lieu de conclure.
- « Séparer A6 de B6 » est un test sur **une seule paire**. Un contrôle réglé pour séparer une paire est sur-ajusté par construction.
- Les leçons de l'étape 6 (cadre vide perdant, sachets gagnants) viennent d'**un brief** : la règle « matière d'abord » en sort très vite généralisée (D62).
- La « question à Junior » (« quels détails il lit comme slop ») est la bonne question, mais elle n'a pas de réponse dans le dossier.

### 5. `inventaire-reste-23-12.md` (7,6 Ko)
**Contenu.** Tri des 20 fichiers V1.8 restants et des 6 commandes de `parcours.py`, avec taille, statut, raison et pépites (numéro de ligne). Un seul fichier « à exploiter » (`recettes.md`). Les commandes `tirage`, `chantier`, `leviers` et `icones` passent hors run, `polices` et `mouvement` sont gardées avec garde-fou.

**Idées fortes.**
- Le risque D2 est nommé outil par outil : `tirage` « tire au sort […] un profil STYLE […] devient la source d'une esquisse, hors des références » ; `icones` « impose une famille et un trait (Lucide) » et « 60,7 Mo à chaque appel ».
- Des pépites précises : l'ordre de composition (chemins l. 133, devenu D62) ; « solution la plus simple à coder = à défendre, sinon suspecte » (pipeline l. 61) ; « "plus beau" n'est pas une observation » (l. 91) ; finir la livraison par 1-2 questions de critique précises (repondre l. 27) ; licence FFL sans sous-ensemble.
- Les recettes « restent des procédés, à appeler seulement quand les références portent déjà l'effet ».

**Faiblesses.**
- Les verdicts reposent sur le coût et le risque D2, pas sur un banc. C'est raisonnable pour couper, moins pour garder.
- `agent/chemins.md` est classé « hors run », mais sa l. 133 est devenue une règle active (`charpente#ordre`, D62). Le statut n'a pas été mis à jour.
- La pépite « 1-2 questions de critique en fin de livraison » est un excellent moyen de **recueillir les corrections de Junior** (carburant de la boucle 2), mais elle n'est reliée ni à I9 ni au registre.

### 6. `inventaire-v18.md` (20 Ko)
**Contenu.** Statut des 164 fichiers de V1.8 : 110 hors run, 45 triés, 7 outils gardés, 1 à exploiter, 1 déjà couvert. C'est surtout une table mécanique.

**Idée forte.** La décision d'architecture implicite : toute la machinerie RUN_CARD (schémas, validateurs, ~30 fixtures, clôture, intégrité, vérification) sort du run. C'est un aveu fort : ce qui faisait l'identité « gouvernance » de V1.8 n'a pas été retenu.

**Faiblesses.**
- Le raisonnement est circulaire : « trié = couvert par les fiches (couverture.py 61/61) ». Le statut renvoie à un outil qui mesure la conservation (voir n° 3).
- 7 « outils gardés » ne sont pas évalués : on ne sait pas lesquels apportent un gain mesuré. Seule la porte est prouvée, et elle dépend de `check_render.py` ; `regard.py`, `planche.py` et `principes.py` n'ont pas de verdict.

### 7. `phrases-dxx.md` (81,8 Ko, 21/12 + ajouts D62 du 24/12)
**Contenu.** Les 429 phrases des 12 fiches qui portent une décision (Dxx) au lieu d'être recopiées mot pour mot de V1.8. Une ligne par phrase : `fiche#section · décisions · phrase`. 335 portent l'étiquette D44. C'est, de fait, **le corps réel des règles de DG amélioré**.

**Idées fortes** (celles qui me paraissent les plus solides) :
- Format défaut → geste : `atelier-finition#defaut-geste` (« Empilement uniforme : recompose dans l'ordre intention, point d'entrée de l'œil, masse, rythme » ; « Ombres, bordures ou flous sans logique : tiens une seule logique ») et la phrase « un défaut appelle son geste, puis une nouvelle capture ». C'est exactement le « savoir servi au symptôme ».
- `direction#vue-non-vue` : écrire la direction « avec des mots qui se vérifient sur la capture ("calendrier visible au premier écran", pas "chaleureux") » ; « Ne la réécris jamais pour coller au résultat ». C'est déjà un contrat de style vérifié.
- `atelier-finition#lecture` : « ne renomme jamais la direction pour coller à l'image ».
- `atelier-finition#passe` : « Un relevé vide […] ne prouve pas la réussite ».
- `donnees-micro#encodage` : polarité (« une dépense ou un retard ne se remplit pas dans la couleur de marque comme une réussite »), et « Un graphique écrit sa conclusion et montre son repère ».
- `donnees-micro#donnees-exemple` (EXD-01) : un seul jeu de données, « une somme affichée se prouve par un test littéral ».
- `etats-formulaire#troncature` (D49) : une information critique ne se tronque jamais.
- `etats-formulaire#engagement` : « Refuser, annuler ou se désabonner reste aussi visible et aussi court qu'accepter » ; « jamais "Annuler" seul quand annuler coûte ».
- `brief#fort-enjeu` (D45) : « Statut réel inconnu : l'état le plus prudent […] jamais un succès confirmé ».
- `media-image#verite` : « Une note, un nombre d'avis […] ne se fabrique pas, même étiqueté ».
- `direction#armes-egales` : la modale reçoit les mêmes moyens que la plus aboutie.
- `charpente#ordre` (D62) : « Matière d'abord […] jamais de cadre vide » ; contrat de style ; prompt voisin. Ces règles sont explicitement marquées « hypothèses à éprouver au banc 7 […] retirées si le bras qui les porte perd ».

**Faiblesses.**
- **Volume.** 429 phrases normatives, soit environ 80 Ko de règles, dont l'immense majorité n'a passé aucun banc. C'est la contradiction la plus nette avec le constat du 23/12 (« beaucoup de règles sans banc »). Seules les lignes D62 portent une clause de retrait.
- **D44 sert de fourre-tout** (335 phrases sur 429) : l'étiquette ne permet plus de remonter à une raison ou à une preuve.
- **Contradictions internes** (détail en partie 2) :
  - la route « photo manquante » existe en deux versions qui coexistent (D44 : emplacement marqué ; D62 : illustration d'abord, emplacement habité) ;
  - `brief#contenu-exemple` interdit « un objet codé qui la remplace », alors que la nouvelle route privilégie le code ;
  - les seuils de contraste des grands textes diffèrent selon la fiche (« 3:1 au-delà de 24 px » ; « moins de 18 px » pour le seuil 4,5:1) ;
  - la longueur de ligne vaut 45-80 signes dans `typo`, 45-75 dans le détecteur proposé.
- **Précisions chiffrées non sourcées** : écart de L OKLCH « 0,30 à 0,33 pour 3:1 » (une approximation qui varie selon la teinte et le fond, que la fiche nuance d'ailleurs), cascade « 30 à 60 ms, 3 à 5 éléments », neutres teintés « C 0,005 à 0,02 ». Certaines sont marquées « points de départ », d'autres non.
- **Risque de « look DG ».** Plusieurs règles poussent vers des marqueurs que le corpus combat ailleurs : neutres teintés vers la teinte dominante (voisin de `fond_creme`), ombres composées en deux couches (une habitude actuelle de kit, non interrogée), filets fins dans `charpente#supports` (ARCHITECTED_FRAME) alors que « mise en page journal à filets fins » est proposé comme marqueur.

### 8. `recherche-2026.md` (7,2 Ko, 20/12)
**Contenu.** Six décisions de DG confrontées à des sources externes datées et liées (Agent Skills, Anthropic context engineering, hooks Claude Code, Harness design, consignes frontend d'OpenAI, DesignPref, CHI 2024 sur la fixation, WebDev Arena, ArtifactsBench, MLLM as UI Judge), plus trois idées manquantes.

**Idées fortes.**
- Une nuance technique décisive pour la porte : « `stop_hook_active` seul n'autorise qu'**un** retour. Pour 3 tours, il faut un **compteur par session_id**. » Le plafond natif est de 8 continuations.
- « Le goût relève d'un évaluateur séparé, pas du hook. » C'est l'appui direct des deux boucles.
- Les pièges restent dans le cœur : « l'agent ne reconnaît pas toujours le moment de lire un fichier. Chaque renvoi doit nommer son déclencheur. » C'est une condition pour que le savoir servi au symptôme fonctionne.
- Une référence transmet aussi sa composition : il faut « dire explicitement ce qu'on prend à chaque référence […] et ce qu'on lui interdit de dicter ».
- Le banc : options « égalité » et « les deux mauvais », plusieurs juges (α = 0,25), analyse par juge, coût par bras.
- « Revoir l'échafaudage à chaque nouveau modèle […] retirer un composant à la fois. »
- La formulation des critères (« museum quality ») fait converger les designs.

**Faiblesses.**
- **Biais de confirmation** : 6 décisions sur 6 sont « conforte ». Aucune source n'a été cherchée pour réfuter (par exemple des travaux où les skills ou consignes longues dégradent la sortie).
- L'idée « ablation : retirer un composant à la fois » n'a pas été appliquée par la suite. Le banc compare A, A+porte et B entier, jamais B moins un composant.
- Le portage des hooks vers Codex n'est pas vérifié (le fichier le dit).

### 9. `recherche-da-polish-2026-12-23.md` (4,2 Ko)
**Contenu.** Recherche en ligne sur DA, créativité et polish : Design Creativity Bench, Google Labs (exploration créative), WebWeaver (contrat de style), CHI 2026 (retours de designers), AUV-Bench, frontend-design d'Anthropic, homogénéisation, polish de praticiens. Suivent les conséquences pour DG (A à G) et un « constat gênant ».

**Idées fortes.**
- « Le trou n'est pas la conformité, c'est l'amplitude » (originalité 0,592 contre 0,764 ; amplitude entre domaines 0,581 contre 0,902).
- WebWeaver : contrat de style explicite, propagé et vérifié, esthétique ≈ 45 % → 90 %. C'est l'appui principal du « contrat de style écrit avant ».
- AUV-Bench : diagnostic exact ≤ 24,7 %. **Un modèle localise mal ses défauts.** C'est l'argument le plus fort pour que la boucle 1 repose sur la mesure, pas sur l'auto-critique.
- Google Labs : « l'image locale pèse fort sur l'attrait » (+1,32 victoire par défaite), ce qui recoupe la leçon A6.
- Le constat gênant, qui est la phrase la plus importante du dossier pour l'architecture : « une grande part du cœur DG recouvre le SKILL.md public d'Anthropic ; ce que DG ajoute doit se prouver par rapport à lui (bras témoin "frontend-design seul") ».

**Faiblesses.**
- Seules **2 sources ont été ouvertes**. Les chiffres de WebWeaver, Design Creativity Bench, CHI 2026 et AUV-Bench viennent de résumés. WebWeaver est un seul banc, sur un seul modèle (Gemini 2.5), avec une métrique d'esthétique dont on ignore la définition. La boucle 2 ne doit pas reposer sur cette seule source.
- La conséquence C (tirage externe pondéré) contredit la mise hors run de `tirage` dans `inventaire-reste` (voir partie 2).

### 10. `reserve-composition-finition.md` (9,4 Ko, 24-25/12)
**Contenu.** Réserve non routée : composition, finition, assets, capacité esthétique, techniques, et des hypothèses « tableaux de bord » tirées de 4 écrans de Junior. Chaque entrée a un statut (machine, regard, intention, réserve) et une source. Une section liste les écartés.

**Idées fortes.**
- La discipline de quarantaine : « Une entrée n'en sort que par un banc gagnant et une décision Dxx. » C'est l'application de la clause D0 qui manquait partout ailleurs.
- Le marquage « non sourcé » des apports oraux de Junior.
- La séparation machine / regard / intention : c'est exactement la ligne de partage entre les deux boucles.
- Les anti-exemples de tableaux de bord : barre à 0 % plus haute qu'à 6 %, total différent de la somme, hausse annoncée que le graphique contredit. Ce sont des défauts de **justesse** (boucle 1), et la plupart se mesurent.
- La liste des écartés « pour ne pas y revenir » (ratios, Z/F, taxonomie lourde, recettes qui prescrivent un aspect).

**Faiblesses.**
- La section « machine (non automatisé) » mélange des règles de justesse (contraste, longueur de ligne) et des préférences de style (ombres en deux couches, durées) sous le même statut.
- Les images des 4 écrans « non conservées » : ces hypothèses ne sont plus vérifiables.
- La réserve grossit (≈ 60 entrées). Sans échéance ni critère d'abandon, elle deviendra la prochaine V1.8.

### 11. `revue-convergence-2026-12.md` (6,6 Ko, 22/12)
**Contenu.** Revue de la liste des marqueurs de convergence (échéance « avant 2027-01 »), confrontée à frontend-design d'Anthropic, Clunky AI (303 sites) et à des extraits non ouverts. Propositions : garder, fusionner, promouvoir, ajouter des candidats, et décider où vit la liste.

**Idées fortes.**
- « Un marqueur sert à nommer la modale, jamais à interdire. »
- Clunky AI : le surtitre en capitales apparaît sur 42 % des pages IA comme des autres, et « aucune des 5 habitudes n'est un signe fiable ». C'est la preuve que la détection de « style IA » par marqueurs ne marche pas comme verdict.
- Des fusions qui clarifient (police par défaut seule ; kit de cartes ; accent terre) et une liste datée avec échéance (2027-04).
- Une habitude propre aux runs DG est relevée : crème, terracotta, serif, prénoms Léa et Malik.

**Faiblesses.**
- Plusieurs appuis viennent d'« extraits non ouverts » (Lookjar, melon studio…) : le fichier le dit mais s'en sert quand même pour proposer.
- Tension non résolue : si les marqueurs ne sont pas des signes fiables, ajouter 3 relevés à `refs.py` et un « détecteur de valeurs par défaut » revient à glisser vers la détection.

### 12. `sources-junior/` (3 textes, 23/12)
**Contenu.** Trois réponses de chatbot (on voit « Exporter vers Sheets » et la question de relance finale) que Junior a collées : composition en 3 piliers, 4 lois universelles, polish en 4 leviers.

**Idées fortes** (après tri, déjà fait par Hark le 23/12) :
- Masses d'abord : « Si vous plissez les yeux (ou floutez fortement votre écran), la scène doit rester lisible uniquement grâce à ses grandes masses. » Ce principe est déjà dans `oeil.py` (vignette, gris).
- Foyer unique ; espace devant le regard ; source de lumière unique ; flux intention → masses → guidage → ambiance.
- Pour l'image seulement : hiérarchie des bords, ombre de contact, lumière réfléchie.

**Faiblesses.**
- Ce sont des textes génériques, non sourcés, écrits pour l'image (photo, cinéma, 3D) et non pour l'interface. Ratios 70/30, 60-30-10, tiers, φ, Z/F : aucun appui. L'écart est justifié.
- Transposé à l'UI, le texte « polish » recommande 4 marqueurs actifs de convergence : grain, halo, blancs teintés vers pêche, ombres très diffuses. La lecture de Hark est juste : **appliquer ces conseils fabriquerait précisément le look IA de 2026**.
- Leur valeur réelle est ailleurs : ils montrent ce que **Junior** juge important (composition, finition), donc où il attend la boucle 2.

### 13. `tri-v18.md` (35,6 Ko, 20-21/12)
**Contenu.** Le tri section par section de V1.8 en 5 lots : savoir, direction, savoir restant, BIBLIOTHEQUE et produit. Pour chaque section : décision proposée, nuance de Hark, statut, arbitrage de Junior (D37, D38, D39, D41, D43).

**Idées fortes.**
- Le retrait des rangs et pourcentages : « le rang déclaré se trompe ».
- « À armes égales » : « sans elle, la planche DIRECTION se gagne contre une modale bâclée ».
- HON-03 « Atteindre avant de déclarer » : un plafond se déclare après un essai par couche.
- La table des 12 caractères en leviers chiffrés, avec « piège réflexe » : « Retenue → neutre interchangeable "propre et moderne" » décrit Z. C'est un défaut → geste interne, utile pour transformer un mot de goût en réglage.
- SECTIONS : pour chaque section ordinaire, ce que la personne cherche, la forme réflexe, les leviers, le test.
- La découverte d'une erreur d'index (« formulaire » → CONTRACTS au lieu de SAVOIR/CONTEXT) : un bon exemple de lecture réelle contre lecture supposée.
- Le conflit atelier contre D3/D5 est détecté et tranché : atelier complet en DIRECTION seulement.
- Les tests de non-généricité et de silhouette rattachés aux étapes d'`oeil.py` au lieu d'une liste parallèle.

**Faiblesses.**
- Les décisions sont prises « au sens » (« pépite ») et non par un banc. Trois lots ont été tranchés en environ 50 minutes le 20/12 (22h51, 23h27, 23h43), « tout validé ». C'est rapide pour environ 280 Ko de prose.
- Le tri garde beaucoup, en lignes et micro-fiches « à la demande ». Le dispositif « à la demande » suppose que l'agent ouvre la bonne fiche au bon moment, ce que `recherche-2026` (#1) met en doute.
- Le tri a bien coupé la gouvernance, mais il a ré-écrit environ 80 Ko de savoir (voir `phrases-dxx`) : le volume a été déplacé, pas réduit.

### 14. `vercel-command-2026-12-23.md` (6,2 Ko)
**Contenu.** Classement des points de vercel-labs/web-interface-guidelines (`command.md`) : couvert, mesurable, réserve, écarté. Bilan : presque tout est déjà couvert par `check_render.py`, `porte.py` et `etats-formulaire`.

**Idées fortes.**
- La méthode est saine : vérifier la couverture par recherche dans le code avant d'ajouter quoi que ce soit.
- Les écarts justifiés par la langue (Title Case, « & ») et par le format des livrables (React, hydratation).
- Le constat utile pour l'architecture : la justesse « hygiène web » est déjà largement mécanisée. Le reste à faire relève du goût et de la composition, pas de l'accessibilité.

**Faiblesses.**
- « Écarté : aucun défaut observé dans nos bancs » : sur 6 à 7 étapes et peu de briefs, l'absence d'observation ne vaut pas absence de défaut.
- La licence de la source n'est pas vérifiée (le point est noté dans `recherche-da-polish` G).

---

## Partie 2 : synthèse transversale

### A. Les 10 idées les plus utiles pour la meilleure version de DG

1. **La mesure est le seul gain prouvé ; tout le reste doit gagner un banc.** La porte est le seul composant qui a gagné ; références et contrôles en 3 tours coûtent 29-42 % et 40 % sans gain (discussion-pipeline). Clause D0 : une règle sans banc gagnant passe en réserve. C'est le principe d'architecture n° 1.
2. **Couper le processus, jamais le budget du rendu.** B6 a coûté 4,76× et perdu contre A6 (discussion-pipeline, non-régression). Toute règle a un coût d'opportunité : du temps de rendu volé.
3. **Le modèle diagnostique mal, la machine pointe.** AUV-Bench ≤ 24,7 % (recherche-da-polish §5) et « un agent qui juge son propre travail le surévalue » (recherche-2026 #2). Le symptôme doit venir de la porte ou du détecteur, et le savoir est servi sur ce symptôme, jamais sur l'auto-jugement (I3 §3).
4. **Le savoir en format défaut → geste.** On le trouve dans la table C1-C6, la table des 12 caractères (tri lot 4-5) et `atelier-finition#defaut-geste` (phrases-dxx). Chaque entrée nomme le défaut observable, le geste et la recapture. C'est le bon format pour « servi au symptôme », et il permet de couper le reste de la prose.
5. **Le contrat de style écrit avant, vérifié sur capture.** Cela correspond à `direction#vue-non-vue` (D33/D36), à `charpente#ordre` (D62) et à WebWeaver. Il faut des mots vérifiables (« calendrier visible au premier écran ») et ne jamais réécrire le contrat pour coller au rendu.
6. **Matière d'abord.** Ordre des routes : vrai du client > construit en code > illustration honnête marquée > … > emplacement habité, jamais un cadre vide. C'est la leçon A6/B6, recoupée par Google Labs (l'image pèse sur l'attrait).
7. **Nommer la modale, armes égales, prompt voisin.** Le contrôle anti-convergence peu coûteux se place en amont : « fais tourner un prompt voisin ; si tu arrives au même endroit, révise ». Les marqueurs nomment la modale, ils n'interdisent pas (Clunky AI : aucun n'est un signe fiable).
8. **Le juge-modèle pour choisir, pas pour diagnostiquer.** ArtifactsBench : 94,4 % de cohérence de classement, contre ≤ 24,7 % de diagnostic exact (AUV-Bench). L'évaluateur de la boucle 2 doit donc **classer des alternatives réelles**, pas lister des défauts.
9. **Apprendre des corrections, à portée projet, sans imposer.** Au plus une contre-version « selon vos choix passés » (I9). C'est le seul garde-fou du corpus contre la complaisance et le rétrécissement (Hidden Costs of Personalization).
10. **Mesurer l'amplitude entre briefs.** C'est le vrai trou des modèles (0,581 contre 0,902 humain) et le risque propre de DG (habitude crème, terracotta, serif, Léa et Malik). Une planche croisée et une distance palette, typo et charpente entre livrables donneraient un indicateur que ni la porte ni le juge ne fournissent.

En complément, deux détails d'implémentation sont à ne pas perdre :
- le compteur de tours par `session_id` pour la porte (recherche-2026 #2) ;
- les contrôles de justesse de données (EXD-01, polarité, somme = total, anti-exemples de tableaux de bord), qui coûtent peu, sont mesurables et touchent des défauts réels des briefs d'app.

### B. Contradictions entre fichiers (et dans un même fichier)

| # | Contradiction | Où |
|---|---|---|
| C1 | **Plafonds de coût incohérents** : D5 STANDARD ≤ 1,5× ; A + porte mesuré à 1,75× à l'étape 6 et jugé acceptable ; l'hypothèse dit ≤ 2× ; I3 T2 accepte ≤ 3× pour l'image d'abord. Passer de 1,5× à 2× est une décision qui n'est écrite nulle part. | discussion-pipeline ; I3 §4 ; D5 cité dans tri lot 5 |
| C2 | **Photo manquante** : D44 dit « emplacement marqué, conçu à la taille » ; D62 dit « illustration d'abord […] jamais un cadre vide ». Les deux lignes coexistent dans `media-image#routes`. `brief#contenu-exemple` dit « jamais un objet codé qui la remplace », alors que la nouvelle route met le code en 2e position. | phrases-dxx (media-image#routes ×3, brief#contenu-exemple) ; discussion-pipeline (assets) |
| C3 | **Tirage** : la commande `tirage` est mise hors run pour risque D2 direct, et la position de Hark était « variété jamais du hasard ». Pourtant `recherche-da-polish` C propose un « tirage externe pondéré », et la correction de 17h05 dit qu'aucune décision ne l'écarte. | inventaire-reste §2 ; discussion-pipeline 16h35 ; recherche-da-polish C ; réserve §4 |
| C4 | **Filets** : `charpente#supports` (ARCHITECTED_FRAME : « bordures, axes, filets ») et `i3-studio#caractere` (« filets fins ») poussent les filets. La revue convergence propose de promouvoir « mise en page journal : filets fins » en marqueur, et la discussion veut un détecteur de filets. De plus, A6, B6 et P6 ont tous 8 filets : le détecteur ne sépare rien. | discussion-pipeline 16h38 ; revue-convergence ; phrases-dxx |
| C5 | **Noir et blanc purs, neutres teintés** : le texte « polish » dit d'éviter #000 et #FFF ; `techniques#optique` (D50) et `donnees-micro#valeur` disent qu'ils restent permis ; le quasi-noir #0B0B0B est un marqueur de gabarit (revue). Les neutres teintés vers la teinte dominante (C 0,005-0,02) ressemblent à `fond_creme`. Le corpus combat et produit le même look. | polish-4-leviers ; phrases-dxx ; revue-convergence |
| C6 | **Seuils de contraste** : « 3:1 au-delà de 24 px » (atelier-finition#passe), « 3:1 pour un texte de 24 px et plus » (media-image), « 4,5:1 comme tout texte de moins de 18 px » (typo#lecture-echelle). Selon WCAG, est « grand » un texte de 18 pt ≈ 24 px, ou de 14 pt gras. La ligne « 18 px » est fausse ou ambiguë. | phrases-dxx |
| C7 | **Longueur de ligne** : 45-80 signes (typo) contre 45-75 (détecteur proposé, réserve). | phrases-dxx ; discussion-pipeline ; réserve |
| C8 | **Budget de titre** : « 2 lignes au plus à 390 px, 3 lignes au plus » (tri lot 1) contre « deux lignes au plus sur téléphone » (typo#titre). | tri-v18 ; phrases-dxx |
| C9 | **Marqueurs : nommer contre détecter** : « jamais à interdire » et « aucun n'est un signe fiable », alors que `refs.py` gagne des relevés et qu'un « détecteur de valeurs par défaut » est proposé. Un détecteur finit toujours par être lu comme un verdict. | revue-convergence ; discussion-pipeline |
| C10 | **Couverture contre clause D0** : `couverture.py` vise 100 % de règles V1.8 relogées, alors que D0 et la réserve exigent qu'une règle sans banc n'entre pas. | couverture-fiches ; discussion-pipeline ; réserve |
| C11 | **Statut de chemins.md** : « hors run », mais sa l. 133 est une règle active (D62). | inventaire-v18, inventaire-reste ; phrases-dxx (charpente#ordre) |
| C12 | **3 directions écrites en STANDARD (D36)** : maintenues dans les fiches, alors que la discussion se demande si c'est du « Design Theater » et que le coût STANDARD est déjà dépassé. | phrases-dxx (direction#diverger) ; discussion-pipeline (piste 4) |
| C13 | **Personnalisation contre public large** : I9 et la boucle 2 calibrent sur Junior, D8 dit que la personne n'est pas toujours Junior, et DesignPref (α = 0,25) montre que deux experts divergent. Un juge calibré sur Junior est, par construction, un mauvais juge pour un autre client. | I9 ; recherche-2026 #4 |

### C. Ce qui soutient ou contredit l'hypothèse des deux boucles

**Boucle 1 (justesse) : fortement soutenue, avec trois corrections.**

Ce qui la soutient :
- Seule la porte a gagné. A + porte coûte 1,4-1,75×, ce qui entre dans le plafond de 2× (discussion-pipeline).
- `vercel-command` montre que l'hygiène web est déjà largement mécanisée.
- AUV-Bench et Harness design justifient une détection hors du modèle.
- Le format défaut → geste existe déjà (C1-C6, caractères, defaut-geste), et le chargement au déclencheur est conforme aux bonnes pratiques Agent Skills (recherche-2026 #1).
- Les contrôles de données et d'états (EXD-01, troncature, engagement, statut prudent) sont mesurables et touchent les briefs réels.

Ses limites :
- **Le savoir au symptôme n'a jamais été mesuré.** On sait que la porte détecte. On ne sait pas si servir la fiche corrige mieux que laisser le modèle corriger seul à partir du message de la porte. C'est testable (porte seule contre porte + fiche) et ce banc manque.
- **Le détecteur glisse vers le goût.** Filets, valeurs de kit, ombres, durées, une seule famille d'icônes : ce ne sont pas des défauts de justesse mais des préférences. Les mettre dans la boucle 1 recrée un « look DG » mécanique. Il faut une frontière nette : la boucle 1 ne contient que ce qui est **faux** (illisible, tronqué, incohérent, inaccessible, mensonger), jamais ce qui est **banal**.
- **Le critère d'admission est trop faible** : séparer une seule paire A6/B6. Il faut au moins plusieurs briefs et des paires main/IA. Le cas des filets montre qu'une partie des contrôles proposés échouerait déjà.

**Boucle 2 (goût) : soutenue sur le principe, fragile sur sa forme actuelle.**

Ce qui la soutient :
- Évaluateur séparé « bien plus facile à régler » (Harness design).
- Contrat de style à 45 → 90 % (WebWeaver, non ouvert).
- Corrections de designers = donnée la plus rentable (CHI 2026).
- Modèles personnalisés > agrégés (DesignPref).
- Un juge-modèle classe bien (ArtifactsBench 94,4 %).
- Junior tient déjà un carnet de goût.

Ce qui la contredit ou la limite :
1. **A6 > B6** : dans le seul banc de DA, ajouter du processus de goût a **fait perdre**. Une boucle payante doit d'abord battre A et A + porte en aveugle, sur plusieurs briefs.
2. **Le contrat de style est mal rangé.** L'écrire est un acte de goût, mais **vérifier la dérive** (palette, police, objet central présents ou non) est mécanique et peu coûteux : sa place est dans la boucle 1. Sinon la boucle 1 laisse passer une dérive que la machine pourrait voir.
3. **« Calibré sur les corrections de Junior »** heurte D8, I9 (pas de transfert d'un projet à l'autre sans accord) et les coûts de la personnalisation (complaisance +61,7 %, rétrécissement +41,7 %). Mieux vaut un évaluateur à **critères explicites** (le vocabulaire observable, la thèse I3) qui **classe** 2-3 alternatives réelles, les corrections de Junior servant à régler ces critères et à valider le juge, pas à imiter son goût. Le goût d'un client se prend au brief et à la portée du projet.
4. **Les critères de l'évaluateur font converger** (« museum quality », Harness design). Un évaluateur unique, même bien calibré, homogénéise. La boucle 2 doit être surveillée par la mesure d'amplitude (idée 10), sinon elle aggrave le trou prouvé.
5. **La divergence n'a pas de boucle.** L'hypothèse ne dit pas qui produit les alternatives que l'évaluateur choisit. Or le trou documenté est l'amplitude, et les remèdes documentés (modale nommée, prompt voisin, options pondérées en conventionnalité, armes égales) sont en amont. Une boucle 2 « contrat → évaluer » sans étape « diverger » juge entre des variations d'une même idée.

### D. Ce qui manque

- **Un bras témoin « frontend-design seul »** (le constat gênant n'est pas suivi d'effet) et un **banc d'ablation** : retirer un composant à la fois, comme le recommande recherche-2026.
- **De la puissance statistique** : tous les verdicts de DA viennent de 1 à 3 briefs et de 1 à quelques juges. Il n'y a pas d'analyse par juge, pas d'options « égalité » et « les deux mauvais » rapportées, pas d'intervalles.
- **Le banc « savoir au symptôme »** : porte seule contre porte + fiche servie, à coût égal.
- **Une table symptôme → fiche** : quelle alerte de la porte ou du détecteur déclenche quelle section. Elle n'existe nulle part. Sans elle, « servi au symptôme » reste un vœu (recherche-2026 #1 : l'agent ne sait pas quand lire).
- **Le volume et le format des corrections de Junior** : combien en existe-t-il, sous quelle forme (paires ? commentaires ? retouches ?), et combien en faut-il pour un juge utile ? Aucun chiffre. C'est la condition de faisabilité de la boucle 2.
- **La mesure d'amplitude** : proposée deux fois, jamais construite.
- **Le coût en tokens par composant** : on a des parts de temps (29-42 %, 40 %) mais pas de décomposition systématique, alors que le plafond est exprimé en multiple de coût.
- **Une procédure de changement de modèle** : les marqueurs vieillissent et l'échafaudage doit être revu à chaque modèle, mais aucun protocole n'existe.
- **Une décision écrite sur le moteur V1.8** (garder ou extraire `parcours.py` et `check_render.py`) : tant qu'elle manque, les bancs mesurent un hybride.
- **Une réponse de Junior à « quels détails lis-tu comme slop ? »** et à « polish = absence de défauts ou aussi le plus ? ». Ces deux réponses définiraient la cible de la boucle 2 mieux que n'importe quelle source externe.

### E. Avis franc

Le dossier est d'une honnêteté rare : il consigne ses propres échecs (A6 > B6, D0 non tenu sur la désirabilité et le coût, recouvrement avec frontend-design). Il contient aussi les bons garde-fous : réserve non routée, clause de retrait D62, critère « sépare les planches », non-régression. Mais il ne les applique pas à lui-même. Le même 23/12 constate « beaucoup de règles sans banc » et propose une trentaine de nouveaux contrôles. Les fiches portent 429 phrases normatives dont seules les lignes D62 ont une condition de retrait. `couverture.py` récompense la conservation. Le vrai risque pour DG n'est pas un manque d'idées, c'est la récidive de V1.8 sous une forme plus propre.

L'hypothèse des deux boucles est la meilleure lecture des preuves, à condition de la resserrer :
- **Boucle 1** : seulement ce qui est faux, mesuré par la machine, y compris la dérive par rapport au contrat de style. Le savoir n'est servi que sur alerte, au format défaut → geste. Plafond de 2× écrit comme décision (il remplace 1,5×).
- **Boucle 2** : diverger d'abord (modale nommée, prompt voisin, armes égales), puis un évaluateur qui **classe** des alternatives réelles avec des critères observables. Les corrections de Junior règlent et valident ce juge à portée projet ; elles ne deviennent pas le goût par défaut de tous les clients. La boucle reste payante et facultative tant qu'elle n'a pas battu A + porte en aveugle sur plusieurs briefs, et elle est surveillée par une mesure d'amplitude.
- **Point de départ** : A + porte comme base, puis chaque ajout entre par banc d'ablation, contre un bras « frontend-design seul ». Ce qui ne gagne pas reste en réserve, y compris la plupart des 429 phrases.
