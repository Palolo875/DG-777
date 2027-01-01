# Protections de l'idée dans DG : proposition sur papier (étape 3, leviers L12, L13, L15, et les 9 défauts du harnais)

Rédigé le 1er janvier 2027 (heure de Douala). **Rien n'a été appliqué** : aucun fichier de DG ni du harnais n'a été modifié, aucun dépôt git n'a été touché, aucun agent cloud ni run payant n'a été lancé. Les seuls fichiers créés sont ce document et un dossier d'essais locaux à 0 jeton, `_carnet_hark/1-vivant/plafond/protections-essais/` (copie des outils, rejeu de `portee.py` et de `fidelite.py`, rendus de contrôle de la police).

**Chemins.** Ceux du dépôt partent de `_carnet_hark/` (copie de lecture `/workspace/lecture-plafond`, commit `b768527`). « Kola/B » désigne `3-preuves/bancs/test1-studio-autonome/run-1/kola/B/`. Les esquisses, les versions intermédiaires et les captures du run ne sont pas dans le dépôt, mais elles existent encore sur la machine, dans `/workspace/test1/kola/B/` : je les ai lues et regardées. Chaque citation a été vérifiée à la ligne indiquée.

---

## 0. En bref

1. **L12 (règle de choix).** La règle « au moins aussi fini ET plus distinctif » (`duel.py` l.215-216) a bien gardé l'ordinaire sur Kola. Mais changer seulement cette règle ne suffit pas : les trois esquisses de Kola n'avaient aucune idée forte à protéger. Les trois idées écrites sont des dispositions du premier écran (`esquisses/carte.md` l.4, 9, 14), et les esquisses B et C sont des aplats presque vides (captures `/workspace/test1/kola/B/rendus/phase1/`). Avec P3, l'idée se choisit sur texte, avant tout rendu. La protection recommandée est donc de **déplacer le choix de l'idée vers le texte**, puis de ne rendre que l'idée choisie et l'ordinaire, à armes égales, pour vérifier que l'idée tient à l'écran.
2. **L13 (demandes de l'œil et portée).** La demande de dessin de l'œil a été rangée en « changement de goût » et renvoyée à un tour 2 qui n'a jamais été ouvert. La réparation du tour 1 a été annulée par `portee.py`, mais **pas seulement à cause des jetons `:root`** : sur 11 changements bloquants, 2 sont des jetons `:root`, 8 sont des règles `article` qui redéfinissent des styles pour ne plus dépendre d'un sélecteur retiré, et 1 est la réparation de l'alerte WhatsApp, faite dans l'en-tête, hors des zones déclarées. De plus, cette réparation **supprimait toute la section « Torréfaction à Bafoussam »**, donc l'histoire de la fondatrice. La version annulée est conservée hors dépôt.
3. **L15 (garder l'idée jusqu'à la livraison).** `fidelite.py` compare la charpente en gris du premier écran et l'aire des images. Rejoué sur quatre versions de Kola, il répond « fidèle » partout, y compris pour la version annulée qui avait perdu une section entière. Il ne peut pas voir la perte d'une idée. Sur Kola, il n'y avait d'ailleurs pas d'idée forte à perdre.
4. **Les 9 défauts du harnais.** Les causes sont localisées dans le code (tableau §5). Le défaut n°6 (police) est confirmé sur la capture du verdict : la police « Noto Serif Display » en graisse 700 perd ses traits fins. Un rendu local montre que la même police en graisse 400, ou « Noto Serif » en 700, reste lisible.
5. **Coût.** Kola a coûté 3,14 fois le modèle seul, donc au-dessus de la garde de 3 fois. Les protections doivent donc être à coût nul ou presque : elles remplacent des étapes au lieu d'en ajouter.

---

## 1. L12. Choisir sans sacrifier l'idée au fini

### 1.1 État actuel

**La règle.** `1-vivant/dg-v4/outils/duel.py` :
- l.48-49 : les deux questions posées aux juges du choix : « Laquelle passe le mieux pour un produit fini de son genre, pour cette demande ? » et « Laquelle se distingue le plus, sans cesser d'être un produit fini ? » ;
- l.215-216 : « D82 : la nouvelle (le challenger) remplace si au moins aussi finie ET plus distinctive pour les deux agents. » ;
- l.27 : « B ou C remplace A s'il paraît au moins aussi fini ET plus distinctif pour les deux agents ».

Cette règle vient de D82 (`1-vivant/decisions.md` l.150) : « B ou C remplace A s'il paraît au moins aussi fini ET plus distinctif, deux par deux contre A, dans les deux ordres, sinon A reste ». **La changer contredit D82** ; il faudra une décision nouvelle de Junior qui l'amende.

**Ce que le chemin demande par ailleurs.**
- Constitution v1.13, Studio 3 (`1-vivant/propositions/constitution-v1.13.md` l.39) : « trois premiers écrans (390 et 1440) à armes égales ».
- `fiches/direction.md` l.26 : « Chaque esquisse, la modale comprise, reçoit ce que reçoit la plus aboutie […] Une esquisse qui perd faute d'avoir été poussée n'a pas été éprouvée ».
- Constitution, règle 2 (l.20 de `Kola/B/constitution.md`) : « La solution ordinaire reste permise, si tu le dis. »

**Ce qui s'est passé sur Kola.**
- Les trois idées sont des dispositions : `Kola/B/esquisses/carte.md` l.4 « le café torréfié à Bafoussam devient une vitrine », l.9 « les trois coopératives […] deviennent trois colonnes », l.14 « les deux boutiques […] deviennent les deux moitiés du premier écran ». Les trois portent « MATIÈRE : aucune » (l.5, 10, 15).
- Les juges ont répondu, quatre fois sur quatre, fini = ancienne et distinctif = nouvelle pour B contre A et pour C contre A (`Kola/B/esquisses/choix-juge.json` l.8-25). Résultat : « aucun ne bat A dans les deux ordres : A reste » (l.5).
- Leurs raisons montrent les deux côtés. `duels-choix/B-contre-A/agent-2/reponse.json` l.1 : « Chez R, trois aplats vides (Dschang, Foumbot, Bangangté) occupent le centre du premier écran et les cafés ne forment qu'une bande basse », et plus loin « T reste sur fond crème, titre serif et cartes blanches, un schéma interchangeable. » `duels-choix/B-contre-A/agent-1/reponse.json` l.1 : « à 1440 le prix du Robusta du Noun colle au bord droit […] à 390 les notes de dégustation se cassent avant le grammage ». `duels-choix/C-contre-A/agent-1/reponse.json` l.1 : « les panneaux Bonapriso et Tamdja gardent presque toute leur surface vide ».
- L'œil du choix a jugé X (A) « interchangeable : oui » et a quand même choisi X, pour la lisibilité des cartes (`Kola/B/oeil/choix/libre/libre.json` l.1). Cet avis n'entre pas dans la décision : `sans-personne.py` l.129-137 ne lit que `trancher-choix`.
- Le journal dit : « Planche et amplitude : écrans distincts, aucune paire TROP PROCHES. Aucune reprise pour page plate. » (`Kola/B/journal.md` l.11).

**Ce que montrent les captures des esquisses** (`/workspace/test1/kola/B/rendus/phase1/`, regardées pour ce document) : B est fait de trois grands aplats bruns et verts, avec seulement le nom de la coopérative en bas de chacun. C laisse vides la moitié basse de ses deux panneaux et tout le bas de l'écran. A est complet et lisible. Les bras n'étaient donc pas égaux, et le contrôle de « page plate » ne l'a pas vu.

**Nuance importante.** Même une règle qui aurait choisi B ou C n'aurait pas donné une idée forte : B et C sont elles aussi des dispositions, et leur titre (« Achat direct, trois coopératives », « Deux boutiques, un atelier à Bafoussam ») ne porte pas d'idée propre. L12 empêche de perdre une idée ; il n'en crée pas. La création relève du bloc idée (L1 à L5) et de la direction (L6 à L11).

**Autre constat, lié au défaut n°6.** Les titres de l'esquisse A sont déjà abîmés au rendu dès la phase 1 (capture `A-1440.png`). Les juges du choix ont donc comparé des esquisses dont les titres étaient abîmés de la même façon. Je n'ai pas de preuve que cela ait changé leur choix.

### 1.2 Options

**Option A. Garder le choix entre trois esquisses rendues, mais changer la règle.** Par exemple : la plus distinctive gagne si elle ne casse rien du plancher, et le fini se juge plus tard, sur la page construite.
- Avantages : petit changement (`duel.py` et une phrase de consigne) ; aucun appel de plus.
- Risques : sur Kola, elle aurait gardé B, c'est-à-dire des aplats vides et une disposition sans idée forte. Elle protège la distinction, pas l'idée. Elle laisse aussi le choix se faire sur des rendus inégalement poussés.
- Coût : nul en appels.
- Avec humain : la personne voit les trois esquisses et peut corriger. Sans humain : le juge machine décide seul, et il a montré sur Kola qu'il valorise la lisibilité et le fini.

**Option B. Rendre les armes égales avant le choix.** Avant de juger, pousser chaque esquisse au niveau de la plus aboutie (direction.md l.26), puis appliquer la règle actuelle ou une règle « idée d'abord ».
- Avantages : respecte une règle déjà écrite ; le fini ne départage plus.
- Risques : il faut un moyen de voir qu'une esquisse est moins poussée, et le contrôle actuel ne l'a pas vu (journal l.11). Pousser trois esquisses coûte cher.
- Coût : jusqu'à une reprise de rendu par esquisse, soit un constructeur de plus en phase 1.
- Avec ou sans humain : même coût.

**Option C. Choisir l'idée sur texte (P3), puis rendre seulement l'idée choisie et l'ordinaire, à armes égales.** Le bloc idée produit environ 30 idées, en élimine par tests vérifiables, puis juge le reste sur texte. La phrase d'idée retenue est écrite dans `idee.md`. En phase 1, on rend deux écrans : l'ordinaire bien fait (A) et l'idée choisie, poussée au même niveau. Le duel ne sert plus à choisir l'idée : il vérifie que l'idée rendue tient à l'écran sans défaut de plancher, et il dit ce qu'elle perd face à l'ordinaire.
- Avantages : le fini d'une esquisse ne peut plus éliminer une idée, puisque l'idée est choisie avant tout rendu. Deux rendus au lieu de trois. Le choix se fait là où la leçon du bloc idée s'applique : donner plus de poids à la déclinaison sur toute la page et à la non-transposabilité qu'à l'utilité (`bloc-idee-kola.md` l.262).
- Risques : une idée écrite peut ne pas tenir à l'écran ; il faut une règle de repli. Le juge sur texte n'est pas éprouvé : sur le bloc idée, l'avis interne divergeait de celui de Junior. Le choix sur texte dépend donc de l'interrupteur de P3 et de l'étiquette « non vérifiée ».
- Coût : le bloc idée est du texte, donc peu cher ; la phase 1 rend deux écrans au lieu de trois ; le choix passe de 7 lancements (œil + 6 juges) à 2 juges pour un seul duel, soit environ 5 lancements de moins. Estimation, non mesurée.
- Avec humain : la personne choisit parmi les idées écrites, à l'étape du jugement (P3). Sans humain : plusieurs juges indépendants, deux ordres ; la note dit « choisie sans humain, non vérifiée » et cite les 2 idées suivantes (P3).

### 1.3 Recommandation : option C, avec un repli explicite

Texte proposé, **non appliqué**.

1. **Nouveau fichier de run `idee.md`**, écrit à la fin du bloc idée, gardé par le harnais comme `choix.txt` :
   ```
   # Idée retenue
   Phrase : « Sur cette page, [fait du brief] devient [dispositif]. »
   Fait source : [ligne de brief.md ou donnees.md]
   Où elle doit se voir : [au moins 3 endroits, nommés]
   Ce qui la porte : [geste, matière réelle ou dessinée, dispositif d'usage]
   Choix : [personne | sans humain] ; si sans humain : « choisie sans humain, non vérifiée »
   Idées suivantes : 1) … 2) …
   ```
2. **Consigne Studio, phase 1, point 3** (remplace « trois premiers écrans ») : « Rends deux premiers écrans, même contenu, 390 et 1440 px : A, la convention du genre tenue comme un bon studio ; I, l'idée de `idee.md`. I reçoit le même soin que A : l'élément qui porte l'idée est poussé, et aucune zone de I ne reste vide sans raison écrite. »
3. **`duel.py`**, nouvelle question `--question idee` pour le duel I contre A, posée aux deux juges dans les deux ordres :
   ```
   1. Sur I, l'idée suivante se voit-elle sans explication : « … » ? oui, en partie, non.
   2. I a-t-il un défaut de plancher visible (texte illisible ou abîmé, page cassée, zone vide sans raison, trace de chantier) ? Lequel ?
   3. Laquelle des deux pages sert le mieux cette demande, et pourquoi ?
   ```
   Règle de décision proposée : I est construite si aucun juge ne relève de défaut de plancher sur I **et** si l'idée est vue « oui » ou « en partie » par les deux juges. Sinon, on passe à l'idée suivante de `idee.md`, une seule fois ; si elle échoue aussi, A est construite et la note dit « idée non tenue à l'écran ». La réponse 3 est notée, mais elle ne décide pas seule : c'est elle qui a favorisé le fini sur Kola.
4. **Plancher d'abord.** Avant ce duel, le contrôle machine et le contrôle au zoom de la grille (titres, textes dans les dessins, barres mobiles) passent sur I et sur A. Un défaut vérifié du plancher sur I l'écarte, quelle que soit l'idée (P4, P6).

**Interaction avec le plancher.** La règle ne laisse jamais passer une page inachevée : le plancher est vérifié avant la question d'idée, et un défaut vérifié élimine. Tant que les défauts n°6, 7 et 8 ne sont pas corrigés, un défaut de rendu des titres peut être pris pour un défaut de la page, ou passer inaperçu.

**Interaction avec le coût.** L'option C retire un rendu d'esquisse et quatre juges du choix. Elle ajoute l'écriture et le tri des idées, en texte. Le bilan attendu est une baisse, mais il n'est pas mesuré.

### 1.4 Vérification sans run payant

- **Rejeu sur papier de Kola.** Appliquer chaque option aux réponses déjà écrites. Règle actuelle : A. Option A : B, d'après les réponses « distinctif = nouvelle ». Option C : elle ne peut pas être rejouée sur Kola, car aucune idée n'a été choisie sur texte avant les esquisses. On peut seulement vérifier que les trois idées de `carte.md` auraient été éliminées par le test « ne s'applique pas telle quelle à un concurrent » ou « tient au-delà du premier écran ». C'est un jugement, pas une mesure.
- **Cas piège.** Une idée forte écrite, rendue avec un défaut de plancher (titre abîmé, zone vide) : la règle doit l'écarter ou demander sa réparation, pas la garder au nom de l'idée. Une idée ordinaire rendue très propre : elle ne doit pas gagner seulement parce qu'elle est finie.
- **Ce qui ne se vérifie que par un run.** Si l'idée choisie sur texte se voit vraiment à l'écran ; si les juges répondent honnêtement à « l'idée se voit-elle » ; le coût réel.

---

## 2. L13. Ne pas perdre les demandes de l'œil pendant la critique et la finition

### 2.1 État actuel

**Les règles.**
- Constitution v1.13, Studio 6 (`propositions/constitution-v1.13.md` l.42) : « un tour est une réparation ou un changement de goût, pas les deux ».
- Consigne Studio, `Kola/B/consigne-studio.md` l.22 : « si remarques-1.txt contient les deux, fais la réparation au tour 1 (phase 3) et garde le goût pour le tour 2 (remarques-2.txt, phase 4). »
- Protocole de l'étape 11 (`3-preuves/bancs/etape11-chemin-studio/PROTOCOLE.md` l.57) : « Critique 2 (optionnelle, Studio 6 : 1 ou 2 tours) ».
- Constitution v1.13, Studio 1 (l.37) : « Sans photo : dessin en code, typographie ou forme. »
- `finition.py` l.11-12 : une réparation de finition doit citer « un constat machine » ; « jamais une QUESTION pour l'œil ».

**Ce qui s'est passé sur Kola, remarque par remarque** (`Kola/B/remarques-1.txt`) :
1. l.3 : « Une photographie ou un dessin du café (grains, sachet ou torréfaction) qui occupe la masse principale ». Le constructeur l'a classée « changement de goût […] Gardé pour le tour 2. Aucune photo fournie ; pas d'image générée du produit. » (`journal.md` l.31). Aucun `remarques-2.txt` ni dossier de critique 2 n'existe dans Kola/B. La phase 4 est passée directement à la finition (`journal.md` l.39). **La demande n'a jamais été traitée.** Un dessin en code était pourtant permis (constitution, Studio 1).
2. l.4 : texte gris et cartes pâles à 390 px. Traité au tour 1, puis annulé (voir ci-dessous), puis refait au lot 3 de finition et gardé (`journal.md` l.45-48).
3. l.5 : « Ouest Cameroun » posé comme une troisième boutique, faits répétés. Même parcours ; la bande des boutiques a été corrigée au lot 3. Le lot 2, qui supprimait les répétitions plus bas, a perdu son duel : les deux juges ont préféré la page qui gardait les sections (`rendus/finition/duel-2/agent-1/reponse.json` l.1 et `agent-2/reponse.json` l.1).

**L'annulation de la réparation.** `duels-critique/tour-1/decision.json` l.6-16 : zones `#atelier`, `#boutiques`, `#cafes` ; « changement hors de la zone (portee.py) » ; « réparation non prouvée : l'ancienne reste ». J'ai rejoué `portee.py` sur la version d'avant (`rendus/apres-phase-2/index.html`) et la version réparée, conservée dans `/workspace/test1/kola/B/rendus/versions/remarques-1-1/index.html`, avec ces trois zones. On retrouve exactement les 11 bloquants de `portee.json` :
- 2 jetons `:root` (`--attenue`, `--trait`) ;
- 8 règles CSS dont le sélecteur est `article`, `article h2` ou `article p, footer p`. La comparaison des sources montre qu'elles reprennent, pour les seules cartes, des styles qui étaient écrits dans des sélecteurs groupés avec `.bloc` ; or les blocs `.bloc` ont été retirés avec leurs sections ;
- 1 changement de texte dans l'en-tête : « WhatsApp : +237… », la réparation de l'alerte machine (`alertes.md` l.2), faite hors des trois zones.

**Donc le diagnostic « portee.py refuse toute réparation faite par les jetons :root » (défaut n°1) est incomplet.** Les jetons ne sont que 2 bloquants sur 11. Même corrigés, les 9 autres auraient suffi à annuler la réparation.

**Ce que la réparation annulée contenait aussi.** La comparaison des sources montre qu'elle supprimait la section `#atelier` entière : « Torréfaction à Bafoussam », avec Mireille Kola, la fondation en 2019 et les trois coopératives, ainsi que les sections livraison, visite et boutiques. Une partie de ces suppressions répondait à la demande « chaque fait une seule fois », mais l'histoire de la maison disparaissait. Annuler cette version n'était donc pas seulement une perte.

**Pourquoi la zone était mal définie.** `sans-personne.py` l.317-326 : la zone vient des `#id` ou `.classe` écrits dans le champ « où » du défaut ; sinon, de `--zone` donné par l'orchestrateur. Les défauts de l'œil disent « cartes produits et paragraphes » et « bande sous les cartes, puis sections et pied » (`remarques-1.txt` l.4-5), sans repère. Les zones ont donc été choisies à la main.

**La finition ne peut pas reprendre une demande de l'œil comme réparation** : `finition.py` l.11-12 n'accepte que des constats machine. Une demande de l'œil n'y entre que comme « amélioration », qui doit gagner un duel dans les deux ordres.

### 2.2 Options

**Option A. Corriger seulement `portee.py`.** Considérer dans la zone une règle CSS dont le sélecteur atteint des éléments de la zone, et un jeton `:root` utilisé dans la zone.
- Avantages : corrige une partie du défaut n°1.
- Risques : ne traite ni la demande de dessin perdue, ni la réparation WhatsApp hors zone, ni les suppressions de contenu. Sur Kola, la réparation serait restée annulée à cause des 9 autres bloquants, sauf si la règle des sélecteurs `article` était aussi corrigée.
- Coût : nul en appels.

**Option B. Ajouter une troisième nature de tour, « demande d'idée ou de matière ».** Chaque remarque de l'œil reçoit une nature : réparation, demande d'idée ou de matière, goût. Une demande d'idée ou de matière ne peut pas être renvoyée : elle est traitée dans le tour ou inscrite comme dette jusqu'à la livraison.
- Avantages : répond directement à la perte du dessin.
- Risques : un tour de plus si on rouvre la critique 2 (œil, puis duel) ; coût.
- Avec humain : la personne dit elle-même la nature de ses remarques. Sans humain : la nature est proposée par une règle écrite et vérifiée par le harnais.

**Option C. Un registre des demandes, soldé à la livraison, plus une portée jugée sur l'effet.** Toutes les remarques de l'œil, les alertes machine et l'idée de `idee.md` sont inscrites dans `demandes.md` avec leur nature et leur état (faite, refusée avec raison, ouverte). Aucune demande ne peut rester « ouverte » à la livraison : elle est faite, ou refusée avec une raison écrite dans la note. Les demandes d'idée ou de matière sont traitées dans les lots de finition existants, sans tour de critique en plus. Pour la portée, une réparation est jugée sur ce qu'elle change à l'écran dans la zone et sur les défauts qu'elle introduit, pas sur le sélecteur écrit ; et une suppression de contenu fourni est toujours signalée.
- Avantages : aucune demande ne se perd en silence ; pas de nouveau tour ; la réparation de contraste par jetons n'est plus annulée pour une raison de sélecteur.
- Risques : juger la portée sur l'effet demande une comparaison de rendu, plus lourde qu'une comparaison de source ; élargir la portée peut laisser passer des changements hors sujet. Une raison de refus peut devenir une formule vide.
- Coût : nul en appels si les demandes passent dans les lots de finition déjà prévus (3 lots au plus, règle 7).
- Avec humain : la personne peut fermer une demande. Sans humain : une demande refusée reste écrite dans la note, « non vérifiée ».

### 2.3 Recommandation : option C

Texte proposé, **non appliqué**.

1. **`sans-personne.py`, `clore-critique`** (l.222-236) : en écrivant `remarques-N.txt`, écrire aussi `demandes.md` :
   ```
   | N° | Source | Demande | Nature | État | Où c'est fait, ou raison du refus |
   | 1 | œil critique 1 | dessin du café en masse principale | idée ou matière | ouverte | |
   | 2 | œil critique 1 | texte plus sombre, cartes séparées | réparation | ouverte | |
   | 3 | œil critique 1 | deux boutiques, chaque fait une fois | réparation | ouverte | |
   | I | idee.md | [phrase d'idée] | idée | ouverte | |
   ```
   Nature proposée par règle : une remarque qui demande d'ajouter ce qui manque pour montrer le sujet ou l'idée (matière, geste, dispositif) est « idée ou matière » ; une remarque qui corrige ce qui gêne la lecture ou l'usage est « réparation » ; le reste est « goût ».
2. **Consigne Studio, l.22** : remplacer « garde le goût pour le tour 2 » par : « Une demande d'idée ou de matière ne se renvoie pas : traite-la dans ce tour si elle ne casse rien, sinon inscris-la pour les lots de finition. Seul un vrai changement de goût attend le tour 2. »
3. **`finition.py`, l.11-12** : une réparation peut citer une demande de `demandes.md`, pas seulement un constat machine. Une amélioration qui répond à une demande d'idée ou de matière le déclare.
4. **Portée d'une réparation** (`portee.py` l.260-262 et `sans-personne.py` l.330-346) :
   - un jeton `:root` modifié est dans la zone si toutes les règles qui l'utilisent s'appliquent à des éléments de la zone, ou si le changement ne fait qu'assombrir ou éclaircir un texte ou un trait pour le contraste ;
   - une règle dont le sélecteur ne porte pas de repère (`article`, `article h2`) est dans la zone si les éléments qu'elle atteint sont dans la zone ; on le vérifie dans le rendu, pas dans le texte du sélecteur ;
   - un changement qui répare une alerte machine citée dans le même tour est permis, même hors zone ;
   - tout bloc de contenu fourni supprimé est listé dans la décision, même s'il est dans la zone.
5. **Livraison** : `note.py` refuse de clore, ou écrit « ÉCHEC de suivi », si `demandes.md` contient encore une ligne « ouverte ».

**Interaction avec le plancher.** Une demande de l'œil ne passe jamais avant un défaut vérifié du plancher. Si une demande conduit à une matière dessinée qui peut passer pour le réel, elle relève du plancher (grille, P6).

**Interaction avec le coût.** Aucun appel de plus si les demandes passent dans les lots existants. Rouvrir la critique 2 coûterait 1 œil et jusqu'à 2 juges (protocole du test 1, tableau des lancements).

### 2.4 Vérification sans run payant

- **Suivi des trois remarques de Kola.** Avec le registre, la demande 1 serait « idée ou matière », donc jamais renvoyée ; à la livraison, elle serait « faite » ou « refusée avec raison ». Aujourd'hui, elle est perdue sans trace dans le bulletin (`bulletin.md` ne la mentionne pas).
- **Rejeu de `portee.py`** sur la version annulée, avec la règle proposée : compter combien des 11 bloquants restent. À faire sur une copie, après écriture de la règle.
- **Cas pièges.** Une réparation de contraste par jeton `:root` doit passer. Un changement de jeton qui abîme une autre partie de la page doit rester bloqué. Une réparation qui supprime une section de contenu fourni doit être signalée.
- **Ce qui ne se vérifie que par un run.** Si le constructeur traite vraiment les demandes d'idée ou de matière ; si le dessin en code apporte quelque chose.

---

## 3. L15. Garder l'idée choisie jusqu'à la livraison

### 3.1 État actuel

- `fidelite.py` l.2-8 : « fidélité du premier écran livré à l'écran choisi […] charpente : premier écran en gris, flouté […] image forte : chaque image de l'esquisse qui occupe ≥ 5 % du premier écran ». l.3 : « ALERTE seulement ».
- `fiches/atelier-finition.md` l.18 : « L'élément qui porte l'idée ne part pas ».
- `trouvailles.md` l.99 : « Comparer la version finale à l'esquisse choisie, même échelle ; le retrait protège l'idée […] recette seulement, pas vu au run 1 ».
- Constitution, règle 7 (`Kola/B/constitution.md` l.25) : « s'il y a une amélioration, l'une pousse l'élément qui porte l'idée. »

**Rejeu de `fidelite.py`** (copie locale des outils, esquisse choisie `/workspace/test1/kola/B/esquisses/choisi.html`) :

| Version comparée | 390 px | 1440 px | Résultat |
|---|---|---|---|
| premier rendu (fin de phase 2) | 0,047 | 0,031 | fidèle |
| réparation annulée du tour 1 | 0,048 | 0,033 | fidèle |
| lot 2 de finition, non livré (sections supprimées) | 0,048 | 0,033 | fidèle |
| livrable final | 0,052 | 0,045 | fidèle |

Seuil : 0,20 (`fidelite.py` l.18). La réparation annulée et le lot 2 supprimaient des sections sous le premier écran ; la fidélité ne regarde que le premier écran. Et Kola n'avait aucune image, donc le contrôle des images fortes n'avait rien à suivre.

**Sur Kola, l'idée choisie était l'ordinaire** (`journal.md` l.17 : « Solution ordinaire de vitrine, dite comme telle »). La finition a poussé cette vitrine : « Lot 3, amélioration : pousse les trois sachets (noms et prix plus grands…) » (`journal.md` l.45). Elle a donc renforcé l'ordinaire, ce qui est cohérent avec la règle 7, mais ne crée pas d'idée.

### 3.2 Options

**Option A. Garder `fidelite.py` et ajouter l'idée écrite au bulletin.** La note de livraison recopie la phrase d'idée.
- Avantages : presque gratuit.
- Risques : rien ne vérifie que l'idée est encore visible.

**Option B. Une vérification de l'idée à la livraison, par l'œil de critique existant.** Ajouter à la dernière critique, ou à la passe finale, deux questions : « l'idée de `idee.md` se voit-elle encore, et où ? » et « qu'est-ce qui a été retiré depuis le premier rendu, et cela portait-il l'idée ? ».
- Avantages : aucun appel de plus si on l'ajoute à un appel existant ; réponse écrite, donc relisible.
- Risques : l'œil n'est pas éprouvé ; il peut répondre « oui » par complaisance si on lui montre la phrase. Il vaut mieux lui demander d'abord quelle idée il voit, puis comparer.
- Avec humain : la personne répond. Sans humain : réponse notée « non vérifiée ».

**Option C. Étendre `fidelite.py` à la page entière et aux éléments nommés dans `idee.md`.**
- Avantages : machine, donc stable.
- Risques : une mesure de pixels ne reconnaît pas une idée ; elle verrait un changement de mise en page, pas la perte d'un sens.

### 3.3 Recommandation : option B, avec `idee.md` comme référence, et A pour la trace

Texte proposé, **non appliqué**.

1. `idee.md` (voir L12) porte la liste « Où elle doit se voir ».
2. `oeil.py`, consigne de critique, appel 2 (`CONSIGNE_QUESTIONS`, l.69, qui demande déjà si « l'élément qui porte l'idée de la page se voit ») : ajouter, sans montrer la phrase d'idée : « Quelle idée propre à cette maison vois-tu, et à quels endroits de la page revient-elle ? Si tu n'en vois aucune, écris “aucune”. » Le harnais compare ensuite la réponse à `idee.md`.
3. À la livraison, `note.py` écrit une ligne « Idée : [phrase] ; vue par l'œil : [réponse] ; endroits : [liste] ; demandes d'idée encore ouvertes : [nombre] ».
4. `fidelite.py` reste comme alerte de mise en page ; il n'est pas présenté comme une protection de l'idée.

**Interaction avec L13.** Le registre `demandes.md` et la ligne d'idée de la note se lisent ensemble : une demande d'idée ouverte à la livraison est un échec de suivi.

### 3.4 Vérification sans run payant

- Le rejeu de `fidelite.py` ci-dessus montre déjà qu'il ne voit pas la suppression de sections.
- Cas piège : prendre une page livrée et retirer l'élément qui porte l'idée, sans changer le premier écran. `fidelite.py` doit rester muet, et la question de l'œil doit pouvoir le relever. Cette seconde partie demande un appel d'œil, donc un petit coût, mais pas un run complet.
- Ce qui ne se vérifie que par un run : si l'idée choisie survit à la construction et à la finition.

---

## 4. Interactions entre les protections

- **Plancher.** Aucune protection ne lève un défaut vérifié du plancher : ni une idée forte mal rendue (L12), ni une demande de l'œil (L13), ni une idée gardée jusqu'à la fin (L15). Le plancher n'élimine que sur des défauts vérifiés, donc après correction des défauts n°6, 7 et 8 au moins.
- **Ordinaire permis.** La règle 2 permet la solution ordinaire si elle est dite. Les protections ne l'interdisent pas : elles empêchent qu'elle gagne par défaut, à cause du fini ou d'une demande perdue. Si aucune idée ne tient, A reste, et la note le dit.
- **Coût.** Kola : B 45,97 min contre A 14,64 min, soit 3,14 fois ; le rendu toute-IA compte pour 15,07 min (`defauts-harnais.md` n°5, `couts.tsv`). Sans ce rendu, le rapport serait d'environ 2,1 (calcul à partir de ces chiffres). Les protections proposées retirent un rendu d'esquisse et quatre juges, et n'ajoutent aucun tour. Le coût du bloc idée en texte reste à mesurer.
- **Décisions existantes.** L12 amende D82 (règle du choix). L13 précise D123 (réparation au tour 1, goût au tour 2) et touche D68 et D78 (portée). L15 précise D83 (`fidelite.py`). Aucune autre décision lue (D105, D114, D115, D119) n'est contredite : le juge non éprouvé continue de choisir, avec l'étiquette « NON VÉRIFIÉ ».

---

## 5. Les 9 défauts du harnais

| N° | Défaut | Cause dans le code | Correction proposée | Test qui prouve la correction | Taille | Priorité |
|---|---|---|---|---|---|---|
| 1 | `portee.py` annule une réparation de contraste | `portee.py` l.260-262 : un sélecteur sans `#` ni `.` (`:root`, `article`) n'est jamais dans la zone. `sans-personne.py` l.331-332 appelle `portee.py` sans `--declare`, et l.335 refuse aussi les alertes. Zones tirées du texte du défaut ou de `--zone` (l.317-326). Sur Kola, 2 bloquants sur 11 sont des jetons `:root`. | Règle de portée sur l'effet (voir L13 §2.3, point 4) : jetons et sélecteurs sans repère jugés par les éléments atteints ; réparation d'alerte citée permise ; suppression de contenu signalée. | Rejeu sur la version annulée de Kola : la réparation de contraste n'est plus bloquée. Cas pièges : jeton qui abîme une autre zone, toujours bloqué ; section supprimée, signalée. Recette `test_portee.py` toujours verte. | moyenne | haute |
| 2 | `finition.json` garde des chemins absolus | `finition.py` l.320 résout le dossier en chemin absolu ; l.257 et l.262 écrivent ces chemins dans la clé du duel et dans `attente`. Les clés `duel-2.cle.json` et `duel-3.cle.json` de Kola contiennent `/tmp/run/...`. | Écrire des chemins relatifs au dossier du run, et les résoudre au moment de lire. | Copier un run en attente de duel dans un autre dossier, puis lancer `finition.py trancher` : il aboutit sans lien `/tmp/run`. | petite | moyenne |
| 3 | Ordre des commandes en phase 3 | `sans-personne.py` `clore_tour` l.483-506 remet la version d'avant si le livrable a changé sans décision. Le protocole dit l'ordre (PROTOCOLE étape 11 l.54), mais rien n'empêche l'erreur. | Avant de remettre l'ancienne version, si une réparation a été faite et qu'aucune décision n'existe, s'arrêter avec le message « lance trancher-duel avant verifier-phase », sans rien remettre. | Rejouer la séquence fautive sur une copie de Kola : la réparation n'est plus retirée, et le message s'affiche. | petite | moyenne |
| 4 | `duel.py poser --brief` attend un texte | `duel.py` l.79 insère la valeur telle quelle dans la consigne ; rien ne distingue un chemin d'un texte. | Si la valeur est un fichier existant, lire sa première ligne ; sinon garder le texte. | Poser un duel avec un chemin de brief : la consigne contient la demande, pas le chemin. | petite | basse |
| 5 | Coût : toute-IA compte dans B | Choix de mesure, pas un bogue : le rendu toute-IA indépendant (D96) sert à relever les clichés et pèse 15,07 min sur 45,97. | Décision à prendre : compter ce rendu à part, ou le remplacer par le rendu de A quand brief et fichiers sont identiques (ce que D82 permettait avant D96). Ne rien changer sans Junior. | Recalcul de Kola avec et sans ce rendu, écrit dans le tableau des coûts. | petite | moyenne (décide si la garde est atteignable) |
| 6 | Police abîmée au rendu non détectée | `contrat.py` l.100-108 vérifie seulement que la famille affichée est la première déclarée. La police « Noto Serif Display » a chargé, en graisse 700. Rendu local : en 700, les traits fins disparaissent ; en 400, ou avec « Noto Serif » en 700, le titre reste lisible. | Ajouter une épreuve de rendu des titres : rendre chaque titre, puis le comparer à un rendu de référence du même texte (même police en graisse 400, ou contours de la police), et signaler les traits disparus. À défaut d'outil fiable, contrôle au zoom obligatoire, avec capture agrandie jointe. | La capture du verdict de Kola B doit être signalée ; la page A (Fraunces) et la page V1.8 ne doivent pas l'être. | moyenne | haute (le plancher dépend de ce défaut) |
| 7 | Trois défauts mobiles de V1.8 non détectés | Aucun contrôle ne mesure la hauteur rendue d'une image à 390 px (`styles.css` l.249 de V1.8 : `height: 112px`), ni la disparition d'un lien d'en-tête à 390 px (`styles.css` l.244 : `.entete-wa { display: none; }`), ni un lien d'évitement mal caché (`styles.css` l.33-41 : `top: -40px`, alors que le lien est plus haut que 40 px). | Trois contrôles : image principale dont la hauteur à 390 px tombe sous un seuil (par exemple un quart de l'écran), en alerte ; action présente dans l'en-tête à 1440 px et absente à 390 px, en alerte ; lien d'évitement dont une partie reste visible hors focus, en alerte. | La page V1.8 de Kola doit déclencher les trois alertes ; une page sans ces défauts n'en déclenche aucune. | moyenne | haute |
| 8 | `duel.py` ne montre que 4 tranches par largeur | `duel.py` l.64 : `maxn=4`, alors que l'œil va jusqu'à 8 (`oeil.py` l.27, `MAX_TRANCHES = 8`). La page A à 390 px mesure environ 6 950 px de haut, la page V1.8 environ 4 290 px : leur bas n'était pas montré. | Montrer la page entière : jusqu'à 8 tranches, ou une image entière réduite en plus. | Poser un duel avec la page A à 390 px : le bas de page est présent dans les images. | petite | moyenne |
| 9 | `aveugle.py` n'accepte que X/Y | `aveugle.py` l.18 : `choices=["X", "Y"]`. Le duel V1.8 a utilisé P/Q (`kola-v18/verdict/cle-v18.json`). | Accepter n'importe quelle paire de lettres, ou ajouter une option de lettres. | Tirer et écrire avec P/Q sur un dossier d'essai ; `test_aveugle.py` toujours vert. | petite | basse |

---

## 6. Questions pour Junior

1. **Le choix de l'idée passe-t-il sur texte ?** Recommandation : oui (option C de L12). L'idée est choisie sur texte, par toi ou, sans toi, par les juges avec l'étiquette « choisie sans humain, non vérifiée » ; ensuite on ne rend que cette idée et l'ordinaire, à armes égales. Cela amende D82.
2. **Les demandes de l'œil deviennent-elles un registre soldé à la livraison ?** Recommandation : oui (option C de L13). Chaque demande reçoit une nature et un état ; aucune ne reste ouverte à la livraison ; les demandes d'idée ou de matière passent dans les lots de finition, sans tour de plus. La portée d'une réparation est jugée sur l'effet à l'écran.
3. **Dans quel ordre corriger le harnais, et que faire du coût du rendu toute-IA ?** Recommandation : corriger d'abord les défauts n°6, 7 et 1, puis 8, 2 et 3, puis 4 et 9 ; et décider à part si le rendu toute-IA (15,07 min) compte dans le coût de DG, car sans lui Kola serait sous la garde de 3 fois.

---

## 7. Ce qui reste incertain

- Un seul brief a été joué (Kola), et son idée choisie était l'ordinaire. Les protections n'ont donc jamais été vues à l'œuvre sur une idée forte.
- Les coûts sont des estimations tirées des durées du test 1, pas des mesures des protections.
- La cause exacte du défaut de police (graisse 700 de « Noto Serif Display ») est observée sur un rendu local ; je n'ai pas cherché pourquoi cette police perd ses traits fins.
- Le classement de la nature des remarques (réparation, idée ou matière, goût) reste un jugement, même avec une règle écrite.

## Décision de Junior sur L12 (01/01/2027 10:21)
Validée, avec le repli sur l'idée suivante et la règle des idées conditionnelles (P8). Voir P9 dans chantier-plafond.md. Non appliquée dans DG v4.

## Décision de Junior sur L13 (01/01/2027 10:22)
Validée : registre soldé à la livraison, portée jugée à l'écran. Voir P10. Non appliquée.

## Décisions du 01/01/2027 10:23
Le rendu toute-IA compte dans le coût (P11). L15 : question finale à l'œil, à l'aveugle de la phrase d'idée. Ordre du harnais : 6, 7, 1, puis 8, 2, 3, puis 4, 9.
