# Grille du plafond DG

Proposition de lecture, 1er janvier 2027 (heure de Douala). Rien n'a été écrit dans git, aucun run n'a été lancé. Les chemins du dépôt partent de `_carnet_hark/` (copie de lecture `/workspace/lecture-plafond`, commit `b768527`). La V1.8 est lue dans le zip déjà dézippé `/tmp/v18`.

**But.** Décrire en choses visibles ce qu'est une page « au niveau d'un bon studio », pour que Junior, les juges machines et DG jugent la même chose. Deux usages : (a) juger des pages à l'aveugle ; (b) juger des idées écrites avant construction (décision P3 : humain optionnel, ~30 idées tirées de faits du brief, élimination par tests vérifiables, jugement du reste sur texte).

**Statut.** Validée par Junior le 01/01/2027 (09:12, puis corrections de 09:30). Un seul essai, sur Kola, et il était contaminé : les exemples Kola et les avis de Junior doivent être retirés ou isolés avant toute épreuve réelle. Le plancher n'élimine qu'une fois les 9 défauts du harnais corrigés.

---

## 0. L'existant, avec chemins et lignes

### 0.1 CFT-00, V1.8 (`/tmp/v18/design/savoir/qualite-creative.md`)

- l.21-23 : titre « CFT-00 — qualité créative et niveau d'ambition ». La qualité attendue « ne se limite pas à l'absence de slop ou à la conformité ». Huit qualités visées : présence, point de vue, spécificité, culture visuelle transformée, composition maîtrisée, expression cohérente, désirabilité située, résolution proportionnée à l'ambition. (Le texte d'introduction en nomme huit ; le tableau en a huit aussi, mais « expression cohérente » n'y figure pas et « retenue » y figure.)
- l.25 : « Ces qualités ne constituent ni un score, ni un verdict automatique, ni une promesse universelle. Elles forment une grille de regard qui aide à choisir, comparer, retirer et polir. » Et : « Décris alors l'écart observable au lieu de le masquer derrière un adjectif. »
- l.27-36, le tableau :

| Dimension | Question de critique | Signal observable attendu |
|---|---|---|
| Présence | Le premier contact possède-t-il une force perceptuelle juste ? | Un foyer, une silhouette ou une relation retient le regard sans effet gratuit. |
| Point de vue | Sent-on une position plutôt qu'une application de composants ? | Des choix de composition, de rythme, de type, de matière ou de contenu sont assumés. |
| Culture visuelle | Les références ont-elles été comprises et transformées ? | Une relation extraite d'un autre domaine devient un choix propre au produit. |
| Spécificité | Qu'est-ce qui appartiendrait moins à un autre produit ? | Contenu, donnée, voix, interaction, structure ou matière portent le contexte réel. |
| Composition | Les masses, vides, axes, échelles et tensions sont-ils maîtrisés ? | Le regard circule avec une hiérarchie et un rythme perceptibles. |
| Désirabilité | Le rendu donne-t-il envie d'entrer, de comprendre ou de continuer ? | La valeur, la confiance ou la curiosité sont soutenues sans manipulation décorative. |
| Résolution | Les détails sont-ils au niveau de l'idée ? | États, responsive, microcopie, transitions, assets et composants tiennent la direction. |
| Retenue | Le design sait-il s'arrêter ? | Les effets, variantes et détails faibles ont été retirés lorsqu'ils n'ajoutent rien. |

- l.48 : « La retenue n'est pas le vide. » Un écran presque vide qui n'est pas un repos voulu est un signal d'enquête.
- l.39 et l.43 : **revue sur capture**, quatre questions « vérifiables sur l'image de la page entière » : où va l'œil en premier, en deuxième, en troisième ; le plus grand élément l'est-il à juste titre ; quelle section pourrait s'échanger avec une autre sans rien perdre ; qu'enlèverait un directeur artistique. « Une réponse qui ne se voit pas sur l'image ne compte pas. »
- l.55 : **Creative Quality Review** : ce qui est présent, ce qui est spécifique, ce qui est culturellement transformé, ce qui est encore générique, ce qui manque de résolution, l'intervention au gain le plus utile. « sans score esthétique ».
- l.58 : en trace légère, la grille de travail de l'agent est la revue sur capture en quatre questions ; les autres grilles s'ouvrent « en trace complète ou pour une personne ».

**Qui l'applique, quand.** L'agent lui-même, sur son propre rendu, après la première scène et après la repasse de craft (`/tmp/v18/gouvernance/pipeline.md` l.85 ; `/tmp/v18/agent/chemins.md` l.151, mode DIRECTION). La ligne du défaut dominant résume la revue (`/tmp/v18/SKILL.md` l.133). C'est donc une grille de **critique et de retouche par l'auteur**, pas une grille de duel entre pages, et pas une grille pour juger une idée avant construction. Un regard séparé existe ailleurs (`/tmp/v18/design/produit/finition.md` l.55), sur images seules.

**Juste à côté, dans la V1.8 :**
- CFT-01, inventaire du sujet et phrase d'idée (`qualite-creative.md` l.104-110) : « Sur cette page, [un élément de l'inventaire] devient [le dispositif…] » ; test du concurrent ; classement du plus évident au moins évident, l'idée gardée venant « d'un fait de deuxième rang ou au-delà ». Limite écrite : « Une idée tirée du sujet n'est ni une garantie de qualité ni une préférence mesurée ».
- Contrat du premier objet (`/tmp/v18/design/direction/premier-objet.md` l.30-39) : présence, foyer, signature, intégration, résolution, désirabilité située, vérité de scène, résilience visible, chacun avec « Suffisant quand… » et « Retour si… ». « Intégration » : l'asset « rend le mécanisme plus clair que le texte seul », retour si « décoratif ».
- CFT-06, écriture (`qualite-creative.md` l.325-327) : « Un titre fort dit une chose vraie que seul ce sujet peut dire » ; « une autre entreprise pourrait-elle imprimer la phrase telle quelle ? ».

### 0.2 Critère de réussite et grille 5 axes

- `1-vivant/critere-reussite.md` l.1-9 : critère **comparatif** (DG ≥ V1.8 et > modèle seul, à l'aveugle, au moins 2 juges dont Junior), plus correction, coût, routage, lisibilité. Il dit **contre qui** gagner, pas **ce qu'est** une page de niveau studio. Il ne décrit pas le plafond.
- `1-vivant/grille-5-axes.md` l.1-7 : grille de **contre-relecture d'une fiche, d'un outil ou d'un lot** (fidélité, cohérence, effets de bord, autonomie, plafonds de taille). **Elle ne concerne pas le plafond** d'une page.

### 0.3 Lecture des références de Junior (`2-sources/references/LISEZMOI.md`)

- l.2 : images retirées du dépôt ; la copie hors dépôt `/workspace/work/e11/references-junior/` n'existe pas sur cette machine. Je n'ai vu aucune image.
- l.7 Setter : « Une idée porte tout : le chien d'arrêt qui trouve, s'arrête, pointe = l'outil d'astreinte ; trame de points = écran de bipeur ; voix drôle ; système qui tient sur tous les supports ». Transposition : « Une idée tirée du sujet décline image, typo, voix et objets ».
- l.8 Arab Daily : « Retenue : photo forte découpée en ovale, grand vide, typo neutre petite, colonne décalée » ; « Le niveau vient de la matière et de la mise en page, sans effet ».
- l.9 Nexora : « Un geste fort (peinture, bord pixelisé, italique serif dans un titre gris sage), tout le reste calme ».
- l.10-11 Volta, Frota : le procédé montré (formes → flou → texture), mosaïque pixel floue, reproductible en CSS/SVG.
- l.16 : « le haut niveau = une idée liée au sujet + de la matière + de la retenue (un seul geste fort). Effet vitrine : maquettes à contenu court et parfait ».
- **Kopaz et Matisse** ne figurent pas dans ce LISEZMOI ni ailleurs dans le dépôt (recherche « kopaz », « matisse » sans résultat). Ils sont cités dans la conversation (« Setter, Kopaz ou la silhouette de Matisse ») sans description écrite. Je ne peux donc pas en tirer d'exemple.

### 0.4 dg-v4

- **Fiche direction, test du voisin** : `1-vivant/dg-v4/SKILL.md` l.19 : « Test du voisin sur 4 axes (charpente, palette, typo, détail) : écris la modale (ce que toute IA ferait ici) et ce que tes derniers rendus ont déjà fait. Habitude connue (12-2026) : fond crème, terracotta, serif ». C'est un test de **forme rendue** contre la modale, pas un test d'idée.
- **i3-studio#idee** (`fiches/i3-studio.md` l.6-8) : inventaire, phrase d'idée, test du concurrent. l.8 : « "Propre et moderne" n'est pas une idée ».
- **i3-studio#pousser** (l.14-16) : « Le geste qui porte l'idée […] se pousse jusqu'au bout ; la retenue porte sur le reste, pas sur lui ». « La retenue n'est pas le vide ».
- **Œil** (`outils/oeil.py`) : critique l.48-53 : « quelle idée se lit en une seconde (une phrase, ou "aucune") ? » ; « Qu'est-ce qui est propre à ce sujet, ici ? » ; « Qu'enlèverais-tu ? » ; au plus 3 défauts ; « Livrerais-tu ça ? ». Choix l.57-59 : idée de chaque écran en une phrase ; « interchangeable avec 50 autres produits ? » ; « Deux écrans portent-ils la même idée ? ». l.69 : l'élément qui porte l'idée se voit-il dès le premier écran ?
- **Duel** (`outils/duel.py` l.48-49 et l.215-216) : deux questions, « Laquelle passe le mieux pour un produit fini de son genre » et « Laquelle se distingue le plus, sans cesser d'être un produit fini ». Règle : le challenger remplace s'il est « au moins aussi fini ET plus distinctif ». C'est la règle qui a gardé l'ordinaire sur Kola (carte, C3).
- **Protocole du test 1** (`3-preuves/bancs/test1-studio-autonome/PROTOCOLE.md` l.31-35) : Junior et le juge machine choisissent la page qui sert le mieux la demande, sans grille. l.48 : « la livrerais-tu telle quelle ? » et « proximité des pages de référence de studio » sont notés sans décider. Consigne des juges machines (`run-1/kola/verdict/juges/agent-1/consigne.md`) : « Laquelle sert le mieux cette demande ? […] Une raison observable. » Aucun critère de plafond n'était donné aux juges.

### 0.5 Carte et recherche déjà faites (`_carnet_hark/1-vivant/plafond/`)

- `carte-plafond.md`, vue d'ensemble points 3, 4, 7, 10 : idées faibles non jugées sur leur force ; règle « aussi fini ET plus distinctif » ; rien ne juge si la page donne envie ; juge non éprouvé.
- `recherche-plafond.md` §3.3 : Contra, rubrique de 35 dimensions, r = 0,94 avec le classement des modèles par les designers, mais sites humains 6es sur 16 alors que les designers les choisissent dans 74 % des votes ; juges de nouveauté instables (un indice change le verdict sur plus de la moitié des paires) ; juges sensibles au style et à la complétude. §3.4 : si le juge distingue mal, la règle de sélection décide. §4 : les studios jugent le concept avant l'exécution (AIGA) ; une grande idée est « vraie pour la marque, distinctive, élastique » (Fabulous Media, praticien).

### 0.6 Ce que Junior a réellement employé (verdicts écrits)

`run-1/kola/verdict/verdict-junior.md` (aveugle) et `run-1/kola-v18/verdict/verdict-junior.md` (informé). Critères employés, dans ses mots :

| Critère employé par Junior | Extrait |
|---|---|
| Hiérarchie et rythme | « elle a une hiérarchie, du rythme » (crème) ; « claire et sobre, avec prix et livraison visibles vite » (grise) |
| Système de couleur lié au produit | « des couleurs par café » |
| Utilité de la commande | « une commande WhatsApp avec total, très utile » ; « surtout grâce à sa commande avec total » |
| Look par défaut | « Fond crème, terracotta, italique et "01, 02, 03" : c'est le look par défaut. » |
| Identité | « elle n'a aucune identité » (grise) |
| Répétition | « "Achat direct" revient plusieurs fois » ; « les trois cartes des coopératives disent la même phrase » ; « répète boutiques et contacts » ; « les trois cafés sont listés deux fois » |
| Composition, vide | « laisse un grand vide à droite sur ordinateur » |
| Rendu réel des titres | « ses titres sont abîmés […] "Foumbot" se lit "Γoumbot" » ; V1.8 : « une typographie lisible » |
| Matière réelle et juste | « aucune photo du café, de l'atelier ni de Mireille Kola » ; « une vraie photo de Bafoussam » mais « La photo montre la ville et un ciel d'orage, pas le café » ; mobile : « une bande de 112 px, presque toute en ciel » |
| Idée propre à la maison | « aucune ne tient une idée propre à cette maison » ; « C'est propre, mais sans idée forte. » |
| Désir | « le titre "Vous commandez en FCFA" ne donne envie à personne » |
| Retenue | « une retenue sans effets » |
| Honnêteté, chantier hors page | « Ces dessins peuvent aussi passer pour le vrai emballage » ; « Le chantier est resté dans la page » |
| Finition mobile et détails | barre du bas sans fond ; WhatsApp disparu de l'en-tête ; lien d'évitement qui dépasse de 2 px |
| Jugement d'ensemble | « Aucune des deux n'est encore au niveau studio » ; « la plus juste des trois et la meilleure base, mais elle n'est pas livrable » ; « plus aboutie » |

Constat : Junior juge **le plafond et le plancher ensemble**, et il juge aussi **l'usage** (commande avec total, prix visibles vite). Il nomme l'idée et la matière comme manques communs, et le look par défaut comme défaut de la gagnante.

---

## 1. Table de correspondance

Colonnes : premier jet (t90) · CFT-00 · critères de Junior · grilles externes (§1.2).

| Premier jet | CFT-00 | Junior | Grilles externes | Lecture |
|---|---|---|---|---|
| 1. Idée tirée du sujet, dite en une phrase, n'irait chez aucun voisin | Spécificité ; Culture visuelle (relation d'un autre domaine devenue choix propre) ; Point de vue | « aucune ne tient une idée propre à cette maison » ; « sans idée forte » ; « aucune identité » ; « look par défaut » | D&AD « Is the idea inspiring? » (en premier) ; TDC « Conceptual Strength » ; Awwwards Créativité 20 % (« an idea that couldn't be swapped onto any other brand », commentaire de juré) | **Doublon utile.** Manque dans le jet : la **force** de l'idée (D&AD, TDC) et le fait qu'elle **se lise** (œil : « idée en une seconde »). « Pas chez un voisin » élimine le générique, ne prouve pas la force. |
| 2. Un seul geste fort, le reste calme | Retenue ; Présence | « une retenue sans effets » | Awwwards Design : « A single strong idea carried through every section beats three competing ideas » (commentaire) | **Doublon.** Nuance V1.8 : « la retenue n'est pas le vide » (l.48) ; Junior reproche à la grise « un grand vide à droite ». |
| 3. Idée reprise à ≥ 3 endroits | absent comme tel ; Résolution dit « les détails […] tiennent la direction » | non nommé tel quel ; il relève les **répétitions** de texte | Awwwards : idée « carried through every section » ; élasticité (Fabulous Media) | **Manque côté CFT-00.** Tension : « reprise » peut devenir « répétée ». À formuler comme déclinaison, pas répétition. |
| 4. Une matière, même codée, au service de l'idée | absent comme dimension ; « polish expressif » l.19 (matière) ; premier objet « Intégration » | matière réelle et juste : photo du café, pas de la ville ; cadrage mobile | AUV-Bench « graphics and imagery », « Image–Text Fit » ; Revelo « Imagery » 5 % | **Manque côté CFT-00 et côté jet initial ?** Non : le jet l'a. Junior met la matière au centre. Junior a demandé de laisser les photos de côté (t82) : la matière codée reste dans le périmètre. |
| 5. Système serré, peu de couleurs et polices, chacune avec un rôle | Composition ; Retenue | « couleurs par café » ; « hiérarchie, du rythme » | Revelo Typographie 25 %, Couleur 25 % ; AUV-Bench cohérence de style | **Doublon partiel.** Risque : compter les couleurs récompense la sobriété ; un microtest a réfuté la sobriété comme juge (carte §1.6, « B7, dernière aux deux lots, est la plus sobre »). Le « rôle » compte plus que le nombre. |
| 6. Une voix propre | Spécificité (« voix ») ; CFT-06 | titres : « ne donne envie à personne » ; répétitions de phrases | AUV-Bench « Copy Quality » ; Awwwards Contenu 10 % | **Doublon partiel** avec 1. Peut rester un critère séparé si on le juge sur les mots visibles. |
| — (absent du jet) | **Présence** | « hiérarchie, du rythme » ; prix visibles vite | Awwwards Design 40 % | **Manque du jet.** |
| — (absent du jet) | **Désirabilité** | « ne donne envie à personne » | aucune grille externe trouvée ne mesure le désir | **Manque du jet.** C'est du goût, à assumer comme tel. |
| — (absent du jet) | **Composition** | hiérarchie, rythme, vide à droite | Revelo Composition 30 % | **Manque du jet**, en partie couvert par 2 et 5. |
| — (absent du jet) | Résolution | titres abîmés, défauts mobiles, chantier dans la page | Revelo mobile −10 % | **Plancher**, pas plafond. À garder hors grille, en porte séparée (P2 : le plancher signale, ne décide pas la direction). |
| — | — | **utilité** : commande avec total, prix visibles | Awwwards Utilisabilité 30 % ; D&AD « fit for purpose » | **Manque du jet.** Frontière plancher/plafond à trancher (question 2) ; tranché le 01/01/2027 : critère 9, noté à part. |

**Contradictions relevées.**
1. Le jet et CFT-00 ne se contredisent pas, mais CFT-00 est une grille de **retouche par l'auteur** ; le jet veut une grille de **jugement commun**, y compris avant construction.
2. « Un seul geste fort » contre « idée reprise à ≥ 3 endroits » : compatible si la reprise est une déclinaison (Setter : le chien, la trame de bipeur, la voix), contradictoire si c'est une répétition (Junior sanctionne les répétitions).
3. « Système serré, peu de couleurs » contre « couleurs par café » saluées par Junior : le nombre n'est pas le critère, le rôle l'est.
4. Pondérer (Awwwards, Revelo) donne un score ; CFT-00 refuse le score, et Contra montre qu'un rubrique pondéré peut suivre un classement sans mesurer le goût.

### 1.2 Grilles externes (recherche ciblée, lue le 1/1/2027)

| Grille | Ce qu'elle juge | Fiabilité mesurée | Lien |
|---|---|---|---|
| D&AD, Entry Kit 2026, « Judging Criteria » | Pour Advertising, Brand, Design…, questions « in order of importance » : « Is the idea inspiring? », « Is it brilliantly executed? », « Is it innovative and inspiring? », « Is it fit for purpose? ». Pour Digital Experience Design, « execution will be prioritised over idea ». | aucune publiée | https://media.dandad.org/documents/Entry_Kit_2026_ENG.pdf (p. 6-7) |
| Type Directors Club, TDC73 | Deux critères : « Conceptual Strength », « Craft Quality » | aucune publiée | https://enter.tdc.org/judging/ |
| Awwwards, système d'évaluation | Design 40 %, Utilisabilité 30 %, Créativité 20 %, Contenu 10 % ; au moins 18 jurés, les 3 notes les plus éloignées retirées | aucune publiée sur l'accord entre jurés | https://www.awwwards.com/about-evaluation/ ; définitions commentées par un juré (2026) : https://www.hontran.dev/blog/awwwards-judging-criteria |
| ADC 101st Annual Awards, guide | Pas de critères détaillés : récompenser « the world's most forward-thinking work in craft, design and innovation » ; les juges choisissent « work they would have been proud to do themselves » | aucune | https://www.adcawards.org/site/adc2022/images/userfiles/downloads/results/ADC101_Entry_Guide.pdf |
| Consensual Assessment Technique (Amabile, 1982) | Pas une liste de critères : des experts du domaine jugent la créativité de produits, chacun selon sa propre définition, et l'on prend leur accord | Revue 2021 (Journal of Creative Behavior 55(2)) : scores agrégés très stables dans le temps (ICC ≈ 0,97 à 2 semaines) ; juges pris un par un bien moins stables (à 4 semaines, 39 % seulement dépassent 0,70) ; l'expertise du juge change le classement | https://www.ovid.com/journals/tjcb/fulltext/10.1002/jocb.462~creativity-assessment-over-time-examining-the-reliability-of ; https://link.springer.com/chapter/10.1007/978-3-319-95498-1_3 |
| AUV-Bench (arXiv 2609.34854, 28/09/2026) | 8 dimensions esthétiques d'interfaces notées par 51 designers : couleur, typographie, graphisme et images, mise en page, cohérence des composants, cohérence du style, qualité du texte, accord image-texte. Aucune dimension d'idée. | accord entre designers faible à modéré : Krippendorff α de 0,328 à 0,431 ; modèles : accord modéré sur la note globale, diagnostic exact du défaut 24,7 % au mieux | https://arxiv.org/html/2609.34854 |
| Revelo, UI Quality Rubric (UI Quality Bench) | « design craft, and only design craft » : typographie 25 %, couleur 25 %, composition 30 %, interaction 15 %, imagerie 5 %, mobile −10 %. Dit ne rien juger de la valeur produit. Recommande un classement final 1-10 plutôt que le score, « more stable », et de juger en aveugle. | accord entre 3 designers seniors : Kendall W = 0,91 (README) | https://huggingface.co/datasets/revelohq/ui-quality-bench/raw/main/RUBRIC.md |
| The Crit, liste de critique de logo (praticien) | Juger l'idée, le système et les usages réels ; « A score […] can hide the reason behind a decision » | aucune | https://thecrit.co/resources/logo-critique-checklist |
| Contra, rubrique 35 dimensions (déjà dans recherche-plafond §3.3) | qualité de design par dimensions | r = 0,94 avec le classement des modèles, mais rate le goût des designers sur les sites humains | https://contralabs.com/frontierdesign/blog |

Constat d'ensemble : les prix qui jugent la création (D&AD, TDC) mettent **l'idée avant l'exécution**. Les rubriques d'interfaces générées (Revelo, AUV-Bench) jugent **le métier visuel**, pas l'idée ni le désir. Leur accord entre juges est élevé quand il s'agit de classer des modèles (Revelo W = 0,91) et faible quand des designers notent dimension par dimension (AUV-Bench α ≈ 0,37).

---

## 2. Proposition de grille fusionnée (9 critères : 8 critères plus l'usage, noté à part)

Principe : chaque critère se répond par **une observation visible**, jamais par un adjectif seul (CFT-00 l.25). On sépare ce qui se **vérifie** (oui/non, avec une preuve qu'on peut montrer) de ce qui reste du **goût**.

Les exemples de réussite viennent de la lecture écrite des références (LISEZMOI), pas des images, que je n'ai pas vues. Les exemples d'échec viennent des trois pages Kola et des verdicts de Junior.

| N° | Critère | Question visible | Réussite (référence) | Échec (Kola) | Idée écrite / page | Vérifiable ou goût |
|---|---|---|---|---|---|---|
| 1 | **Idée tirée du sujet** | Peut-on dire en une phrase ce que la page fait d'un fait propre à cette maison ? Cette phrase tiendrait-elle pour le voisin ? | Setter : le chien d'arrêt qui trouve, s'arrête et pointe = l'outil d'astreinte (LISEZMOI l.7). | DG v4 : idées « trois colonnes », « deux moitiés » (sujet.md l.36-37), puis « solution ordinaire de vitrine ». Junior : « aucune ne tient une idée propre à cette maison ». | les deux | **Vérifiable** : la phrase cite un fait du brief (lots de 12 kg, trois coopératives, visite du premier samedi) ; test du voisin. **Goût** : la force de l'idée. |
| 2 | **Idée lisible et forte** | Sans lire le texte, quelle idée se voit en une seconde ? Est-elle plus qu'une mise en page ? | Setter : l'idée « porte tout ». | V1.8 : « C'est propre, mais sans idée forte. » Œil : réponse « aucune » permise. | page surtout ; sur une idée écrite, seulement « se comprend-elle en une phrase ? » | **Goût** pour la force. **Vérifiable** en partie : nommer l'idée vue sans lire, ou « aucune ». |
| 3 | **Un geste fort, le reste calme** | Quel est l'élément qui porte l'idée ? Qu'est-ce qui lui dispute l'attention sans servir ? Le calme est-il un repos voulu ou un vide ? | Nexora : un geste fort, tout le reste calme (l.9). Arab Daily : grand vide, typo petite (l.8). | DG v4 : sobre, mais « aucune identité » et « grand vide à droite ». Page crème : plusieurs effets du look par défaut sans geste propre. | page ; sur une idée écrite : « quel geste la porterait ? » | **Vérifiable** en partie : nommer le geste ; lister ce qui lui dispute l'attention. **Goût** : la justesse du geste. |
| 4 | **Idée déclinée, pas répétée** | Où l'idée revient-elle (accueil, produits, commande…) ? Chaque retour la transforme-t-il, ou répète-t-il la même chose ? | Setter : l'idée « décline image, typo, voix et objets » ; « système qui tient sur tous les supports ». | Page crème : une couleur par café reprise des sachets aux cartes (relevé par les juges machines), mais « Achat direct » répété et trois cartes identiques. V1.8 : trois cafés listés deux fois. | les deux : sur l'idée écrite, « où pourrait-elle vivre ? » (test P3 des ≥ 3 endroits) | **Vérifiable** : compter les endroits et dire pour chacun si c'est une déclinaison ou une répétition. **Goût** : la qualité de chaque déclinaison. |
| 5 | **Matière au service de l'idée** | Quelle matière voit-on (photo, dessin, texture, trame, découpe) ? Est-elle réelle (photo) ou dessinée (dessin, texture codée) ? Les distinguer dans la réponse ; la matière dessinée reste admise. Montre-t-elle le sujet, et sert-elle l'idée ? Une matière dessinée qui peut passer pour le réel va au plancher (honnêteté). | Arab Daily : photo forte découpée en ovale. Volta : procédé montré, faisable en CSS/SVG. | V1.8 : vue de la ville et ciel d'orage, « pas le café » ; sur mobile, bande de 112 px. | page ; sur une idée écrite : « quelle matière, codée ou non, la rendrait visible ? » | **Vérifiable** : réelle ou dessinée ; la matière montre-t-elle le sujet (oui/non) ; tient-elle à 390 px. **Goût** : sa qualité. |
| 6 | **Système serré, chaque choix a un rôle** | Pour chaque couleur, police, taille marquante : quel rôle joue-t-elle ? Lesquels pourrait-on retirer ? | Setter : système cohérent sur tous les supports. Références mesurées : peu de décisions, chacune porte (Reverse_2, 25/11/2026). | Page crème : « couleurs par café » (rôle clair), mais look par défaut. DG v4 : titres abîmés au rendu. | page | **Vérifiable** : nommer le rôle de chaque choix ; repérer les marqueurs connus (crème, terracotta, « 01, 02, 03 »). **Goût** : l'accord d'ensemble. Ne pas compter les couleurs comme score. |
| 7 | **Voix propre** | Les titres et phrases pourraient-ils être signés par une autre maison ? Ont-ils un ton ? | Setter : « voix drôle ». | V1.8 : « Vous commandez en FCFA ». Page crème : « Le café de l'Ouest », italique relevée comme cliché (sujet.md l.23). | les deux | **Vérifiable** : test « une autre entreprise pourrait-elle imprimer cette phrase ? » (CFT-06 l.327). **Goût** : le ton. |
| 8 | **Présence et désir** | Au premier écran, à 1440 px, puis séparément à 390 px : qu'est-ce qui retient le regard ? Donne-t-il envie d'entrer ou de commander ? Écrire deux réponses distinctes. | Présence : CFT-00. Désir : aucune référence décrite ne le formule ; à demander à Junior. | V1.8 : titre qui « ne donne envie à personne ». Page crème : sachets colorés dès le premier écran (raison des juges machines). | page | **Goût**, presque entièrement, jugé séparément à 1440 px et à 390 px. **Vérifiable** en partie : dire où va l'œil en premier à chaque largeur (revue sur capture, l.43). |
| 9 | **Usage : accès aux informations et dispositifs utiles (noté à part)** | Le visiteur trouve-t-il vite les informations dont il a besoin (produits, prix, livraison, contacts) ? Quels dispositifs lui sont utiles (par exemple une commande avec total) ? Ce critère est noté à part des critères 1 à 8. Un dispositif d'usage peut être l'idée, sans métaphore, mais il ne compte comme idée que s'il passe le test de l'idée de la validation de Junior ; sinon, il reste seulement une qualité d'usage. | Tableau de bord qui montre d'abord ce qui attend le visiteur aujourd'hui (exemple donné par Junior). | Une information nécessaire au choix, difficile à trouver ; ou aucun dispositif qui aide le visiteur à agir. | les deux : sur une idée écrite, le dispositif prévu | **Vérifiable** : localiser les informations et les dispositifs à 1440 px et à 390 px, et dire ce qu'ils permettent de faire. |

**Hors grille, porte du plancher (avant la grille, signalée à part, ne départage pas le plafond)** : il élimine la page, quelle que soit l'idée, en cas de :

- **Fait inventé.**
- **Matière dessinée qui peut passer pour le réel** (honnêteté), par exemple des sachets dessinés pris pour le vrai emballage.
- **Texte illisible** ou déformé.
- **Page cassée.**
- **Trace de fabrication ou de chantier** laissée dans la page (« à fournir », notes internes).
- **Défauts relevés au contrôle au zoom** ci-dessous.

Les autres défauts mobiles et les problèmes d'accessibilité sont aussi relevés ici, à part.

Contrôle au zoom obligatoire, à 1440 px et à 390 px :
- **Titres** : traits fins qui disparaissent, glyphes abîmés.
- **Textes dans les dessins** : débordements.
- **Barres mobiles fixes ou flottantes** : fond, lisibilité, recouvrement, sur chacun des fonds qu'elles recouvrent.

Le plancher n'élimine que sur des défauts **vérifiés** : les 9 défauts du harnais doivent donc être corrigés d'abord. Le plancher vérifie et signale, il ne décide pas de la direction (P2). Junior relève ces défauts, mais ce sont des conditions de livraison, pas des marques de niveau studio.

**Pour une idée écrite (usage b, P3)** : seuls 1, 4, et en partie 3, 5, 7 se jugent sur texte. 2, 6 et 8 demandent un rendu. Le critère 9 se note à part, sur le dispositif prévu pour une idée écrite et sur le rendu de la page. Les tests vérifiables de P3 couvrent déjà 1 (fait du brief, pas chez un voisin), 4 (≥ 3 endroits) et la faisabilité en code. La grille ajoute, pour le jugement du reste : le geste qui porterait l'idée, la matière qui la rendrait visible, la voix.

**Sortie du jugement.** Pas de classement unique. Donner trois choix séparés, chacun avec une raison observable ; une même page peut recevoir plusieurs de ces choix :
- **La plus aboutie**.
- **La plus juste** : quelle page est la plus juste par rapport au sujet ?
- **La meilleure base** : quelle page serait la meilleure base pour continuer le travail ?

Pour chaque page, indiquer séparément le résultat du plancher (défauts vérifiés), le critère 9 (usage) et si elle atteint le niveau studio. Lire dans l'ordre idée (1, 2, 4) → direction (3, 5, 6, 7) → désir (8, à 1440 px et à 390 px). Règle stricte : sans idée propre, pas « niveau studio » ; la finition ne compense pas l'absence d'idée. Aucun de ces trois choix ne lève cette règle ni un défaut vérifié du plancher.

---

## 3. Appliquer la grille sans tomber dans les biais connus

Constats sourcés seulement ; les règles proposées en découlent et restent à discuter.

1. **Pas de score total.** CFT-00 l.25 : « ni un score, ni un verdict automatique ». Contra : un rubrique de 35 dimensions suit le classement des modèles (r = 0,94) mais classe 6es les sites humains que les designers choisissent dans 74 % des votes (recherche-plafond §3.3). The Crit (praticien) : un score « can hide the reason behind a decision ». Revelo lui-même recommande un classement final plutôt que son score pondéré. → Répondre critère par critère, par une observation ; garder les trois choix séparés et motivés de la sortie du jugement (§2), sans classement unique.
2. **Ordre de présentation.** Le protocole du test 1 fait déjà passer les juges machines dans les deux ordres (PROTOCOLE l.34) ; P3 le reprend pour les idées. → Garder les deux ordres ; un avis qui change avec l'ordre est noté instable.
3. **Le fini contre l'idée.** La règle « au moins aussi fini ET plus distinctif » (duel.py l.215-216) a gardé l'ordinaire sur Kola (carte, C3). D&AD et TDC placent l'idée avant l'exécution ; D&AD fait exception pour le design d'expérience numérique, où l'exécution passe avant. Les studios jugent le concept avant l'exécution (AIGA, recherche-plafond §4). Les juges privilégient style et complétude (« Style over Substance », recherche-plafond §3.3). → Pour les idées écrites, ne pas montrer de rendu. Pour les pages, répondre aux critères d'idée (1, 2, 4) avant de regarder la finition, et noter le plancher à part.
4. **Juges instables sur la nouveauté.** Un indice glissé dans la consigne change le verdict de nouveauté sur plus de la moitié des paires (recherche-plafond §3.3). → Ne pas demander « laquelle est la plus originale ? » ; demander des observations : quel fait du brief, quel voisin, quels endroits.
5. **Un juge seul est moins stable qu'un groupe.** CAT : scores agrégés stables (ICC ≈ 0,97), juges individuels bien moins (revue 2021). Designers entre eux : α ≈ 0,37 sur des dimensions esthétiques (AUV-Bench). → Plusieurs juges, et garder leurs réponses séparées plutôt que de les moyenner.
6. **Le juge machine n'a pas le goût des designers.** Contra, via la presse seulement : designers 75 % pour l'humain, juges IA 32 % (recherche-plafond §3.3). Sur Kola, le juge machine a été d'accord avec Junior, sur un seul cas. → Le verdict machine reste « non éprouvé » tant qu'il n'a pas été comparé à Junior sur plusieurs paires.
7. **Qui juge.** CAT : l'expertise du juge change le classement. → Dire qui a jugé (Junior, juge machine, DG) à côté de chaque réponse.

---

## 4. Questions ouvertes pour Junior (3)

1. **L'idée d'abord ?** Acceptes-tu que la grille se lise dans l'ordre idée (1, 2, 4), puis direction (3, 5, 6, 7), puis désir (8), et qu'une page sans idée propre ne puisse pas être dite « niveau studio », même très bien finie ?
2. **L'utilité dans le plafond ?** Tu as salué la commande WhatsApp avec total et les prix visibles vite. Est-ce un critère du plafond, ou une condition du plancher notée à part ? *(Tranché le 01/01/2027 : critère 9, usage, noté à part.)*
3. **Tes références manquantes.** Kopaz et Matisse ne sont pas décrits dans le dépôt. Qu'est-ce qui fait leur niveau, en une phrase chacun ? Et pour le désir, quelle référence te donne le plus envie ?

---

## 5. Limites

- Aucune image de référence vue : exemples tirés de la lecture écrite du LISEZMOI (28/12), « à relire par Junior ».
- Kopaz et Matisse : aucune description trouvée dans le dépôt.
- ADC : pas de critères détaillés publiés trouvés ; seulement une formule générale.
- Les définitions des critères Awwwards viennent d'un commentaire de juré, pas de la page officielle, qui ne donne que les poids.
- La grille a été essayée sur les trois pages Kola le 01/01/2027 (`essai-grille-kola.md`), dans un essai contaminé (voir la section finale). Elle n'a été essayée sur aucune idée écrite.
- Un seul brief jugé par Junior au test 1 (Kola), dont un avis informé.

---
## Validation de Junior (1/1/2027 09h12) — fait foi sur ce qui précède
1. Plancher avant la grille : un fait inventé, un texte illisible ou une page cassée élimine, quelle que soit l'idée (sur défauts vérifiés). Étendu par les corrections du 01/01/2027 09:30 ci-dessous : voir la porte du plancher au §2.
2. Test de l'idée : elle se dit en une phrase « ici, tel fait devient tel dispositif », se voit sans qu'on l'explique, tient au-delà du premier écran, et ne s'applique pas telle quelle à un concurrent. Un slogan ne suffit pas.
3. Une idée peut être dans l'usage (ex. un tableau de bord qui montre d'abord ce qui t'attend aujourd'hui), sans métaphore ; sinon la grille pousserait au gadget. La question ouverte 2 (utilité) est tranchée ainsi.
4. Ordre de lecture : idée → direction → désir. Règle stricte : sans idée propre, pas « niveau studio », la finition ne compense pas. Direction et désir sont notés même quand l'idée manque, pour savoir quoi réparer.

---
## Corrections après essai Kola (01/01/2027 09:30)

Corrections validées par Junior (heure de Douala, UTC+1), décision P6. Elles complètent la validation du 1/1/2027 09h12 et l'emportent sur ce qu'elles modifient.

1. **Sortie du jugement** : le classement unique est remplacé par trois choix : la plus aboutie, la plus juste, la meilleure base.
2. **Usage** : ajout du critère 9, noté à part (accès aux informations et dispositifs utiles). Un dispositif d'usage peut être l'idée, sans métaphore, s'il passe le test de l'idée.
3. **Matière** : distinction entre matière réelle et matière dessinée ; une matière dessinée qui peut passer pour le réel relève de l'honnêteté et va au plancher.
4. **Présence et désir** : jugés séparément à 1440 px et à 390 px.
5. **Plancher** : ajout des traces de fabrication ou de chantier laissées dans la page (« à fournir », notes internes), et contrôle au zoom obligatoire des titres, des textes dans les dessins et des barres mobiles fixes.

La règle stricte reste inchangée : la finition ne compense pas l'absence d'idée. Le plancher n'élimine que sur des défauts vérifiés : les 9 défauts du harnais doivent être corrigés d'abord.

**Écarté** : élargir « un geste fort » (critère 3) à la composition et au rythme, car cela diluerait le critère.

**Réserve de contamination** : l'essai sur Kola était contaminé, car la grille contenait les avis de Junior sur Kola comme exemples. Avant toute épreuve réelle, retirer ou isoler ces exemples et juger des pages jamais commentées.
