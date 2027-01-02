# Lot 1 — avant / après

**Mise à jour D136.** La première partie décrit `8be0941`. Le contenu manquant y autorisait encore des exemples marqués ; `3659746` a remplacé cette règle dans `SKILL.md`, `design/direction/cadrer.md` et `design/direction/premier-objet.md` : rien d’inventé pour une destination réelle, exemples seulement pour un produit fictif déclaré. L’état final du lot 1 est `c68501b`, corrigé par D136. Les restes actuels sont dans `_travail_v18/REPRISE-V18.md`.

**Mise à jour D137.** Décisions 3 et 6 : la déclaration de direction passe aux sept lignes de D133, et sans photo utilisable la matière peut être un dessin honnête (D134). SKILL.md : 32 702 / 33 000 o. Le détail est dans `_carnet_hark/1-vivant/decisions.md` et `_travail_v18/REPRISE-V18.md`.

**Mise à jour D138.** Décision 4 : plafonds de lecture obligatoire en octets et blocs à la demande. Le vocabulaire perceptuel de SAVOIR/STATE et les entrées SUPPORT, GRID et SCENE sortent des étapes, sans suppression ; la lecture directe les sert encore. Somme DIRECTION : 143 921 → 123 362 o. SKILL.md : 32 702 / 33 000 o. Le détail est dans `_carnet_hark/1-vivant/decisions.md` et `_travail_v18/REPRISE-V18.md`.

**Mise à jour D139.** Décision 5 : la table des profils STYLE, les dials et les styles multi-médias passent à la demande ; CFT-02 et TENSION restent dans ESQUISSES. ESQUISSES : 25 524 → 20 793 o. Somme DIRECTION : 123 362 → 118 631 o. SKILL.md : 32 702 / 33 000 o. Le détail est dans `_carnet_hark/1-vivant/decisions.md` et `_travail_v18/REPRISE-V18.md`.

**Mise à jour D140.** Décision 7 : la livraison reste la trace écrite par l’agent ; note.py reste dehors. Les exemples de trace disent « verdict de verifier recopié » au lieu de « aucun bloquant » (+46 o, hors lectures plafonnées). parcours.py signale une trace qui nie un bloquant quand recette.json de verifier en contient, manque, ou est périmé. SKILL.md : 32 702 / 33 000 o. Le détail est dans `_carnet_hark/1-vivant/decisions.md` et `_travail_v18/REPRISE-V18.md`.

**Mise à jour D141.** Décision 8 : tirage, chantier et leviers restent facultatifs. tirage écrit travail/tirage-<page>.md, daté et nommé par page ; chantier relit ce tirage au lieu d’en refaire un. --nouveau-tirage force un nouveau tirage. Un chantier sans --poles garde les leviers. diriger.md dit qu’un style imposé par le client prime sur le tirage, hors lectures plafonnées. SKILL.md : 32 702 / 33 000 o. Le détail est dans `_carnet_hark/1-vivant/decisions.md` et `_travail_v18/REPRISE-V18.md`.

**Mise à jour D142.** Décision 9 : décision de journal, sans effet sur le paquet. La transposition s’ajoute à la juxtaposition ; elle ne la remplace pas. Le défaut de Kola (idées restées des dispositions du premier écran) n’est pas traité par D142 ; il est inscrit au lot 3, avec la phrase facultative de CFT-01. 0 o sur SKILL.md et sur les lectures plafonnées. SKILL.md : 32 702 / 33 000 o. Le détail est dans _carnet_hark/1-vivant/decisions.md et _travail_v18/REPRISE-V18.md.

**Mise à jour D143.** Décision 10 : décision de journal, sans effet sur le paquet. standard.md et les 6 planches de principes restent pour l’instant. Lot 5 : retirer « , sans plafond » de design/direction/standard.md:105 (−14 o) et adapter scripts/test_audit_regressions.py:1161 ; cette expression porte sur le coût réel annoncé, sans conflit avec D138. Lot 6 : les 6 planches (163 235 o, 5,26 % du paquet de 158 fichiers) peuvent sortir avec leurs renvois, après avoir mesuré au prochain run autorisé (phase 8) si elles sont ouvertes. La variante des 258 o de renvois n’est pas faite. Décision 11 séparée, prochaine et dernière décision du lot 1. 0 o sur le paquet. Le détail est dans _carnet_hark/1-vivant/decisions.md et _travail_v18/REPRISE-V18.md.




Copie de travail : `/workspace/dg-v18-base/`. Base : commit `16369c7` « V1.8 LOCAL R2026-11-25k telle quelle ». Lot 1 : commit `8be0941` « Lot 1 : §3, §4, §8 ».

SKILL.md : 32923 o avant, 32741 o après (budget du cœur : 33 000 o). Tailles de section : du titre `###` à la ligne vide avant le titre suivant, en octets UTF-8.

SKILL.md est compilé par `scripts/build_core.py` depuis les blocs sources ; les modifications ont été faites dans les sources, puis compilées. `build_core.py --check` : conforme.


## §3

Taille : 4172 o avant, 4018 o après (-154).

**Raison.** Règle 1 de la constitution v1.13 (« S’il manque un avis, un prix ou une photo, compose sans cet élément et signale-le dans notes-agent.md, ## Manque ») et D72 (pas d’emplacement « à fournir » visible ; ce qui manque passe en tête de la note), validées par Junior le 1/1/2027 à 15h33 pour la photo.

- Ajout de la règle photo dans le paragraphe « Destination réelle sans contenu » (bloc compilé CONTENU). La phrase d’origine sur la photo était seulement dans le bloc différé `CONTENU-SUITE` (`cadrer.md`), hors du cœur.
- La règle « contenu plausible marqué comme exemple » pour nom, offre, prix, horaires, adresse est laissée telle quelle : Junior ne l’a pas tranchée. Elle reste en tension avec la règle 1 v1.13 et D72, qui interdisent d’inventer un prix même marqué « exemple ».
- Pour tenir la taille et le budget du cœur (33 000 o), deux puces de « Prise de brief » sont déplacées, mot pour mot, dans le bloc différé `CONTENU-SUITE` de `cadrer.md` : « La réponse est une proposition… » et « Si une ligne ne peut modifier… ». Elles ne sont plus lues dans le cœur ; elles restent dans le paquet.

### Avant

```markdown
### 3. Avant de construire — contenu réel et premier objet

**Prise de brief.** Au plus trois demandes, en un seul échange, par gain de plafond : contenu réel (textes, chiffres, preuves, noms), marque, asset principal ou route autorisée, destination si elle est incertaine.
- L’accord pour une génération ou un outil branché sur le compte de la personne se demande dans le même échange.
- Ce que l’agent sait de la personne (mémoire, échanges passés) ne devient une hypothèse sur le client qu’avec son accord : il le propose comme une demande ; sans accord, l’hypothèse vient du brief seul, et aucun détail personnel n’entre dans l’artefact. Brief riche : aucune demande, hors ces accords.
- Le build se fait dans le même tour, avec des hypothèses nommées ; les demandes accompagnent la proposition, sous « Ce qui manque pour la vraie version ».
- Une réponse n’est attendue avant le build que si la personne l’a demandé ou si l’action est irréversible ou coûteuse. Sans personne pour répondre : plafond déclaré, demandes listées à la livraison.
- La réponse est une proposition, pas un compte rendu de cadrage ; le raisonnement de cadrage reste dans la trace.
- Si une ligne ne peut modifier ni artefact, claim, preuve, limite ou décision, elle est omise ; `N/A-JUSTIFIED` reste réservé à une non-applicabilité réelle et justifiée selon ACTION.

**Destination réelle sans contenu.** Si la surface sert un vrai commerce, service ou personne mais que ses contenus manquent (nom, offre, prix, horaires, adresse), remplis-la d’un contenu plausible **marqué comme exemple** plutôt que d’emplacements vides : elle doit se lire comme une page, pas comme un gabarit. Une mention discrète, en pied de page, dit ce qui est exemple ; le détail va dans la trace. L’action principale (commander, écrire, appeler, venir) reste fonctionnelle avec une valeur d’exemple marquée (numéro, adresse, lien) : une valeur inconnue ne la retire pas. Pour un produit fictif ou non encore construit, les fonctions, intégrations et conformités affirmées sont aussi des contenus d’exemple, marqués comme le nom et le prix.

Sur une surface `DIRECTION`, convertis ensuite le brief vague avec la chaîne **promesse → objet de preuve → geste**. L’objet passe avant les listes de bénéfices et rend le mécanisme plus clair que le texte seul. Sur un premier contact (accueil, commerce, lancement, événement), l’action principale se voit au premier écran à chaque largeur et revient en fin de page ; une composition qui la repousse se justifie par la tâche, jamais par la signature. La recette le prouve : `--in-frame SÉLECTEUR` sur l’action du premier écran.

Les données d’exemple restent cohérentes entre elles : totaux, pourcentages, unités, dates et prix se recoupent. Un chiffre sans référence (« +32 % ») se situe (par rapport à quoi, sur quelle période) ou se retire. Un graphique suit la même règle : ses données sont observées avec leur source, ou marquées comme exemple et cohérentes ; son encodage ne grossit pas l’écart (axe tronqué non signalé, surface non proportionnelle, échelle trompeuse). Un écran tire tous ses blocs d’un seul jeu de données ; tout encodage (barre, jauge, part, rang) se calcule depuis la valeur, jamais dessiné à côté, et une somme affichée se prouve avec `--assert`.

**Atteindre avant de déclarer.** Sur une décision visuelle ouverte, le niveau visé est haut. Un plafond ne se déclare qu’après un essai par couche qui porte la thèse, écrit dans la trace : atteinte, échec ou interdite. Ce qui est codable se code ; un sujet figuratif ne se dessine pas de mémoire. Génération d’image et outil branché attendent l’accord de la personne. Détail : `DIRECTION/CREATIVE-BOOT`.

[REQUIS PAR LE MODULE — toute tâche de surface ; une ligne compacte peut suffire en LITE uniquement si le changement est réellement local] Ne dessine pas avant d’avoir cadré public, JTBD (la tâche que la personne veut accomplir), décision dominante, preuves et contraintes. Si un élément manque, formule une hypothèse et son impact.
```

### Après

```markdown
### 3. Avant de construire — contenu réel et premier objet

**Prise de brief.** Au plus trois demandes, en un seul échange, par gain de plafond : contenu réel (textes, chiffres, preuves, noms), marque, asset principal ou route autorisée, destination si elle est incertaine.
- L’accord pour une génération ou un outil branché sur le compte de la personne se demande dans le même échange.
- Ce que l’agent sait de la personne (mémoire, échanges passés) ne devient une hypothèse sur le client qu’avec son accord : il le propose comme une demande ; sans accord, l’hypothèse vient du brief seul, et aucun détail personnel n’entre dans l’artefact. Brief riche : aucune demande, hors ces accords.
- Le build se fait dans le même tour, avec des hypothèses nommées ; les demandes accompagnent la proposition, sous « Ce qui manque pour la vraie version ».
- Une réponse n’est attendue avant le build que si la personne l’a demandé ou si l’action est irréversible ou coûteuse. Sans personne pour répondre : plafond déclaré, demandes listées à la livraison.

**Destination réelle sans contenu.** Si la surface sert un vrai commerce, service ou personne mais que ses contenus manquent (nom, offre, prix, horaires, adresse), remplis-la d’un contenu plausible **marqué comme exemple** plutôt que d’emplacements vides : elle doit se lire comme une page, pas comme un gabarit. Une mention discrète, en pied de page, dit ce qui est exemple ; le détail va dans la trace. L’action principale (commander, écrire, appeler, venir) reste fonctionnelle avec une valeur d’exemple marquée (numéro, adresse, lien) : une valeur inconnue ne la retire pas. Pour un produit fictif ou non encore construit, les fonctions, intégrations et conformités affirmées sont aussi des contenus d’exemple, marqués comme le nom et le prix. Une photo manquante : compose sans elle, sans emplacement « photo à fournir » ni consigne de prise de vue ; signale-la dans `## Manque`, note à part.

Sur une surface `DIRECTION`, convertis ensuite le brief vague avec la chaîne **promesse → objet de preuve → geste**. L’objet passe avant les listes de bénéfices et rend le mécanisme plus clair que le texte seul. Sur un premier contact (accueil, commerce, lancement, événement), l’action principale se voit au premier écran à chaque largeur et revient en fin de page ; une composition qui la repousse se justifie par la tâche, jamais par la signature. La recette le prouve : `--in-frame SÉLECTEUR` sur l’action du premier écran.

Les données d’exemple restent cohérentes entre elles : totaux, pourcentages, unités, dates et prix se recoupent. Un chiffre sans référence (« +32 % ») se situe (par rapport à quoi, sur quelle période) ou se retire. Un graphique suit la même règle : ses données sont observées avec leur source, ou marquées comme exemple et cohérentes ; son encodage ne grossit pas l’écart (axe tronqué non signalé, surface non proportionnelle, échelle trompeuse). Un écran tire tous ses blocs d’un seul jeu de données ; tout encodage (barre, jauge, part, rang) se calcule depuis la valeur, jamais dessiné à côté, et une somme affichée se prouve avec `--assert`.

**Atteindre avant de déclarer.** Sur une décision visuelle ouverte, le niveau visé est haut. Un plafond ne se déclare qu’après un essai par couche qui porte la thèse, écrit dans la trace : atteinte, échec ou interdite. Ce qui est codable se code ; un sujet figuratif ne se dessine pas de mémoire. Génération d’image et outil branché attendent l’accord de la personne. Détail : `DIRECTION/CREATIVE-BOOT`.

[REQUIS PAR LE MODULE — toute tâche de surface ; une ligne compacte peut suffire en LITE uniquement si le changement est réellement local] Ne dessine pas avant d’avoir cadré public, JTBD (la tâche que la personne veut accomplir), décision dominante, preuves et contraintes. Si un élément manque, formule une hypothèse et son impact.
```


## §4

Taille : 1751 o avant, 1730 o après (-21).

**Raison.** D37 : divergence sans rangs ni probabilités (« le rang déclaré se trompe »), validé par Junior le 1/1/2027 à 15h33.

- Retirés : « classé du plus évident au moins évident », « avec leur probabilité et le rang du fait qui les porte », « moins probables », « tirées d’un fait de deuxième rang ou au-delà ». Remplacé par « tirées d’un fait propre au sujet ».
- Gardés tels quels : cinq directions, la modale, le tirage, le choix sur la planche, et la déclaration en neuf lignes. Deux marques « en attente de décision » sont ajoutées : « Cinq directions et tirage » (conflit avec le choix sur texte, D130) et « Neuf ou sept lignes » (D133 : fiche de direction en sept lignes).

### Avant

```markdown
### 4. Avant de construire — diverger, puis déclarer la direction

[REQUIS PAR LE MODULE — premier écran, identité ou scène d’une surface `DIRECTION` dont la décision visuelle est ouverte ; pas pour un correctif local] **Diverger sur image**, avant le premier build : l’inventaire du sujet classé du plus évident au moins évident ; cinq directions avec leur probabilité et le rang du fait qui les porte, dont la modale (ta première idée astucieuse est la modale au second degré) ; puis lis l’étape ESQUISSES (`read_route.py --etape ESQUISSES --fichier esquisses.txt`) ; trois esquisses moins probables, tirées d’un fait de deuxième rang ou au-delà, chacune poussée avec sa propre source, en premier écran complet, aussi à 390 px pour un produit d’abord mobile ; choix sur la planche, face à la modale défendue en une ligne (ce qu’elle ferait de mieux pour ce sujet) et esquissée en vrai produit ; avant de construire la gardée, lis l’étape CONSTRUCTION ; puis atelier et `verifier`. Décision étroite : trois directions, une esquisse. Détail : `DIRECTION/DIVERGENCE`.

[REQUIS PAR LE MODULE — surface `DIRECTION`, ou surface `STANDARD` ou `ITER` dont la décision visuelle est ouverte] **Déclarer la direction** avant de construire la suite : `DIRECTION`, `VISION`, `REGISTRE` (une base et un modificateur pris dans au moins deux dimensions du registre (composition, matière, représentation, époque et culture, densité, interaction, voix)), `NIVEAU` (avec l’expression attendue : sobre, affirmée ou expressive), `ASSET`, `COMPOSANT`, `FINITION`, `MOUVEMENT`, `MOBILE`, en mots qui se vérifient sur capture. Après la capture, chaque ligne est vue ou se corrige. Détail : `DIRECTION/DIVERGENCE`.
```

### Après

```markdown
### 4. Avant de construire — diverger, puis déclarer la direction

[REQUIS PAR LE MODULE — premier écran, identité ou scène d’une surface `DIRECTION` dont la décision visuelle est ouverte ; pas pour un correctif local] **Diverger sur image**, avant le premier build : l’inventaire du sujet ; cinq directions, dont la modale (ta première idée astucieuse est la modale au second degré) ; puis lis l’étape ESQUISSES (`read_route.py --etape ESQUISSES --fichier esquisses.txt`) ; trois esquisses, tirées d’un fait propre au sujet, chacune poussée avec sa propre source, en premier écran complet, aussi à 390 px pour un produit d’abord mobile ; choix sur la planche, face à la modale défendue en une ligne (ce qu’elle ferait de mieux pour ce sujet) et esquissée en vrai produit ; avant de construire la gardée, lis l’étape CONSTRUCTION ; puis atelier et `verifier`. Décision étroite : trois directions, une esquisse. Détail : `DIRECTION/DIVERGENCE`. *(Cinq directions et tirage : en attente de décision.)*

[REQUIS PAR LE MODULE — surface `DIRECTION`, ou surface `STANDARD` ou `ITER` dont la décision visuelle est ouverte] **Déclarer la direction** avant de construire la suite : `DIRECTION`, `VISION`, `REGISTRE` (une base et un modificateur pris dans au moins deux dimensions du registre (composition, matière, représentation, époque et culture, densité, interaction, voix)), `NIVEAU` (avec l’expression attendue : sobre, affirmée ou expressive), `ASSET`, `COMPOSANT`, `FINITION`, `MOUVEMENT`, `MOBILE`, en mots qui se vérifient sur capture. Après la capture, chaque ligne est vue ou se corrige. Détail : `DIRECTION/DIVERGENCE`. *(Neuf ou sept lignes : en attente de décision.)*
```


## §8

Taille : 1988 o avant, 1981 o après (-7).

**Raison.** Contrôle final renforcé validé par Junior le 1/1/2027 à 15h33 ; règle 5 v1.13 (« Si ça empire, reviens à la dernière version saine ») ; règle 6 v1.13 (« Ne te déclare pas réussi ») et règle 8 v1.13 (preuve générée par la machine).

- Ajout du retour à la dernière version saine, avec `check_render.py --json` puis `--baseline` : l’option existe déjà dans V1.8, elle compare une mesure à une mesure antérieure mais ne restaure pas le fichier.
- Ajout, après `verifier` : `porte.py`, `fini.py` (3 alertes mobiles) et `contrat.py` (rendu des titres), et l’interdiction de déclarer soi-même « aucun bloquant ». Ces outils ne sont pas encore dans `scripts/` : voir `A-FAIRE-lot2.md`.
- Pour tenir la taille, trois phrases sont déplacées, mot pour mot, dans le bloc différé `BOUCLE-RECETTE` de `boucle.md` : « Une nouvelle rationale… », « Observe à taille réelle et au zoom… », « Travaille sobrement… ». Elles ne sont plus lues dans le cœur.

### Avant

```markdown
### 8. En regardant — boucle d’édition

La boucle commune est : **préparer → construire → observer → isoler le défaut dominant → modifier l’artefact ou la décision → observer à nouveau → comparer → décider**. La modification doit changer une relation visible, une tâche, une preuve, une contrainte ou une propriété de robustesse. Une nouvelle rationale, une variante décorative ou une reformulation de la trace ne constitue pas une correction. Observe à taille réelle et au zoom, pas seulement en vignette. Travaille sobrement : groupe les commandes ; écris le HTML une fois, puis retouche-le ; une version de la boucle se capture en une image (`parcours.py captures --version`) ; relance `verifier` seulement après un changement qui peut modifier un défaut. `check_render.py` bloque polices et images externes, sauf avec `--allow-external`.

**Revue sur capture** : quatre questions vérifiables sur l’image de la page entière (où va l’œil en premier ; le plus grand élément l’est-il à juste titre ; quelle section s’échangerait ; qu’enlèverait un directeur artistique). Une faiblesse de craft ouvre Gate C (`ACTION/GATE-C`). Détail : `SAVOIR/CRAFT/CFT-00`.

**Atelier sur capture.** Sur une surface `DIRECTION`, ou dès que la décision visuelle est ouverte, quel que soit le mode, après la première capture, au moins un tour, même en trace légère : lecture sans le texte, au bureau et au premier écran mobile ; test de retrait et d’intensification, où l’élément qui porte l’idée ne part pas, comparés à la version sur une planche ; défaut dominant corrigé et recapturé ; chaque version jugée contre l’esquisse retenue (`captures --version vN --contre ESQUISSE.html`), où l’idée doit se lire aussi vite. Il est requis dans le scope de B1b. Avant de livrer, la passe de finition, par lots, jusqu’à ce que `verifier` ne laisse aucun signal sans correction ni raison. Détail : `ACTION/ATELIER-EDITION`.
```

### Après

```markdown
### 8. En regardant — boucle d’édition

La boucle commune est : **préparer → construire → observer → isoler le défaut dominant → modifier l’artefact ou la décision → observer à nouveau → comparer → décider**. La modification doit changer une relation visible, une tâche, une preuve, une contrainte ou une propriété de robustesse. Une version de la boucle se capture en une image (`parcours.py captures --version`) ; relance `verifier` seulement après un changement qui peut modifier un défaut. Si un tour empire, reviens à la dernière version saine (`check_render.py --json`, puis `--baseline`). `check_render.py` bloque polices et images externes, sauf avec `--allow-external`.

**Revue sur capture** : quatre questions vérifiables sur l’image de la page entière (où va l’œil en premier ; le plus grand élément l’est-il à juste titre ; quelle section s’échangerait ; qu’enlèverait un directeur artistique). Une faiblesse de craft ouvre Gate C (`ACTION/GATE-C`). Détail : `SAVOIR/CRAFT/CFT-00`.

**Atelier sur capture.** Sur une surface `DIRECTION`, ou dès que la décision visuelle est ouverte, quel que soit le mode, après la première capture, au moins un tour, même en trace légère : lecture sans le texte, au bureau et au premier écran mobile ; test de retrait et d’intensification, où l’élément qui porte l’idée ne part pas, comparés à la version sur une planche ; défaut dominant corrigé et recapturé ; chaque version jugée contre l’esquisse retenue (`captures --version vN --contre ESQUISSE.html`), où l’idée doit se lire aussi vite. Il est requis dans le scope de B1b. Avant de livrer, la passe de finition, par lots, jusqu’à ce que `verifier` ne laisse aucun signal sans correction ni raison ; puis porte.py, fini.py (3 alertes mobiles) et contrat.py (rendu des titres). Ne déclare jamais « aucun bloquant » toi-même : recopie le verdict machine. Détail : `ACTION/ATELIER-EDITION`.
```

## Fichiers liés modifiés

| Fichier | Changement | Décision |
|---|---|---|
| `design/direction/cadrer.md` | bloc différé `CONTENU-SUITE` : la photo manquante ne devient ni emplacement « photo à fournir » ni consigne de prise de vue ; on compose sans elle et on la signale dans `## Manque`, note à part. La phrase « Le marquage est discret dans l’interface… » est gardée ; « explicite dans la réponse » devient « explicite dans la réponse, sous `## Manque` ». Reçoit les deux puces de brief déplacées du cœur. | règle 1 v1.13, D72 |
| `references/recettes.md` | recette `emplacement-photo` : le cadre, la légende « Photo à fournir » et le code HTML/CSS sont retirés ; composer sans la photo absente, la photo et la prise de vue vont dans `## Manque` ; vérification : aucun cadre vide, aucun « à fournir », aucune consigne de prise de vue. Le nom de la recette est gardé. | règle 1 v1.13, D72 |
| `design/savoir/images-et-sources.md` | l. 68 et ligne « Le vrai du client » du tableau : « emplacement marqué » devient `SANS-ASSET`, composer sans l’image absente, signalée dans `## Manque`. | règle 1 v1.13, D72 |
| `design/direction/diriger.md` | divergence compilée et détail `DIR-LEVIERS` : rangs et probabilités retirés ; trace « nomme les directions et le fait qui porte chacune » ; marques d’attente sur cinq directions/tirage et sur neuf ou sept lignes. La déclaration elle-même n’est pas modifiée. | D37 ; conflits 3 et 4 en attente |
| `design/savoir/qualite-creative.md` | « Classer » l’inventaire par rangs devient « Le plus évident » : l’avertissement sur la convergence et le test du concurrent restent, sans rangs. | D37 |
| `references/examples.md`, `guides/3-maitriser.md` | « idée : rang n » devient « idée : un fait de l’inventaire » (ou « le fait de l’inventaire qui la porte »). | D37 |
| `design/direction/boucle.md` | retour à la dernière version saine ; reçoit les trois phrases déplacées du §8. | règle 5 v1.13 |
| `design/produit/finition.md` | contrôle final : porte.py, fini.py, contrat.py ; verdict machine recopié. | règles 6 et 8 v1.13 |
| `scripts/validate_structure.py` | garde CORE-01 : la phrase exigée « tirées d’un fait de deuxième rang ou au-delà » devient « tirées d’un fait propre au sujet ». Sans cela, la validation échouait sur la nouvelle rédaction. | D37 |

## Laissé tel quel, à signaler

*Liste correspondant à 8be0941 ; voir la mise à jour D136.*

- `design/direction/diriger.md` l. 44 (« Pas de figuratif de mémoire ») : « un emplacement marqué » et « Sans photo, une atmosphère construite… vaut mieux qu’un aplat ou qu’un dessin ». Lié au conflit D134 (matière tirée, style d’abord), non tranché.
- `design/direction/diriger.md` l. 123 : « un asset manquant devient une route `CODE-NATIVE` ou `SANS-ASSET` ou un emplacement marqué ».
- `design/savoir/images-et-sources.md` l. 131 : même repli « ou un emplacement marqué » quand aucune variante générée n’est à la hauteur.
- `design/savoir/identite.md` l. 31 : « emplacement marqué » pour un signe figuratif complexe, pas pour une photo.
- §3 et §9 gardent « Ce qui manque pour la vraie version » comme titre des demandes ; `## Manque` est le titre de la note à part. Les deux coexistent.
- §3 garde « contenu plausible marqué comme exemple » pour les contenus texte manquants.

## Vérifications

- `python3 scripts/build_core.py --check` : skill conforme à sa compilation, budget 32 741 / 33 000 o.
- `python3 scripts/validate_structure.py` : seul échec `[DOC-03]`, aide de `scripts/regard.py` indisponible (`scipy` absent). Même échec sur la base non modifiée.
- Aucun outil de rendu lancé ; rien poussé ; `/workspace/dg777` non modifié.

## Diff brut des sources

```diff
diff --git a/design/direction/boucle.md b/design/direction/boucle.md
index c7c7cb9..a68ff34 100644
--- a/design/direction/boucle.md
+++ b/design/direction/boucle.md
@@ -22 +22 @@ Le `one-shot` est une branche raccourcie de la même discipline, jamais l’abse
-La boucle commune est : **préparer → construire → observer → isoler le défaut dominant → modifier l’artefact ou la décision → observer à nouveau → comparer → décider**. La modification doit changer une relation visible, une tâche, une preuve, une contrainte ou une propriété de robustesse. Une nouvelle rationale, une variante décorative ou une reformulation de la trace ne constitue pas une correction. Observe à taille réelle et au zoom, pas seulement en vignette. Travaille sobrement : groupe les commandes ; écris le HTML une fois, puis retouche-le ; une version de la boucle se capture en une image (`parcours.py captures --version`) ; relance `verifier` seulement après un changement qui peut modifier un défaut. `check_render.py` bloque polices et images externes, sauf avec `--allow-external`.
+La boucle commune est : **préparer → construire → observer → isoler le défaut dominant → modifier l’artefact ou la décision → observer à nouveau → comparer → décider**. La modification doit changer une relation visible, une tâche, une preuve, une contrainte ou une propriété de robustesse. Une version de la boucle se capture en une image (`parcours.py captures --version`) ; relance `verifier` seulement après un changement qui peut modifier un défaut. Si un tour empire, reviens à la dernière version saine (`check_render.py --json`, puis `--baseline`). `check_render.py` bloque polices et images externes, sauf avec `--allow-external`.
@@ -24,0 +25,4 @@ La boucle commune est : **préparer → construire → observer → isoler le d
+Observe à taille réelle et au zoom, pas seulement en vignette. Travaille sobrement : groupe les commandes ; écris le HTML une fois, puis retouche-le.
+
+Une nouvelle rationale, une variante décorative ou une reformulation de la trace ne constitue pas une correction.
+
diff --git a/design/direction/cadrer.md b/design/direction/cadrer.md
index 0b3a5a9..7ad1360 100644
--- a/design/direction/cadrer.md
+++ b/design/direction/cadrer.md
@@ -35,2 +34,0 @@ Cet ordre arbitre les priorités ; ce n’est pas un ordre de construction. La c
-- La réponse est une proposition, pas un compte rendu de cadrage ; le raisonnement de cadrage reste dans la trace.
-- Si une ligne ne peut modifier ni artefact, claim, preuve, limite ou décision, elle est omise ; `N/A-JUSTIFIED` reste réservé à une non-applicabilité réelle et justifiée selon ACTION.
@@ -41 +39 @@ Cet ordre arbitre les priorités ; ce n’est pas un ordre de construction. La c
-**Destination réelle sans contenu.** Si la surface sert un vrai commerce, service ou personne mais que ses contenus manquent (nom, offre, prix, horaires, adresse), remplis-la d’un contenu plausible **marqué comme exemple** plutôt que d’emplacements vides : elle doit se lire comme une page, pas comme un gabarit. Une mention discrète, en pied de page, dit ce qui est exemple ; le détail va dans la trace. L’action principale (commander, écrire, appeler, venir) reste fonctionnelle avec une valeur d’exemple marquée (numéro, adresse, lien) : une valeur inconnue ne la retire pas. Pour un produit fictif ou non encore construit, les fonctions, intégrations et conformités affirmées sont aussi des contenus d’exemple, marqués comme le nom et le prix.
+**Destination réelle sans contenu.** Si la surface sert un vrai commerce, service ou personne mais que ses contenus manquent (nom, offre, prix, horaires, adresse), remplis-la d’un contenu plausible **marqué comme exemple** plutôt que d’emplacements vides : elle doit se lire comme une page, pas comme un gabarit. Une mention discrète, en pied de page, dit ce qui est exemple ; le détail va dans la trace. L’action principale (commander, écrire, appeler, venir) reste fonctionnelle avec une valeur d’exemple marquée (numéro, adresse, lien) : une valeur inconnue ne la retire pas. Pour un produit fictif ou non encore construit, les fonctions, intégrations et conformités affirmées sont aussi des contenus d’exemple, marqués comme le nom et le prix. Une photo manquante : compose sans elle, sans emplacement « photo à fournir » ni consigne de prise de vue ; signale-la dans `## Manque`, note à part.
@@ -44 +42 @@ Cet ordre arbitre les priorités ; ce n’est pas un ordre de construction. La c
-Une photo manquante devient un emplacement conçu pour elle (recette `emplacement-photo` : ratio, cadrage voulu, légende, ton attendu, « photo à fournir »), jamais un objet codé qui la remplace : la page se conçoit pour ses vraies images.
+Prise de brief, deux règles du noyau déplacées ici pour tenir le budget : la réponse est une proposition, pas un compte rendu de cadrage ; le raisonnement de cadrage reste dans la trace. Si une ligne ne peut modifier ni artefact, claim, preuve, limite ou décision, elle est omise ; `N/A-JUSTIFIED` reste réservé à une non-applicabilité réelle et justifiée selon ACTION.
@@ -46 +44,3 @@ Une photo manquante devient un emplacement conçu pour elle (recette `emplacemen
-Le marquage est discret dans l’interface (« exemple », « à confirmer ») et explicite dans la réponse, qui liste ce qu’il faut fournir. Le marquage de vérité s’applique sans exception. Les valeurs d’exemple restent cohérentes avec le métier (unités, catégories, ordres de grandeur). Une fiction assumée, comme une affiche ou un récit, n’est pas une preuve ; un signe de preuve inventé (logo client, avis, chiffre, mention officielle) n’est jamais un décor.
+Une photo manquante ne devient ni un emplacement « photo à fournir » ni une consigne de prise de vue dans la page : compose sans elle, avec ce qui est vrai (texte, typographie, forme codée), et signale-la dans `## Manque`, note à part.
+
+Le marquage est discret dans l’interface (« exemple », « à confirmer ») ; ce qui manque est explicite dans la réponse, sous `## Manque`, qui liste ce qu’il faut fournir. Le marquage de vérité s’applique sans exception. Les valeurs d’exemple restent cohérentes avec le métier (unités, catégories, ordres de grandeur). Une fiction assumée, comme une affiche ou un récit, n’est pas une preuve ; un signe de preuve inventé (logo client, avis, chiffre, mention officielle) n’est jamais un décor.
diff --git a/design/direction/diriger.md b/design/direction/diriger.md
index 90d3c20..a5d1d5a 100644
--- a/design/direction/diriger.md
+++ b/design/direction/diriger.md
@@ -209 +209 @@ En `DIRECTION`, considère une **alternative située** lorsque la décision est
-[REQUIS PAR LE MODULE — premier écran, identité ou scène d’une surface `DIRECTION` dont la décision visuelle est ouverte ; pas pour un correctif local] **Diverger sur image**, avant le premier build : l’inventaire du sujet classé du plus évident au moins évident ; cinq directions avec leur probabilité et le rang du fait qui les porte, dont la modale (ta première idée astucieuse est la modale au second degré) ; puis lis l’étape ESQUISSES (`read_route.py --etape ESQUISSES --fichier esquisses.txt`) ; trois esquisses moins probables, tirées d’un fait de deuxième rang ou au-delà, chacune poussée avec sa propre source, en premier écran complet, aussi à 390 px pour un produit d’abord mobile ; choix sur la planche, face à la modale défendue en une ligne (ce qu’elle ferait de mieux pour ce sujet) et esquissée en vrai produit ; avant de construire la gardée, lis l’étape CONSTRUCTION ; puis atelier et `verifier`. Décision étroite : trois directions, une esquisse. Détail : `DIRECTION/DIVERGENCE`.
+[REQUIS PAR LE MODULE — premier écran, identité ou scène d’une surface `DIRECTION` dont la décision visuelle est ouverte ; pas pour un correctif local] **Diverger sur image**, avant le premier build : l’inventaire du sujet ; cinq directions, dont la modale (ta première idée astucieuse est la modale au second degré) ; puis lis l’étape ESQUISSES (`read_route.py --etape ESQUISSES --fichier esquisses.txt`) ; trois esquisses, tirées d’un fait propre au sujet, chacune poussée avec sa propre source, en premier écran complet, aussi à 390 px pour un produit d’abord mobile ; choix sur la planche, face à la modale défendue en une ligne (ce qu’elle ferait de mieux pour ce sujet) et esquissée en vrai produit ; avant de construire la gardée, lis l’étape CONSTRUCTION ; puis atelier et `verifier`. Décision étroite : trois directions, une esquisse. Détail : `DIRECTION/DIVERGENCE`. *(Cinq directions et tirage : en attente de décision.)*
@@ -215,3 +215,3 @@ En `DIRECTION`, considère une **alternative située** lorsque la décision est
-1. **Échantillonner.** Dresse d’abord l’inventaire du sujet (`SAVOIR/CRAFT/CFT-01`) et classe-le du plus évident au moins évident : le premier rang est ce que tout agent prendrait pour ce sujet. Écris ensuite cinq directions de premier écran, chacune avec la probabilité estimée qu’un modèle la produise pour ce brief et le rang du fait de l’inventaire qui la porte.
-   - La plus probable est le `MODAL` de `DIRECTION/CREATIVE-BOOT` ; la modale au second degré, l’idée astucieuse que tout agent trouverait, ne s’estime pas : c’est ta première idée astucieuse, écrite telle qu’elle vient avant les pistes ; elle ne gagne qu’en battant les autres ; les probabilités sont un ordre de grandeur, jamais une preuve de rareté ; le rang du fait dit d’où vient l’idée, mais ne mesure pas non plus sa rareté : un agent ne voit pas sa propre modale, d’où les sources par piste et les esquisses à armes égales ; un nom de produit inventé passe le même test. Sur un brief vague, pose d’abord une hypothèse de produit (public, promesse) et écris l’inventaire supposé dans la trace : la personne peut le corriger.
-   - Garde trois directions moins probables, dont une issue de `python3 scripts/parcours.py tirage`, chacune portée par un fait de deuxième rang ou au-delà et tirée d’une piste différente du sujet : ce qu’il produit, montré tel quel ; sa forme ou son deuxième attribut qui le signe (le plus saillant est déjà modal), agrandi, recadré ou devenu la structure ; son nom, dont les lettres portent une image ; son lieu ; son rituel ; son opposé ; une donnée qui lui est propre.
+1. **Échantillonner.** Dresse d’abord l’inventaire du sujet (`SAVOIR/CRAFT/CFT-01`). Écris ensuite cinq directions de premier écran, chacune avec le fait de l’inventaire qui la porte.
+   - La première est le `MODAL` de `DIRECTION/CREATIVE-BOOT` ; la modale au second degré est l’idée astucieuse que tout agent trouverait : c’est ta première idée astucieuse, écrite telle qu’elle vient avant les pistes ; elle ne gagne qu’en battant les autres ; un agent ne voit pas sa propre modale, d’où les sources par piste et les esquisses à armes égales ; un nom de produit inventé passe le même test. Sur un brief vague, pose d’abord une hypothèse de produit (public, promesse) et écris l’inventaire supposé dans la trace : la personne peut le corriger.
+   - Garde trois directions autres que la modale, dont une issue de `python3 scripts/parcours.py tirage`, chacune portée par un fait propre au sujet et tirée d’une piste différente du sujet : ce qu’il produit, montré tel quel ; sa forme ou son deuxième attribut qui le signe (le plus saillant est déjà modal), agrandi, recadré ou devenu la structure ; son nom, dont les lettres portent une image ; son lieu ; son rituel ; son opposé ; une donnée qui lui est propre.
@@ -232 +232 @@ Pour une identité de marque, les esquisses sont des signes en noir et la planch
-La suite de la page se construit comme une séquence, dans la direction gardée : avant d’en bâtir la première section, écris-la en une ligne (`BIBLIOTHEQUE/SEQUENCE`), puis vérifie-la sur la page réduite de `verifier`. Cette procédure tient lieu d’alternative située et de premier tour d’atelier. En trace légère, la ligne « modal, trame et parti » nomme les directions, leurs probabilités et le rang du fait qui les porte, la source de chaque esquisse, la défense de la modale, les marqueurs relevés, la planche, le choix, qui l’a fait (auteur du rendu, personne ou absent) et sa raison, la branche gardée ; en décision étroite, l’élément imposé et l’axe resté ouvert.
+La suite de la page se construit comme une séquence, dans la direction gardée : avant d’en bâtir la première section, écris-la en une ligne (`BIBLIOTHEQUE/SEQUENCE`), puis vérifie-la sur la page réduite de `verifier`. Cette procédure tient lieu d’alternative située et de premier tour d’atelier. En trace légère, la ligne « modal, trame et parti » nomme les directions et le fait qui porte chacune, la source de chaque esquisse, la défense de la modale, les marqueurs relevés, la planche, le choix, qui l’a fait (auteur du rendu, personne ou absent) et sa raison, la branche gardée ; en décision étroite, l’élément imposé et l’axe resté ouvert.
@@ -236 +236 @@ La suite de la page se construit comme une séquence, dans la direction gardée
-[REQUIS PAR LE MODULE — surface `DIRECTION`, ou surface `STANDARD` ou `ITER` dont la décision visuelle est ouverte] **Déclarer la direction** avant de construire la suite : `DIRECTION`, `VISION`, `REGISTRE` (une base et un modificateur pris dans au moins deux dimensions du registre (composition, matière, représentation, époque et culture, densité, interaction, voix)), `NIVEAU` (avec l’expression attendue : sobre, affirmée ou expressive), `ASSET`, `COMPOSANT`, `FINITION`, `MOUVEMENT`, `MOBILE`, en mots qui se vérifient sur capture. Après la capture, chaque ligne est vue ou se corrige. Détail : `DIRECTION/DIVERGENCE`.
+[REQUIS PAR LE MODULE — surface `DIRECTION`, ou surface `STANDARD` ou `ITER` dont la décision visuelle est ouverte] **Déclarer la direction** avant de construire la suite : `DIRECTION`, `VISION`, `REGISTRE` (une base et un modificateur pris dans au moins deux dimensions du registre (composition, matière, représentation, époque et culture, densité, interaction, voix)), `NIVEAU` (avec l’expression attendue : sobre, affirmée ou expressive), `ASSET`, `COMPOSANT`, `FINITION`, `MOUVEMENT`, `MOBILE`, en mots qui se vérifient sur capture. Après la capture, chaque ligne est vue ou se corrige. Détail : `DIRECTION/DIVERGENCE`. *(Neuf ou sept lignes : en attente de décision.)*
diff --git a/design/produit/finition.md b/design/produit/finition.md
index 8979d2b..ca39508 100644
--- a/design/produit/finition.md
+++ b/design/produit/finition.md
@@ -41 +41 @@ Une couleur de marque, une contrainte de contenu ou une construction technique s
-**Atelier sur capture.** Sur une surface `DIRECTION`, ou dès que la décision visuelle est ouverte, quel que soit le mode, après la première capture, au moins un tour, même en trace légère : lecture sans le texte, au bureau et au premier écran mobile ; test de retrait et d’intensification, où l’élément qui porte l’idée ne part pas, comparés à la version sur une planche ; défaut dominant corrigé et recapturé ; chaque version jugée contre l’esquisse retenue (`captures --version vN --contre ESQUISSE.html`), où l’idée doit se lire aussi vite. Il est requis dans le scope de B1b. Avant de livrer, la passe de finition, par lots, jusqu’à ce que `verifier` ne laisse aucun signal sans correction ni raison. Détail : `ACTION/ATELIER-EDITION`.
+**Atelier sur capture.** Sur une surface `DIRECTION`, ou dès que la décision visuelle est ouverte, quel que soit le mode, après la première capture, au moins un tour, même en trace légère : lecture sans le texte, au bureau et au premier écran mobile ; test de retrait et d’intensification, où l’élément qui porte l’idée ne part pas, comparés à la version sur une planche ; défaut dominant corrigé et recapturé ; chaque version jugée contre l’esquisse retenue (`captures --version vN --contre ESQUISSE.html`), où l’idée doit se lire aussi vite. Il est requis dans le scope de B1b. Avant de livrer, la passe de finition, par lots, jusqu’à ce que `verifier` ne laisse aucun signal sans correction ni raison ; puis porte.py, fini.py (3 alertes mobiles) et contrat.py (rendu des titres). Ne déclare jamais « aucun bloquant » toi-même : recopie le verdict machine. Détail : `ACTION/ATELIER-EDITION`.
diff --git a/design/savoir/images-et-sources.md b/design/savoir/images-et-sources.md
index b96b06e..6df2787 100644
--- a/design/savoir/images-et-sources.md
+++ b/design/savoir/images-et-sources.md
@@ -68 +68 @@ La profondeur de recherche augmente par déclencheur : confiance ou erreur coût
-Si ces requêtes ne donnent rien d’honnête, passe à la route suivante du rôle (« Routes par rôle », ci-dessous) ; au bout des routes, retiens `SANS-ASSET` ou un emplacement marqué, et dis-le (`DIRECTION/VISUAL_TARGET`).
+Si ces requêtes ne donnent rien d’honnête, passe à la route suivante du rôle (« Routes par rôle », ci-dessous) ; au bout des routes, retiens `SANS-ASSET` : compose sans l’image absente et signale-la dans `## Manque` (`DIRECTION/VISUAL_TARGET`).
@@ -76 +76 @@ Si ces requêtes ne donnent rien d’honnête, passe à la route suivante du rô
-| **Le vrai du client** : son produit, son lieu, son plat, son équipe (preuve produit, contenu) | 1. `FOURNI`, demandé à la prise de brief · 2. `CODE-NATIVE` si le produit est numérique (interface, donnée) · 3. emplacement marqué | Une image trouvée ou générée présentée comme celle du client |
+| **Le vrai du client** : son produit, son lieu, son plat, son équipe (preuve produit, contenu) | 1. `FOURNI`, demandé à la prise de brief · 2. `CODE-NATIVE` si le produit est numérique (interface, donnée) · 3. `SANS-ASSET` : composer sans, signalé dans `## Manque` | Une image trouvée ou générée présentée comme celle du client |
diff --git a/design/savoir/qualite-creative.md b/design/savoir/qualite-creative.md
index 27cc469..f383ad8 100644
--- a/design/savoir/qualite-creative.md
+++ b/design/savoir/qualite-creative.md
@@ -106 +106 @@ Un principe récité sans conséquence visible est du théâtre procédural.
-**Classer.** Range ensuite l’inventaire du plus évident au moins évident. Le premier rang est ce que tout agent prendrait pour ce sujet (pour un fleuriste, les fleurs ; pour une boulangerie, le pain) : des agents qui lisent le même brief dressent le même inventaire, et le premier rang les fait converger. L’idée gardée vient d’un fait de deuxième rang ou au-delà, sauf si le premier gagne sur la planche (`DIRECTION/DIVERGENCE`) ; la trace dit de quel rang elle vient.
+**Le plus évident.** Ce que tout agent prendrait pour ce sujet (pour un fleuriste, les fleurs ; pour une boulangerie, le pain) fait converger les agents qui lisent le même brief : méfie-toi de l’idée qui en part, et passe-la au test du concurrent. La trace dit de quel fait vient l’idée gardée.
diff --git a/guides/3-maitriser.md b/guides/3-maitriser.md
index 5cf3f83..b208c2f 100644
--- a/guides/3-maitriser.md
+++ b/guides/3-maitriser.md
@@ -121 +121 @@ DIRECTION DÉCLARÉE ET THÈSE: « [nom tiré du sujet] » : la preuve du produi
-MODAL, TRAME ET PARTI: titre centré, sous-titre, deux boutons, trois cartes de bénéfices ; trame promesse → bénéfices → preuve → contact, rompue : la preuve ouvre la page ; s’écarter pour la première scène seulement ; idée : rang 2 de l’inventaire ; choisi par : auteur du rendu
+MODAL, TRAME ET PARTI: titre centré, sous-titre, deux boutons, trois cartes de bénéfices ; trame promesse → bénéfices → preuve → contact, rompue : la preuve ouvre la page ; s’écarter pour la première scène seulement ; idée : un fait de l’inventaire ; choisi par : auteur du rendu
diff --git a/references/examples.md b/references/examples.md
index 2d1b01b..4c04690 100644
--- a/references/examples.md
+++ b/references/examples.md
@@ -45 +45 @@ DIRECTION DÉCLARÉE ET THÈSE: « [nom tiré du sujet] » : [vision en une phra
-MODAL, TRAME ET PARTI: photo pleine largeur, titre centré, trois cartes « nos services » ; trame héros → services → avis → contact, rompue : l’objet de preuve ouvre la page ; s’écarter pour la première scène seulement, garder la navigation et le contact attendus ; marqueur relevé : [nom], gardé par l’atelier contre une variante sans lui ; idée : fait de rang 2 de l’inventaire, contre la modale défendue ; structure `GRID/HIERARCHICAL`, profil `STYLE/EDITORIAL_PRECISION` ; choisi par : auteur du rendu, sur la planche
+MODAL, TRAME ET PARTI: photo pleine largeur, titre centré, trois cartes « nos services » ; trame héros → services → avis → contact, rompue : l’objet de preuve ouvre la page ; s’écarter pour la première scène seulement, garder la navigation et le contact attendus ; marqueur relevé : [nom], gardé par l’atelier contre une variante sans lui ; idée : un fait de l’inventaire, contre la modale défendue ; structure `GRID/HIERARCHICAL`, profil `STYLE/EDITORIAL_PRECISION` ; choisi par : auteur du rendu, sur la planche
@@ -64 +64 @@ DIRECTION DÉCLARÉE ET THÈSE: « [nom tiré du sujet] » : [vision en une phra
-MODAL, TRAME ET PARTI: [ce que n’importe quelle IA produirait : structure, palette, typographie, assets] ; trame [l’ordre attendu], rompue : [le premier objet] ouvre la page ; s’écarter pour [ce qui sert la thèse], garder [ce qui sert l’usage] ; idée : rang [n] de l’inventaire ; modale défendue : [ce qu’elle ferait de mieux pour ce sujet] ; structure [`GRID/…`, `SCENE/…` ou `SUPPORT/…`] et profil [`STYLE/…` ou mélange] ; choisi par : [auteur du rendu, personne ou absent]
+MODAL, TRAME ET PARTI: [ce que n’importe quelle IA produirait : structure, palette, typographie, assets] ; trame [l’ordre attendu], rompue : [le premier objet] ouvre la page ; s’écarter pour [ce qui sert la thèse], garder [ce qui sert l’usage] ; idée : [le fait de l’inventaire qui la porte] ; modale défendue : [ce qu’elle ferait de mieux pour ce sujet] ; structure [`GRID/…`, `SCENE/…` ou `SUPPORT/…`] et profil [`STYLE/…` ou mélange] ; choisi par : [auteur du rendu, personne ou absent]
@@ -83 +83 @@ DIRECTION DÉCLARÉE ET THÈSE: « [nom tiré du sujet] » : [vision en une phra
-MODAL, TRAME ET PARTI: [grille de vignettes uniforme] ; trame [attendue], gardée : la collection se parcourt d’abord ; le profil transforme la matière, le rythme et le traitement des pièces, pas la structure ; idée : rang 2 de l’inventaire, le traitement des pièces ; structure `GRID/MODULAR`, profil `STYLE/COLLAGE_ASSEMBLY` ; choisi par : la personne, entre deux esquisses
+MODAL, TRAME ET PARTI: [grille de vignettes uniforme] ; trame [attendue], gardée : la collection se parcourt d’abord ; le profil transforme la matière, le rythme et le traitement des pièces, pas la structure ; idée : le traitement des pièces ; structure `GRID/MODULAR`, profil `STYLE/COLLAGE_ASSEMBLY` ; choisi par : la personne, entre deux esquisses
diff --git a/references/recettes.md b/references/recettes.md
index ee100c6..108b684 100644
--- a/references/recettes.md
+++ b/references/recettes.md
@@ -371 +371 @@ tabs.forEach(t => t.addEventListener('click', () => tabs.forEach(x => {
-**Problème.** Sans photo réelle du lieu, du produit ou des personnes, la page remplace l’image par un objet codé (étiquette, tableau, dessin) qui la déguise, ou laisse un rectangle gris qui fait gabarit. Un vrai studio fait l’inverse : il compose la page pour ses photos à venir.
+**Problème.** Sans photo réelle du lieu, du produit ou des personnes, la page risque de montrer un cadre vide, une mention « photo à fournir » ou une consigne de prise de vue : elle se lit comme un chantier.
@@ -375 +375 @@ tabs.forEach(t => t.addEventListener('click', () => tabs.forEach(x => {
-**Procédé.** Un cadre au ratio du futur cliché, à la place et à l’échelle qu’aura la photo ; un fond du ton dominant attendu, pris dans la palette ; une légende de prise de vue (sujet, cadrage, lumière) ; une mention discrète « photo à fournir ». Le cadre est décrit comme l’image attendue, pour la lecture d’écran. Aucune fausse photo, aucune icône d’appareil, aucun objet codé à la place.
+**Procédé.** Compose sans la photo absente : la page se lit finie, sans emplacement vide, sans « photo à fournir » et sans consigne de prise de vue. La place prévue pour l’image porte ce qui est vrai : le texte réel, la typographie, une forme ou une matière codée au service de l’idée. La photo qui manque, et la prise de vue à faire, vont dans `## Manque`, note à part, jamais dans la page livrée. Aucune fausse photo, aucune image trouvée ou générée présentée comme celle du client.
@@ -377,17 +377 @@ tabs.forEach(t => t.addEventListener('click', () => tabs.forEach(x => {
-```html
-<figure class="emplacement-photo" style="--ratio: 4 / 5; --ratio-mobile: 1; --ton: #8a7b6a">
-  <div class="cadre" role="img" aria-label="Photo à fournir : l’établi de l’atelier, lumière du matin, un vélo sur le pied"></div>
-  <figcaption><span class="consigne">Photo à fournir</span> L’établi, lumière du matin, cadrage serré sur les mains et l’outil.</figcaption>
-</figure>
-<style>
-.emplacement-photo { margin: 0; container-type: inline-size }
-.emplacement-photo .cadre { aspect-ratio: var(--ratio); background: var(--ton);
-  background-image: linear-gradient(160deg, rgb(255 255 255 / .10), transparent 60%);
-  box-shadow: inset 0 0 0 1px rgb(0 0 0 / .08) }
-.emplacement-photo figcaption { font-size: .8rem; margin-top: .5rem; opacity: .75 }
-.emplacement-photo .consigne { font-weight: 600; margin-right: .4em }
-@container (max-width: 420px) { .emplacement-photo .cadre { aspect-ratio: var(--ratio-mobile, var(--ratio)) } }
-</style>
-```
-
-**La direction décide.** Le ratio, la place et l’échelle de chaque photo, le ton attendu, la consigne de prise de vue ; la mise en page reste celle qu’aura la page avec ses photos.
+**La direction décide.** Ce qui occupe la place de l’image absente, et comment la page accueillera la vraie photo quand elle arrivera ; cette intention reste dans la note.
@@ -395 +379 @@ tabs.forEach(t => t.addEventListener('click', () => tabs.forEach(x => {
-**Vérifier.** À 1440 et 390 px, le cadre garde son ratio et sa place ; il est décrit pour la lecture d’écran ; la page ne contient aucune image qui se donne pour une vraie photo du client.
+**Vérifier.** À 1440 et 390 px, aucun cadre vide, aucune mention « à fournir », aucune consigne de prise de vue ; la page ne contient aucune image qui se donne pour une vraie photo du client (`fini.py`).
diff --git a/scripts/validate_structure.py b/scripts/validate_structure.py
index af0767a..41de179 100644
--- a/scripts/validate_structure.py
+++ b/scripts/validate_structure.py
@@ -827 +827 @@ CORE_FLOOR = [("python3 scripts/read_route.py --mode MODE", "activation de la li
-              ("tirées d’un fait de deuxième rang ou au-delà", "idée tirée d’un fait de deuxième rang de l’inventaire classé"),
+              ("tirées d’un fait propre au sujet", "idée tirée d’un fait propre au sujet (sans rang, D37)"),
```


---


# Lot 1 — §3 contenu absent (`3659746`)

Commit `3659746` « Lot 1 : §3 contenu absent aligné sur la règle 1 ». Trois fichiers, une ligne chacun : `SKILL.md`, `design/direction/cadrer.md`, `design/direction/premier-objet.md`.

**Avant.** Pour une destination réelle sans contenu, le §3 disait de remplir la page d’un contenu plausible **marqué comme exemple**, et de garder l’action principale fonctionnelle avec une valeur d’exemple marquée.

**Après.** Rien d’inventé, même marqué comme exemple : seuls le fourni et le sourcé s’affichent comme vrais. Composer sans, sans emplacement vide, et lister dans `## Manque`. Sans canal fourni, l’action principale est retirée. Un produit fictif ou non encore construit, déclaré comme tel, peut porter des contenus d’exemple marqués visiblement « données d’exemple ».

Le diff brut reste dans le bundle (`base-v18.bundle`, historique jusqu’à `c68501b`).

# Lot 1 — divergence combinée (§4)

Base : commit `3659746` « Lot 1 : §3 contenu absent aligné sur la règle 1 ». Le §3 de ce commit n’est pas touché.

Décision de Junior du 1/1/2027 à 16h16 : divergence combinée.

## §4

Taille : 1730 o avant, 1729 o après (-1). SKILL.md : 32867 o avant, 32866 o après (budget 33 000).

**Raisons.**
- De V1.8 : inventaire du sujet, cinq directions écrites d’une ligne, modale comprise, chacune d’un fait propre au sujet (D37 : pas de rangs ni de probabilités).
- De la v4, D130 : l’idée se choisit sur texte, avant tout rendu. Avec une personne, elle choisit, après au plus 1-2 questions fermées si une idée est conditionnelle (D129). Sans personne, une idée sans condition, « choisie sans humain, non vérifiée », avec les deux suivantes ; « plafond limité par le brief » si aucune ne part d’un fait propre à la maison.
- Ensuite deux premiers écrans à armes égales : l’idée retenue et l’ordinaire bien fait (la modale défendue). Plus trois esquisses.
- À l’écran, on vérifie seulement que l’idée tient (visible, sans défaut du plancher) ; sinon l’idée suivante, puis l’ordinaire (D130, D135).
- Le tirage devient facultatif.
- La marque « Cinq directions et tirage : en attente de décision » est retirée, ce conflit étant tranché. « Neuf ou sept lignes : en attente de décision » reste sur la déclaration, inchangée.
- Pour tenir la taille, le cœur ne donne plus le chemin `--fichier esquisses.txt` ni le lieu de la liste ; le lieu de la liste (trace légère, ligne « modal, trame et parti ») est écrit dans le détail `DIRECTION/DIVERGENCE`.
- Formulation raccourcie dans le cœur : « chacune d’un fait propre au sujet » au lieu de « chacune tirée d’un fait propre au sujet ».

### Avant

```markdown
### 4. Avant de construire — diverger, puis déclarer la direction

[REQUIS PAR LE MODULE — premier écran, identité ou scène d’une surface `DIRECTION` dont la décision visuelle est ouverte ; pas pour un correctif local] **Diverger sur image**, avant le premier build : l’inventaire du sujet ; cinq directions, dont la modale (ta première idée astucieuse est la modale au second degré) ; puis lis l’étape ESQUISSES (`read_route.py --etape ESQUISSES --fichier esquisses.txt`) ; trois esquisses, tirées d’un fait propre au sujet, chacune poussée avec sa propre source, en premier écran complet, aussi à 390 px pour un produit d’abord mobile ; choix sur la planche, face à la modale défendue en une ligne (ce qu’elle ferait de mieux pour ce sujet) et esquissée en vrai produit ; avant de construire la gardée, lis l’étape CONSTRUCTION ; puis atelier et `verifier`. Décision étroite : trois directions, une esquisse. Détail : `DIRECTION/DIVERGENCE`. *(Cinq directions et tirage : en attente de décision.)*

[REQUIS PAR LE MODULE — surface `DIRECTION`, ou surface `STANDARD` ou `ITER` dont la décision visuelle est ouverte] **Déclarer la direction** avant de construire la suite : `DIRECTION`, `VISION`, `REGISTRE` (une base et un modificateur pris dans au moins deux dimensions du registre (composition, matière, représentation, époque et culture, densité, interaction, voix)), `NIVEAU` (avec l’expression attendue : sobre, affirmée ou expressive), `ASSET`, `COMPOSANT`, `FINITION`, `MOUVEMENT`, `MOBILE`, en mots qui se vérifient sur capture. Après la capture, chaque ligne est vue ou se corrige. Détail : `DIRECTION/DIVERGENCE`. *(Neuf ou sept lignes : en attente de décision.)*
```

### Après

```markdown
### 4. Avant de construire — diverger, puis déclarer la direction

[REQUIS PAR LE MODULE — premier écran, identité ou scène d’une surface `DIRECTION` dont la décision visuelle est ouverte ; pas pour un correctif local] **Diverger, puis choisir sur texte**, avant tout rendu : inventaire du sujet ; cinq directions d’une ligne, modale comprise, chacune d’un fait propre au sujet ; tirage facultatif. La personne choisit (1-2 questions fermées si une idée est conditionnelle) ; sans personne, choisis une idée sans condition, « choisie sans humain, non vérifiée », avec les deux suivantes ; « plafond limité par le brief » si aucune ne part d’un fait propre à la maison. Puis lis l’étape ESQUISSES ; deux premiers écrans à armes égales, idée retenue et ordinaire bien fait (modale défendue). À l’écran, vérifie que l’idée tient (visible, sans défaut du plancher) ; sinon l’idée suivante, puis l’ordinaire. Lis l’étape CONSTRUCTION ; atelier, `verifier`. Détail : `DIRECTION/DIVERGENCE`.

[REQUIS PAR LE MODULE — surface `DIRECTION`, ou surface `STANDARD` ou `ITER` dont la décision visuelle est ouverte] **Déclarer la direction** avant de construire la suite : `DIRECTION`, `VISION`, `REGISTRE` (une base et un modificateur pris dans au moins deux dimensions du registre (composition, matière, représentation, époque et culture, densité, interaction, voix)), `NIVEAU` (avec l’expression attendue : sobre, affirmée ou expressive), `ASSET`, `COMPOSANT`, `FINITION`, `MOUVEMENT`, `MOBILE`, en mots qui se vérifient sur capture. Après la capture, chaque ligne est vue ou se corrige. Détail : `DIRECTION/DIVERGENCE`. *(Neuf ou sept lignes : en attente de décision.)*
```

## Fichiers liés

| Fichier | Changement |
|---|---|
| `design/direction/diriger.md` | Détail `DIRECTION/DIVERGENCE` : titre « Diverger, puis choisir sur texte » ; cinq directions d’une ligne ; liste dans la trace, ligne « modal, trame et parti » ; tirage facultatif ; la modale sert d’ordinaire bien fait ; étape 2 réécrite : choix sur texte (D130, D129), deux premiers écrans à armes égales (idée retenue I, ordinaire A), vérification à l’écran et repli (D130, D135) ; décision étroite, identité, trace et moment de la déclaration alignés. |
| `design/savoir/identite.md` | « Diverger » : les deux rendus sont l’idée retenue et l’ordinaire ; l’idée se choisit sur texte, l’écran vérifie seulement qu’elle tient. Renvoi au nouveau titre. |
| `gouvernance/pipeline.md` | Comparaison d’abord sur texte, puis deux premiers écrans ; « rendu sur planche » remplacé. |
| `design/savoir/connexions.md` | « se retient sur la planche, face à la modale » devient l’idée choisie sur texte, vérifiée à l’écran face à l’ordinaire. Renvoi au nouveau titre. |
| `agent/chemins.md` | « divergence sur image » devient « divergence combinée ». |
| `guides/glossaire.md` | Entrée « Divergence combinée » ; modale au second degré ; tirage facultatif. |
| `references/examples.md` | Trace : liste des directions écrites, choix par la personne sur texte ou « choisie sans humain, non vérifiée », vérification à l’écran. |
| `scripts/parcours.py` | Textes seulement, logique inchangée : `tirage` et `chantier` disent le tirage facultatif ; gabarit de trace sans probabilités ni rang ; le signal de trace cherche « fait » au lieu de « rang » (reste de D37, lot 1). |
| `scripts/test_parcours.py` | P25 et P92 alignés sur les phrases actuelles (sans probabilité ni rang). |
| `scripts/validate_structure.py` | Gardes CORE-01 alignées : fait propre au sujet, modale défendue comme ordinaire, deux écrans à armes égales, ESQUISSES, CONSTRUCTION ; la garde « aussi à 390 px » du cœur est remplacée par « idée choisie sur texte avant tout rendu » (le 390 px reste dans le détail). |

Non modifiés : l’étape ESQUISSES (`agent/chemins.md`, « une fois les directions écrites », routes de structure et de style) ne parle pas de trois esquisses ; `design/formes/choisir.md` et `qualite-creative.md` CFT-01 non plus.

## Vérifications

- `build_core.py --check` : conforme, 32 866 / 33 000 o.
- `validate_structure.py` : seul échec DOC-03 (scipy absent), préexistant.
- `test_parcours.py` : la mention initiale « passe » était inexacte. L’audit a relevé P136 et l’arrêt du test de `emplacement-photo` ; tests adaptés par D136, suite complète à relancer en fin de lot. Avant ce lot, trois cas échouaient depuis le lot 1 (P25, P88, P92 : phrases de rang et de probabilité) ; ils sont corrigés ici.
- `validate_all.py` s’arrête sur deux points venus du lot 1 : `A-FAIRE-lot2.md` compté comme fichier inattendu, et `references/recettes.md` renvoie à `fini.py`, pas encore copié.

## Diff brut des fichiers liés

```diff
diff --git a/agent/chemins.md b/agent/chemins.md
index f4442df..59220ab 100644
--- a/agent/chemins.md
+++ b/agent/chemins.md
@@ -215,7 +215,7 @@ Les blocs `RUN-*` donnent l’entrée, la sortie et le contrôle minimal de chaq
 
 **Entrée.** Identité, surface de marque, premier contact ou hypothèse de direction autonome.
 
-**Faire.** Exécuter le pipeline `ACTION/PIPELINE-DIRECTION` : divergence sur image pour un premier écran ouvert (`DIRECTION/DIVERGENCE`), ailleurs alternative située lorsque nécessaire, ancre utile, `DIRECTION/VISUAL_TARGET`, spec, checkpoint si nécessaire, build de la première scène significative, `ACTION/VISUAL_PROOF`, capture et comparaison. La première scène significative doit être présentable par défaut : elle porte déjà la direction, la hiérarchie, la typographie, la composition, la palette, la matière ou l’asset pertinent, les composants authored nécessaires et un niveau de finition suffisant pour juger la proposition comme un objet réel plutôt qu’un wireframe générique. Les détails sans rôle produit restent exclus. Lorsque la direction est nouvelle, ambiguë ou exposée à la convergence générique, le sourcing Web ou documentaire est recommandé ; s’il soutient un claim, une tendance, une provenance ou une décision non fondée en mémoire, il devient une ancre à ouvrir, dater, borner et transformer.
+**Faire.** Exécuter le pipeline `ACTION/PIPELINE-DIRECTION` : divergence combinée pour un premier écran ouvert (`DIRECTION/DIVERGENCE`), ailleurs alternative située lorsque nécessaire, ancre utile, `DIRECTION/VISUAL_TARGET`, spec, checkpoint si nécessaire, build de la première scène significative, `ACTION/VISUAL_PROOF`, capture et comparaison. La première scène significative doit être présentable par défaut : elle porte déjà la direction, la hiérarchie, la typographie, la composition, la palette, la matière ou l’asset pertinent, les composants authored nécessaires et un niveau de finition suffisant pour juger la proposition comme un objet réel plutôt qu’un wireframe générique. Les détails sans rôle produit restent exclus. Lorsque la direction est nouvelle, ambiguë ou exposée à la convergence générique, le sourcing Web ou documentaire est recommandé ; s’il soutient un claim, une tendance, une provenance ou une décision non fondée en mémoire, il devient une ancre à ouvrir, dater, borner et transformer.
 
 **Sortie.** Paquet `DIRECTION` d’`ACTION/CLOSE-PACKAGE`. En trace légère (`ACTION/HANDOFF`), la réponse visible et la trace légère en tiennent lieu. Pour chaque ancrage mobilisé, distinguer si nécessaire son rôle de direction, de production ou de vérification, les attributs retenus et rejetés, la transformation effectuée et les limites de transfert ; une référence Web n’est ni une preuve de réussite, ni une autorisation de copie.
 
diff --git a/design/direction/diriger.md b/design/direction/diriger.md
index a5d1d5a..c96f327 100644
--- a/design/direction/diriger.md
+++ b/design/direction/diriger.md
@@ -206,30 +206,32 @@ Avant de diverger, situe la première idée sur les axes de position de `SAVOIR/
 En `DIRECTION`, considère une **alternative située** lorsque la décision est ouverte et qu’une position différente peut raisonnablement modifier le choix. Elle doit répondre à un public, un JTBD, une contrainte ou une opportunité distincte. Ses leviers sont les axes de `SAVOIR/CRAFT/CFT-02` ; sa matérialisation, sa trace selon le niveau retenu et sa comparaison suivent `ACTION/PIPELINE-DIRECTION` (étapes 3 et 7).
 
 <!-- noyau:début DIR-LEVIERS-LIGNE -->
-[REQUIS PAR LE MODULE — premier écran, identité ou scène d’une surface `DIRECTION` dont la décision visuelle est ouverte ; pas pour un correctif local] **Diverger sur image**, avant le premier build : l’inventaire du sujet ; cinq directions, dont la modale (ta première idée astucieuse est la modale au second degré) ; puis lis l’étape ESQUISSES (`read_route.py --etape ESQUISSES --fichier esquisses.txt`) ; trois esquisses, tirées d’un fait propre au sujet, chacune poussée avec sa propre source, en premier écran complet, aussi à 390 px pour un produit d’abord mobile ; choix sur la planche, face à la modale défendue en une ligne (ce qu’elle ferait de mieux pour ce sujet) et esquissée en vrai produit ; avant de construire la gardée, lis l’étape CONSTRUCTION ; puis atelier et `verifier`. Décision étroite : trois directions, une esquisse. Détail : `DIRECTION/DIVERGENCE`. *(Cinq directions et tirage : en attente de décision.)*
+[REQUIS PAR LE MODULE — premier écran, identité ou scène d’une surface `DIRECTION` dont la décision visuelle est ouverte ; pas pour un correctif local] **Diverger, puis choisir sur texte**, avant tout rendu : inventaire du sujet ; cinq directions d’une ligne, modale comprise, chacune d’un fait propre au sujet ; tirage facultatif. La personne choisit (1-2 questions fermées si une idée est conditionnelle) ; sans personne, choisis une idée sans condition, « choisie sans humain, non vérifiée », avec les deux suivantes ; « plafond limité par le brief » si aucune ne part d’un fait propre à la maison. Puis lis l’étape ESQUISSES ; deux premiers écrans à armes égales, idée retenue et ordinaire bien fait (modale défendue). À l’écran, vérifie que l’idée tient (visible, sans défaut du plancher) ; sinon l’idée suivante, puis l’ordinaire. Lis l’étape CONSTRUCTION ; atelier, `verifier`. Détail : `DIRECTION/DIVERGENCE`.
 <!-- noyau:fin DIR-LEVIERS-LIGNE -->
 
 <!-- différé:début DIR-LEVIERS -->
-**Diverger sur image.** [REQUIS PAR LE MODULE — premier écran, identité ou scène d’une surface `DIRECTION` dont la décision visuelle est ouverte ; pas pour un correctif local] Avant le premier build :
+**Diverger, puis choisir sur texte.** [REQUIS PAR LE MODULE — premier écran, identité ou scène d’une surface `DIRECTION` dont la décision visuelle est ouverte ; pas pour un correctif local] Avant tout rendu :
 
-1. **Échantillonner.** Dresse d’abord l’inventaire du sujet (`SAVOIR/CRAFT/CFT-01`). Écris ensuite cinq directions de premier écran, chacune avec le fait de l’inventaire qui la porte.
-   - La première est le `MODAL` de `DIRECTION/CREATIVE-BOOT` ; la modale au second degré est l’idée astucieuse que tout agent trouverait : c’est ta première idée astucieuse, écrite telle qu’elle vient avant les pistes ; elle ne gagne qu’en battant les autres ; un agent ne voit pas sa propre modale, d’où les sources par piste et les esquisses à armes égales ; un nom de produit inventé passe le même test. Sur un brief vague, pose d’abord une hypothèse de produit (public, promesse) et écris l’inventaire supposé dans la trace : la personne peut le corriger.
-   - Garde trois directions autres que la modale, dont une issue de `python3 scripts/parcours.py tirage`, chacune portée par un fait propre au sujet et tirée d’une piste différente du sujet : ce qu’il produit, montré tel quel ; sa forme ou son deuxième attribut qui le signe (le plus saillant est déjà modal), agrandi, recadré ou devenu la structure ; son nom, dont les lettres portent une image ; son lieu ; son rituel ; son opposé ; une donnée qui lui est propre.
+1. **Échantillonner.** Dresse d’abord l’inventaire du sujet (`SAVOIR/CRAFT/CFT-01`). Écris ensuite cinq directions de premier écran, une ligne chacune, dont la modale, chacune avec le fait de l’inventaire qui la porte. La liste vit dans la trace légère, ligne « modal, trame et parti ».
+   - La première est le `MODAL` de `DIRECTION/CREATIVE-BOOT` ; la modale au second degré est l’idée astucieuse que tout agent trouverait : c’est ta première idée astucieuse, écrite telle qu’elle vient avant les pistes ; elle sert d’ordinaire bien fait, rendu à côté de l’idée retenue ; un agent ne voit pas sa propre modale, d’où les sources par piste et les deux écrans à armes égales ; un nom de produit inventé passe le même test. Sur un brief vague, pose d’abord une hypothèse de produit (public, promesse) et écris l’inventaire supposé dans la trace : la personne peut le corriger.
+   - Les autres directions sont portées chacune par un fait propre au sujet et tirées d’une piste différente du sujet : ce qu’il produit, montré tel quel ; sa forme ou son deuxième attribut qui le signe (le plus saillant est déjà modal), agrandi, recadré ou devenu la structure ; son nom, dont les lettres portent une image ; son lieu ; son rituel ; son opposé ; une donnée qui lui est propre. Le tirage (`python3 scripts/parcours.py tirage`) est facultatif : une source possible de directions, pas une étape imposée.
    - Chacune passe le test du lien : le procédé dit une idée du sujet, il ne décore pas.
    - **Une piste se traduit en marque, en contenu ou en détail**, jamais en costume de l’objet : l’objet imprimé du monde du sujet (ticket, étiquette, horaire, carte) nourrit un détail, il ne déguise pas le rendu en document (`DIRECTION/STANDARD`, « Un vrai produit d’abord »).
    - **Une source par piste.** Pour chaque direction gardée, cherche ensuite ses propres références à partir de son fait, pas de la catégorie (`parcours.py references` avec les mots du fait) ; au moins une recherche hors du domaine, dans le monde du fait (pour un boulanger : un carnet de fournées, un four, un ticket de pesée, plutôt qu’une autre boulangerie). Les références de calibration (`DIRECTION/STANDARD`, « Calibrer le niveau ») disent le niveau ; elles ne donnent pas l’idée.
-   - Chacune nomme aussi son registre (voir `REGISTRE` ci-dessous) ; les trois gardées diffèrent de la modale et entre elles sur au moins deux dimensions du registre (composition, matière, représentation, époque et culture, densité, interaction, voix), pas seulement par l’idée.
+   - Chacune nomme aussi son registre (voir `REGISTRE` ci-dessous) ; les directions diffèrent de la modale et entre elles sur au moins deux dimensions du registre (composition, matière, représentation, époque et culture, densité, interaction, voix), pas seulement par l’idée.
    - Un sujet ancré dans un lieu se calibre par ses références locales, pas par un registre « luxe » importé (`SAVOIR/SOURCE`, « Calibration culturelle »).
    - Une donnée calculée devenue image est une piste parmi d’autres, pas le défaut (inventaire : `SAVOIR/CRAFT/CFT-01`).
-2. **Esquisser là où le produit vit, à armes égales, puis choisir sur la planche.** Avant la planche, chaque esquisse, la modale comprise, reçoit ce que reçoit la plus aboutie : sa source, l’élément qui porte son idée poussé au niveau d’expression déclaré (ligne `NIVEAU`), sa voix typographique, sa matière si elle en a une. Une esquisse qui perd faute d’avoir été poussée n’a pas été éprouvée : pousse-la, ou dis pourquoi elle ne peut pas l’être ; `planche.py` signale une page nettement plus plate que les autres. Rends les trois en premier écran complet, même contenu, à 1440 px, et aussi à 390 px pour un produit d’abord mobile (une application) ; corrige sur capture les défauts de mise en page avant de juger. Assemble la planche avec la modale en référence (l’existant s’il y en a un, sinon la modale, esquissée au même niveau que les trois autres et comme la ferait un bon studio : l’idiome de la catégorie parfaitement tenu, avec ses emplacements d’image) : `python3 scripts/planche.py planche.png modale.html a.html b.html c.html --bureau-seul` (sans `--bureau-seul` pour un produit d’abord mobile : la planche montre aussi le mobile). Avant de juger, défends la modale en une ligne, ce qu’elle ferait de mieux pour ce sujet, et esquisse-la sous cet angle : une modale bâclée est une victoire facile. Une esquisse ne l’emporte que si elle bat à la vue la modale ainsi défendue ; sinon garde la modale et dis pourquoi. La planche juge deux questions : laquelle passe pour un produit fini de son genre, et laquelle se distingue sans cesser de l’être ; une esquisse qui se lit comme une démonstration de concept perd, sauf si le brief l’appelle. Une voix typographique jugée modale suit la même règle : elle part en perdant sur la planche, pas sur son étiquette. Ce choix est celui de l’agent : il choisit une branche, il ne prouve rien ; l’atelier éprouve ensuite la branche gardée. La planche est jointe à la réponse : la personne voit les directions écartées et peut réorienter. Nomme ce que la retenue perd. Pour un produit d’abord au bureau, la recomposition à 390 px se construit ensuite sur la seule direction gardée ; si son idée ne tient pas en mobile, reviens à la planche.
+2. **Choisir sur texte, puis rendre deux premiers écrans à armes égales.** L’idée se choisit sur la liste écrite, avant tout rendu (D130). Avec une personne : elle choisit ; pour une idée qui demande un fait absent du brief, pose au plus une ou deux questions fermées (D129). Sans personne : choisis parmi les idées sans condition et écris « choisie sans humain, non vérifiée » avec les deux idées suivantes ; si aucune idée ne part d’un fait propre à la maison, ajoute « plafond limité par le brief ». Les idées conditionnelles non retenues et leurs questions vont dans la réponse.
+   Puis lis l’étape ESQUISSES (`read_route.py --etape ESQUISSES --fichier esquisses.txt`) et rends seulement deux premiers écrans, à armes égales : l’idée retenue (I) et l’ordinaire bien fait (A, la modale défendue en une ligne : ce qu’elle ferait de mieux pour ce sujet). Chacun reçoit ce que reçoit l’autre : sa source, l’élément qui porte son idée poussé au niveau d’expression déclaré (ligne `NIVEAU`), sa voix typographique, sa matière si elle en a une ; `planche.py` signale une page nettement plus plate que l’autre. Premier écran complet, même contenu, à 1440 px, et aussi à 390 px pour un produit d’abord mobile ; corrige sur capture les défauts de mise en page avant de juger. Planche : `python3 scripts/planche.py planche.png ordinaire.html idee.html --bureau-seul` (sans `--bureau-seul` pour un produit d’abord mobile).
+   À l’écran, on ne rechoisit pas au goût : vérifie seulement que l’idée tient, c’est-à-dire qu’elle est visible et sans défaut du plancher (D130, D135). Si elle échoue, repli sur l’idée suivante de la liste, rendue à la place de I ; l’ordinaire seulement si ce repli échoue aussi. Une idée visible et sans défaut du plancher n’est pas écartée parce que l’ordinaire plaît davantage. Les deux écrans sont joints à la réponse. Pour un produit d’abord au bureau, la recomposition à 390 px se construit ensuite sur la direction gardée ; si son idée ne tient pas en mobile, repli comme ci-dessus.
 3. **Éprouver sur capture.** L’atelier (`ACTION/ATELIER-EDITION`) sur la retenue : lecture sans le texte, test de retrait et d’intensification, défaut dominant.
 4. **Mesurer avant de montrer.** Le parcours par défaut, `python3 scripts/parcours.py verifier page.html --foyer SÉLECTEUR --action SÉLECTEUR` sur la version gardée : recette à toutes ses largeurs, regard (attention, foyer, contraste sur le fond réel, marqueurs de vague), captures @2x, signaux de finition et planche de mouvement, en une fiche ; `--refs DOSSIER` la met à côté des références. Pendant la boucle : `parcours.py captures page.html --version v2` ; `verifier` revient sur la version à livrer.
 
-**Décision étroite.** Si la marque, la structure ou l’asset principal sont imposés et ne laissent ouvert qu’un axe de position (`SAVOIR/CRAFT/CFT-02`), écris trois directions (la modale et deux autres), esquisse la plus forte des deux et compare-la à la modale sur la planche ; les étapes 3 et 4 restent dues. Un brief court ou vague n’est pas une décision étroite.
+**Décision étroite.** Si la marque, la structure ou l’asset principal sont imposés et ne laissent ouvert qu’un axe de position (`SAVOIR/CRAFT/CFT-02`), écris trois directions (la modale et deux autres), choisis sur texte, puis rends l’idée retenue et la modale comme ci-dessus ; les étapes 3 et 4 restent dues. Un brief court ou vague n’est pas une décision étroite.
 
-Pour une identité de marque, les esquisses sont des signes en noir et la planche d’épreuve d’identité (`SAVOIR/IDENTITY`) s’ajoute à celle des écrans.
+Pour une identité de marque, les deux rendus sont des signes en noir et la planche d’épreuve d’identité (`SAVOIR/IDENTITY`) s’ajoute à celle des écrans.
 
-La suite de la page se construit comme une séquence, dans la direction gardée : avant d’en bâtir la première section, écris-la en une ligne (`BIBLIOTHEQUE/SEQUENCE`), puis vérifie-la sur la page réduite de `verifier`. Cette procédure tient lieu d’alternative située et de premier tour d’atelier. En trace légère, la ligne « modal, trame et parti » nomme les directions et le fait qui porte chacune, la source de chaque esquisse, la défense de la modale, les marqueurs relevés, la planche, le choix, qui l’a fait (auteur du rendu, personne ou absent) et sa raison, la branche gardée ; en décision étroite, l’élément imposé et l’axe resté ouvert.
+La suite de la page se construit comme une séquence, dans la direction gardée : avant d’en bâtir la première section, écris-la en une ligne (`BIBLIOTHEQUE/SEQUENCE`), puis vérifie-la sur la page réduite de `verifier`. Cette procédure tient lieu d’alternative située et de premier tour d’atelier. En trace légère, la ligne « modal, trame et parti » nomme les cinq directions écrites et le fait qui porte chacune, les idées conditionnelles, le choix sur texte, qui l’a fait (la personne, ou « choisie sans humain, non vérifiée » avec les deux idées suivantes) et sa raison, la source de chaque écran rendu, la défense de la modale, la vérification à l’écran et le repli éventuel, les marqueurs relevés, la branche gardée ; en décision étroite, l’élément imposé et l’axe resté ouvert.
 <!-- différé:fin DIR-LEVIERS -->
 
 <!-- noyau:début DIR-DECLARATION-LIGNE -->
@@ -237,7 +239,7 @@ La suite de la page se construit comme une séquence, dans la direction gardée
 <!-- noyau:fin DIR-DECLARATION-LIGNE -->
 
 <!-- différé:début DIR-DECLARATION -->
-**Déclarer la direction.** [REQUIS PAR LE MODULE — surface `DIRECTION`, ou surface `STANDARD` ou `ITER` dont la décision visuelle est ouverte] Avant de construire la suite (après la planche ; sans divergence, avant le premier build), nomme ce que tu vas faire :
+**Déclarer la direction.** [REQUIS PAR LE MODULE — surface `DIRECTION`, ou surface `STANDARD` ou `ITER` dont la décision visuelle est ouverte] Avant de construire la suite (après le choix de l’idée ; sans divergence, avant le premier build), nomme ce que tu vas faire :
 
 ```text
 DIRECTION — un nom court tiré du sujet (« Piste de relais »), pas un adjectif.
diff --git a/design/savoir/connexions.md b/design/savoir/connexions.md
index 523271a..559e8cb 100644
--- a/design/savoir/connexions.md
+++ b/design/savoir/connexions.md
@@ -100,7 +100,7 @@ Une condition établie peut appeler la contribution utile ; une relation déjà
 
 **Condition et décision.** Une relation visuelle reste ouverte : présence, caractère ou crédibilité doivent être construits. Aucun défaut observé n’est requis pour préparer cette relation.
 
-**Sources.** `DIRECTION/CREATIVE-BOOT` ; `DIRECTION/VISUAL_TARGET` ; `DIRECTION/DIVERGENCE` (diverger sur image) ; `SAVOIR/CRAFT/CFT-00` ; `SAVOIR/CRAFT/CFT-01` (inventaire du sujet et phrase d’idée) ; `SAVOIR/CRAFT/CFT-06` (écriture et contenu) ; `SAVOIR/STYLE` ; `BIBLIOTHEQUE/SELECT` ; `BIBLIOTHEQUE/CONTRACTS`.
+**Sources.** `DIRECTION/CREATIVE-BOOT` ; `DIRECTION/VISUAL_TARGET` ; `DIRECTION/DIVERGENCE` (diverger, puis choisir sur texte) ; `SAVOIR/CRAFT/CFT-00` ; `SAVOIR/CRAFT/CFT-01` (inventaire du sujet et phrase d’idée) ; `SAVOIR/CRAFT/CFT-06` (écriture et contenu) ; `SAVOIR/STYLE` ; `BIBLIOTHEQUE/SELECT` ; `BIBLIOTHEQUE/CONTRACTS`.
 
 **Intervention et effet attendu.** Relier promesse et objet de preuve à une masse, un rythme, une voix, une matière, un contenu ou un comportement concret ; préparer le premier objet complet avec les qualités prioritaires utiles.
 
@@ -108,7 +108,7 @@ Une condition établie peut appeler la contribution utile ; une relation déjà
 
 **Moyens et limites.** Le bilan FABRICATION conserve moyens réels et plafonds par couche. Une photographie absente n’est pas remplacée par une image présentée comme celle d’un produit réel.
 
-**Observation et réexamen.** Prévoir présence, spécificité et résolution dans l’objet entier ; l’effet reste attendu avant observation, et un premier écran se retient sur la planche, face à la modale ; le registre déclaré se vérifie par ses marqueurs sur la capture, le mouvement déclaré sur la planche de mouvement. Réexaminer après changement de promesse, contenu, direction ou moyens.
+**Observation et réexamen.** Prévoir présence, spécificité et résolution dans l’objet entier ; l’effet reste attendu avant observation, et un premier écran suit l’idée choisie sur texte, vérifiée à l’écran face à l’ordinaire (la modale) ; le registre déclaré se vérifie par ses marqueurs sur la capture, le mouvement déclaré sur la planche de mouvement. Réexaminer après changement de promesse, contenu, direction ou moyens.
 
 ### C08 — Élément vers ensemble
 
diff --git a/design/savoir/identite.md b/design/savoir/identite.md
index ac157f9..5de4b16 100644
--- a/design/savoir/identite.md
+++ b/design/savoir/identite.md
@@ -24,13 +24,13 @@ Pour une démonstration ou une proposition, le signe et le nom se marquent comme
 
 ### Construire le signe
 
-1. **Partir du sujet.** L’idée vient des pistes du noyau (« Diverger sur image ») : ce que le sujet produit, son deuxième attribut qui le signe (le plus saillant est déjà modal), son nom et ses lettres, son lieu, son rituel, l’objet imprimé de son monde. Le littéral (la tasse pour un café, l’appareil photo pour un photographe) est l’étiquette d’une catégorie, pas une marque : il ne gagne qu’en battant les autres pistes.
+1. **Partir du sujet.** L’idée vient des pistes du noyau (« Diverger, puis choisir sur texte ») : ce que le sujet produit, son deuxième attribut qui le signe (le plus saillant est déjà modal), son nom et ses lettres, son lieu, son rituel, l’objet imprimé de son monde. Le littéral (la tasse pour un café, l’appareil photo pour un photographe) est l’étiquette d’une catégorie, pas une marque : il ne gagne qu’en battant les autres pistes.
 2. **Choisir le type de signe par l’usage.** Une marque verbale suffit quand le nom est court et porte la différence ; un monogramme ou un symbole quand la marque vivra souvent en petit (application, avatar, tampon) ; la combinaison quand les deux usages coexistent.
 3. **Dessiner en noir d’abord**, en formes simples, sur une grille et des proportions nommées (module, épaisseur de trait, rayon). La couleur vient après, quand la forme tient seule ; si elle ne tient qu’en couleur, la couleur fait le travail de la forme.
 4. **Composer la marque verbale** dans une police ouverte choisie pour la voix, puis la régler à la main : approche des paires, alignements optiques, un détail propre au nom si la thèse le demande. Une police modifiée garde sa licence (`SAVOIR/TOOLS/MOYENS`).
 5. **Rester dans la portée de l’agent.** Un signe géométrique, typographique ou construit se code en SVG et s’éprouve sur rendu. Un signe figuratif complexe ne se dessine pas de mémoire (« Pas de figuratif de mémoire », noyau) : génération dirigée marquée, ou emplacement marqué, avec la limite dite.
 
-**Diverger.** Les esquisses de la planche sont des signes en noir, au même niveau, à côté de la modale : ce que tout agent ferait pour ce brief (l’initiale dans un cercle, le pictogramme littéral, le dégradé à la mode). Une esquisse ne l’emporte qu’en battant la modale à la vue, et à 32 px comme en grand.
+**Diverger.** Les deux rendus sont des signes en noir, au même niveau, l’idée retenue et l’ordinaire (la modale) : ce que tout agent ferait pour ce brief (l’initiale dans un cercle, le pictogramme littéral, le dégradé à la mode). L’idée se choisit sur texte ; à l’écran, on vérifie seulement qu’elle tient, visible et sans défaut du plancher, à 32 px comme en grand (`DIRECTION/DIVERGENCE`).
 
 ### Éprouver le signe
 
diff --git a/gouvernance/pipeline.md b/gouvernance/pipeline.md
index 2fd625e..45a3559 100644
--- a/gouvernance/pipeline.md
+++ b/gouvernance/pipeline.md
@@ -18,7 +18,7 @@ La branche `one-shot` est une exécution raccourcie de cette même boucle, jamai
 
 Lorsque la décision est ouverte, formule des positions distinctes sur les axes pertinents de `SAVOIR/CRAFT/CFT-02`, l’émotion traduite en levier visuel ; pour la structure, sur les axes de tension de `BIBLIOTHEQUE/TENSION`.
 
-Pour un premier écran, une identité ou une scène dont la décision visuelle est ouverte, les positions se comparent sur image : directions verbalisées, esquisses sur une planche, là où le produit vit, la modale en référence, à la mesure de ce qui reste ouvert (`DIRECTION/DIVERGENCE`, « Diverger sur image »). Hors de ce cas, il n’existe aucun quota de directions : une position retenue et une alternative située suffisent lorsque le risque dominant et les tensions sont déjà clairs.
+Pour un premier écran, une identité ou une scène dont la décision visuelle est ouverte, les positions se comparent d’abord sur texte : cinq directions écrites, choix de l’idée sur texte, puis deux premiers écrans à armes égales, l’idée retenue et l’ordinaire (la modale), là où le produit vit, à la mesure de ce qui reste ouvert (`DIRECTION/DIVERGENCE`, « Diverger sur image »). Hors de ce cas, il n’existe aucun quota de directions : une position retenue et une alternative située suffisent lorsque le risque dominant et les tensions sont déjà clairs.
 
 La projection `creative_direction_set` de `gouvernance/schemas/production_contracts.schema.json` est conditionnelle : elle décrit une comparaison lorsqu’une décision ouverte et une alternative plausible la rendent utile. Si elle est produite, au moins deux positions distinctes matérialisent cette comparaison ; aucun plafond de directions n’est imposé. Ce minimum de structure du contrat ne demande ni variantes ni builds supplémentaires aux autres runs. Les qualités prioritaires de CREATIVE-BOOT sont un foyer de construction distinct du nombre de positions.
 
@@ -32,7 +32,7 @@ Une émotion n’est une direction que lorsqu’elle change une décision visibl
 
 Le déclenchement appartient à `DIRECTION/DIVERGENCE` et les leviers à `SAVOIR/CRAFT/CFT-02`. En trace complète, avant le build, la trace du run (retrouvable par `trace_locator`) nomme la position retenue, l’alternative considérée, la raison de son niveau de matérialisation et la preuve attendue ; la projection JSON ne porte pas ce paquet (voir `ACTION/RUN_CARD`). En trace légère, la première proposition nomme l’alternative écartée (checkpoint, étape 7).
 
-Matérialise l’alternative seulement au niveau nécessaire pour comparer la décision : phrase, schéma, cible ou rendu ; pour un premier écran à décision visuelle ouverte, ce niveau est le rendu sur planche. Ne construis pas une variante qui ne peut modifier aucune décision. Si aucune alternative située ne change raisonnablement le choix, note cette condition et passe à la spec après avoir nommé la raison.
+Matérialise l’alternative seulement au niveau nécessaire pour comparer la décision : phrase, schéma, cible ou rendu ; pour un premier écran à décision visuelle ouverte, ce niveau est le texte des directions, puis les deux premiers écrans. Ne construis pas une variante qui ne peut modifier aucune décision. Si aucune alternative située ne change raisonnablement le choix, note cette condition et passe à la spec après avoir nommé la raison.
 
 ### 4. Produire la spec visuelle
 
diff --git a/guides/glossaire.md b/guides/glossaire.md
index 905ff53..bc78828 100644
--- a/guides/glossaire.md
+++ b/guides/glossaire.md
@@ -29,9 +29,9 @@ Trois groupes : [le design](#les-mots-du-design), [le travail](#les-mots-du-trav
 | **Premier objet** | L’élément qui rend la direction visible et utile dans la première proposition : objet, scène, composant, interaction ou relation de contenu. |
 | **Défaut dominant** | Le défaut qui pèse le plus sur la qualité perçue ou sur l’usage ; c’est lui qu’on corrige en premier. |
 | **Boucle d’amélioration** | Après la première proposition : regarder le rendu réel, isoler le défaut dominant, modifier le rendu, regarder de nouveau et décider. Une critique écrite seule ne corrige rien. |
-| **Divergence sur image (planche)** | Pour un premier écran dont la décision visuelle est ouverte : plusieurs directions, tirées chacune d’une piste différente du sujet (sa forme, son nom, son lieu, son rituel, son opposé…), esquissées là où le produit vit, puis comparées côte à côte sur une planche, la modale en référence, avant d’en retenir une ; moins d’esquisses quand un seul axe reste ouvert ([direction divergente, déclenchement](../design/direction/diriger.md#directiondivergence--direction-divergente-déclenchement), `scripts/planche.py`). |
-| **Modale au second degré** | L’idée astucieuse que tout agent trouverait pour ce brief, au-delà du défaut visible. Nommée, elle ne gagne qu’en battant les autres directions ([direction divergente, déclenchement](../design/direction/diriger.md#directiondivergence--direction-divergente-déclenchement)). |
-| **Tirage** | `python3 scripts/parcours.py tirage` tire au sort deux pistes du sujet et une dimension de registre ; l’une des trois esquisses en part et passe le même test du lien que les autres ([direction divergente, déclenchement](../design/direction/diriger.md#directiondivergence--direction-divergente-déclenchement)). |
+| **Divergence combinée** | Pour un premier écran dont la décision visuelle est ouverte : cinq directions écrites d’une ligne, dont la modale, chacune d’un fait propre au sujet ; l’idée se choisit sur texte, puis deux premiers écrans à armes égales, l’idée retenue et l’ordinaire bien fait (la modale) ; à l’écran, on vérifie que l’idée tient, sinon repli sur l’idée suivante, puis sur l’ordinaire ; trois directions écrites en décision étroite ([direction divergente, déclenchement](../design/direction/diriger.md#directiondivergence--direction-divergente-déclenchement), `scripts/planche.py`). |
+| **Modale au second degré** | L’idée astucieuse que tout agent trouverait pour ce brief, au-delà du défaut visible. Nommée, elle sert d’ordinaire bien fait, rendu à côté de l’idée retenue ([direction divergente, déclenchement](../design/direction/diriger.md#directiondivergence--direction-divergente-déclenchement)). |
+| **Tirage** | `python3 scripts/parcours.py tirage` tire au sort deux pistes du sujet et une dimension de registre ; c’est une source facultative de directions, pas une étape imposée ; une direction qui en part passe le même test du lien que les autres ([direction divergente, déclenchement](../design/direction/diriger.md#directiondivergence--direction-divergente-déclenchement)). |
 | **Leviers** | `python3 scripts/parcours.py leviers tension,précision` sert, avant le build, les leviers de départ et le piège réflexe des pôles de caractère choisis (un par paire, deux au plus), avec l’ordre de composition ; des points de départ, jamais des mesures ([traduire un caractère en leviers](../design/formes/choisir.md#bibliothequeread--responsabilités-et-convention-de-route)). |
 | **Déclaration de direction** | Avant de construire la suite, l’agent nomme la direction (un nom tiré du sujet), sa vision en une phrase, son registre d’expression et son mouvement, puis la cible concrète, dont chaque ligne est ensuite marquée vue ou non vue sur la capture ; c’est une intention, que la capture confirme ou non ([direction divergente, déclenchement](../design/direction/diriger.md#directiondivergence--direction-divergente-déclenchement)). |
 | **Cible concrète** | Les six dernières lignes de la déclaration (niveau, asset, composant, finition, mouvement, mobile), écrites avec des mots qui se vérifient sur la capture ; après la capture, chaque ligne est marquée vue ou non vue ([direction divergente, déclenchement](../design/direction/diriger.md#directiondivergence--direction-divergente-déclenchement)). |
diff --git a/references/examples.md b/references/examples.md
index 4c04690..69f51d1 100644
--- a/references/examples.md
+++ b/references/examples.md
@@ -42,7 +42,7 @@ Les crochets marquent ce que chaque run tire de son propre brief : l’exemple n
 ```text
 RUN: DIRECTION · décision : la première scène de l’atelier · risque : page de services interchangeable · preuve : planche, atelier, `parcours.py verifier` (recette à 1440, 768 et 390 px) · arrêt : aucun défaut bloquant, action au premier écran
 DIRECTION DÉCLARÉE ET THÈSE: « [nom tiré du sujet] » : [vision en une phrase] ; registre : [base et modificateur, deux marqueurs] ; expression : [sobre, affirmée ou expressive] ; mouvement : [le moment orchestré, ou « aucun » et sa raison] ; lignes non vues : [aucune, ou celles qui restent] ; [ce que le client veut savoir] → [objet de preuve, composant codé, contenus marqués « exemple »] → [le geste attendu]
-MODAL, TRAME ET PARTI: photo pleine largeur, titre centré, trois cartes « nos services » ; trame héros → services → avis → contact, rompue : l’objet de preuve ouvre la page ; s’écarter pour la première scène seulement, garder la navigation et le contact attendus ; marqueur relevé : [nom], gardé par l’atelier contre une variante sans lui ; idée : un fait de l’inventaire, contre la modale défendue ; structure `GRID/HIERARCHICAL`, profil `STYLE/EDITORIAL_PRECISION` ; choisi par : auteur du rendu, sur la planche
+MODAL, TRAME ET PARTI: photo pleine largeur, titre centré, trois cartes « nos services » ; trame héros → services → avis → contact, rompue : l’objet de preuve ouvre la page ; s’écarter pour la première scène seulement, garder la navigation et le contact attendus ; marqueur relevé : [nom], gardé par l’atelier contre une variante sans lui ; directions écrites : [les cinq, une ligne chacune] ; idée : un fait de l’inventaire, contre la modale défendue ; structure `GRID/HIERARCHICAL`, profil `STYLE/EDITORIAL_PRECISION` ; choisi par : la personne, sur texte ; à l’écran : l’idée tient
 PLAFOND, ESSAIS ET CONTENUS MARQUÉS: typographie et couleur au plafond (polices libres atteintes et vues sur capture, palette choisie pour la thèse) ; références : [deux ateliers réels ouverts, ce que chacun change dans le build] ; photos : vrai commerce, génération non autorisée, donc route SANS-ASSET assumée, l’objet codé porte la scène, aucune fausse photo ni vélo dessiné de mémoire ; tarifs, horaires et numéro marqués « exemple »
 DÉFAUT DOMINANT RESTANT: aucun bloquant ; ce qui retient : [l’objet de preuve] ; ce qui reste générique : [une partie ordinaire] ; geste de `SAVOIR/STATE` appliqué et recapturé : [son nom], ou l’atelier qui a conservé
 PROCHAINE PREUVE: vrais tarifs, horaires et numéro intégrés, puis capture mobile
@@ -61,7 +61,7 @@ Comme plus haut, les crochets marquent ce que chaque run tire de son propre brie
 ```text
 RUN: DIRECTION · décision : la première scène de [ce service] · risque : page générique · preuve : planche, atelier, `parcours.py verifier` · arrêt : premier objet lu en premier, aucun défaut bloquant
 DIRECTION DÉCLARÉE ET THÈSE: « [nom tiré du sujet] » : [vision en une phrase] ; registre : [base et modificateur] ; expression : [sobre, affirmée ou expressive] ; mouvement : [le moment orchestré, ou « aucun » et sa raison] ; lignes non vues : [aucune, ou celles qui restent] ; [ce que la personne veut savoir] → [premier objet tiré du produit] → [premier geste]
-MODAL, TRAME ET PARTI: [ce que n’importe quelle IA produirait : structure, palette, typographie, assets] ; trame [l’ordre attendu], rompue : [le premier objet] ouvre la page ; s’écarter pour [ce qui sert la thèse], garder [ce qui sert l’usage] ; idée : [le fait de l’inventaire qui la porte] ; modale défendue : [ce qu’elle ferait de mieux pour ce sujet] ; structure [`GRID/…`, `SCENE/…` ou `SUPPORT/…`] et profil [`STYLE/…` ou mélange] ; choisi par : [auteur du rendu, personne ou absent]
+MODAL, TRAME ET PARTI: [ce que n’importe quelle IA produirait : structure, palette, typographie, assets] ; trame [l’ordre attendu], rompue : [le premier objet] ouvre la page ; s’écarter pour [ce qui sert la thèse], garder [ce qui sert l’usage] ; idée : [le fait de l’inventaire qui la porte] ; modale défendue : [ce qu’elle ferait de mieux pour ce sujet] ; structure [`GRID/…`, `SCENE/…` ou `SUPPORT/…`] et profil [`STYLE/…` ou mélange] ; choisi par : [la personne, sur texte, ou « choisie sans humain, non vérifiée » avec les deux idées suivantes] ; à l’écran : [l’idée tient, ou repli et sa raison]
 PLAFOND, ESSAIS ET CONTENUS MARQUÉS: [couches au plafond, et l’essai fait pour chacune] ; données fictives marquées « exemple »
 DÉFAUT DOMINANT RESTANT: aucun bloquant ; [le premier objet] remplace [l’élément attendu du modal] (paire v1/v1b : le premier geste est lu en premier) ; ce qui reste générique : [les états secondaires] ; geste de `SAVOIR/STATE` appliqué et recapturé : [son nom]
 PROCHAINE PREUVE: parcours clavier et lecteur d’écran du premier objet
diff --git a/scripts/parcours.py b/scripts/parcours.py
index 445462d..ce43039 100644
--- a/scripts/parcours.py
+++ b/scripts/parcours.py
@@ -2672,7 +2672,7 @@ _ETIQUETTE = re.compile(r"^\s*(?:<!--\s*)?(?:[-*>]\s+)?(?:\*\*)?(" + "|".join(re
                         + r")(?:\*\*)?\s*:(?:\*\*)?\s*(.*)$")
 _ENVISAGE = re.compile(r"envisag|à appliquer|à essayer", re.I)
 _CHOISI = re.compile(r"choisi(?:e)? par\s*:", re.I)
-_RANG = re.compile(r"\brang\b", re.I)
+_RANG = re.compile(r"\bfaits?\b", re.I)
 _STRUCTURE = re.compile(r"\b(?:GRID|SCENE|SUPPORT)/[A-Z_]+")
 _PROFIL = re.compile(r"\bSTYLE/[A-Z_]+|\bmélange\b", re.I)
 _APPLIQUE = re.compile(r"appliqu|recaptur|conserv|tranch", re.I)
@@ -2699,7 +2699,7 @@ def chantier(dossier: Path, poles: str | None = None) -> tuple[str, Path]:
             tir += f" Structure non tirée ({exc})."
     except Exception as exc:
         tir = f"Tirage indisponible ({exc})."
-    detail += ["## Tirage", tir, "Une des esquisses part de ce tirage (idée, grille et profil) et passe le test du lien comme les autres.", "",
+    detail += ["## Tirage", tir, "Tirage facultatif : une source possible de directions, pas une étape imposée ; une direction qui en part passe le test du lien comme les autres.", "",
                "## Étapes de lecture (DIRECTION)",
                "- une fois les directions écrites : python3 scripts/read_route.py --etape ESQUISSES --fichier esquisses.txt",
                "- avant le premier build de la direction gardée : python3 scripts/read_route.py --etape CONSTRUCTION --fichier construction.txt", ""]
@@ -2717,7 +2717,7 @@ def chantier(dossier: Path, poles: str | None = None) -> tuple[str, Path]:
         gabarit.write_text("\n".join([
             "RUN: [mode, décision, risque, capacités de l'environnement]",
             "DIRECTION DÉCLARÉE ET THÈSE: [nom, registre, expression (sobre, affirmée ou expressive), mouvement, vision ; promesse → objet de preuve → geste]",
-            "MODAL, TRAME ET PARTI: [modale et sa défense en une ligne, première idée astucieuse, directions avec leurs probabilités, le rang du fait et la source de chacune, planche, choix et raison ; structure GRID/…, SCENE/… ou SUPPORT/… et profil STYLE/… de la gardée ; choisi par : à remplir]",
+            "MODAL, TRAME ET PARTI: [cinq directions écrites et le fait qui porte chacune, modale et sa défense en une ligne, choix sur texte et qui l’a fait, deux écrans rendus, vérification à l’écran et repli éventuel ; structure GRID/…, SCENE/… ou SUPPORT/… et profil STYLE/… de la gardée ; choisi par : à remplir]",
             "PLAFOND, ESSAIS ET CONTENUS MARQUÉS: [plafond atteint, essai par couche, contenus d'exemple]",
             "DÉFAUT DOMINANT RESTANT: [à remplir après la dernière capture]",
             "PROCHAINE PREUVE: [à remplir]"]) + "\n", encoding="utf-8")
@@ -2768,8 +2768,8 @@ def controle_trace(texte: str) -> tuple[list[str], list[str]]:
             signaux.append(f"{n}: (ligne {i}) ne nomme pas la structure (`GRID/…`, `SCENE/…` ou `SUPPORT/…`) et le profil (`STYLE/…` ou un mélange) "
                            "de la direction gardée : choisis-les dans l'étape ESQUISSES (`read_route.py --etape ESQUISSES`), sinon la composition se fait de mémoire.")
         if n == "MODAL, TRAME ET PARTI" and not _RANG.search(contenu):
-            signaux.append(f"{n}: (ligne {i}) ne dit pas de quel rang de l'inventaire vient l'idée gardée (« rang 2 ») : la probabilité est "
-                           "un ordre de grandeur, le rang se vérifie (`DIRECTION/DIVERGENCE`) ; sans objet en décision étroite.")
+            signaux.append(f"{n}: (ligne {i}) ne dit pas de quel fait de l'inventaire vient l'idée gardée : "
+                           "la trace nomme le fait propre au sujet (`DIRECTION/DIVERGENCE`) ; sans objet en décision étroite.")
         if n == "DIRECTION DÉCLARÉE ET THÈSE" and not _EXPRESSION.search(contenu):
             signaux.append(f"{n}: (ligne {i}) ne dit pas l'expression attendue (« sobre », « affirmée » ou « expressive ») : "
                            "elle borne l'intensification de l'atelier (ligne `NIVEAU` de la déclaration, `DIRECTION/DIVERGENCE`).")
@@ -2922,7 +2922,7 @@ def main(argv=None) -> int:
         except Exception as exc:
             structure = f"Structure non tirée : {exc}.\n"
         print(f"Pistes tirées : {pistes[0]} ; {pistes[1]}.\nDimension de registre tirée : {dim}.\n" + structure +
-              "Une des trois esquisses part de ce tirage, idée, grille et profil, et passe le test du lien comme les autres : sans lien au sujet, elle perd sur la planche.")
+              "Tirage facultatif : une source possible de directions, pas une étape imposée ; une direction qui en part passe le test du lien comme les autres.")
         return 0
     if a.commande == "chantier":
         resume, _ = chantier(Path(a.dossier), a.poles)
diff --git a/scripts/test_parcours.py b/scripts/test_parcours.py
index cb6f01a..b0c99d4 100644
--- a/scripts/test_parcours.py
+++ b/scripts/test_parcours.py
@@ -274,8 +274,8 @@ def statiques(parcours, attendre) -> None:
     attendre("objet de preuve `.plan`" in avec and "CFT-04a" in avec and "CFT-04a" not in sans,
              "verifier : la fiche sert la question du diagramme quand un objet de preuve est nommé, et seulement alors")
     divergence = parcours.lire_route("DIRECTION/DIVERGENCE")
-    attendre("ne s’estime pas : c’est ta première idée astucieuse" in divergence
-             and "jamais une preuve de rareté" in divergence,
+    attendre("c’est ta première idée astucieuse, écrite telle qu’elle vient avant les pistes" in divergence
+             and "tirées d’une piste différente du sujet" in divergence,
              "divergence : la modale au second degré s'observe (première idée) ; la probabilité ne prouve pas la rareté")
     pistes_toutes = parcours.re.search(r"piste différente du sujet : (.+?)\.\s*(?:-\s*)?Chacune passe", divergence, parcours.re.S)
     attendre(bool(pistes_toutes) and "son deuxième attribut qui le signe" in pistes_toutes.group(1),
@@ -755,9 +755,9 @@ def statiques_trace(parcours, attendre) -> None:
     code, out = lancer("\n".join(sans_choix))
     attendre(code == 0 and "ne dit pas qui a choisi" in out and "B3" in out,
              "trace : ligne modal sans « choisi par » signalée, sans échec")
-    sans_rang = [l.replace(" ; idée : fait de rang 2 de l’inventaire, contre la modale défendue", "") if l.startswith("MODAL") else l for l in lignes]
+    sans_rang = [l.replace(" ; idée : un fait de l’inventaire, contre la modale défendue", "") if l.startswith("MODAL") else l for l in lignes]
     code, out = lancer("\n".join(sans_rang))
-    attendre(sans_rang != lignes and code == 0 and "ne dit pas de quel rang" in out,
+    attendre(sans_rang != lignes and code == 0 and "ne dit pas de quel fait" in out,
              "trace : ligne modal sans rang de l'inventaire signalée, sans échec ; présent, rien (exemple de la skill)")
     sans_structure = [l.replace(" ; structure `GRID/HIERARCHICAL`, profil `STYLE/EDITORIAL_PRECISION`", "") if l.startswith("MODAL") else l for l in lignes]
     code, out = lancer("\n".join(sans_structure))
diff --git a/scripts/validate_structure.py b/scripts/validate_structure.py
index 41de179..6786523 100644
--- a/scripts/validate_structure.py
+++ b/scripts/validate_structure.py
@@ -824,18 +824,18 @@ CORE_FLOOR = [("python3 scripts/read_route.py --mode MODE", "activation de la li
               ("**Pousser le geste.**", "ambition au-delà du plancher : le geste porteur se pousse jusqu’au bout"),
               ("**Un vrai produit d’abord.**", "le niveau pro d'abord : la page passe pour celle d'un bon studio"),
               ("Une métaphore qui déguise tout l’objet (document simulé, objet imité) est un gadget", "la métaphore qui déguise tout l'objet est un gadget, sauf brief"),
-              ("tirées d’un fait propre au sujet", "idée tirée d’un fait propre au sujet (sans rang, D37)"),
-              ("face à la modale défendue en une ligne", "la modale défendue avant d’être écartée"),
-              ("chacune poussée avec sa propre source", "esquisses à armes égales, chacune avec sa source"),
-              ("puis lis l’étape ESQUISSES", "étape ESQUISSES lue avant les esquisses"),
-              ("lis l’étape CONSTRUCTION", "étape CONSTRUCTION lue avant le premier build"),
+              ("chacune d’un fait propre au sujet", "idée tirée d’un fait propre au sujet (sans rang, D37)"),
+              ("ordinaire bien fait (modale défendue)", "la modale défendue, rendue comme ordinaire bien fait"),
+              ("deux premiers écrans à armes égales", "idée retenue et ordinaire rendus à armes égales"),
+              ("Puis lis l’étape ESQUISSES", "étape ESQUISSES lue avant les rendus"),
+              ("Lis l’étape CONSTRUCTION", "étape CONSTRUCTION lue avant le premier build"),
               ("sauf ses **étapes**", "les étapes se lisent toujours, hors de la lecture sur signal"),
               ("elles calibrent le niveau, pas l’idée", "références de calibration distinctes des sources d’idée"),
               ("fonctions, intégrations et conformités affirmées", "fonctions d'un produit fictif marquées"),
               ("sauf avec `--allow-external`", "recette check_render et son blocage externe par défaut"),
               ("où va l’œil en premier", "revue sur capture en quatre questions, grille de travail en trace légère"),
               ("ouvre Gate C (`ACTION/GATE-C`)", "activation de Gate C par la revue sur capture"),
-              ("aussi à 390 px pour un produit d’abord mobile", "esquisses comparées aussi en mobile pour un produit d’abord mobile"),
+              ("choix sur texte" and "avant tout rendu", "idée choisie sur texte avant tout rendu (D130)"),
               ("`python3 scripts/parcours.py trace FICHIER`", "contrôle de la forme de la trace légère")]
 
 
```

**Suite, après relecture.** `test_read_route.py` échouait sur un cas (SUJ-01) : la carte des sujets attend le mot « planche » dans `ACTION/PIPELINE-DIRECTION`, retiré par la réécriture de `gouvernance/pipeline.md`. Ce test n’avait pas été lancé lors du commit `d52bfff`. Correction : `gouvernance/pipeline.md` dit maintenant que les deux écrans sont « mis côte à côte sur une planche », et le renvoi « Diverger sur image » devient « Diverger, puis choisir sur texte ». Commit de suite. `test_read_route.py` : 107 cas passent. `validate_structure.py` : seul DOC-03. SKILL.md inchangé, 32 866 o.

**Mise à jour D144.** Décision 11 : commit 1 seulement. Les routes de integrite.md, pipeline.md, principes.md et structure.md passent dans agent/regles-conservees.md, sous les mêmes codes et avec le même texte. Les quatre fichiers restent jusqu’au lot 6, réduits à un renvoi. La trace complète reste servie par cloture.md, travail.md, verification.md, statuts.md et machine_projection.md. SKILL.md : 32 702 / 33 000 o, inchangé. Lectures plafonnées identiques. Paquet local : 159 fichiers. Lot 6 : sortir les 12 fichiers de gouvernance avec validate_reading_map.py, validate_run_card.py, validate_contracts.py, test_journal_mobilisation.py et validate_all.py, et déplacer alors les routes de la trace complète si elles doivent rester lisibles. Le détail est dans _carnet_hark/1-vivant/decisions.md et _travail_v18/REPRISE-V18.md.

**Mise à jour D145.** Début du lot 2. `porte.py`, `fini.py`, `contrat.py`, `mesure.py` et `horloge.py` sont copiés dans `base-v18/scripts/` et inscrits aux deux manifestes (local 164, GitHub 170). Le repli `/tmp/v18/scripts` de `porte.py` est fermé : le `check_render.py` voisin l'emporte, et `DG_V18_SCRIPTS` ou `--v18` ne servent que s'il manque. `contrat.py` sort avec le code 2 et « PANNE » si un import échoue. `A-FAIRE-lot2.md` passe de `base-v18/` à `_travail_v18/`, sans suppression. Les fixtures des alertes mobiles sont dans `_travail_v18/lot2-fixtures/`, hors du paquet. Le cas `porte.py` sans numpy, « NON VÉRIFIÉ » avec le code 0, est laissé pour D147. SKILL.md : 32 702 / 33 000 o, inchangé.

**Mise à jour D146.** D146, décision 2 du lot 2, approuvée avec les corrections de Bot Review et le test : décision de journal, plus un test dans scripts/test_core_budget.py. porte.py garde ses seuils par défaut, 5 tailles de texte et 4 couleurs de texte (porte.py:32). medianes.py, refs.py et convergence.md ne sont pas copiés : leurs 30 795 o restent dans le carnet (_carnet_hark/1-vivant/dg-v4/), rien n’est supprimé. Aucun run ne prouve qu’une page a été perdue à cause de ces seuils, mais ce compte signale aussi des pages préférées : Kola A recevait 4 alertes (10 tailles et 6 couleurs à 390 px, 12 tailles et 6 couleurs à 1440 px) et a pourtant été préférée (D127) ; selon D95, B7, dernière dans les deux lots, était la plus sobre (5 puis 6 tailles, 4 couleurs). Écart à D16 (decisions.md:22) : D16 fixe les seuils sur la médiane des références quand il y en a, et seulement sans références sur 5 / 4 ; D146 applique 5 / 4 par défaut dans tous les cas. porte.py ne compte que le premier écran, tandis que parcours finition (parcours.py:531) compte la page entière et regroupe les couleurs par pas de 8 : les chiffres ne sont donc pas à aligner. verifier --refs ne remplace pas medianes.py. --seuils T,C[,A] est une option manuelle de porte.py et ne doit pas être présentée comme une commande de medianes.py. Note pour D147 : les alertes restent des alertes, ni bloquantes ni retirées ; elles déclenchent l’œil séparé en STANDARD à partir de 2 alertes (porte.py:726). SKILL.md et les lectures plafonnées inchangés. Prochaine décision : D147.

**Mise à jour D147.** D147, décision 3 du lot 2, approuvée avec les corrections de Bot Review. `porte.py` écrit par défaut `porte-verdict-<page>.json` à côté de la page, avec le nom de la page ; `--sortie` reste disponible. `fini.py` écrit `fini-verdict-<page>.json` à côté de la page, avec le nom de la page, et `--json` garde sa sortie standard. `parcours.py trace` imprime à chaque trace une ligne de verdict machine pour la page de la trace : le `recette.json` de `verifier` (`parcours-<page>/recette.json`), le verdict de `porte.py` et celui de `fini.py`. La fraîcheur est comparée à cette page seulement, ce qui corrige le défaut où la page HTML la plus récente du dossier servait de référence. Une sortie absente, illisible ou périmée donne « non vérifié ». Une entrée `non_verifie` de `porte.py` donne aussi « non vérifié », par exemple « parcours.py finition : ImportError » sans numpy, sauf la phrase exacte « états : etats.py n'a pas tourné (ModuleNotFoundError) », ignorée parce que `etats.py` n'est pas dans le paquet. Seuls les vrais bloquants comptent : RETURN de `verifier`, bloquant de `porte.py`, bloquant de `fini.py`. Les alertes restent des alertes, et l'œil séparé en STANDARD à partir de 2 alertes (`porte.py:726`) ne change pas. `contrat.py` reste hors du compte. Le signal D140 compare aussi les verdicts de `porte.py` et `fini.py` quand la trace dit « aucun bloquant » ; il reste non bloquant, `trace` sort avec le code 0, et la trace reste en six lignes. Les exemples disent « verdict machine recopié » : `references/examples.md:43`, `:47`, `:62`, `:66` et `guides/3-maitriser.md:119`. L'aide de `--seuils` (`porte.py:451`) et `porte.py:24` ne présentent plus `medianes.py` ni `refs.py` comme source ; `medianes.py` n'est pas copié. Si la trace est un fichier séparé et que le dossier contient plusieurs pages HTML, la page est ambiguë et la ligne dit « non vérifié ». SKILL.md et les lectures plafonnées sont inchangés. Prochaine décision : D148.

**Mise à jour D148.** D148, décision 4 du lot 2, approuvée avec les corrections de Bot Review : décision de journal, 0 o dans le paquet. `note.py` n’est pas copié et reste un candidat dans `_carnet_hark/1-vivant/dg-v4/outils/note.py` ; il dépend du tribunal v4 (`tribunal.json`, `finition.json`, `controle.empreinte`). La livraison reste celle de D140 : réponse visible et trace en six lignes écrites par l’agent. La ligne de verdict D147 donne les bloquants, les alertes et les contrôles non vérifiés de `verifier`, `porte.py` et `fini.py` ; elle n’est pas un contrôle de la version livrée. Deux limites de D147, corrigées par D150 : la fraîcheur ne regarde que la date de modification du HTML (`parcours.py:2850`), donc une modification de CSS ou de JS n’est pas vue ; une sortie absente cache les bloquants des autres outils (`parcours.py:2887-2888`). D147 ne retire aucune affirmation de l’agent et ne lit pas `juge-statut.json` ; `note.py` fait ces deux choses. Le registre D131 reste hors du paquet ; le reprendre seulement comme signal non bloquant si un run montre qu’une demande de l’œil séparé est restée ouverte. `finition.md:55` n’en couvre qu’une partie.

**Mise à jour D149.** D149, décision 5 du lot 2, approuvée avec les corrections de Bot Review : décision de journal, 0 o dans le paquet. `verite.py` reste un candidat hors du paquet, dans `_carnet_hark/1-vivant/dg-v4/outils/verite.py`. Il compare les faits de la page aux sources ; D147 ne le recoupe pas. Ne pas l’écarter sur la foi de `_travail_v18/tri/inventaire.md:192` : D90 a corrigé sa trop grande sévérité sur la forme. L’essai a lieu à la phase 8, avec l’accord de Junior, hors du dépôt, dans un dossier temporaire, sans copier les données du run 1, et avec toutes les sources fournies. Compter séparément : les faux bloquants, les inventions manquées, et les faux « non vérifié » sur les noms propres (Kola V1.8, `_carnet_hark/3-preuves/bancs/test1-studio-autonome/run-1/kola-v18/gardes/tribunal.md:25-31` : 4).

**Mise à jour D150.** D150, correction des deux limites de D147, approuvée avec les corrections de Bot Review : 0 o sur SKILL.md et sur les lectures plafonnées, manifestes inchangés (164 en local, 170 sur GitHub). Une fonction unique `empreinte_page` dans `scripts/parcours.py` (chargée par `porte.py` et `fini.py` depuis le `parcours.py` voisin) calcule un SHA-256 brut (un changement CRLF/LF compte) de la page et de ses fichiers locaux liés (`<link>`, `<script>`, `<img>`, `<source src/srcset>`, `<video>`, `<audio>`, `<iframe>`, `<object data>`, `<embed src>`, SVG `<image>/<use>`, `<base href>` local uniquement, CSS `@import`/`url()`, imports JS statiques), triés par chemin relatif, dédoublonnés, sans `?query`/`#fragment`, avec suivi des liens symboliques (contenu de la cible), protection contre les cycles, et enregistrement des fichiers ou liens cassés comme absents (casse significative). Les fichiers `porte-verdict-*.json`, `fini-verdict-*.json`, `recette.json`, `.porte-*` et `parcours-<page>/` ne sont jamais hachés, même référencés. Chaque JSON de verdict (`porte`, `fini` et `recette.json` écrit par `verifier`) porte ce champ `empreinte` : un `RETURN` de `check_render.py` (code 1) reçoit l’empreinte, un code 2 laisse l’ancienne `recette.json` intacte sans nouvelle empreinte. Un ancien JSON sans empreinte donne « non vérifié — … : empreinte absente ». Si une sortie manque, est illisible ou périmée, la ligne nomme quand même les bloquants des autres sorties fraîches (ex. « non vérifié — porte : sortie absente ; fini : 5 bloquants »), et un bloquant passe toujours avant « non vérifié » dans le signal D140. Limites préexistantes conservées sans modification : une page hors du dossier de la trace (`page_de_trace`), `verifier --sortie` hors de `parcours-<page>/` (`trace` lit le dossier par défaut), ainsi que les chargements dynamiques (`fetch`, chemins calculés) et ressources externes. Relecture du code par Bot Review, correctifs avant publication : si la commande de recette lève une exception, l’ancienne `recette.json` est restaurée ; `porte.py` et `fini.py` gardent le chemin de page donné, sans suivre les liens symboliques, comme `empreinte_page`, pour qu’une page atteinte par un alias ne reste pas périmée ; les références commençant par `/` et une `<base href>` absolue sont ignorées, et une base externe ne fait rien résoudre localement ; les imports JS et `@import` minifiés sont suivis, les imports en commentaire JS sont ignorés ; un `srcset` contenant une URL `data:` n’est pas coupé à sa virgule ; les antislashs sont normalisés ; une page absente donne le code 2 avec un message clair dans `porte.py` et `fini.py`. Tests renforcés : `url()`, `srcset` et `import()` vérifiés chacun, empreinte absente vérifiée séparément pour `verifier`, `porte` et `fini`, `DG_V18_SCRIPTS` et `PYTHONPATH` piégés.

**Mise à jour D151.** D151, décision 7 du lot 2, approuvée par Junior avec le choix proposé par Bot Review (§10 de la proposition) : 0 o sur SKILL.md et sur les lectures plafonnées. Les commandes du contrôle final sont imprimées par `parcours.py trace`, parce qu’aucune lecture de l’agent ne mène à `scripts/README.md` : `SKILL.md:110` et `design/produit/finition.md:41` nomment les outils sans renvoi, et `scripts/README.md` n’est cité que par `README.md:98`, ouvert à la demande (`SKILL.md:201`). La section de `scripts/README.md` proposée est donc abandonnée. Si le verdict d’un outil pour la page est absent, la trace imprime sur la sortie standard, après le verdict machine et hors des six lignes, la commande exacte de cet outil pour cette page : `parcours.py verifier`, `porte.py` avec `--mode app` ou `--mode site` obligatoire, ou `fini.py`. Il en va de même pour un verdict périmé, illisible, venu d’une autre page ou sans empreinte ; aucun rappel pour un verdict frais. Chemins absolus des scripts et de la page résolus à l’exécution, sans suivre le lien symbolique éventuel de la page (D150). La limite de 3 tours de `porte.py` n’est mentionnée que si elle est atteinte : à la place de la commande, la trace dit de ne pas relancer (code 3 au 4e appel). Code de sortie inchangé, 0 pour une trace conforme ; alertes non bloquantes. L’aide de `porte.py --sortie` ne cite plus `controle.py` (D85), absent du paquet, et dit que l’option est facultative. `references/recettes.md:379` n’est pas corrigé : il renvoie à `fini.py` pour vérifier que la page ne contient aucune image donnée pour une vraie photo du client, contrôle que l’en-tête de `fini.py` (:3-16) ne décrit pas et qui reste visuel. Correction inscrite au lot 5, savoir restant. Non éprouvé en run.

**Mise à jour D152.** D152, décision 8 du lot 2, approuvée avec les limites notées par Bot Review : décision de journal, 0 o dans le paquet. Garder `design/direction/boucle.md:22` (`SKILL.md:106`) et `check_render.py --baseline`. C’est à l’agent de revenir à la dernière version saine ; `--baseline` compare deux mesures et ne restaure rien : `compare_baseline` (`scripts/check_render.py:1234`) ne reçoit aucune page. V1.8 ne restaure pas automatiquement, contrairement à la v4 (`_carnet_hark/3-preuves/bancs/test1-studio-autonome/run-1/kola/B/constitution.md:23` : « la machine remet le dernier rendu sain »). Aucun texte du paquet ne laisse croire à une restauration par `--baseline`. Limite : rien ne dit où garder une copie saine de la page et de ses fichiers liés. Aucune régression entre deux tours n’a été trouvée sur Kola.

**Mise à jour D153.** D153, décision 9 du lot 2, approuvée avec les limites notées par Bot Review : décision de journal, 0 o dans le paquet. Garder les trois alertes mobiles de `fini.py` (`scripts/fini.py:13-14`) : image principale réduite en bande à 390 px, action d’en-tête visible à 1440 px et masquée à 390 px, lien d’évitement qui dépasse hors focus. Ne pas ajouter le seuil de D80, bloquant de `sujet.py` : 120 px à 390 px, et il exige un dossier `matiere/`. Le défaut de Kola (`images/bafoussam.webp`, 390×112 px) est déjà signalé par l’alerte de bande de `fini.py`. D80 ne l’aurait pas vu : pas de dossier `matiere/`, et la photo est une image CC0 de Wikimedia Commons. Les « 120 » de `scripts/fini.py:11`, :34 et :39 concernent les blocs vides. Essayer D80 seulement si un run laisse passer une petite photo qui n’est pas une bande, avec l’accord de Junior.

**Mise à jour D154.** D154, décision 10 du lot 2, approuvée avec les limites notées par Bot Review : décision de journal, 0 o dans le paquet. D76 est portée par `SKILL.md:60`, `design/direction/cadrer.md:39` et `design/savoir/connexions.md:25` : « seuls le fourni et le sourcé s’affichent comme vrais ». Limite : les quatre étiquettes exactes de D76 (fourni / sourcé avec lien / connu du modèle / supposé) ne sont exigées fait par fait nulle part dans le paquet. `TRUTH/*` (`design/direction/diriger.md:187-189`) est un autre vocabulaire. Aucune ligne ajoutée. Le registre D131 reste hors du paquet (D148).

**Mise à jour D155.** D155, décision 1 du lot 3, choix délégué par Junior après la contre-lecture de Bot Review : +71 o sur CFT-01 servi (`SAVOIR/CRAFT/CFT-01`, 7 572 → 7 643 o), −18 o sur `DIRECTION/DIVERGENCE` servi (13 634 → 13 616 o), 0 o sur SKILL.md et sur les lectures plafonnées. Ajout dans `design/savoir/qualite-creative.md:108` : « Le dispositif n’est pas seulement une disposition du premier écran. » Pourquoi : dans le bras v4 de Kola, les trois idées étaient des dispositions du premier écran (`_carnet_hark/3-preuves/bancs/test1-studio-autonome/run-1/kola/B/esquisses/carte.md:4`, :9, :14) ; le test de l’idée de `_carnet_hark/1-vivant/plafond/chantier-plafond.md:10` demande qu’une idée se voie sans explication et tienne au-delà du premier écran. Réserve de Bot Review : V1.8 avait trouvé un vrai dispositif sur Kola, « le lot de 12 kg devient un calendrier de torréfaction » (`_travail_v18/tri/kola-assistant.txt:138`) ; la phrase vise la dérive de v4 et ne garantit rien. Version courte retenue plutôt que +119 o : « tient au-delà », séparé de « du premier écran », était ambigu (obligation de répéter l’idée, ou exclusion d’un objet d’un seul écran). Alignement de `design/direction/diriger.md:215` : suppression de « de premier écran » ; « cinq directions de premier écran » devient « cinq directions », soit « Écris ensuite cinq directions, une ligne chacune, dont la modale, chacune avec le fait de l’inventaire qui la porte. » Les deux premiers écrans rendus (`diriger.md:225`) restent inchangés. Aucune obligation de trace. Test et contrôle de mutation dans `scripts/test_core_budget.py`. Non éprouvé en run.
Pourquoi : « d’une ligne » faisait doublon avec « une ligne chacune ».

**Mise à jour D156.** D156, décision 2 du lot 3, choix délégué par Junior après la contre-lecture de Bot Review : décision de journal regroupée, 0 o dans le paquet. Un seul journal couvre les propositions D156 à D162 du plan du lot 3 pour économiser le quota ; D157 à D162 sont couvertes par D156 et ne sont pas des décisions séparées. Transposition (D156) : reste au journal, sans ajouter la phrase prévue par D142 ; la relation transposée est déjà dans CFT-00 (`design/savoir/qualite-creative.md:31` : « Une relation extraite d’un autre domaine devient un choix propre au produit. »). Proposition D157 : `direction.py` (2 368 o) n’est pas copié ; il vérifie seulement que les sept lignes sont remplies, déjà demandées par `SKILL.md:74`. Proposition D158 : `sujet.py` (15 140 o) n’est pas copié ; l’inventaire est déjà demandé (`design/savoir/qualite-creative.md:104`, `design/direction/diriger.md:215`), et le seuil de 120 px a été écarté par D153. Proposition D159 : `oeil.py`/idee_vue (17 219 o) n’est pas copié et reste un candidat hors du paquet ; `scripts/parcours.py:1927` demande déjà « quelle idée se lit en une seconde ». Proposition D160 : `duel.py` (18 685 o) n’est pas copié ; la vérification à l’écran est déjà dans `design/direction/diriger.md:226`. Proposition D161 : garder CFT-00, CFT-02 et `choisir.md` (D139, `decisions.md:207` ; TENSION dans `design/formes/choisir.md:49`). Proposition D162 : garder D141 (`decisions.md:209`) pour tirage, chantier et leviers ; un constat suffit. `connexions.md`, `contexte.md` et `fondements.md` sont reportés au lot 5 (`_travail_v18/tri/inventaire.md:139`). L’ancienne mention « lot 3 » venait de `_travail_v18/tri/build.py:44-46`.

Lot 3 clos avec D155 et D156. Prochain lot : lot 4, outils.

**Mise à jour D157.** D157, décision 1 du lot 4, approuvée par Junior avec les corrections de Bot Review : +1 445 o sur scripts/parcours.py (213 979 → 215 424 o), −12 o sur design/savoir/contexte.md (7 973 → 7 961 o), +6 970 o de tests dans scripts/test_parcours.py, 0 o sur SKILL.md (32 702 o) et sur les lectures plafonnées. poids() lit désormais les @font-face des feuilles CSS locales liées et de leurs @import locaux, y compris en ../, et compte les fichiers de police locaux qu’ils citent. Pourquoi : parcours.py polices écrit par défaut une feuille polices.css et des fichiers à côté, mais poids() ne lisait les polices que dans le HTML ; le seuil de 300 Ko ignorait donc les polices locales. Preuve : Kola V1.8 lie fonts/polices.css (_carnet_hark/3-preuves/bancs/test1-studio-autonome/run-1/kola-v18/livrable/index.html:8) ; l’agent a conclu « Les polices ne sont pas chargées » (_travail_v18/tri/kola-assistant.txt:405, :414), a hésité (:416), puis a vu que le vérificateur ne compte pas les @font-face d’un CSS lié (:466). Ce défaut n’était pas bloquant. Sur ce livrable, le relevé passe de 0 à 3 déclarations et de 0 à 58 952 o. Correction de Bot Review : conserver le comptage et réutiliser l’extraction de D150 (_extraire_refs_html, _extraire_refs_css, _CSS_IMPORT, _resoudre_ref), filtrée sur les fichiers .css comme dans l’empreinte, au lieu d’un analyseur propre ; +1 445 o contre +1 773 o pour le premier projet. L’empreinte D150 est inchangée. Aucune requête réseau ; chaque feuille et chaque fichier de police comptent une fois. Non suivis : <base href> et @import écrit directement dans un <style> du HTML. Seuils, total de la page et verdict D147 inchangés ; le poids reste une question. Libellés alignés dans scripts/parcours.py et design/savoir/contexte.md:55 (« 300 Ko de polices ») ; le reste de contexte.md attend le lot 5. Réserves de Bot Review : le relevé compte les polices déclarées, pas les polices utilisées ; un commentaire HTML contenant @font-face est compté, particularité préexistante. Tests écrits avant le changement et contrôle de mutation dans scripts/test_parcours.py (statiques_poids_polices). Non éprouvé en run.

**Mise à jour D158.** D158, décision 2 du lot 4, approuvée par Junior après la contre-lecture de Bot Review : décision de journal regroupée, 0 o dans le paquet. Un seul journal absorbe explicitement les propositions D158 et D159 du plan du lot 4 pour économiser le quota ; la proposition D159 est couverte par D158 et n’est pas une décision séparée. Proposition D158 du plan (options --largeurs et --sortie de check_render.py) : non faite. Les deux erreurs ont été observées sur Kola (_travail_v18/tri/kola-cmds.txt:133, erreur masquée par 2>/dev/null, et :339), mais l’agent a lu check_render.py (_travail_v18/tri/kola-calls.txt:182) et a relancé seul avec les bonnes options, --widths et --captures (_travail_v18/tri/kola-cmds.txt:342). L’aide nomme déjà --widths (scripts/check_render.py:21), --captures (:24) et --json (:1377). La règle préfère une aide claire à un nouvel alias. Proposition D159 du plan : garder tous les autres outils du paquet, à la demande pour ceux qui dépendent d’un signal ; les sorties déjà prévues restent au lot 6 (D144). Ne copier aucun des 17 outils v4 restants, conservés dans _carnet_hark/1-vivant/dg-v4/outils/ ; aucun ne corrige une faute de V1.8 que le paquet ne couvre pas déjà. Motifs de Bot Review : controle.py, le verdict est déjà donné par trace ; detecteur.py, faux positifs og:image et favicon sur Kola ; etats.py, aucune alerte d’état sur Kola et son absence est déjà gérée ; fidelite.py, dit « fidèle » même quand une section a disparu, et captures --contre couvre déjà la comparaison ; portee.py, a annulé des réparations sur Kola B ; finition.py, doublon de parcours finition ; savoir.py et declencheurs.tsv, effet non prouvé ; jurisprudence.py, testé seulement en recette ; compteur.py, retiré par D97 ; amplitude.py, planche.py v4 et planche_ecrans.py, outils de banc ; couverture.py, fiches.py, read_route_fiches.py et verif_mode_emploi.py, dépendent de fichiers v4 absents du paquet ; references_timeout.py, 3 sites capturés en 29,1 s sur Kola, sans perte. Les tests, fixtures, gabarits et documents v4 associés restent des preuves du carnet.

Lot 4 clos avec D157 et D158. Prochain lot : lot 5, savoir restant. Prochaine décision : D159.

**Mise à jour D159.** D159, décision 1 du lot 5, approuvée par Junior avec la correction de Bot Review : +14 o sur references/recettes.md (51 754 → 51 768 o), −14 o sur design/direction/standard.md (21 207 → 21 193 o), soit 0 o net sur ces deux textes, +826 o de tests dans scripts/test_audit_regressions.py, 0 o sur SKILL.md (32 702 o) et sur les lectures plafonnées. references/recettes.md:379 devient : « **Vérifier.** À 1440 et 390 px, aucun cadre vide, aucune mention « à fournir » (`fini.py`), aucune consigne de prise de vue ; la page ne contient aucune image qui se donne pour une vraie photo du client (sur capture). » Le renvoi à fini.py, placé auparavant après le contrôle de l’image, ne porte plus que sur les mentions « à fournir ». Pourquoi : D151 a inscrit cette correction au lot 5 ; fini.py bloque sur les mentions « à fournir » et les images cassées (scripts/fini.py:3-5, :23), sans juger si une image se donne pour une vraie photo du client. La règle reste à references/recettes.md:375 et design/savoir/images-et-sources.md:76. Réserve de Bot Review : la provenance d’une image ne se voit pas toujours sur une capture ; « sur capture » indique comment l’agent vérifie, et aucun outil ne contrôle cette provenance. design/direction/standard.md:105 : retrait de « , sans plafond ». Pourquoi : D143 a inscrit ce retrait au lot 5 pour lever la tension avec les budgets de coût de D111 (Simple ≤ 2× le coût du modèle seul, Studio ≤ 3×, plus seulement à la demande). Cette ligne n’appartient pas au tronc du mode STANDARD. Aucun passage de Kola ne montre que l’une ou l’autre phrase a causé un défaut. Tests écrits avant le changement et contrôle de mutation dans scripts/test_audit_regressions.py. Non éprouvé en run.

**Mise à jour D160.** D160, décision 2 du lot 5, approuvée par Junior après la contre-lecture de Bot Review : décision de journal regroupée, 0 o dans le paquet. Un seul journal absorbe les propositions D160 et D161 du plan du lot 5 pour économiser le quota ; la proposition D161 est couverte par D160 et n’est pas une décision séparée. Proposition D160 du plan : l’échéance de CONVERGENCE à design/savoir/gout-et-tendances.md:56 reste 2027-01, et n’est pas reportée à 2027-04. Pourquoi : la date dépassée est le seul signal visible qui affiche à l’agent « Liste à revérifier » (scripts/regard.py:628-631, :866-868). La revue de décembre 2026 (_carnet_hark/2-sources/revue-convergence-2026-12.md) a produit la liste de la v4 (_carnet_hark/1-vivant/dg-v4/convergence.md, [VEILLE 2026-12], échéance 2027-04 ; D54, D58), jamais appliquée à V1.8. Écarts à reprendre lors d’une prochaine revue : fusions en police par défaut seule (Inter, Geist, Roboto, pile système), kit de cartes SaaS (absorbant le bento), accent terre (brun, rouille, terracotta) et imperfection simulée (tramage) ; promotion de la mise en page journal ; remplacement par fond quasi noir et un seul accent acide ; ajout du mot du titre accentué et de l’habillage de gabarit (D54), puis des icônes Lucide et du surtitre en capitales comme marqueurs actifs (D58) ; marqueurs « à confirmer » de la v4 : police par défaut, bandeau défilant, bleu Klein, rétro-numérique et gravure, illustration peinte et convergences relevées lors des essais. D58 a retiré le verre dépoli et restreint les halos. Proposition D161 du plan : garder design/savoir/connexions.md, index lu par --connexions (connexions.md:11) ; design/savoir/contexte.md, dont le libellé de D157 à :55 (« 300 Ko de polices ») ; design/savoir/fondements.md. Garder les autres fichiers de savoir restants (design/savoir/, design/direction/, design/formes/, design/produit/ et references/), à la demande pour ceux qui y sont déjà : aucun défaut de run relevé. Aucune fiche v4 copiée (_travail_v18/tri/inventaire.md:191) : ces fiches reprennent surtout des routes V1.8 et leur lecteur n’est pas dans le paquet ; elles restent dans le carnet. Les réserves du carnet restent en réserve. Reporter au lot 6 l’étude de la sortie du paquet agent des guides et des sommaires humains, avec conservation hors du paquet ; SKILL.md:201 réserve déjà la lecture humaine aux personnes. Aucune sortie décidée aujourd’hui.

Lot 5 clos avec D159 et D160. Prochain lot : lot 6, sortir des fichiers du paquet agent. Prochaine décision : D161.

**Mise à jour D161.** D161, décision avant le lot 6, approuvée par Junior dans la version sobre corrigée par Bot Review : −60 o sur design/direction/diriger.md (40 995 → 40 935 o), soit −30 o à :44 et −30 o à :248 (−66 o pour les deux interdictions retirées, +6 o pour la clause sur l’emballage), +1 804 o de tests dans scripts/test_core_budget.py. Tronc DIRECTION : 37 794 → 37 764 / 39 000 o (−30 o). 0 o sur SKILL.md (32 702 o) et sur ESQUISSES (20 793 o), CONSTRUCTION (27 342 o), STANDARD (7 796 o), ITER (6 200 o), LITE (8 835 o) et SYSTÈME (8 555 o). design/direction/diriger.md:44 : retrait de « ni un dessin du produit réel » ; reste « jamais un dessin posé par défaut (D134, ligne `HONNÊTETÉ`) », sans ajouter de préférence pour le dessin. :248 : retrait de « jamais un dessin du produit réel » ; « aucune imitation d’un emballage » devient « aucune imitation de l’emballage réel » : une silhouette simple et assumée d’un emballage dessiné est permise, une fausse copie de l’emballage réel reste interdite. Gardes conservées : trait simple et aplats, mention « dessin » quand elle est nécessaire, photo absente dans ## Manque, et « jamais présenté comme le vrai sujet ». Pourquoi : la formule de D137 pouvait se lire comme une interdiction de tout dessin honnête du produit, alors que son intention (decisions.md:205) n’interdisait qu’un dessin réaliste ou présenté comme le vrai sujet. Cela vaut pour tout produit ou service sans photo, pas seulement pour Kola : Junior insiste sur le fait que Kola est un exemple parmi d’autres. Preuve de Kola, parmi d’autres : _carnet_hark/3-preuves/bancs/test1-studio-autonome/run-1/kola-v18/verdict/juges-resultat.txt:1-2 et _carnet_hark/3-preuves/bancs/test1-studio-autonome/run-1/kola-v18/verdict/verdict-junior.md:19, où le modèle seul montrait les produits sous forme de sachets colorés. Ce run de Kola est antérieur à D137. Réserves de Bot Review : aucun outil ne contrôle les gardes d’honnêteté ; la vérification reste manuelle, sur capture (references/recettes.md:379). Observer les dessins en phase 8. design/savoir/images-et-sources.md:76 reste inchangé. Tests écrits et échouant avant le changement dans scripts/test_core_budget.py (D137DirectionTests) ; contrôle de mutation : sept mutations détectées. Non éprouvé en run. Journal, commande avec total : le parcours d’achat reste hors du périmètre de DG (design/savoir/techniques.md:42). En phase 8, noter si la page aide le client à commander avec un total exact calculé à partir des prix fournis.

**Mise à jour D162.** D162, décision avant le lot 6, approuvée par Junior selon la correction de Bot Review : −32 o sur design/savoir/images-et-sources.md (31 408 → 31 376 o), à :135, et +1 858 o de tests dans scripts/test_core_budget.py. Retrait de « et pose un grain fin par-dessus » ; la phrase devient « Oriente la lumière (un côté plus clair que l’autre), garde la couleur d’accent en petite quantité ; préfère un flou réel … ». Pourquoi : cette consigne imposait un grain automatique dans l’atmosphère, en contradiction avec design/savoir/images-et-sources.md:79 et :118 ; son retrait supprime cette contradiction. La recette matiere garde le grain conditionnel. 0 o sur SKILL.md (32 702 o), le tronc DIRECTION (37 764 o), ESQUISSES (20 793 o), CONSTRUCTION (27 342 o), STANDARD (7 796 o), ITER (6 200 o), LITE (8 835 o) et SYSTÈME (8 555 o) ; :135 est dans SAVOIR/SOURCE (24 070 → 24 038 o), lue à la demande. Palette de moyens sans photo : gardée hors du paquet jusqu’à la phase 8, avec son renvoi proposé et son protocole, dans _travail_v18/phase8/palette-sans-photo-D162.md ; ni la palette ni le renvoi n’entrent dans le paquet. Pourquoi : aucune faute observée en run ne la justifie encore ; certains moyens redisent design/direction/diriger.md:44 et :61, design/savoir/images-et-sources.md:82 et les recettes ; risque d’ajouter du décor sur les sujets austères (design/direction/diriger.md:265) ; LITE ne la voit pas ; une lecture complète de SAVOIR/SOURCE coûterait +3 299 o (mesure de la proposition initiale sur b47e8b3, retrait du grain compris). En phase 8, comparer la variante sur des briefs variés : DG sert des sites, des applications, des tableaux de bord, des marques et de l’éditorial, pas seulement Kola. Seuls les moyens qui gagnent seront publiés ; si la palette est publiée, ajouter le rappel de references/recettes.md:377 (prévoir l’arrivée de la vraie photo, qui remplace ensuite le dessin). Aucun des dix moyens n’est figé dans un test (D62). Test écrit et échouant avant le changement dans scripts/test_core_budget.py (D162AtmosphereTests) ; contrôle de mutation : cinq mutations détectées. Non éprouvé en run.

- **D163 (lot 6, 2/1/2027) :** déplacement mot pour mot des 17 routes de la trace complète, des blocs REGISTRES et des concepts HON-04/05/06/08 et VAL-01 vers `agent/regles-conservees.md` ; `statuts.md`, `travail.md`, `verification.md` et `cloture.md` réduits à des renvois courts ; copies avant déplacement dans `_travail_v18/hors-agent/gouvernance/`. 164 fichiers ; SKILL.md 32 702 o ; lectures plafonnées identiques à l’octet.

- **D164 (lot 6, 2/1/2027) :** sortie de 6 fichiers sans route (`gouvernance/integrite.md`, `pipeline.md`, `principes.md`, `structure.md`, `references/canonical_minimum.md`, `references/flow.md`), copiés dans `_travail_v18/hors-agent/`. 164 → 158 fichiers (manifeste 158/164) ; `SKILL.md` 32 702 → 32 401 o (−301 o) ; lectures plafonnées inchangées.

- **D165 (lot 6, 2/1/2027) :** sortie de 5 fichiers de trace complète (`cloture.md`, `statuts.md`, `travail.md`, `verification.md`, `references/machine_projection.md`), texte de la projection machine déplacé dans `references/examples.md`, supports régénérés par `supports/generer.py`. 158 → 153 fichiers (manifeste 153/159) ; `SKILL.md` 32 401 → 32 231 o (−170 o) ; lectures plafonnées inchangées.

- **D166 (lot 6, clôture, 2/1/2027) :** journal à 0 o. `journal_mobilisation.py` et son test, les 6 planches (D143), les guides et sommaires (`guides/2-comprendre.md` lu par `read_route.py:59`), les validateurs (`validate_reading_map.py`, `validate_run_card.py`, `validate_contracts.py`, `validate_all.py` — **D144 révisée**) et le reste des « 123 fichiers » restent dans le paquet. Lot 6 clos (164 → 153 fichiers ; `SKILL.md` 32 231 o) ; phase 7 (vérifier) suivante ; prochaine décision : D167.

- **D167 (phase 7, 2/1/2027) :** mentions périmées réalignées après le lot 6 et plafond du noyau corrigé sur la carte de lecture (31 500 → 33 000 o), supports régénérés. +109 o sur le paquet ; 153 fichiers ; SKILL.md 32 231 o ; lectures plafonnées inchangées. Journal : build GitHub reporté à une livraison GitHub ; test de l’agent neuf sauté par choix de Junior.

- **D168 (après le run Kola 2, 2/1/2027) :** dans design/formes/catalogue.md, le h1 nomme l’offre par un fait propre au sujet (BIBLIOTHEQUE/SCENE, ESQUISSES, +96 o) et nouveau paragraphe « Commande préparée » (BIBLIOTHEQUE/SECTIONS, CONSTRUCTION, +337 o). +433 o sur le paquet ; 153 fichiers ; SKILL.md 32 231 o ; ESQUISSES 20 889 o, CONSTRUCTION 27 679 o ; autres lectures plafonnées inchangées. Journal : crédits gardés sur la page par défaut selon Junior ; règles non servies en STANDARD, LITE, ITER et SYSTÈME, à observer en phase 8.

- **D169 (après le run Kola 2, 2/1/2027) :** (a) à la fin de design/formes/catalogue.md:257 (BIBLIOTHEQUE/SEQUENCE, tronc DIRECTION), rompre la trame change l’ordre, pas les fonctions du genre : une vitrine garde ses produits distinguables, leurs prix et un moyen de commander, sans rien inventer. +166 o sur le paquet ; 153 fichiers ; DIRECTION tronc 37 764 → 37 930 o ; autres lectures plafonnées inchangées, dont SKILL.md 32 231 o. (b) Rejeté par Junior : brief sans données inchangé (D72, §3, SKILL.md:60). (c) Journal, 0 o : revoir l’hypothèse de lecture quand « plafond limité par le brief » est déclaré. STANDARD ne reçoit pas (a) (4 o de marge) ; à observer.
