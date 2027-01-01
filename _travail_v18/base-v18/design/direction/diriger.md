# Direction — diriger

Rendre la direction pilotable : cible visuelle, atelier de direction, direction divergente.

## DIRECTION/CREATIVE-BOOT — activer la boucle avant le premier pixel

Pour une décision visuelle ouverte, active avant le build un **Creative Boot** court.

Le boot est un sous-ensemble de la cible (`DIRECTION/CADRES`) ; il tient au maximum les décisions suivantes :

```text
DECISION: décision que le premier rendu doit permettre de prendre
PROMISE: promesse à rendre perceptible
PROOF-OBJECT: objet, état, donnée ou relation qui rend la promesse crédible
GESTURE: premier geste ou action attendu
MODAL: ce que n’importe quelle IA produirait ici (structure, palette, typo, assets) ; se nomme avec les marqueurs de vague datés de `SAVOIR/TOOLS`, que `regard.py` relève sur le rendu
PARTI: garder ou s’écarter — où et pourquoi au regard de la thèse ; projeté dans `direction.parti` (le modal dans `direction.modal`)
STRUCTURAL-TENSION: axe(s) de tension selon BIBLIOTHEQUE (un ou deux, `BIBLIOTHEQUE/TENSION`)
STRUCTURAL-SIGNATURE: relation que cette structure rend possible au-delà de l’héritage
CFT-TARGETS: jusqu’à trois qualités créatives prioritaires pour la construction
FABRICATION: moyens réels (assets, marque, polices, composants, génération, sources, contenu) → essai de la route disponible pour chaque couche qui porte la thèse → plafond par couche (structure, typo, couleur, assets, contenu) → construire, construire avec plafond déclaré, demander X ou changer de route ; inclut la base de l’ancre et ce qu’elle ne permet pas d’affirmer
FIRST-OBJECT: artefact complet construit pour rendre les choix jugeables
DOMINANT-DEFECT: défaut perceptuel ou structurel recherché en premier
```

`DIRECTION` possède la promesse, l’objet, le geste, `MODAL`/`PARTI` et `FABRICATION` ; `BIBLIOTHEQUE` possède la tension et la signature structurelles ; `SAVOIR/CRAFT` possède le jugement des qualités de présence et de fabrication ; `ACTION` possède l’observation, la preuve, la correction et la clôture. Les `CFT-TARGETS` sont un foyer de construction, pas un score : les autres dimensions restent applicables lorsqu’un risque ou une décision les active et ne deviennent `N/A-JUSTIFIED` que si elles sont réellement hors périmètre.

<!-- noyau:début MOY-PLAFOND-LIGNE -->
**Atteindre avant de déclarer.** Sur une décision visuelle ouverte, le niveau visé est haut. Un plafond ne se déclare qu’après un essai par couche qui porte la thèse, écrit dans la trace : atteinte, échec ou interdite. Ce qui est codable se code ; un sujet figuratif ne se dessine pas de mémoire. Génération d’image et outil branché attendent l’accord de la personne. Détail : `DIRECTION/CREATIVE-BOOT`.
<!-- noyau:fin MOY-PLAFOND-LIGNE -->

<!-- différé:début MOY-PLAFOND -->
<!-- concept:HON-03 -->
Avant le premier rendu, le boot doit conduire à un artefact complet, crédible et observable — jamais à un wireframe volontairement creux lorsque les capacités sont disponibles ; lorsqu’elles manquent, `FABRICATION` déclare le plafond avant le build et le rendu sort avec la meilleure route de `DIRECTION/VISUAL_TARGET`. Après observation, la boucle d’édition et la trace prennent le relais : **un défaut dominant**, la modification réelle ou la raison de l’arrêt (`DIRECTION/DOUBLE-LOOP`, one-shot).

**Atteindre avant de déclarer.** Sur une décision visuelle ouverte, le niveau visé est haut ; il se déduit de la destination et ne se demande pas.
- Une demande simple garde un rendu simple : le niveau porte sur la justesse et la finition, pas sur la quantité.
- Avant le premier essai, fais l’inventaire de la portée : ce que l’environnement offre vraiment, couche par couche (connecteurs et MCP, dont les générateurs d’images ; paquets et bibliothèques installables ; recherche ; fichiers fournis), en une ligne de trace.
- Un plafond sous ce niveau ne se déclare qu’après un essai : pour chaque couche qui porte la thèse (typographie, surface, asset principal, objet de preuve, données), essaie la route que l’environnement offre — carte des moyens (`SAVOIR/TOOLS/MOYENS` ; polices ouvertes : `python3 scripts/parcours.py polices "Famille:400,700i"`), connecteur, recherche, génération dirigée si la destination la permet (prompt et exploitation : `SAVOIR/SOURCE`, « Diriger une génération ») — et écris dans la trace l’essai et son issue : atteinte, échec ou interdite.
- Pour l’asset principal et la matière, cherche par rôle, dans l’ordre des routes de ce rôle, en passant à la suivante à un signe d’arrêt (`SAVOIR/SOURCE`, « Routes par rôle ») : dans la carte puis au-delà si elle ne donne rien de juste, et ce qui manque à la scène (geste, lieu, silhouette non reconnaissable) ; une source qui refuse se remplace par un canal officiel ou une autre source, jamais contournée. Un essai par couche qui porte la thèse ; les autres gardent l’héritage.
- Une technique qu’aucune mémoire sûre ne porte se cherche avant d’être codée (`SAVOIR/TECH`, « Chercher une méthode »).
- Une génération d’image, ou un outil branché sur le compte de la personne (connecteur, MCP, clé), attend son accord, même pour une démonstration : il se demande à la prise de brief ; sans accord, la route n’est pas prise et la réponse dit ce qu’elle aurait apporté. Une image générée se marque.

**Pas de figuratif de mémoire.** Ce qui est codable par nature (interface, données, typographie, géométrie, motif) se code. Au niveau haut, la planéité se choisit : une matière codée (grain, trame, papier, lumière, fond perdu) s’essaie contre l’aplat, et l’aplat n’est gardé que s’il gagne. Un marqueur de vague employé ainsi, une fois et sur l’idée, est un moyen (`SAVOIR/TOOLS/CONVERGENCE`). Un sujet figuratif (objet, lieu, personne, animal, plante) vient d’un asset fourni, d’une source ouverte, ou d’une génération dirigée marquée ; s’il reste absent, composer sans lui et le signaler dans `## Manque` ; il ne se dessine qu’en dessin simplifié, déclaré dans `HONNÊTETÉ`, jamais présenté comme le vrai sujet. Sans photo utilisable, la matière peut être un dessin honnête en code, la typographie ou une forme liée à l’idée, jamais un dessin posé par défaut ni un dessin du produit réel (D134, ligne `HONNÊTETÉ`).
<!-- différé:fin MOY-PLAFOND -->

Sa valeur se juge à sa conséquence sur le premier objet, non à la complétude du formulaire ; il peut être omis pour un delta strictement local.

## DIRECTION/VISUAL_TARGET — rendre la direction pilotable

Sur une surface `DIRECTION`, la cible visuelle rassemble les décisions nécessaires avant le build. Elle ne remplace ni la spec détaillée ni les preuves d’ACTION. Elle empêche de commencer avec un adjectif, une palette ou une liste de composants.

| Champ | Décision à déclarer avant le build |
|---|---|
| **Thèse** | Quel monde, quel public et quelle promesse la surface doit-elle rendre crédibles ? |
| **Conséquence observable** | Ce que l’utilisateur doit percevoir, comprendre ou pouvoir faire dans la première scène si la thèse est tenue. |
| **Ancre** | `ANCHOR-GENERATED`, `ANCHOR-OBSERVED` ou `ANCHOR-PROVIDED` ; ce qui a été observé ; attributs retenus, rejetés et limites de transfert. |
| **Silhouette** | Rapport vide/masses, foyer, axe, cadre ou circulation reconnaissable sans le contenu fin. |
| **Relations de plans** | Relation entre premier plan, contexte, asset, preuve et action ; ne pas confondre profondeur décorative et hiérarchie de lecture. |
| **Opération visuelle dominante** | Relation par laquelle un contenu, une preuve ou une donnée rend la promesse perceptible. |
| **Matière / asset** | Rôle dans la promesse, route de production initiale, cadrage, zone sûre, contraste, mobile, fallback et condition de retrait. Une matière native au code — règle, trame d’impression, masque, gradient, typographie, SVG ou composition procédurale — est un choix complet lorsqu’elle porte mieux la relation qu’un asset externe. |
| **Typographie** | Rôle du display, du corps, des données et de l’action ; mesure, cadence et contre-indication. |
| **Objet de preuve** | Objet, média, état ou fenêtre produit qui répond directement à la promesse. |
| **Modal / parti** | Le modal nommé (ce que n’importe quelle IA produirait ici) et le parti : garder ou s’écarter, où et pourquoi, avec raison produit ou perceptuelle. |
| **Résolution initiale** | Quel niveau de contenu réel, d’état, de responsive, d’asset et de détail doit déjà tenir au premier rendu ? |

Cette table est la seule représentation canonique de la cible. L’opération dominante peut être discrète : retenue, vide, séquence, contraste de densité ou émergence d’un signal critique. Elle ne prescrit ni texture, ni type géant, ni masque, ni palette, ni composant.

### DIRECTION/CADRES — correspondance des cadres

La déclaration, le Creative Boot, l’atelier, le cadrage du noyau, la trace légère et la `RUN_CARD` sont des vues de cette cible. La déclaration (`DIRECTION/DIVERGENCE`, « Déclarer la direction ») est la vue écrite à chaque run où la décision visuelle est ouverte ; les autres vues gardent leurs propres règles de moment et de niveau de trace. Une même notion y porte le nom suivant ; elle est écrite une fois, dans la vue qui la rend décisionnelle (règle de réconciliation du noyau).

| Notion | Cible | Déclaration | Cadrage du noyau | Creative Boot | Atelier | Trace légère | `RUN_CARD` |
|---|---|---|---|---|---|---|---|
| Promesse | Thèse ; conséquence observable | vision en tête | situation ; promesse | `PROMISE` | moment humain | thèse | `direction.thesis` |
| Objet de preuve | Objet de preuve | vision en tête (« grâce à quoi ») | objet de preuve | `PROOF-OBJECT` | — | thèse (objet de preuve) | — |
| Geste | Opération visuelle dominante | `GESTE FORT` | geste produit | `GESTURE` | geste produit | thèse (geste) | — |
| Tension | Compilation (tension) | — | tension | `STRUCTURAL-TENSION` (`BIBLIOTHEQUE/TENSION`) | tension | — | — |
| Modal et parti | Modal / parti | — | position/exclusion | `MODAL`, `PARTI` | position et exclusion | modal, trame et parti | `direction.modal`, `direction.parti` |
| Alternative écartée | — | — | contre-choix situé | — | contre-choix situé | proposition (alternative écartée) | — |
| Trame modale | — (test de trame, `BIBLIOTHEQUE/SELECT`) | — | test de trame | — | — | modal, trame et parti | `direction.trame` (facultatif) |
| Ancre et moyens | Ancre ; matière / asset | `MATIÈRE` | ancre ; plafond | `FABRICATION` | — | plafond atteint, essais par couche et contenus marqués | `direction.calibration` |
| Vérité | — | `HONNÊTETÉ` | marquage de vérité | — | vérité de la scène | contenus marqués | — |
| Premier objet | Résolution initiale | — | premier objet | `FIRST-OBJECT` | — | — | `direction.first_object` |
| Signature | Silhouette | — | — | `STRUCTURAL-SIGNATURE` | — | — | `creative_close.signature` |
| Défaut dominant | — | — | — | `DOMINANT-DEFECT` | — | défaut dominant restant | `creative_close.dominant_defect` |
| Registre | — | `SYSTÈME` | — | — | — | — | — |
| Niveau visé | — | `GESTE FORT` | — | `CFT-TARGETS` | — | — | — |
| Composants et finition | — | `SYSTÈME` | — | — | — | — | — |
| Mouvement | — | `SYSTÈME` | — | — | — | — | — |
| Mobile | — | `MOBILE` | — | — | — | — | — |

Le boot et l’atelier n’ajoutent que ce que la cible ne porte pas : la décision du rendu (`DECISION`, la décision dominante de la ligne `RUN`), les qualités visées (`CFT-TARGETS`) et le défaut recherché pour le boot ; le moment humain et le contre-choix pour l’atelier.

### Compilation de la première proposition

Pour une surface visuelle ouverte, ne traite pas les champs de `VISUAL_TARGET` comme une liste indépendante. Compile-les dans cet ordre : **contexte réel → promesse → tension → relation perceptible → objet de preuve → geste → composition → matière, typographie et asset → états et contraintes → premier rendu jugeable**. La sortie attendue est une relation visible dans l’artefact, pas un dossier complet autour d’un artefact générique. Cet ordre décide quoi construire ; la séquence de composition du noyau (intention → … → retenue) dit comment le construire, à partir de la relation compilée.

Les décisions de compilation se lisent dans la table : promesse = thèse + conséquence observable ; relation = opération dominante + relations de plans ; composition = silhouette + relations de plans ; résolution initiale = ligne du même nom.

La qualité ne vient pas d’une police, d’une image ou d’une texture ajoutées séparément, mais du renforcement mutuel de la composition, du contenu, du type, de l’objet de preuve, de la matière, des états et du comportement ; un élément sans relation visible est retiré ou sa limite nommée.

Un registre naturel, organique, éditorial, architectural, tactile ou technique est une hypothèse située, non un preset. Il peut modifier la matière, la respiration, la profondeur, la typographie, la donnée ou le geste lorsque cette relation appartient au produit. Dans une surface de qualité, l’agent peut aussi composer un composant authored : un objet visible dont la silhouette, le contenu, la hiérarchie, la matière et le comportement sont pensés pour le contexte, sans rendre les primitives critiques inhabituelles par principe.

**Qualifier la direction.** Une direction artistique est située lorsqu’elle relie un point de vue, un produit, un public, un contenu, un médium et une contrainte à un premier objet observable. Sa créativité se juge par la pertinence de l’écart ou de la relation produite, pas par la nouveauté seule ; son goût se lit dans la sélection, la proportion et la retenue des choix, pas dans une préférence universelle. Le craft et le polish du rendu construit restent jugés dans `SAVOIR` et vérifiés dans `ACTION` ; ils ne sont pas promis par la seule force de la thèse ou de la référence.

### Test d’utilité de l’ancre

Une ancre visuelle est suffisante seulement si elle apporte au moins :

1. une décision qui change réellement la structure, la hiérarchie, la matière ou le rapport texte/preuve ;
2. une contre-indication identifiable, c’est-à-dire un choix à ne pas transférer ;
3. une liste d’attributs retenus, rejetés et non transférables.

Une image jolie mais sans conséquence de décision est décorative et ne suffit pas comme ancre. Une référence ne prouve ni l’efficacité produit, ni le droit de réemploi, ni l’adéquation au public ; elle documente une relation observée ou une résolution de craft.

### DIRECTION/ASSET-ROUTE — décider la route de production

Toute génération d’image, asset ou ancre `ANCHOR-GENERATED`, attend l’accord de la personne, demandé à la prise de brief, même pour une démonstration (`DIRECTION/EXTERNAL-START`). L’accord demandé dit le coût : trois ou quatre générations par image retenue (`SAVOIR/SOURCE`, « Diriger une génération »).

Lorsqu’un asset ou son absence porte une décision perceptible, nomme **une route de production initiale** avant le build. Cette route peut être révisée sur preuve si la décision de direction reste stable et si la révision réduit un risque de droits, de performance, de fidélité, de maintenance ou d’intégration.

Ce n’est ni un statut, ni une préférence d’outil : c’est une réponse située au rôle de l’asset, aux droits, au délai et à la **destination**. En produit réel, un asset manquant devient une route `CODE-NATIVE` ou `SANS-ASSET`, jamais un faux asset ; en démo, une approximation marquée illustrative. Un contenu absent reste hors de la page et va dans `## Manque` ; exemples marqués seulement pour un produit fictif déclaré.

| Route | À retenir lorsque | À déclarer honnêtement |
|---|---|---|
| `CODE-NATIVE` | La relation utile est mieux portée par type, données, matière, SVG, mise en page ou mouvement produit. | Ce qui ne sera pas simulé comme image, photo ou illustration authentique. |
| `FOURNI` | Un asset réel transmis ou déjà autorisé porte la promesse. | Disponibilité, droit connu ou inconnu, zones de crop et contraintes d’usage. |
| `CURATÉ` | Une source externe autorisée apporte une matière, une preuve ou une spécificité qu’il serait faible de simuler. | Provenance, droit, transformation prévue et raison de ce choix plutôt qu’un voisin facile. |
| `GÉNÉRÉ-DIRIGÉ` | Une image originale sert réellement la direction et aucune source autorisée observée dans le scope, le délai et les droits du run ne résout mieux le besoin. | Direction de composition, référence(s) de calibration, modèle/outil si connu, itérations observées et limites de fidélité. |
| `HYBRIDE` | La valeur vient de la rencontre entre asset, composition, traitement, donnée, type ou code. | Quelle part porte le sens, ce qui est transformé et le fallback si l’asset est retiré. |
| `SANS-ASSET` | La retenue porte mieux la relation que tout asset. | Ce qui porte la promesse à la place et la condition qui ferait revenir sur ce choix. |

La génération ne reçoit ni le rôle de défaut, ni celui de rattrapage décoratif. Une image générée est une **hypothèse visuelle comparable**, non une autorité esthétique. Une référence observée est un calibrateur, non un modèle à reproduire. La recherche ne vaut pas accumulation : elle explore seulement lorsqu’une source, un médium ou un registre peut modifier la direction.

Une route est insuffisante si elle n’explique pas pourquoi l’asset, à son crop réel et dans son contexte réel, augmente la preuve, la compréhension ou la singularité de la surface. Sources par couche : carte des moyens (`SAVOIR/TOOLS`, `[VEILLE]`) ; un asset moyen reçoit le traitement que justifie la thèse (`SAVOIR`, section `DESIGN-ATLAS`), jamais un dessin de remplacement.

### DIRECTION/ANCHOR-RESERVE — réserve `ANCHOR-GENERATED` en enjeu identitaire élevé

Lorsque l’enjeu identitaire est élevé et que seule la voie `ANCHOR-GENERATED` — hypothèse visuelle générée — est utilisée, la `RUN_CARD` porte une réserve explicite : « Direction calibrée uniquement sur hypothèse générée, sans référence observée ni contrainte réelle. » Le statut de direction ne peut pas être `HELD` sans cette réserve ou sans calibration complémentaire par `ANCHOR-OBSERVED`, `ANCHOR-PROVIDED` ou contrainte réelle. Cette réserve décrit une limite de calibration ; elle ne déclare ni l’image fausse, ni la direction invalide par principe. Dans une `RUN_CARD`, cette base est `direction.calibration.basis` : `real_constraint` lorsqu’une contrainte réelle calibre la direction, sinon `generated_only_reserved`, qui interdit `ACCEPTED` (`ACTION/PIPELINE-DIRECTION`).

### Prête à construire

> **Passage à `SPECCED`.** Dans `ACTION/STATUS`, `SPECCED` signifie que la direction, la hiérarchie, le contrat ou l’ancre nécessaires sont disponibles ; cela ne signifie ni construit, ni observé, ni accepté. Une surface `DIRECTION` est prête à construire lorsque chaque champ de la table de `VISUAL_TARGET` est renseigné ou `N/A-JUSTIFIED` ; la route d’asset (`DIRECTION/ASSET-ROUTE`) seulement si nécessaire.

La cible peut vivre dans la `RUN_CARD`, le ticket ou le manifeste local. Après le build, `ACTION/VISUAL_PROOF` vérifie le rendu réel contre cette cible.

---

## DIRECTION/DIRECTION-ATELIER — module officiel de direction située

<!-- différé:début RECONCILIATION -->
`CREATIVE-BOOT`, `VISUAL_TARGET` et `DIRECTION-ATELIER` ne demandent pas trois descriptions concurrentes : la table de `DIRECTION/CADRES` dit quelle notion correspond à quelle autre. Lorsque la même information apparaît sous plusieurs noms, conserve-la dans la vue qui la rend décisionnelle et renvoie les autres vues à cette sortie : la promesse devient la thèse si elle est transformée en position, le parti devient une exclusion s’il gouverne la scène, et l’ancre devient une preuve de calibration si elle modifie la composition. Les champs non transformés ne sont pas recopiés.
<!-- différé:fin RECONCILIATION -->


`DIRECTION-ATELIER` est un module de craft officiel de V1. Il est **activable**, jamais automatique : utilise-le pour une surface `DIRECTION` lorsque la première scène, l’identité, la confiance culturelle ou la relation entre promesse et preuve demandent une position située. Ne l’active pas si son contrat ne peut modifier ni la structure, ni l’objet de preuve, ni le choix de direction. Il ne doit jamais devenir un questionnaire imposé à la personne. La direction reste le propriétaire du cadrage créatif ; la preuve exécutée, les gates, les verdicts et la clôture restent ceux d’`ACTION`.

> **Règle de portée.** Une fois le module activé, son noyau s’applique dans la même trace locale que `DIRECTION/VISUAL_TARGET`. `ACTION` reste le propriétaire de la preuve, de la capture, de `CAPABILITY-BASIS`, des verdicts et de la clôture.

### Noyau du contrat

Le contrat utilise la cible visuelle existante ; il ne la remplace pas par un formulaire parallèle (voir `DIRECTION/CADRES`). Il rend explicites les décisions qui risquent autrement de se réduire à un adjectif, une palette ou une tendance.

| Élément | Décision à rendre retrouvable | Limite à conserver |
|---|---|---|
| **Moment humain** | Dans quelle situation concrète la personne rencontre-t-elle la promesse ? | Ce n’est pas un portrait de public ni une donnée utilisateur validée. |
| **Tension** | Quelle polarité organise la direction : hésitation/élan, densité/respiration, mémoire/disparition, contrôle/transmission ou équivalent situé ? | La tension ne suffit pas si elle ne change aucune décision visible. |
| **Geste produit** | Quelle action, relation ou transformation l’artefact rend-il perceptible ? | Un geste de démonstration ne prouve pas un résultat produit réel. |
| **Position et exclusion** | Quelle lecture est retenue, et quel gabarit, effet ou relation est refusé avec une raison produit ou perceptuelle ? | L’exclusion n’impose ni nouveauté ni opposition artificielle. |

Lorsque le choix est ouvert, formule des familles internes réellement distinctes, puis conserve la position retenue et un **contre-choix situé** : le choix plausible qui serait meilleur sous une autre contrainte. Ces familles restent internes ; la personne reçoit une proposition principale, sauf arbitrage stratégique ou demande explicite. Si aucun choix plausible ne peut modifier la décision, l’absence de contre-choix est `N/A-JUSTIFIED` dans la trace existante. Aucun quota de familles, de variantes ou de builds n’est créé.

### Vérité de la scène et clôture de craft

<!-- noyau:début VERITE-LIGNE -->
**Vérité de la scène.** Un marquage local près du claim ou de l’objet : `OBSERVED` ou `ILLUSTRATIVE` (la fiction l’emporte), plus `MECHANISM` s’il y a lieu. Les labels `TRUTH/*` restent internes ; un artefact fictif le dit visiblement, en langage produit (« données d’exemple », « image générée »). Détail : `DIRECTION/DIRECTION-ATELIER`.
<!-- noyau:fin VERITE-LIGNE -->

<!-- différé:début VER-SCENE -->
<!-- concept:HON-01 -->
Place un **marquage local de vérité** à proximité du claim ou de l’objet concerné. Ce marquage n’est ni un statut ACTION, ni une voie d’ancrage, ni un verdict. Il a deux axes : la **factualité**, `OBSERVED` ou `ILLUSTRATIVE`, obligatoire et exclusive ; la **nature**, `MECHANISM`, qui se cumule avec la factualité. La fiction l’emporte : un élément illustratif rend le tout `ILLUSTRATIVE`.
<!-- différé:fin VER-SCENE -->

| Label local | Signification exacte |
|---|---|
| `TRUTH/OBSERVED` | L’affirmation se limite à l’artefact, la capture, le test ou la source réellement observés ; sa base et son scope restent déclarés selon ACTION. |
| `TRUTH/ILLUSTRATIVE` | L’objet, le contenu ou l’exemple sert à rendre une hypothèse visible ; il ne représente ni une personne, ni une donnée, ni un résultat réels. |
| `TRUTH/MECHANISM` | Le rendu matérialise une relation produit, une action ou une transformation ; il ne prouve pas à lui seul un effet externe, une préférence ou une tâche réussie. |

<!-- différé:début VER-AUDIENCE -->
**Audience.** Les labels `TRUTH/*` sont internes : spec, trace, annotations. Ils n’apparaissent jamais dans l’interface produit. Un artefact fictif ou de démonstration qui sort de l’atelier le dit visiblement, en langage produit et en proportion du risque (« données d’exemple », « marque fictive », « image générée »), sans baisser son niveau visuel.
<!-- différé:fin VER-AUDIENCE -->

Après le build, utilise la capture et les preuves applicables d’ACTION. La critique de craft, consignée dans la revue créative unique, emploie des verbes et leurs effets — par exemple **isole**, **déplace**, **matérialise**, **ralentit**, **efface** — puis nomme le défaut ou la réserve qui reste. « Premium », « beau » ou « créatif » ne constituent pas une preuve de clôture.

Le module est terminé lorsqu’il a changé, confirmé ou abandonné une décision visible, ou documenté honnêtement qu’il ne pouvait pas le faire : `N/A-JUSTIFIED` si aucune conséquence n’était applicable, `NOT-OBSERVED` si la conséquence attendue n’a pas été observée (`ACTION/STATUS`). Il reste un conseil de craft instrumenté : il ne garantit ni goût universel, ni préférence, ni compréhension utilisateur, ni conformité, ni qualité de sortie par simple invocation.

## DIRECTION/DIVERGENCE — direction divergente, déclenchement

Le mode `DIRECTION` exige une comparaison de positions réellement distinctes lorsque la décision est ouverte. Il ne demande pas un catalogue de variantes et n’impose aucun quota de nouveauté.

Avant de diverger, situe la première idée sur les axes de position de `SAVOIR/CRAFT/CFT-02`, leur seul propriétaire : notamment structure, matière, voix, temporalité, densité, rapport texte/image. Pour diverger et nommer le registre, les dimensions du registre ; pour une alternative située, les axes de `CFT-02`, qu’elles regroupent (correspondance dans `SAVOIR/STYLE`, « Taxonomie transversale ») ; pour la structure, les axes de tension (`BIBLIOTHEQUE/TENSION`).

<!-- concept:ALT-01 -->
En `DIRECTION`, considère une **alternative située** lorsque la décision est ouverte et qu’une position différente peut raisonnablement modifier le choix. Elle doit répondre à un public, un JTBD, une contrainte ou une opportunité distincte. Ses leviers sont les axes de `SAVOIR/CRAFT/CFT-02` ; sa matérialisation, sa trace selon le niveau retenu et sa comparaison suivent `ACTION/PIPELINE-DIRECTION` (étapes 3 et 7).

<!-- noyau:début DIR-LEVIERS-LIGNE -->
[REQUIS PAR LE MODULE — premier écran, identité ou scène d’une surface `DIRECTION` dont la décision visuelle est ouverte ; pas pour un correctif local] **Diverger, puis choisir sur texte**, avant tout rendu : inventaire du sujet ; cinq directions d’une ligne, modale comprise, chacune d’un fait propre au sujet ; tirage facultatif. La personne choisit (1-2 questions fermées si une idée est conditionnelle) ; sans personne, choisis une idée sans condition, « choisie sans humain, non vérifiée », avec les deux suivantes ; « plafond limité par le brief » si aucune ne part d’un fait propre à la maison. Puis lis l’étape ESQUISSES ; deux premiers écrans à armes égales, idée retenue et ordinaire bien fait (modale défendue). À l’écran, vérifie que l’idée tient (visible, sans défaut du plancher) ; sinon l’idée suivante, puis l’ordinaire. Lis l’étape CONSTRUCTION ; atelier, `verifier`. Détail : `DIRECTION/DIVERGENCE`.
<!-- noyau:fin DIR-LEVIERS-LIGNE -->

<!-- différé:début DIR-LEVIERS -->
**Diverger, puis choisir sur texte.** [REQUIS PAR LE MODULE — premier écran, identité ou scène d’une surface `DIRECTION` dont la décision visuelle est ouverte ; pas pour un correctif local] Avant tout rendu :

1. **Échantillonner.** Dresse d’abord l’inventaire du sujet (`SAVOIR/CRAFT/CFT-01`). Écris ensuite cinq directions de premier écran, une ligne chacune, dont la modale, chacune avec le fait de l’inventaire qui la porte. La liste vit dans la trace légère, ligne « modal, trame et parti ».
   - La première est le `MODAL` de `DIRECTION/CREATIVE-BOOT` ; la modale au second degré est l’idée astucieuse que tout agent trouverait : c’est ta première idée astucieuse, écrite telle qu’elle vient avant les pistes ; elle sert d’ordinaire bien fait, rendu à côté de l’idée retenue ; un agent ne voit pas sa propre modale, d’où les sources par piste et les deux écrans à armes égales ; un nom de produit inventé passe le même test. Sur un brief vague, pose d’abord une hypothèse de produit (public, promesse) et écris l’inventaire supposé dans la trace : la personne peut le corriger.
   - Les autres directions sont portées chacune par un fait propre au sujet et tirées d’une piste différente du sujet : ce qu’il produit, montré tel quel ; sa forme ou son deuxième attribut qui le signe (le plus saillant est déjà modal), agrandi, recadré ou devenu la structure ; son nom, dont les lettres portent une image ; son lieu ; son rituel ; son opposé ; une donnée qui lui est propre. Le tirage (`python3 scripts/parcours.py tirage`) est facultatif : une source possible de directions, pas une étape imposée.
   - Chacune passe le test du lien : le procédé dit une idée du sujet, il ne décore pas. Un style imposé par le client prime sur le tirage.
   - **Une piste se traduit en marque, en contenu ou en détail**, jamais en costume de l’objet : l’objet imprimé du monde du sujet (ticket, étiquette, horaire, carte) nourrit un détail, il ne déguise pas le rendu en document (`DIRECTION/STANDARD`, « Un vrai produit d’abord »).
   - **Une source par piste.** Pour chaque direction gardée, cherche ensuite ses propres références à partir de son fait, pas de la catégorie (`parcours.py references` avec les mots du fait) ; au moins une recherche hors du domaine, dans le monde du fait (pour un boulanger : un carnet de fournées, un four, un ticket de pesée, plutôt qu’une autre boulangerie). Les références de calibration (`DIRECTION/STANDARD`, « Calibrer le niveau ») disent le niveau ; elles ne donnent pas l’idée.
   - Chacune nomme aussi son registre (voir `SYSTÈME` ci-dessous) ; les directions diffèrent de la modale et entre elles sur au moins deux dimensions du registre (composition, matière, représentation, époque et culture, densité, interaction, voix), pas seulement par l’idée.
   - Un sujet ancré dans un lieu se calibre par ses références locales, pas par un registre « luxe » importé (`SAVOIR/SOURCE`, « Calibration culturelle »).
   - Une donnée calculée devenue image est une piste parmi d’autres, pas le défaut (inventaire : `SAVOIR/CRAFT/CFT-01`).
2. **Choisir sur texte, puis rendre deux premiers écrans à armes égales.** L’idée se choisit sur la liste écrite, avant tout rendu (D130). Avec une personne : elle choisit ; pour une idée qui demande un fait absent du brief, pose au plus une ou deux questions fermées (D129). Sans personne : choisis parmi les idées sans condition et écris « choisie sans humain, non vérifiée » avec les deux idées suivantes ; si aucune idée ne part d’un fait propre à la maison, ajoute « plafond limité par le brief ». Les idées conditionnelles non retenues et leurs questions vont dans la réponse.
   Puis lis l’étape ESQUISSES (`read_route.py --etape ESQUISSES --fichier esquisses.txt`) et rends seulement deux premiers écrans, à armes égales : l’idée retenue (I) et l’ordinaire bien fait (A, la modale défendue en une ligne : ce qu’elle ferait de mieux pour ce sujet). Chacun reçoit ce que reçoit l’autre : sa source, l’élément qui porte son idée poussé au niveau d’expression déclaré (ligne `GESTE FORT`), sa voix typographique, sa matière si elle en a une ; `planche.py` signale une page nettement plus plate que l’autre. Premier écran complet, même contenu, à 1440 px, et aussi à 390 px pour un produit d’abord mobile ; corrige sur capture les défauts de mise en page avant de juger. Planche : `python3 scripts/planche.py planche.png ordinaire.html idee.html --bureau-seul` (sans `--bureau-seul` pour un produit d’abord mobile).
   À l’écran, on ne rechoisit pas au goût : vérifie seulement que l’idée tient, c’est-à-dire qu’elle est visible et sans défaut du plancher (D130, D135). Si elle échoue, repli sur l’idée suivante de la liste, rendue à la place de I ; l’ordinaire seulement si ce repli échoue aussi. Une idée visible et sans défaut du plancher n’est pas écartée parce que l’ordinaire plaît davantage. Les deux écrans sont joints à la réponse. Pour un produit d’abord au bureau, la recomposition à 390 px se construit ensuite sur la direction gardée ; si son idée ne tient pas en mobile, repli comme ci-dessus.
3. **Éprouver sur capture.** L’atelier (`ACTION/ATELIER-EDITION`) sur la retenue : lecture sans le texte, test de retrait et d’intensification, défaut dominant.
4. **Mesurer avant de montrer.** Le parcours par défaut, `python3 scripts/parcours.py verifier page.html --foyer SÉLECTEUR --action SÉLECTEUR` sur la version gardée : recette à toutes ses largeurs, regard (attention, foyer, contraste sur le fond réel, marqueurs de vague), captures @2x, signaux de finition et planche de mouvement, en une fiche ; `--refs DOSSIER` la met à côté des références. Pendant la boucle : `parcours.py captures page.html --version v2` ; `verifier` revient sur la version à livrer.

**Décision étroite.** Si la marque, la structure ou l’asset principal sont imposés et ne laissent ouvert qu’un axe de position (`SAVOIR/CRAFT/CFT-02`), écris trois directions (la modale et deux autres), choisis sur texte, puis rends l’idée retenue et la modale comme ci-dessus ; les étapes 3 et 4 restent dues. Un brief court ou vague n’est pas une décision étroite.

Pour une identité de marque, les deux rendus sont des signes en noir et la planche d’épreuve d’identité (`SAVOIR/IDENTITY`) s’ajoute à celle des écrans.

La suite de la page se construit comme une séquence, dans la direction gardée : avant d’en bâtir la première section, écris-la en une ligne (`BIBLIOTHEQUE/SEQUENCE`), puis vérifie-la sur la page réduite de `verifier`. Cette procédure tient lieu d’alternative située et de premier tour d’atelier. En trace légère, la ligne « modal, trame et parti » nomme les cinq directions écrites et le fait qui porte chacune, les idées conditionnelles, le choix sur texte, qui l’a fait (la personne, ou « choisie sans humain, non vérifiée » avec les deux idées suivantes) et sa raison, la source de chaque écran rendu, la défense de la modale, la vérification à l’écran et le repli éventuel, les marqueurs relevés, la branche gardée ; en décision étroite, l’élément imposé et l’axe resté ouvert.
<!-- différé:fin DIR-LEVIERS -->

<!-- noyau:début DIR-DECLARATION-LIGNE -->
[REQUIS PAR LE MODULE — surface `DIRECTION`, ou surface `STANDARD` ou `ITER` dont la décision visuelle est ouverte] **Déclarer la direction** après le choix de l’idée et avant le premier rendu, avec son nom et sa vision : `MATIÈRE`, `HONNÊTETÉ`, `GESTE FORT`, `SYSTÈME`, `VOIX`, `DÉCLINAISON`, `MOBILE`, en mots qui se vérifient sur capture. Après la capture, chaque ligne est vue ou se corrige. Détail : `DIRECTION/DIVERGENCE`.
<!-- noyau:fin DIR-DECLARATION-LIGNE -->

<!-- différé:début DIR-DECLARATION -->
**Déclarer la direction.** [REQUIS PAR LE MODULE — surface `DIRECTION`, ou surface `STANDARD` ou `ITER` dont la décision visuelle est ouverte] Après le choix de l’idée et avant le premier rendu (sans divergence, avant le premier build), nomme ce que tu vas faire :

```text
DIRECTION — un nom court tiré du sujet (« Piste de relais »), pas un adjectif.
VISION — la thèse en une phrase : ce que la personne doit voir, comprendre ou ressentir, et grâce à quoi.
MATIÈRE — ce que l’on voit hors du texte, d’où cela vient, réel ou dessiné, et en quoi cela montre l’idée ; l’image principale et son traitement ; si elle manque, comment la construire ; toujours déclarée, même plate ou absente.
HONNÊTETÉ — dans un dessin : trait simple, aplats, aucune imitation d’un emballage ou d’un objet réel ; mention visible « dessin » seulement si, au zoom, il peut encore passer pour le réel ; jamais un dessin du produit réel ; photo absente dans `## Manque`.
GESTE FORT — l’élément qui porte l’idée, ce qui est retiré ou calmé autour ; niveau visé, en un test vérifiable sur capture (« qu’on la prenne pour la capture réelle d’une marque soignée »), et l’expression attendue : sobre, affirmée ou expressive, déduite du sujet, du public et de la destination.
SYSTÈME — typographie, couleur, grille et échelle, avec leur rôle ; registre : une base et un modificateur pris dans au moins deux dimensions du registre (composition, matière, représentation, époque et culture, densité, interaction, voix), et deux marqueurs visibles sur la capture ; composants ordinaires et leurs conventions ; finition : rayons, filets, icônes, gris, espacements ; mouvement, ou « aucun » avec sa raison.
VOIX — ton, titre et phrases tirés des faits de l’idée, au niveau d’expression choisi ; un titre qu’une autre maison pourrait imprimer se reprend.
DÉCLINAISON — en une phrase, ce que l’idée devient d’une section à l’autre ; le détail par section reste dans la séquence existante (`BIBLIOTHEQUE/SEQUENCE`).
MOBILE — ce que deviennent le geste et la matière à 390 px, et comment l’image se recadre.
```

Les sept lignes forment la cible concrète : écris-les comme pour un autre designer, avec des mots qui se vérifient sur la capture, jamais un adjectif seul. Après la capture, marque chaque ligne vue ou non vue : une ligne non vue se corrige ou se retire, jamais ne se garde par une phrase. Avant de construire, `python3 scripts/parcours.py leviers tension,précision` traduit le caractère visé (un pôle par paire, deux au plus) en leviers et pièges, avec l’ordre de composition.

Quand le run reprend un rendu précédent, l’antécédent se compare dans `REUSE-CHALLENGE` (`DIRECTION/REUSE`, « Où lire l’antécédent ») ; quand un profil de `SAVOIR/STYLE` est retenu, il se décide dans `PROFILE-DECISION`. Ni l’un ni l’autre ne s’annonce.

La déclaration est une intention (`DECISION-INTENT`), non un verdict : la capture dit ensuite si la direction tient. Un nom ou une vision qu’un concurrent pourrait signer se reprend. Dès que la déclaration est fixée, avant de construire la suite, relis-la contre la page que tu produirais pour n’importe quel brief semblable : une ligne qui s’y retrouverait telle quelle se révise, habillage de gabarit compris (`SAVOIR/STATE`) ; la trace dit ce qui a changé. Montre la déclaration à la personne dès qu’elle est fixée si elle suit le run ; sinon, elle ouvre la réponse, en une ligne. En trace complète, la vision va dans `direction.thesis`.
<!-- différé:fin DIR-DECLARATION -->

La direction retenue ne l’emporte que si son avantage est formulé en une phrase vérifiable reliant la position à un effet attendu sur la tâche, la compréhension, la preuve, la singularité ou la contrainte. Une palette seule, un adjectif ou une variation cosmétique ne constituent pas une direction distincte.

L’axe matière doit toujours être **déclaré**, y compris lorsqu’il est hérité, plat, absent ou inchangé. Il n’impose jamais une texture. Une surface peut être plate, photographique, illustrée, spatiale ou retenue si cette position sert mieux le contenu, la tâche, la preuve ou la contrainte.

Le checkpoint suit `ACTION/PIPELINE-DIRECTION` : la première proposition en tient lieu, sauf action irréversible ou coûteuse ; elle présente la position retenue, l’alternative considérée, la raison du choix et la preuve attendue. Si le regard requis n’est pas disponible, le run indique `BLOCKED`, `EXPLORATORY` ou le statut prévu par `ACTION` ; l’absence ne devient jamais une validation implicite.

---
