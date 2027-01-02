# D162 — Palette de moyens sans photo, variante réservée à la phase 8

Fichier de travail, hors du paquet agent. D162 n’ajoute au paquet ni la section ni son renvoi ; elle retire seulement le grain automatique de design/savoir/images-et-sources.md:135. Les chemins du paquet partent de _travail_v18/base-v18/ ; les numéros de ligne sont ceux de la base b47e8b3.

La palette reste hors du paquet jusqu’à la phase 8 : aucune faute observée en run ne la justifie encore. Plusieurs moyens redisent design/direction/diriger.md:44 et :61, design/savoir/images-et-sources.md:82 et les recettes (matiere, lumiere-verre, decoupe-masque). Elle risque d’ajouter du décor sur un sujet austère, comme un tableau de bord SaaS ou un notaire (design/direction/diriger.md:265). LITE ne voit pas le renvoi. Une lecture complète de SAVOIR/SOURCE coûterait +3 299 o selon la proposition initiale (+3 331 o pour la section, −32 o pour le grain retiré) ; le grain étant maintenant retiré, la section seule coûterait +3 331 o.

## Section proposée

Emplacement proposé : design/savoir/images-et-sources.md, juste avant ### Construire une atmosphère (:133), dans SAVOIR/SOURCE. Lecture séparée proposée : python3 scripts/read_route.py "SAVOIR/SOURCE/Composer sans photo". Taille : 3 331 o, titre et ligne vide finale compris. Chaque puce donne : ce qu’est le moyen — quand il convient — comment le coder — son piège.

```markdown
### Composer sans photo

[MÉTHODE] Facultatif, pour tout médium, quand l’image manque et que la matière reste à trouver. L’idée et son dispositif viennent d’abord (`SAVOIR/CRAFT/CFT-01`) : le moyen les rend visibles et se décline au-delà du premier écran, ou dans les états d’un même écran. Jamais posé par défaut. Un moyen principal ; un second seulement s’il le sert. Liste ouverte : un autre moyen ou une surface plate reste valide. Sans asset externe ; en natif, traduire avec les moyens de la plateforme.

- **Typographie-image.** Des mots réels deviennent la forme principale — nom, chiffre ou citation marquants — HTML et CSS (`clamp()`, grille, masque), ou SVG `textPath` — titre géant générique, texte coupé à 320 px ou lu deux fois.
- **Contenu en image.** Données ou interface réelles deviennent la composition — tableau de bord, application, service — HTML/CSS du composant, ou SVG calculé depuis les données — chiffres, avis ou écrans inventés.
- **Famille de formes.** Des formes d’un même vocabulaire, parfois un personnage — identité à décliner, états d’app, produit à montrer — SVG `<symbol>` et `<use>` — blob ou mascotte par défaut, registre enfantin ; dessin sous `HONNÊTETÉ`, sans imiter l’emballage réel.
- **Champs de lumière.** Des couleurs fondues créent profondeur ou passage — atmosphère ou transition — dégradés CSS superposés, ou formes avec `filter: blur` — lueur de gabarit, flou plein écran coûteux, contraste du texte.
- **Texture.** Une surface évoque une matière — quand cette matière appartient au sujet — tuile SVG `feTurbulence` en fond à taille fixe, ou recette `matiere` — grain partout, jointure visible ; un filtre sur l’élément floute le texte.
- **Pixel ou trame.** La densité de points ou de pixels construit une forme — passage entre valeurs, impression, écran — SVG `<pattern>`, ou canvas agrandi avec `image-rendering: pixelated` — rétro de tendance, moiré ; dessiner une fois.
- **Motif.** Une unité tirée du sujet se répète — bord, séparation, série éditoriale — SVG `<pattern>` ou `repeating-linear-gradient` — ornement vide, motif culturel dont le sens est inconnu.
- **Papier découpé.** Des plans superposés racontent par couches — récit éditorial, affiche, scène simple — formes SVG, ou CSS `clip-path` et `mask-image` — ombre sur chaque couche, texte ou focus découpé.
- **Empreinte.** Un cachet ou une surimpression marque un état — quand ce geste existe dans le monde du sujet — SVG `textPath`, masque irrégulier, `mix-blend-mode` — faux sceau officiel, fausse certification, faux artisanat.
- **Tracé.** Des lignes montrent un parcours ou une structure — horaire, plan, procédé, notice — SVG `<path>` et `stroke-dasharray` — fausse carte ou faux plan technique ; donner en texte les valeurs utiles.

Sur capture, bureau et mobile, retirer le moyen doit faire perdre une part de l’idée (`SAVOIR/CRAFT/CFT-00`). Si la même exécution conviendrait à un autre sujet, reprends sa forme depuis l’inventaire (test du concurrent, `SAVOIR/CRAFT/CFT-01`) ; n’ajoute ni grain ni dégradé pour finir. Décoratif : `aria-hidden` ; informatif : nom ou équivalent textuel ; contraste et mouvement réduit : `SAVOIR/CONTEXT`.
```

## Renvoi proposé

Un seul renvoi, dans design/direction/diriger.md:247 (+45 o), ligne MATIÈRE de DIR-DECLARATION, servie par DIRECTION/DIVERGENCE à la demande, après le choix de l’idée et avant le premier rendu. Un run LITE, ou un run qui ne déclare pas de direction, ne rencontre pas ce renvoi.

Avant :
> MATIÈRE — ce que l’on voit hors du texte, d’où cela vient, réel ou dessiné, et en quoi cela montre l’idée ; l’image principale et son traitement ; si elle manque, comment la construire ; toujours déclarée, même plate ou absente.

Après :
> MATIÈRE — ce que l’on voit hors du texte, d’où cela vient, réel ou dessiné, et en quoi cela montre l’idée ; l’image principale et son traitement ; si elle manque, comment la construire (`SAVOIR/SOURCE`, « Composer sans photo ») ; toujours déclarée, même plate ou absente.

## Protocole de la phase 8

DG sert des sites, des applications, des tableaux de bord, des marques et de l’éditorial ; Kola n’est qu’un exemple parmi d’autres. Comparer la variante sur des briefs variés, avec l’accord de Junior. Ne figer aucun des dix moyens dans un test (D62).

Avec l’accord de Junior, étendre la comparaison prévue à **six briefs variés**, tous au même niveau de contenu disponible entre les bras :

1. **Site commercial** : quelques produits physiques, sans photo.
2. **Application mobile** : trois écrans d’un service, avec un état vide.
3. **Tableau de bord** : données fournies, lecture et actions prioritaires.
4. **Marque** : identité et trois déclinaisons.
5. **Éditorial** : long article à mettre en page.
6. **Brief austère** : notaire, clinique ou dispositif médical sans photo, où aucun dessin n’est attendu (déjà prévu, « Restes à aligner », `_travail_v18/REPRISE-V18.md`).

Ajouter, si le budget le permet, un septième brief avec de bonnes photos, pour vérifier que la palette ne les remplace pas. Le brief austère dédié compte parmi les six.

Deux bras principaux (douze runs pour six briefs) : le paquet de référence, après D162 (grain automatique retiré), sans la palette, et le même paquet avec la palette et son renvoi ajoutés seulement sur une copie d’essai. Le modèle seul reste la comparaison prévue pour la phase 8 (phase 8 du plan de travail, `_travail_v18/REPRISE-V18.md`) ; l’ajouter au moins sur deux ou trois briefs si le coût limite le banc. Sans le bras DG sans la palette, on ne saurait pas attribuer un écart à la palette. Pour économiser le quota, on peut faire les six briefs avec la palette et ne produire le bras sans la palette que sur quatre d’entre eux, dont le brief austère ; les autres bras peuvent réutiliser des runs déjà prévus en phase 8 s’ils partent de la même base.

Jugement humain à l’aveugle, captures à 1440 et 390 px, ordre mélangé :
- préférence entre les bras, pour chaque brief ;
- l’idée se voit-elle sans explication, et tient-elle au-delà du premier écran ?
- lisibilité, accessibilité, honnêteté et finition.

**Barre humaine.** Les planches du propriétaire sont montrées aux juges humains seulement après leur comparaison, ou comme étalon de niveau, jamais aux agents qui produisent les rendus. Question : ce rendu tiendrait-il sa place parmi ces planches, dans son propre médium, pour la précision de l’exécution, la spécificité et la cohérence ? On juge le niveau, pas la ressemblance. Les planches comprennent des présentations très soignées ; comparer aussi les usages réels sur mobile.

**Uniformité.** Réunir les six rendus avec la palette, noms masqués. Le juge note pour chacun le moyen principal, la présence de grain ou de formes molles, et dit si plusieurs semblent sortir du même studio. Seuils proposés, à fixer avant le banc : si le même moyen principal revient sur quatre briefs ou plus parmi six, ou si la combinaison grain + forme molle apparaît sans lien au sujet, réécrire ou retirer le moyen concerné. Comparer cette fréquence à celle du bras sans la palette.

**Autres relevés.** Noter si la section a été ouverte et à quel moment (comme D138, Phase 8, D138, dans « Restes à aligner » de `_travail_v18/REPRISE-V18.md`), le coût et le poids des pages. Échecs : décor par défaut sur le brief austère, remplacement d’une vraie photo, dessin trompeur, donnée inventée.

Décision : la variante ne reste envisageable que si elle est au moins à parité sur l’ensemble, sans régression sur le brief austère et sans uniformisation (D62). Ne publier ensuite que les moyens qui gagnent, c’est-à-dire ceux qui ont réellement amélioré les rendus ; relever pour chaque rendu le moyen utilisé et son effet. Couper les moyens en cause ou abandonner la section si les conditions ne sont pas remplies. Si la palette, ou une partie, est publiée, ajouter le rappel de references/recettes.md:377 : la direction prévoit comment la page accueillera la vraie photo quand elle arrivera ; cette photo remplacera alors le moyen composé sans elle.
