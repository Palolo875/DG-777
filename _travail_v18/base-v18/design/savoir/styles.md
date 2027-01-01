# Savoir — styles

Profils de style contrôlés et réglages.

# SAVOIR/STYLE — profils contrôlés et dials

Un profil de style règle une manière d’exprimer une décision : rapport au type, matière, densité, contraste et mouvement. Il ne choisit ni JTBD, ni support, ni grille, ni scène.

Le parcours est : `DIRECTION/START → SAVOIR/FRAME si le cadrage est à éclaircir → SAVOIR/STYLE si nécessaire → ACTION/RUN-*`. Ajoute `BIBLIOTHEQUE/SELECT` uniquement lorsque la structure d’écran ou la combinaison de routes est ouverte ; si la structure existante suffit, justifie le non-chargement dans la trace.

### Règle de sélection

Un profil est retenu seulement s’il modifie une décision que le run doit réellement prendre et soutient le public, la tâche, le positionnement ou le contexte. Aucun profil n’est choisi par défaut.

Le registre, lui, se nomme toujours en `DIRECTION` : le registre de la ligne `SYSTÈME` de la déclaration (`DIRECTION/DIVERGENCE`, « Déclarer la direction ») le compose avec les dimensions de la taxonomie ci-dessous, une base et un modificateur pris dans deux dimensions différentes, sans retenir forcément un profil du catalogue. Un mélange (« éditorial industriel », « produit soigné tactile », « illustré plat sportif ») est valide s’il forme une thèse ; le test de style ci-dessous dit s’il change la surface ou s’il n’est qu’une étiquette.

La `RUN_CARD` ou la trace locale note, sans créer de nouveau schéma :

```text
PROFILE-DECISION — décision réellement modifiée.
DIALS — dials relevés, abaissés ou inchangés.
COUNTERINDICATION — situation où le profil devient nuisible.
EVIDENCE — capture, observation ou preuve montrant son effet.
```

`PROFILE-DECISION` se lit en deux temps : le profil retenu, qui est une intention (vers `DECISION-INTENT`), puis l’effet constaté après capture (vers `DECISION-CHANGE`). Ces libellés se mappent aux champs canoniques d’ACTION : `PROFILE-DECISION` vers `DECISION-INTENT` puis `DECISION-CHANGE`, `DIALS` vers la décision perceptuelle et son scope, `COUNTERINDICATION` vers `RISK` et `LIMIT`, et `EVIDENCE` vers `PROOF/TRACE-LOCATOR` avec méthode, résultat, owner et `NEXT-PROOF`. Ils ne sont ni des états de run, ni des issues, ni des verdicts.

Un profil est refusé lorsqu’il sert de raccourci pour un genre, un ensemble de composants, une esthétique « premium » ou une collection de motifs. Les profils ci-dessous sont des profils internes d’expression ; ils ne sont ni des catégories scientifiques, ni des packs de composants, ni des styles prêts à appliquer.

Le catalogue est **borné et non exhaustif** : l’absence d’un profil ne justifie ni d’en choisir un par confort, ni d’en inventer un nouveau pour chaque brief. Un profil peut être réutilisé seulement si la décision, le public, le contexte et la relation produit restent suffisamment comparables ; la trace doit alors dire `WHY-NOW`, ce qui reste identique et ce qui change. Une répétition due à la disponibilité d’un profil ou à la réussite d’un run précédent n’est pas une décision située. Lorsqu’un profil précédent est disponible, `REUSE-CHALLENGE` s’applique aussi au style, et l’absence de profil reste une sortie valide.

Un profil observé dans une référence réelle, découvert par recherche ou construit pour la décision peut être préféré aux profils internes ci-dessous lorsqu’il sert mieux le JTBD, le public ou le contexte. Il suit la même discipline : intention, axes d’expression, contre-indication, transformation de la référence et `PROFILE-DECISION` dans la trace. Le catalogue interne n’est ni exhaustif ni prioritaire par défaut ; une référence n’est jamais une recette, un profil externe n’est jamais une autorisation de copier une marque, une interface, un asset ou un composant tel quel.

### Taxonomie transversale

Les profils ne sont pas tous du même type. Avant de choisir un profil, distingue sa dimension principale et les dimensions qu’il influence réellement :

| Dimension | Exemples | Question de décision | Axes de `CFT-02` |
|---|---|---|---|
| Composition | `EDITORIAL_PRECISION`, Swiss, modulaire, radial, asymétrique | Comment le regard circule-t-il et où se situe le foyer ? | Structure, Rythme |
| Matière et rendu | `RAW_BRUTALISM`, `TACTILE_VOLUME`, imprimé, plat, métallique | Quelle matérialité ou quel degré de planéité sert le produit ? | Matière |
| Représentation | `PICTORIAL_UTILITY`, pixel art, collage, vectoriel, photographie, 3D | Que rend visible ou compréhensible le mode de représentation ? | Matière, Texte / image |
| Époque et culture | rétro, Y2K, cyberpunk, moderniste, vernaculaire | Quelle mémoire ou relation culturelle est activée, pour quel public ? | Temporalité |
| Densité et énergie | minimaliste, maximaliste, silencieuse, énergique, contemplative | Quelle quantité de signal et de variation la tâche peut-elle porter ? | Densité, Intensité émotionnelle |
| Interaction et temps | instrumentale, ludique, cinétique, réactive, séquentielle | Que change le geste, la transition ou le temps dans la compréhension ? | Mouvement |
| Voix et comportement | populaire, institutionnelle, expérimentale, chaleureuse, radicale | Quelle relation la surface établit-elle avec la personne ? | Voix, Formalité |

Les sept dimensions du registre regroupent dix des douze axes d’expression de `SAVOIR/CRAFT/CFT-02`, leur seul propriétaire ; la dernière colonne donne la correspondance. Contraste et convention ↔ écart ne sont pas des dimensions du registre.

Ces dimensions peuvent être combinées, mais leur combinaison doit produire une thèse. `Y2K`, `cyberpunk`, `rétro`, `pop art`, `Swiss` ou `brutalisme` peuvent être des références culturelles, des influences ou des dials ; ils ne sont pas automatiquement des profils canoniques ni des prescriptions de surface.

À la demande, si un profil peut changer la composition, la voix, la matière ou le contraste, ou si un profil est tiré ou imposé : la table des profils `STYLE/*`, les dials et les styles multi-médias de `SAVOIR/STYLE`.

<!-- différé:début STYLE-PROFILS -->
| Profil | Intention | Expression possible | Contre-indications |
|---|---|---|---|
| `STYLE/RAW_BRUTALISM` | Rendre une position, contrainte ou matière impossible à ignorer. | Structure tendue, type frontal mais lisible, matière franche, contraste net, densité concentrée. | Contexte critique, première fois, données sensibles ou friction qui masque état/action. Ne jamais imiter un défaut d’accessibilité. |
| `STYLE/EDITORIAL_PRECISION` | Donner au langage, au rythme et à la sélection le poids principal. | Baseline, colonnes, blancs calibrés, hiérarchie typo, métadonnées précises, densité séquencée. | Dashboard temps réel, comparaison très rapide ou données dominantes. Éviter la préciosité. |
| `STYLE/PICTORIAL_UTILITY` | Transformer image, illustration ou scène en explication ou repère. | Composition autour d’un artefact, type sobre, matière visuelle porteuse d’une relation produit. | Image sans fonction explicative, droits/provenance/alternative/performance non maîtrisés. |
| `STYLE/QUIET_SYSTEM` | Rendre un système fiable, calme et opérable sans neutralité vide. | Colonnes, baseline, modules réglés, type rationnel, matière réduite à des seuils et états utiles. | Campagne, manifeste ou objet de collection à présence émotionnelle autonome. |
| `STYLE/MAXIMAL_EXPRESSION` | Donner à l’abondance, à l’énergie ou à la pluralité une hiérarchie lisible et mémorable. | Contrastes de masse, couleurs ou matières coordonnées, rythme dense, superposition maîtrisée, contenu riche et points de repos. | Tâche urgente, surcharge cognitive, statut critique ambigu ou public non préparé. |
| `STYLE/DIGITAL_MEMORY` | Transformer une mémoire numérique ou une culture d’écran en relation utile au produit. | Pixel, raster, scanline, interface rétro, signal, néon ou artefact de compression soumis à une hiérarchie actuelle. | Nostalgie plaquée, cliché cyberpunk, faible lisibilité, motion agressive ou performance non maîtrisée. |
| `STYLE/TACTILE_VOLUME` | Donner chaleur, proximité et matérialité à une interaction ou une identité. | Volume doux, ombres calibrées, surface tactile, objets authored, feedback physique et profondeur mesurée. | Contraste faible, affordance ambiguë, interface dense, donnée critique ou poids de rendu excessif. |
| `STYLE/COLLAGE_ASSEMBLY` | Rendre visibles l’archive, la pluralité, la tension ou l’assemblage de sources. | Fragments, découpes, superpositions, échelles disjointes, annotations et provenance intégrées à la composition. | Provenance ou droits incertains, hiérarchie confuse, lecture linéaire indispensable ou collage purement décoratif. |
<!-- différé:fin STYLE-PROFILS -->

### Usage et test

BIBLIOTHEQUE fournit l’architecture, pas l’habillage. Un même objet ou une même scène peut recevoir des expressions différentes sans changer sa responsabilité de preuve.

> **Test de style.** Masque les couleurs de marque, l’image et le logo. Si hiérarchie, type, densité et matière ne traduisent plus une différence substantielle, le profil dépend du médium masqué. Il est légitime si ce médium porte une relation déclarée et dispose d’un fallback. Sinon, il n’y avait pas de profil choisi, seulement une étiquette.

<!-- différé:début STYLE-DIALS -->
### Dials

[À ADAPTER] Les dials sont des relations perceptuelles qualitatives, non des recettes de layout, des valeurs machine ou des scores. Un dial peut rester inchangé si aucune décision du run ne le concerne ; sa position, sa contre-indication, son médium, son scope et sa conséquence observable doivent être formulés sans fabriquer de seuil esthétique.

Les dials sont les axes d’expression de `SAVOIR/CRAFT/CFT-02`, seule liste d’axes : variance et originalité y forment l’axe « convention ↔ écart », la voix typographique l’axe « voix », la matérialité l’axe « matière » ; motion, densité, contraste, formalité et intensité émotionnelle y ont leur ligne.

Aucun dial ne neutralise une exigence d’accessibilité, de contexte critique, de preuve ou de direction retenue. Les dials sont des hypothèses de jugement de SAVOIR ; ACTION vérifie leurs conséquences avec ses méthodes, gates, statuts et verdicts. Ils sont choisis après `DOMAIN-FRAME` et `CREATIVE-BOOT`, seulement s’ils changent une décision ; une position extrême est une décision à défendre, non un style à démontrer. La position retenue, l’alternative ou l’absence justifiée, la contre-indication et la conséquence observable doivent pouvoir être reliées au premier objet.

<!-- différé:fin STYLE-DIALS -->
<!-- différé:début STYLE-MEDIAS -->
### Styles visuels, culturels et multi-médias

Un profil peut s’exprimer dans le graphique, l’interface, l’image, le mouvement, le son, l’espace ou la matière, selon le médium. Le nom du profil ne fixe donc pas une technique. `STYLE/DIGITAL_MEMORY` peut conduire à une typographie, une animation, un son, une texture ou une logique de navigation ; `STYLE/TACTILE_VOLUME` peut concerner une illustration, une interaction, une scène 3D ou un feedback haptique. Toute traduction doit déclarer le médium, les capacités disponibles, les contraintes de production et la preuve adaptée.

Le style est une hypothèse de direction, jamais un raccourci de secteur. Ne déduis pas qu’une marque culturelle doit être maximaliste, qu’un outil financier doit être minimaliste ou qu’un produit technique doit être cyberpunk. Le produit, le JTBD, le public, la donnée, la culture et la contrainte déterminent si une expression est pertinente.

<!-- différé:fin STYLE-MEDIAS -->
### Vocabulaire à rendre observable

Les termes ci-dessous ne sont pas interdits comme citations, hypothèses ou langage de marque. Ils sont insuffisants comme décision seuls. Lorsqu’ils apparaissent dans une justification, ajoute leur conséquence perceptible, comportementale ou technique et leur contre-indication.

| Terme faible seul | À préciser par | À éviter comme preuve de |
|---|---|---|
| « premium », « luxe », « haut de gamme » | proportion, matière, rareté, prix, public, tâche et signal observé | qualité universelle ou statut automatique |
| « moderne », « contemporain », « actuel » | contraste avec une convention datée, public, usage ou contrainte réelle | nouveauté ou pertinence par défaut |
| « beau », « élégant », « propre » | relation de forme, hiérarchie, rythme, lisibilité ou défaut retiré | direction ou efficacité |
| « original », « créatif », « audacieux » | position choisie, parti (écart au modal), risque assumé et différence perceptible | divergence simplement décorative |
| « intuitif », « simple », « fluide », « seamless » | tâche, étape, état, effort, erreur et preuve d’usage | utilisabilité sans observation |
| « cohérent », « harmonieux », « aligné » | relation précise entre éléments, règle de système et exception | approbation globale non vérifiable |
| « immersif », « impactant », « émotionnel » | effet attendu, contexte, durée, risque de surcharge et preuve située | effet garanti sur tout public |

Cette table ne remplace pas le jugement de contexte. Elle empêche seulement le vocabulaire d’acquitter une décision qu’aucun objet, changement ou test ne soutient.

---
