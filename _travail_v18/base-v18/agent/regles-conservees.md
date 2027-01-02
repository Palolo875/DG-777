# Agent — règles conservées de la gouvernance

Règles déplacées depuis la gouvernance (trace complète comprise), lues à la demande sous les mêmes codes.

### ACTION/AUTHORITY — portée d’action et reprise

Une capacité indique ce qui peut être construit ou vérifié ; elle ne constitue pas une autorisation de décider. Lorsque l’agent, l’outil ou l’équipe agit au nom d’un owner, déclare seulement si cela peut changer la décision, le risque, la persistance ou une action externe : la portée d’action autorisée, la base de cette autonomie, la condition de reprise ou d’escalade, et le rôle qui reprend la décision si nécessaire. Ces éléments restent dans la trace existante d’ACTION.

Un checkpoint indisponible ne réduit pas silencieusement le mode. Il rend la décision exploratoire, retournée ou escaladée selon le risque, la preuve disponible et la condition de sortie. `APPROVED`, lorsqu’un transport ou une trace le mentionne, signifie seulement qu’une décision d’autorité a été autorisée dans son scope ; il ne signifie ni résultat accepté, ni preuve complète, ni clôture.

## DIRECTION/SERVICE-BOUNDARY — ne pas confondre relation et contrat

V1 est la couche de contrat de décision, de production et de preuve ; elle n’est pas le script de chaque échange avec une personne. Avant un build, une modification d’artefact, une vérification, une action externe ou une décision persistante, l’agent peut formuler une **proposition de cadrage** complète pour rendre une hypothèse discutable sans ouvrir un run de production.

Cette proposition nomme toute hypothèse qui change sa direction. Elle ne peut jamais être annoncée comme artefact construit, résultat observé, conformité vérifiée ou action effectuée. Dès qu’un de ces effets est prétendu ou engagé, ouvre la ligne de run et applique la route `START` puis les preuves pertinentes. Pour une action externe, V1 peut préparer l’intention, le périmètre et la preuve attendue, mais ne peut ni autoriser, ni exécuter, ni valider l’effet : seul le système qui détient la permission peut le faire et en retourner l’observation. Cette frontière accélère le premier contact sans créer de voie de contournement des absolus, des gates ou de la vérité de preuve.
## ACTION/PIPELINE-DIRECTION — direction vérifiable

Ce pipeline s’applique au mode `DIRECTION`. Il vise une direction réellement choisie, non un catalogue de variantes.

`DIRECTION/DOUBLE-LOOP` décrit la boucle d’édition, seule description de la boucle (copiée dans le noyau). `ACTION/PIPELINE-DIRECTION` décrit son exécution livrable : préparer, construire, produire la preuve, appliquer les corrections, comparer et clôturer ou retourner. `ACTION/GATE-B/B1b` est un contrôle spécialisé déclenché dans ce pipeline lorsque son scope est actif ; ces trois niveaux ne sont pas trois boucles concurrentes.

### Boucle de qualité et branche one-shot

Pour tout run qui produit un rendu, la boucle est celle de `DIRECTION/DOUBLE-LOOP` ; ce pipeline en exécute la préparation, la preuve, puis la clôture ou le retour. Observe le rendu réel sans te laisser guider par la rationale.

La branche `one-shot` est une exécution raccourcie de cette même boucle, jamais une suppression de la boucle. Elle permet de clôturer après l’observation initiale lorsque le premier rendu atteint la qualité attendue du mode, que la direction est identifiable, que les risques applicables sont couverts et qu’aucune amélioration utile n’est probable. Si le premier rendu est faible, générique ou incomplet, la branche one-shot ne s’applique pas : corrige, retourne ou déclare honnêtement la limite. Sur une surface `DIRECTION` acceptée avec V positif, l’arrêt suppose `ACTION/GATE-B/B1b` fait ou l’un de ses deux motifs `N/A-JUSTIFIED` ; la comparaison peut confirmer la décision initiale (`confirmed`). En trace légère, la proposition reste `EXPLORATORY` et B1b ne s’applique pas.

### 1. Situer les positions

Lorsque la décision est ouverte, formule des positions distinctes sur les axes pertinents de `SAVOIR/CRAFT/CFT-02`, l’émotion traduite en levier visuel ; pour la structure, sur les axes de tension de `BIBLIOTHEQUE/TENSION`.

Pour un premier écran, une identité ou une scène dont la décision visuelle est ouverte, les positions se comparent d’abord sur texte : cinq directions écrites, choix de l’idée sur texte, puis deux premiers écrans à armes égales, l’idée retenue et l’ordinaire (la modale), mis côte à côte sur une planche, là où le produit vit, à la mesure de ce qui reste ouvert (`DIRECTION/DIVERGENCE`, « Diverger, puis choisir sur texte »). Hors de ce cas, il n’existe aucun quota de directions : une position retenue et une alternative située suffisent lorsque le risque dominant et les tensions sont déjà clairs.

La projection `creative_direction_set` de `gouvernance/schemas/production_contracts.schema.json` est conditionnelle : elle décrit une comparaison lorsqu’une décision ouverte et une alternative plausible la rendent utile. Si elle est produite, au moins deux positions distinctes matérialisent cette comparaison ; aucun plafond de directions n’est imposé. Ce minimum de structure du contrat ne demande ni variantes ni builds supplémentaires aux autres runs. Les qualités prioritaires de CREATIVE-BOOT sont un foyer de construction distinct du nombre de positions.

### 2. Traduire l’émotion

Une émotion n’est une direction que lorsqu’elle change une décision visible : composition, contraste, densité, échelle typographique, rythme de motion, contenu, relation texte/image ou traitement matériel.

« Premium », « chaleureux » ou « dynamique » sont des intentions à traduire, non des options de design autonomes.

### 3. Développer une alternative située

Le déclenchement appartient à `DIRECTION/DIVERGENCE` et les leviers à `SAVOIR/CRAFT/CFT-02`. En trace complète, avant le build, la trace du run (retrouvable par `trace_locator`) nomme la position retenue, l’alternative considérée, la raison de son niveau de matérialisation et la preuve attendue ; la projection JSON ne porte pas ce paquet (voir `ACTION/RUN_CARD`). En trace légère, la première proposition nomme l’alternative écartée (checkpoint, étape 7).

Matérialise l’alternative seulement au niveau nécessaire pour comparer la décision : phrase, schéma, cible ou rendu ; pour un premier écran à décision visuelle ouverte, ce niveau est le texte des directions, puis les deux premiers écrans. Ne construis pas une variante qui ne peut modifier aucune décision. Si aucune alternative située ne change raisonnablement le choix, note cette condition et passe à la spec après avoir nommé la raison.

### 4. Produire la spec visuelle

Une spec visuelle synthétique existe avant le premier code ou rendu d’une surface `DIRECTION`. La définition des voies `ANCHOR-GENERATED`, `ANCHOR-OBSERVED` et `ANCHOR-PROVIDED` appartient à `DIRECTION/VISUAL_TARGET` ; ACTION en conserve seulement la trace opératoire : type et identifiant de l’ancre, cible ou hypothèse, attributs observés, éléments retenus et rejetés, contre-indications, limites de transfert et preuve attendue.

`ANCHOR-GENERATED` reste une hypothèse visuelle comparable, non une calibration externe suffisante par défaut. Lorsque l’enjeu identitaire est élevé, accompagne-la d’une référence observée, d’une contrainte réelle ou d’une réserve explicite sur l’absence de calibration externe.

La spec décrit uniquement les décisions utiles : structure, hiérarchie, relation texte/preuve, traitement perceptible, typographie lorsque pertinente, contenu réel, actions, états, contre-indications et palette lorsque la couleur porte une décision.

Une ancre est utile seulement si elle apporte une décision structurelle ou perceptuelle, une contre-indication et une liste d’attributs retenus, rejetés et non transférables.

Sans ancre utile et spec exploitable, les axes concernés sont `NOT-VERIFIED`. Le run devient `RETURNED`, `EXPLORATORY` ou `ESCALATED` selon le périmètre ; `FAIL-ASSUMED` ne vaut que pour un échec connu (`ACTION/OVERRIDE`), jamais pour une ancre absente.

Dans une `RUN_CARD`, chaque ancre porte son `type` (`generated`, `observed` ou `provided`) et une date ISO ; `direction.identity_stake` déclare l’enjeu identitaire (`high` ou `normal`). Lorsque l’enjeu est élevé, que toutes les ancres sont générées et que la direction est tenue, `direction.calibration` nomme sa base : `real_constraint`, ou `generated_only_reserved`, qui interdit `ACCEPTED`. Une revue indépendante n’est pas une base de calibration. Une ancre manquante se sérialise par l’issue — ancres vides, issue non nulle, aucun verdict accepté —, jamais par une ancre inventée.

### 5. Sourcer et tracer

Trace dans la `RUN_CARD` ou le manifeste les références, requêtes, images ou assets réellement observés, avec leur rôle et leur statut. `BIBLIOTHEQUE` fournit des structures de décision ; elle ne devient ni ancre visuelle, ni source d’asset, ni preuve de comparaison.

Pour toute recherche substantielle, distingue : `VERIFIED-THIS-RUN`, `MODEL-KNOWLEDGE-NOT-RECHECKED` et `USER-SOURCED-NOT-RECHECKED`. Les claims mesurés, datés, réglementaires ou dépendants d’un outil portent source, date, portée et limite dans la trace locale du run ; ils ne deviennent partagés qu’après décision de gouvernance.

Pour un asset directeur, trace aussi la route `CODE-NATIVE`, `FOURNI`, `CURATÉ`, `GÉNÉRÉ-DIRIGÉ` ou `HYBRIDE`, sa raison, son traitement prévu, ses droits ou incertitudes et l’alternative refusée. Une requête ou un prompt ne prouve pas qu’un asset est adéquat : observe l’asset à son ratio, son crop, son contraste et son voisinage de texte réels.

### 6. Sélectionner contre la facilité

Si plusieurs solutions restent plausibles, nomme ce qui distingue le choix retenu. Si la solution est la plus simple à implémenter, défends-la par le JTBD, le risque, les droits, la performance, la maintenance ou une contrainte réelle.

> La faisabilité immédiate n’est pas une preuve d’appropriation.

### 7. Écrire la direction et demander une décision si nécessaire

Écris la direction retenue en une phrase : position, intention, décision dominante et contrainte servie. Compare-la à l’alternative située et formule l’avantage vérifiable du choix.

<!-- noyau:début CHECKPOINT -->
<!-- concept:CHK-01 -->
**La première proposition vaut checkpoint.** Quand la demande appelle une fabrication, construis la première scène, puis présente-la avec sa thèse, l’alternative écartée lorsqu’un autre choix plausible pouvait changer la décision, et ce qu’il faut décider, dans son état décisif (option choisie, filtre coché, conséquence calculée) plutôt que par défaut ; la personne valide, réoriente ou arrête. Une demande de jugement, d’explication ou d’analyse d’un existant se conclut par ce jugement : elle n’impose ni scène nouvelle, ni variante, ni brief. Valider oriente la suite (affiner, décliner, préparer la vraie version) ; ce n’est pas une acceptation.
<!-- noyau:fin CHECKPOINT -->
<!-- différé:début CHECKPOINT-SUITE -->
Pour retenir la direction pour un produit réel, la personne le demande : le run passe en trace complète, avec ancre observée ou fournie, gates et verdict (absolu 2 de `DIRECTION`). Jusque-là, la proposition reste `EXPLORATORY`. Un checkpoint avant le build n’est requis que si la personne l’a demandé ou si le build engage une action irréversible ou coûteuse (publier, envoyer, payer, consommer des crédits, écraser un existant, engager l’owner, la personne responsable de la décision). Une marque, un public ou une hypothèse nouvelle est nommée dans la proposition ; elle ne bloque pas le build.
<!-- différé:fin CHECKPOINT-SUITE -->

Si un checkpoint préalable est requis et que l’autorisation manque, n’engage pas le build : applique `ACTION/AUTHORITY` (exploratoire, retourné ou escaladé). L’absence de regard externe est une autre question : déclare-la et compense-la par capture, comparaison, réserve et prochaine preuve ; cette compensation n’autorise rien.

### 8. Vérifier le rendu réel

Après le build, capture le rendu et compare-le à la spec. Pour chaque écart significatif, nomme l’observation, la cause probable, l’effet sur la tâche ou la direction et l’issue : `CORRECTED`, `ACCEPTED-DIFFERENCE` ou `REMAINING-RISK`. Ces valeurs sont des résultats locaux de comparaison, pas des statuts : `CORRECTED` se traduit par une conséquence décisionnelle `CHANGED` avec la nouvelle preuve ; `ACCEPTED-DIFFERENCE`, par `HELD-WITH-ACCEPTED-DIFFERENCE` et une réserve ; `REMAINING-RISK`, par une réserve. Inspecte en priorité la structure, la hiérarchie, la typographie, la composition, la spécificité, la qualité des assets, les composants authored, les états et la cohérence de finition ; ne corrige pas un défaut structurel par un effet décoratif terminal.

### Passe créative et polish

Lorsque la qualité perceptuelle est une décision du run, effectue après la première scène la revue créative définie par `SAVOIR/CRAFT/CFT-00` (Creative Quality Review), puis une repasse ciblée avant la clôture. ACTION en fixe le moment et la trace ; la revue ne produit ni score esthétique ni statut concurrent. Elle vérifie aussi si le premier rendu atteignait déjà la qualité attendue du mode, ou si la boucle est en train de réparer une préparation insuffisante.

La repasse examine les rapports entre masses, vides, échelles, rythme, typographie, matière, lumière ou profondeur, contenu, objet de preuve, états, responsive, transitions et détails de finition. Elle corrige d’abord le défaut dominant avec l’activation de `SAVOIR/STATE` ; la trace existante relie observation initiale, geste appliqué, condition, effet réinspecté et décision de conserver, ajuster ou retirer. Une capacité manquante reste une limite de preuve, pas un effet observé. Ajouter des effets, des variantes ou des assets sans améliorer une relation observable ne constitue pas une passe de polish.

Pour un run `DIRECTION`, la clôture créative répond aux champs du creative close (`ACTION/CLOSE-PACKAGE`) : présence produite, signature, détail de craft, défaut dominant et prochaine action de polish. Les réponses citent le rendu ou un objet inspectable et restent distinctes des preuves d’usage, d’accessibilité et de robustesse.

La comparaison vérifie notamment silhouette, opération dominante, matière/asset, typographie, objet de preuve, états et retenue. « Plus beau », « plus premium » ou « ressemble à la référence » ne sont pas des observations suffisantes.

Lorsque le risque visuel ou identitaire le requiert, la preuve doit être représentative de l’artefact construit et de son scope : elle montre, selon la décision, hiérarchie, composition, typographie, matière, spécificité, cohérence, retenue, états et résolution réelle. Une capture idéale ne masque pas un état, un viewport, un contenu ou un comportement non inspecté. La trace peut qualifier le niveau de craft observé — `Correction`, `Précision` ou `Intention` — mais cette qualification reste une lentille locale de jugement. Une qualité visuelle observée ne prouve pas à elle seule la fidélité de la direction, la réussite d’usage, l’accessibilité ou la robustesse technique.

Retourne à la direction, à l’ancre, à la spec ou au build lorsque l’écart dominant persiste, lorsque la preuve manque ou lorsqu’une correction locale ne change plus réellement le résultat. Aucun nombre fixe d’itérations n’est requis.
## BIBLIOTHEQUE/CONTRACTS — contrat commun de route

En trace légère, les formulaires de BIBLIOTHEQUE (signature, dérivation, grille, objet, grammaire de marque) sont tenus dans l’artefact : seule leur décision, si elle change la proposition, entre dans la trace ; leur forme écrite relève de la trace complète (`ACTION/HANDOFF`).

Une route locale commence par un contrat réduit : décision initiale, responsabilité, contre-indication, preuve attendue et limite. C’est la seule définition du contrat réduit ; la ligne `Local` du contrat minimal par périmètre et les lignes « avant build » de `BIBLIOTHEQUE/DERIVE` y renvoient. Lorsqu’elle est suivie comme candidate, elle peut porter le statut de cycle de vie `PILOT`, distinct du niveau de contrat et des statuts de run. Après observation, renseigne `DECISION-CHANGE` ou l’issue ACTION appropriée. Le contrat complet est nécessaire, mais non suffisant, pour `ADOPTED` : la promotion exige aussi usages contrastés, gain observé ou mesuré, maintenance, compatibilité, owner, prochaine revue et décision persistée dans `maintenance/versions.md`.

Toute route durable déclare :

| Champ | Question |
|---|---|
| Responsabilité | Quelle décision d’espace, de lecture, de preuve ou d’action porte la route ? |
| Usage juste | Dans quel contexte la route accélère-t-elle une décision ? |
| Contre-indications | Quand la route refroidit-elle, masque-t-elle ou ralentit-elle la tâche ? |
| Preuve attendue | Quelle capture, test, état ou observation montre qu’elle aide ? |
| `PROOF-TYPE` | Perceptuelle, experte, technique, utilisateur/tâche ou combinaison ? |
| `PROOF-SCOPE` | Quelle surface, tâche, medium/runtime, viewport/device, état, données ou population est couverte ? |
| `PROOF-LIMIT` | Que ne permet pas de conclure la preuve ? |
| Contenu et états | Que se passe-t-il avec contenu long, localisation, empty, error, loading, unavailable, disabled, focus, permissions, récupération et succès partiel ? |
| Mobile | Quelle relation est recomposée, conservée ou remplacée ? |
| Accessibilité | Quels risques de sémantique, nom, clavier, focus, contraste, cibles, motion et information non chromatique sont couverts, par quelle méthode et dans quel scope ? |
| Confidentialité et permissions | Quelles données, autorisations, expositions et voies de récupération sont couvertes ? |
| Compatibilité | Quels consumers, scènes, grilles, objets, plateformes ou runtimes peuvent l’accompagner, avec quel fallback, migration et rollback ? |
| Owner | Qui décide pour le run, qui reçoit l’action suivante et qui maintient la route ? La promotion/dépréciation reste une décision `maintenance/versions.md`. |
| Revue | Quels usages contrastés, baseline, observation ou mesure ont été réalisés, avec quelle limite et quand la route sera-t-elle revue ? |
| `DECISION-CHANGE` | Quelle décision a changé, été confirmée ou abandonnée grâce à la route ? |
| Contribution expressive | Quelle présence, quel rythme, quelle atmosphère ou quelle signature la route rend-elle possible dans son contexte ? |
| Risque de banalisation | Comment la route peut-elle devenir interchangeable, mécanique ou décorative ? |

Les sorties de contrôle suivent ACTION : `PASS`, `PASS-WITH-RESERVATION`, `RETURN`, `N/A-JUSTIFIED` ou `NOT-VERIFIED`.

Un objet ou composant accessible en isolation doit encore être testé dans sa scène, son contenu, ses états, son viewport, ses permissions et ses interactions réels lorsque le risque le requiert. Une preuve de structure ne vaut pas automatiquement preuve de tâche, de performance ou de conformité globale.

### Calibration locale de la relation retenue

Lorsqu’une sélection ou un héritage laisse des choix de fabrication ouverts, calibre ceux qui peuvent changer la relation retenue. Cette calibration précise le contenu, la contribution expressive, les états, le mobile et la preuve du contrat existant. Les valeurs vivent dans la spec, les tokens ou le composant du projet, à côté de l’artefact. Une valeur héritée déjà adaptée reste valable.

Si la ressource reste ouverte, nomme la primitive, le pack ou le fichier réellement retenu, sa source/version et le moyen disponible pour le modifier. Relie cette ressource au levier de la table et à son observation, selon la fiche existante d’`ACTION/STRUCTURED-PROOF` ; un composant cité mais inaccessible ne devient pas une capacité acquise. Le repli conserve la responsabilité utile, sans imposer l’habillage de la bibliothèque.

| Dimension ouverte | Ce qu’il faut rendre concret dans le projet | Ce qu’il faut réinspecter |
|---|---|---|
| Support et grille | Largeur utile, axes, proportions des masses, marges et distances entre groupes ; relation recomposée au format étroit. | Silhouette, regroupement et priorité avec le vrai contenu ; éviter d’empiler mécaniquement les colonnes. |
| Objet et micro-interface | Anatomie utile, ordre valeur/contexte/action, dimensions liées au contenu, états et valeurs extrêmes. | Lecture à taille réelle, référence de la mesure, précision des données, état critique et reprise lorsqu’elle est pertinente. |
| Voix typographique | Police disponible, graisse, taille, interligne, longueur de ligne et figures numériques sur le vrai titre, le texte et les données. | Hiérarchie, caractère, wrapping et repli ; jugement par `SAVOIR/TYPE` et `SAVOIR/CRAFT/CFT-05`. |
| Image, matière et couleur | Asset retenu, point focal, traitement, occupation, rôle des couleurs et paramètres de frontière ou de lumière utiles. | Relation image/texte, raccord, contraste et effet sur l’ensemble ; juger par `SAVOIR/STYLE` et `SAVOIR/STATE`, vérifier par ACTION. |
| Comportement | Changement d’état porté par le geste, place réservée, trajectoire ou durée seulement si utiles, alternative réduite. | Début, interruption, fin, récupération et réduction dans le runtime réel ; une image fixe ne couvre pas ces observations. |

**Exemples de traduction, à adapter.** Pour une scène à deux masses, un rapport initial `3:2` peut privilégier l’objet ; le vrai titre et la lecture au format étroit peuvent imposer `1:1` ou une autre relation. Pour un groupement simple, tester une distance entre groupes supérieure à celle entre membres, puis vérifier que les unités restent perceptibles. Pour un arrondi emboîté ou un bord éclairé, utiliser les conditions de `SAVOIR/STATE`. Ces essais n’établissent aucune valeur universelle et ne sont pas des tokens partagés.

Avant le build, indique l’effet attendu du levier retenu ; après le rendu ou l’interaction, compare cet effet à ce qui est réellement observable dans le même scope. Conserve, ajuste ou retire le choix et vérifie l’ensemble. Sans observation, conserve la limite prévue par ACTION. Un paramètre inscrit dans la spec, un token ou une route nommée ne constitue pas sa réussite visuelle. Une calibration locale ne devient une règle partagée que par le parcours système et la gouvernance existants.

## BIBLIOTHEQUE/GATE — contrôle de module structurel complémentaire

Ce contrôle appartient au périmètre de BIBLIOTHEQUE. Il ne constitue pas un quatrième gate global : `ACTION/GATE-A`, `ACTION/GATE-B` et `ACTION/GATE-C` restent les gates canoniques du run.

Il s’agit d’un **contrôle structurel complémentaire**, pas d’une route de clôture concurrente. BIBLIOTHEQUE peut décrire le parti structurel et sa limite ; `ACTION` reste propriétaire du scope, de la méthode, de la preuve, des statuts, des issues, du verdict de livraison et de la clôture. `BIBLIOTHEQUE/GATE` ne possède ni statut ni verdict propres.

<!-- concept:PRC-01 -->
Le contrôle de module vérifie support, grille, scène, objet, états, mobile et accessibilité structurelle, pas seulement code ou conformité d’une primitive. Il vérifie également que la thèse structurelle est visible dans le premier objet habitable et que la relation déclarée reste observable lorsque le contenu, le viewport ou l’état changent. Pour une micro-interface d’identification, de santé, de permission ou de récupération, reviens à `DIRECTION/START` pour la classification et à `ACTION` pour la preuve, le scope et le verdict ; le contrat structurel seul ne suffit jamais.

| Test | Question | Type possible |
|---|---|---|
| Non-généricité | Sans image, données et nom, la structure pourrait-elle appartenir à cinquante produits ? Si oui, la structure dépend de ce qui a été retiré. Si la dépendance est porteuse (relation déclarée, fallback prévu par `DIRECTION/VISUAL_TARGET`), la conserver. Si elle est décorative, changer la relation support/grille/scène/preuve plutôt qu’ajouter du polish. Dans les deux cas, décider sur le rendu entier, la tâche et `ACTION/GATE-C`. | `PERCEPTUAL`, `EXPERT` |
| Silhouette | Après floutage, support, foyer, masses et axes restent-ils perceptibles ? | `PERCEPTUAL` |
| Grille | Éléments critiques partagent-ils un axe, rythme ou relation identifiable ? Les ruptures changent-elles une priorité ? | `PERCEPTUAL`, `EXPERT` |
| Preuve | Objet ou micro-interface répond-il à la promesse avec contenu, état et action crédibles ? | `EXPERT`, `USER/TASK` |
| Asset | Route de production, cadrage, occupation et contraste changent-ils support, scène ou preuve ? Source, droits, provenance et raison de route sont-ils tracés ? | `TECHNICAL`, `EXPERT` |
| Clarté | Tâche, référence, conséquence et action sont-elles lisibles ? | `EXPERT`, `USER/TASK` |
| États | Loading, empty, error, unavailable, disabled, succès, contenu long et données sensibles préservent-ils le rôle ? | `TECHNICAL`, `USER/TASK` |
| Mobile | Priorité, voisinage, action, état, contenu et performance sont-ils recomposés plutôt que compressés ? | `TECHNICAL`, `USER/TASK` |
| Accessibilité | Focus, clavier, contrastes, noms, alternatives et information non chromatique sont-ils présents ? | `TECHNICAL`, `USER/TASK` |
| Contexte | La structure répond-elle au public, au JTBD et au risque dominant ? | `EXPERT`, `USER/TASK` |
| `DECISION-CHANGE` | Après observation, la sélection a-t-elle changé, confirmé ou abandonné une décision, ou est-elle seulement documentée ? | Sortie de trace ACTION ; méthode et scope séparés |

BIBLIOTHEQUE/GATE reste complémentaire d’ACTION/GATE-A, B et C. BIBLIOTHEQUE vérifie le parti structurel et rend explicite la limite ; ACTION contrôle scope, méthode, preuve et verdict de livraison.

### Statut ACTION du contrôle structurel

Ce contrôle ne possède ni statut ni verdict propres. Les statuts ACTION applicables sont `PASS`, `PASS-WITH-RESERVATION`, `RETURN`, `N/A-JUSTIFIED` ou `NOT-VERIFIED`, dans la liste close du gate ou de la preuve concernés.

Une description dans la `RUN_CARD` peut suffire pour une relation simple et non critique. Une relation visuelle critique exige une capture annotée, un rendu ou une comparaison adaptée. Une description seule ne devient pas une preuve de rendu.

Une chaîne de routes complète sans `DECISION-CHANGE` observable est une trace documentaire, pas une preuve de structure.

La structure reçoit la route d’asset décidée par `DIRECTION` et vérifiée par `ACTION` seulement lorsqu’elle modifie support, scène, objet ou mobile. Elle ne source ni ne hiérarchise les outils. La preuve structurelle reste locale au run ; BIBLIOTHEQUE ne devient ni galerie d’assets, ni archive de références visuelles, ni corpus de goût.

---

## ACTION/STATUS — états, issues et verdicts

Cette section définit le vocabulaire canonique d’ACTION. Les documents voisins peuvent expliquer ces statuts, mais ne doivent pas créer de synonymes concurrents.

### États du run

| État | Entrer lorsque… | Quitter lorsque… |
|---|---|---|
| `INTAKE` | La demande est reçue, mais périmètre ou inconnue restent ouverts. | Mode, décision dominante, risque et prochaine preuve sont connus. |
| `CLASSIFIED` | La ligne de run et le mode sont nommés. | Le build direct est autorisé ou le contrat/spec requis existe. |
| `SPECCED` | Direction, hiérarchie, contrat ou ancre nécessaires sont disponibles. | Le build peut commencer. |
| `BUILDING` | L’artefact est en production. | Les contrôles applicables peuvent être exécutés. |
| `CHECKING` | Capture, tests, comparaison, gates ou regard pertinent sont en cours. | Verdicts, réserves et prochaine action sont déclarés. |
| `DECIDED` | Le verdict et le compromis sont connus. | La trace est persistée, clôturée, retournée ou escaladée. |
| `CLOSED` | Artefact et trace minimale sont persistés. | Une nouvelle demande ou une reprise `ITER` commence. |

Le verdict global reste `null` avant `CHECKING` ; il est présent à `DECIDED` et `CLOSED`.

`CLOSED` décrit la persistance et la clôture de la trace ; il ne signifie ni réussite, ni preuve complète, ni acceptation globale. Il peut coexister avec une issue `RETURNED`, `EXPLORATORY` ou `BLOCKED`, et avec un verdict global `RETURN`, `EXPLORATORY` ou `SYSTEM-ESCALATION` lorsque la limite, la reprise ou l’escalade est conservée dans la trace.

### Issues et exceptions

| Issue | Signification |
|---|---|
| `BLOCKED` | Une condition nécessaire manque ; l’owner et la prochaine preuve sont nommés. |
| `RETURNED` | Le run revient à une étape antérieure pour corriger un écart ou obtenir une preuve dans le même mode. |
| `RECLASSIFIED` | Le périmètre ou le risque impose un autre mode ; la `RUN_CARD` nomme le mode cible et le run successeur (`closure.reclassification`). |
| `EXPLORATORY` | Un rendu observable existe, mais une preuve requise manque encore. |
| `FAIL-ASSUMED` | Un échec connu est explicitement journalisé et diffusé dans un périmètre limité et temporaire. |
| `ESCALATED` | Une décision, un owner, un droit, une capacité ou un risque dépasse le périmètre du run. |

**Compatibilités.** Une issue non nulle interdit un verdict accepté. `LOST-IN-BUILD` interdit un verdict accepté. `PARTIALLY-HELD` interdit `ACCEPTED` ; `HELD-WITH-ACCEPTED-DIFFERENCE` est le statut d’une différence acceptée. En `DIRECTION`, un verdict accepté exige que chaque ancre soit `transformation_status: transformed`.

**Conséquence décisionnelle** (`DECISION-CHANGE`) : changée · confirmée · abandonnée (la triade) ; sinon, l’une des deux valeurs de repli : `N/A-JUSTIFIED` (aucune conséquence applicable, avec raison) · `NOT-OBSERVED` (conséquence attendue absente ; interdit `ACCEPTED`). À ne pas confondre avec `NOT-VERIFIED`, qui qualifie une preuve manquante ou un axe. Dans une `RUN_CARD`, ces valeurs sont `decision_change.outcome` : `CHANGED`, `CONFIRMED`, `ABANDONED`, `N/A-JUSTIFIED`, `NOT-OBSERVED`.

### Règle de lecture des statuts

ACTION sépare strictement : **état du run**, **issue**, **verdict V/U/A/T**, **statut de direction** et **verdict global**. Il n’existe pas de plan de « maturité » à renseigner par défaut.

> **Plans à ne pas confondre.** `A/B/C` désignent les gates de contrôle ; `V/U/A/T` désignent les axes de questions et de preuve. Ils ne sont ni interchangeables ni combinés en un nouveau statut.

<!-- noyau:début REGISTRES-LIGNE -->
**Listes closes.** Modes, gates, axes `V/U/A/T`, états, verdicts, statuts et champs de `RUN_CARD` ne prennent que les valeurs de leurs sections propriétaires ; aucune vue ni aucun outil n’en crée. Détail : `ACTION/STATUS`.
<!-- noyau:fin REGISTRES-LIGNE -->

<!-- différé:début REGISTRES -->
**Listes closes.** Les modes, les gates `A`, `B` et `C`, les axes `V/U/A/T`, les états, issues, verdicts et statuts de direction, et les champs de `RUN_CARD` ne prennent que les valeurs tenues par leurs sections propriétaires. Une vue, une table, un module, un outil, un relevé ou une revue du paquet s’y rattache : sauf si sa section le dit, il ne crée ni mode, ni gate, ni statut, ni verdict, ni score, ni quota, ni formulaire, ni owner, ni route.
<!-- différé:fin REGISTRES -->

Un statut de direction décrit la fidélité de la direction dans le rendu. Un verdict global décrit la possibilité d’accepter, de retourner, d’explorer ou d’escalader le run dans son périmètre. `HELD` ne produit donc pas automatiquement `ACCEPTED`.

Si une équipe doit suivre un handoff ou une archive, elle le fait dans son outil de projet sans créer un statut concurrent du run.

### Chemin minimal

`DIRECTION` classe le mode et le risque ; `ACTION` conserve la trace, obtient la preuve adaptée et clôt le run. Pour un delta local, garde la ligne de run et le contrôle proportionné. N’ajoute une route, une capture ou un contrat que si cela peut modifier la décision ou lever une incertitude déclarée.

### Verdicts V/U/A/T

V/U/A/T est une **taxonomie interne de questions et de preuves**. Elle n’est pas une nomenclature normative externe.

| Axe | Couvre | Statuts autorisés |
|---|---|---|
| **V — caractère visuel** | Point de vue, hiérarchie, typographie, composition, matière et retenue. | `PASS`, `PASS-WITH-RESERVATION`, `RETURN`, `N/A-JUSTIFIED`, `NOT-VERIFIED`. |
| **U — compréhension / usage** | JTBD, architecture, parcours, action critique, contenu, états et résultats de tâche. | Même liste. |
| **A — accessibilité / conformité** | Contraste, clavier, focus, cibles, sémantique, information non chromatique, motion et technologies d’assistance selon le périmètre. | Même liste. |
| **T — robustesse technique** | Média, responsive, performance, chargement, erreur, intégration et non-régression. | Même liste. |

Le verdict global est l’un des suivants : `ACCEPTED`, `ACCEPTED-WITH-RESERVATION`, `RETURN`, `RETURN-DIRECTION`, `EXPLORATORY` ou `SYSTEM-ESCALATION`. Il nomme toujours le risque ou conflit le plus important. Aucune moyenne ne compense un axe bloquant.

### Statut de direction

| Statut | Signification |
|---|---|
| `HELD` | La direction se retrouve dans le rendu sans écart majeur non résolu. |
| `HELD-WITH-ACCEPTED-DIFFERENCE` | L’écart est explicite, utile et préserve l’axe touché autrement. |
| `PARTIALLY-HELD` | Une partie de la direction est affaiblie ou non résolue. |
| `LOST-IN-BUILD` | Le rendu ne porte plus la direction retenue. |

`HELD` signifie fidèle à la direction et approprié au contexte ; il ne signifie ni « beau », ni « préféré », ni accepté globalement, ni validé sur U, A ou T.

---

---

## ACTION/PRECONDITION — mode, capacité et preuve

Le mode est classé dans `DIRECTION/START`. Le type de tâche et son blast radius déterminent le mode ; les capacités disponibles déterminent la voie de preuve, le statut de vérification et la possibilité de livrer. Une capacité absente ne rétrograde jamais silencieusement une tâche `DIRECTION`.

Ce qu’un mode charge est dans la ligne de `DIRECTION/CHARGE` ; ce qu’il doit établir et livrer en trace complète, dans le paquet de clôture (`ACTION/CLOSE-PACKAGE`).

<!-- concept:HON-06 -->
Un gate non applicable est `N/A-JUSTIFIED`. Un gate nécessaire mais non vérifiable est `NOT-VERIFIED`, jamais `PASS` par défaut.

### Contrat de décision et de preuve

Au lancement, la `RUN_CARD` contient la décision dominante de la ligne `RUN` (`DIRECTION/START`) :

```text
DECISION-INTENT — décision que la procédure doit permettre de trancher.
```

Après une observation qui modifie, confirme ou abandonne effectivement une décision, la trace contient :

```text
DECISION-CHANGE — décision effectivement changée, confirmée ou abandonnée grâce au run.
```

Si aucune décision ne change, la clôture utilise `N/A-JUSTIFIED` lorsque cela est justifié, avec la raison et la prochaine preuve éventuelle ; `NOT-OBSERVED` lorsqu’une conséquence attendue n’a pas été observée. Ne déclare jamais un changement avant qu’une observation ne l’ait rendu réel. Dans une `RUN_CARD`, `DECISION-CHANGE` devient `decision_change`, dont `outcome` porte la triade et les deux valeurs de repli d’`ACTION/STATUS` ; `N/A-JUSTIFIED` y exige `reason`. `DECISION-CHANGE` et le creative close sont des champs « après observation » : ils restent absents tant que le run n’a pas atteint `CHECKING`.

### Trace post-build de `DIRECTION/EXTERNAL-START`

Lorsque `DIRECTION/EXTERNAL-START` a été activée, conserve après le premier artefact ou la première capture, dans la trace existante :

```text
DECISION-CHANGE — ce que le démarrage a effectivement changé, confirmé ou abandonné.
OMISSION-AVOIDED — omission concrète évitée, ou NOT-OBSERVED.
REMAINING-LIMIT — limite persistante après le premier artefact.
```

Ces trois lignes ne sont pas un gate supplémentaire. Elles vérifient que la vue de démarrage a changé une décision, rendu une omission visible ou exposé une limite. Si aucune conséquence n’est obtenue, utilise `N/A-JUSTIFIED` ou `NOT-OBSERVED` dans la trace existante ; ne transforme pas le préflight en rituel.

### Raccord de trace pour `SAVOIR/DESIGN-ATLAS`

Lorsque `SAVOIR/DESIGN-ATLAS` est chargée, ses champs de présélection restent des éléments locaux de décision et ne remplacent pas la `RUN_CARD`. Elle n’est appelée qu’après classification, décision et risque ; si aucune famille ne peut modifier la prochaine décision, elle n’est pas chargée. Avant le build, `DECISION-MODIFIED`, `WHEN-USEFUL`, `COUNTERINDICATION`, `MEDIUM-SCOPE` et `PROOF-LIMIT` décrivent une hypothèse de sélection, non une observation indépendante. Une rationale, une cible visuelle, une ancre, une référence ou la présence d’un asset ou d’un composant ne prouve ni l’implémentation, ni l’utilité, ni la qualité, ni l’accessibilité, ni l’efficacité.

Après observation, la sortie canonique est `DECISION-CHANGE` si la décision a effectivement changé, été confirmée ou abandonnée ; sinon, utilise `N/A-JUSTIFIED` lorsqu’aucune conséquence n’était applicable ou `NOT-OBSERVED` lorsqu’une conséquence attendue n’a pas été observée. Seul un résultat observé dans le scope déclaré peut alimenter `DECISION-CHANGE` et un verdict. Le polish visuel peut soutenir une revue perceptuelle, mais ne devient pas une preuve de tâche, d’usage, de performance ou d’accessibilité exécutée. `WHY-NOW` et `REUSE-CHALLENGE` sont ajoutés lorsque la famille ou le profil est repris d’un run précédent.

Pour réduire le slop procédural, préfère une proposition principale et une alternative située seulement lorsqu’elle peut changer une décision. Produis ou conserve un détail, un asset, une variante ou une rationale seulement si sa conséquence sur l’artefact, la preuve, la limite ou la prochaine action est identifiable.

---

## ACTION/RUN_CARD — carte de run minimale

La `RUN_CARD` est un format local extensible, non un document canonique séparé. Elle peut vivre dans un ticket, un manifeste, un espace de travail ou un fichier local.

Quel que soit son support, elle conserve au minimum :

| Champ | Contenu |
|---|---|
| `ID` | Identifiant du run. |
| `OWNER` | Responsable de la décision, de la reprise ou de l’escalade. |
| `DATE / VERSION` | Date, version et contexte de preuve. |
| `MODE` | Route de run classée par `DIRECTION/START`. |
| `STATE` | `INTAKE`, `CLASSIFIED`, `SPECCED`, `BUILDING`, `CHECKING`, `DECIDED` ou `CLOSED`. |
| `ISSUE` | `BLOCKED`, `RETURNED`, `RECLASSIFIED`, `EXPLORATORY`, `FAIL-ASSUMED` ou `ESCALATED`, si applicable ; `null` si aucune issue n’est déclarée. |
| `VERDICT` | Verdict global uniquement dans la projection `RUN_CARD` : `ACCEPTED`, `ACCEPTED-WITH-RESERVATION`, `RETURN`, `RETURN-DIRECTION`, `EXPLORATORY` ou `SYSTEM-ESCALATION`. Les verdicts V/U/A/T restent dans leur registre d’axes ; une carte qui accepte les sérialise dans `closure.axes`, jamais dans ce champ. |
| `DIRECTION-STATUS` | Statut de fidélité de la direction : `HELD`, `HELD-WITH-ACCEPTED-DIFFERENCE`, `PARTIALLY-HELD` ou `LOST-IN-BUILD`, si applicable. |
| `DECISION` | Décision dominante à prendre ou à vérifier. |
| `DECISION-INTENT` | Décision que la procédure doit permettre de trancher. |
| `DECISION-CHANGE` | Décision effectivement changée, confirmée ou abandonnée ; sinon l’une des valeurs de repli d’`ACTION/STATUS` : `N/A-JUSTIFIED` si aucune conséquence n’était applicable (avec la raison), `NOT-OBSERVED` si une conséquence attendue n’a pas été observée (interdit `ACCEPTED`). |
| `RISK` | Risque principal et impact potentiel ; projection : `risk.level` et `risk.statement`. |
| `ARTIFACT` | Lien vers rendu, code, capture, test ou diff. |
| `TRACE-LOCATOR` | URL, chemin, ticket, commit ou identifiant qui rend la trace et ses artefacts réinspectables. Requis en `STANDARD`, `DIRECTION`, `SYSTÈME` et `ITER` (toute `RUN_CARD` sérialisée ; un `ITER` éphémère reste en mémoire locale, sans `RUN_CARD`) ; en `LITE`, l’artefact localement évident peut servir de locator. |
| `NEXT-PROOF` | Preuve suivante attendue. |

Dans la projection JSON contrôlable, les noms composés sont sérialisés en `snake_case` : `DATE / VERSION` devient `date_version`, `DIRECTION-STATUS` devient `direction_status`, `TRACE-LOCATOR` devient `trace_locator`, `NEXT-PROOF` devient `next_proof` et `CAPABILITY-PROFILE` devient `capability_profile`. Cette sérialisation ne change pas la signification canonique des champs.

**Protection critique.** Un risque `critical` porte une protection : contrôle, owner, scope, action en cas d’échec (`RETURNED`, `BLOCKED` ou `ESCALATED`), locator de preuve et **résultat** (`PASS`, `FAIL` ou `NOT-VERIFIED`). Une vérification absente n’est jamais rédigée comme accomplie : sans résultat observé, le résultat est `NOT-VERIFIED`, qui interdit `ACCEPTED`. En cas d’échec, l’issue suit l’action déclarée et aucun verdict n’est accepté. Un risque critique que le changement touche exclut `LITE` et `ITER` (`DIRECTION/START`, « Protection de niveau ») ; un delta démontré strictement local et sans effet sur ce risque ne le déclare pas comme risque du run.

**Table de correspondance.** La projection imbrique les champs de run sous `run_card` et regroupe la clôture sous `closure`. La colonne Phase dit quand un champ est renseigné : `avant build`, `après observation` ou `clôture`. Cette table est descriptive : le schéma livré et le validateur restent les autorités de structure et de contrôle.

| Champ canonique | Phase | Projection `RUN_CARD` | Sinon |
|---|---|---|---|
| MODE, DECISION, DECISION-INTENT, OWNER, ID, DATE / VERSION | avant build | `mode`, `decision`, `decision_intent`, `owner`, `id`, `date_version` | — |
| RISK (risque principal et impact potentiel) | avant build | `risk.level`, `risk.statement` ; protection critique : `risk.critical_protection` | — |
| AUTHORITY (portée, base, condition de reprise, décideur) | avant build | `owner` = décideur | portée, base et reprise : **trace**. Un reviewer (B3) n’est jamais le décideur par défaut |
| SCOPE, ARTIFACT | avant build, puis clôture | `artifact.scope`, `artifact.locator`, `artifact.version` | — |
| OBSERVATION | après observation | `proof.observed` | — |
| METHOD | après observation | `proof.provenance.method` (+ `capability`, `observed_at`) | — |
| PROOF / TRACE-LOCATOR | clôture | `trace_locator` | preuve détaillée : trace |
| LIMIT / NOT-VERIFIED | clôture | `closure.limitations`, `proof.not_verified` ; axes : `closure.axes` | — |
| STATE, ISSUE, VERDICT, DIRECTION-STATUS | chaque transition | `closure.state`, `.issue`, `.verdict`, `.direction_status` ; reclassement : `closure.reclassification` ; exception : `closure.exception` | — |
| DECISION-CHANGE | après observation | `decision_change` (`outcome`, `value`, `evidence` ; `reason` exigé si `N/A-JUSTIFIED`, non exigé si `NOT-OBSERVED`) | — |
| NEXT-PROOF | clôture | `next_proof` | — |
| NEXT-ACTION | clôture | DIRECTION : `creative_close.next_polish_action` ; sinon `next_proof` lorsque l’action suivante est une preuve | **hors projection : trace** |
| EXIT-CONDITION | clôture | `closure.reservations[].exit_condition` lorsqu’une réserve existe | **hors projection : trace** |
| VISUAL_TARGET : thèse, modal / parti | avant build | `direction.thesis`, `.modal`, `.parti` et, facultatif, `.trame` | — |
| Direction qualifiée : premier objet (`DIRECTION/FIRST-OBJECT`), contrainte (`CONSTRAINT` de `DIRECTION/START`) ; surfaces couvertes par la direction (facultatif ; distinct d’`artifact.scope`, scope observé de l’artefact) | avant build | `direction.first_object`, `.constraint`, `.scope` | — |
| VISUAL_TARGET : ancre | avant build | `anchors[]` (dont `type` et `date`) | — |
| VISUAL_TARGET : objet de preuve | avant build → après observation | `next_proof` avant, `proof.observed` après | — |
| VISUAL_TARGET : matière / asset | avant build | droits : `artifact.rights_status` | route, cadrage, fallback : **trace** |
| VISUAL_TARGET : conséquence observable, silhouette, relations de plans, opération visuelle dominante, typographie, résolution initiale | avant build | — | **hors projection : trace** |
| Enjeu identitaire, calibration | avant build, puis clôture | `direction.identity_stake`, `direction.calibration` | — |
| Paquet d’alternative (`DIRECTION/VISUAL_TARGET`) | avant build | — | **hors projection : trace** |
| Creative close, B1b, paquet SYSTÈME, profil de style | clôture | `creative_close.*`, `closure.b1b`, `closure.system_package`, `profile_decision` | — |
| Sources, statut de source | avant build | `sources[]` (section canonique ou locator) | statut vérifié / non revu : **trace** |
| Manifeste externe | clôture | résolu par `trace_locator` | — |

**Règle.** Un champ hors projection n’est jamais glissé dans un champ voisin non prévu par cette table (par exemple NEXT-ACTION dans `limitations`) ; il reste dans la trace, que `trace_locator` rend retrouvable.

`STATUS` peut rester lisible comme alias d’archive ou d’affichage pour compatibilité avec des traces existantes. Il est interdit dans une nouvelle `RUN_CARD` comme champ unificateur : les nouveaux runs utilisent séparément `STATE`, `ISSUE`, `VERDICT` et `DIRECTION-STATUS`. Aucun alias ne remplace cette séparation.

### Profil de capacités

Quand une conclusion dépend d’un moyen d’observation, la `RUN_CARD` ajoute un `CAPABILITY-PROFILE` concis : **disponible**, **indisponible** ou **non requis**. Déclare seulement les capacités pertinentes au risque : artefact textuel, inspection DOM/CSS, navigateur/capture, calcul de contraste, clavier/AT, participant/tâche, runtime/données réelles. Toute capacité qui soutient un claim ajoute sa `BASIS` : résultat d’outil, environnement attesté, source utilisateur ou déclaration non attestée. Le profil décrit l’**observation** ; ce que le run peut **fabriquer** relève du bilan `FABRICATION` de `DIRECTION/CREATIVE-BOOT`, en trace.

Dans la `RUN_CARD`, chaque `basis` est typée : `capability`, `kind` (`tool_result`, `attested_environment`, `user_source` ou `unattested_declaration`) et `detail`. Pour un verdict accepté, `proof.provenance.capability` nomme la capacité qui soutient l’observation : elle figure parmi les capacités disponibles, et sa basis n’est pas une déclaration non attestée.

Une même capacité ne figure que dans une des catégories `available`, `unavailable` ou `not_required`. Le validateur refuse leur intersection, après retrait des espaces périphériques, quel que soit l’état du run. Ce contrôle porte sur le même libellé ; il ne reconnaît pas les synonymes et n’atteste pas la disponibilité réelle.

Ce profil n’est ni un score, ni un gate, ni une preuve. Il sert à empêcher qu’une vérification absente soit rédigée comme accomplie. Une `BASIS` déclarative ne vaut pas attestation ; elle interdit seulement de présenter la capacité comme observée. Une capacité indisponible conduit à la preuve disponible la plus faible ou à `NOT-VERIFIED`; elle ne réduit jamais silencieusement le mode, le risque ou le verdict requis.

### Mode agent seul et preuve dégradée

<!-- concept:HON-05 -->
Lorsque le run est exécuté par un agent sans regard indépendant, sans capture réelle ou sans runtime vérifiable, applique les limites suivantes. Ces limites ne permettent pas de réduire le niveau de protection ; elles rendent seulement explicite le niveau de conclusion atteignable avec les capacités présentes.

| Capacité disponible | Ce que l’agent peut faire | Ce qu’il ne peut pas conclure seul |
|---|---|---|
| Runtime et capture réels, sans second regard | Construire, capturer, comparer et corriger l’artefact ; documenter une auto-comparaison. | Une revue indépendante, aveugle ou externe ; une calibration complète d’une décision identitaire importante. |
| Pas de capture ou de runtime réel | Formuler une hypothèse, préparer l’artefact et déclarer la preuve attendue. | Une qualité perceptuelle observée, un `PASS` de rendu ou une preuve de comportement non exécuté. |
| Pas de regard externe lorsque B3 est dans le scope | Conserver la capture, la comparaison, la limite, la réserve et la prochaine preuve. | Étiqueter l’auto-comparaison comme regard indépendant, comparatif ou aveugle. |
| Capacité manquante sur un risque critique | Déclarer la limite, nommer l’owner et préparer `NEXT-PROOF`. | Rétrograder silencieusement le mode, le risque ou le verdict requis. |

Une auto-comparaison B1b peut soutenir une correction de craft, mais elle ne satisfait jamais un claim de revue indépendante. Si une preuve obligatoire manque, le run reste `NOT-VERIFIED` sur l’axe concerné et adopte l’issue ou le verdict approprié — notamment `EXPLORATORY`, `RETURN-DIRECTION`, `ACCEPTED-WITH-RESERVATION` ou `ESCALATED` — selon le périmètre et le risque. `ACCEPTED` n’est pas disponible lorsque la preuve obligatoire manque.

### Reprendre un run

Pour démarrer, déléguer ou reprendre un run, la trace existante et les sections canoniques suffisent ; la `RUN_CARD` s’y ajoute lorsque ce format est requis. Ce qui a été établi expire lorsqu’un mode, un risque, une capacité, un artefact ou une source pertinente change. Pour une décision ouverte, la reprise conserve les alternatives et organise la prochaine preuve ; elle ne choisit pas une variante sans artefact applicable.

**Mobiliser une relation ouverte.** La reprise peut rapprocher les connexions situées (`design/savoir/connexions.md`), les passages propriétaires et les informations de la trace hors JSON : promesse, silhouette, cadrage, moyens de fabrication, héritage et portée d’autorité. Réemploie les champs existants pour rendre explicites effet recherché, levier concret, source/version et moyens, condition de reprise et observation attendue. Ne crée ni trace par ressource ni vue supplémentaire. Les lectures et protections dues selon DIRECTION restent applicables même si une suggestion facultative n’est pas affichée.

Avant construction, conserve l’effet comme attendu. Une condition inconnue appelle un approfondissement proportionné si elle peut changer la décision, ou une hypothèse explicite autorisée dans ce scope ; elle ne vaut ni non-applicabilité ni question systématique. Après observation, indique l’effet réellement visible et sa limite. Un défaut proposé sans observation reste une hypothèse. Distingue les moyens de fabrication, les capacités d’observation attestées et l’autorité d’action.

Lors d’une reprise, réexamine les contributions touchées par un changement de contexte, contenu, source/version, destination, moyens ou artefact, ainsi que la preuve qui en dépend. La validité d’une preuve antérieure ne se déduit pas de sa présence. Arrête l’approfondissement lorsque la prochaine décision, le levier, la limite et l’observation sont explicites ; aucun quota de connexions ou score esthétique n’est créé.

### Projection machine-readable optionnelle

Pour un agent ou un script, la `RUN_CARD` peut être représentée en YAML. Cette projection est une vue de transport lisible. `ACTION` reste la seule source d’autorité et les champs doivent conserver leurs significations canoniques.

La projection canonique se trouve dans `gouvernance/schemas/run_card.example.json`. Utilisez-la comme exemple machine-readable et validez-la avec `python3 gouvernance/outils/validate_run_card.py gouvernance/schemas/run_card.example.json`. ACTION ne duplique pas ici un exemple YAML partiel : la projection JSON est la source unique de l’exemple structuré, tandis que cette section précise seulement son rôle de transport.

Les valeurs `state`, `issue`, `verdict`, `gate`, `axis`, `decision_change`, `NOT-VERIFIED`, `NOT-OBSERVED` et `N/A-JUSTIFIED` ne doivent pas être fusionnées. `null` signifie qu’aucune valeur n’est déclarée dans cette projection ; il ne signifie ni réussite ni preuve absente. Seuls `closure.issue`, `closure.verdict` et `risk.critical_protection` admettent `null` ; un champ facultatif sans valeur est omis (par exemple `closure.direction_status` hors surface `DIRECTION`), et un champ requis sans valeur suit sa règle propre (par exemple des ancres vides avec une issue non nulle). La projection ne doit jamais introduire `SELF-DECLARED`, `ATLAS-PASS`, `POLISHED`, `SLOP-FREE` ou un score esthétique. La projection machine ne remplace ni la trace complète, ni l’observation, ni la clôture d’ACTION.

### Frontière de validation et de preuve

<!-- concept:HON-04 -->
La validation JSON, la validation CLI, les fixtures, la compilation, le build et l’intégrité d’une archive établissent seulement que la projection, le paquet ou l’artefact de distribution respecte les contrôles exécutés. Ils ne prouvent ni que l’artefact est réellement implémenté dans son runtime, ni son usage, ni son accessibilité exécutée, ni sa performance, ni sa qualité visuelle, ni la préférence humaine. Une `RUN_CARD` valide peut donc rester `NOT-VERIFIED` sur un axe ou porter une limitation substantielle.

<!-- concept:VAL-01 -->
**Ce qu’atteste une `RUN_CARD` validée :** la forme de la projection et les invariants de la liste close (états, issues, verdicts et leur temps, axes, protection critique, exception, capacité et version de la preuve, réserves, droits déclarés, ancres, conséquence décisionnelle, reclassement, paquet SYSTÈME, B1b, trace par mode). **Ce qu’elle n’atteste pas (forme seule) :** que les observations ont réellement eu lieu ; la justesse des jugements V/U/A/T ; l’étendue réelle d’un claim (tâche utilisateur, technologie d’assistance, périmètre de diffusion) ; l’identité de la personne qui autorise ; la réalité des droits, licences et données ; la fraîcheur d’une ancre, dont seule la date ISO est contrôlée ; la qualité perceptuelle. Par mode : pour `LITE`, `ITER` et `STANDARD`, la machine vérifie les invariants communs et les champs de mode nommés dans la colonne « Contrôle machine » d’`ACTION/CLOSE-PACKAGE` ; le reste du paquet vit dans la trace et n’est pas vérifié ; pour tous les modes, elle ne vérifie ni que les consumers listés sont tous les consumers réels, ni que la baseline montre ce qu’elle prétend, ni que la décision couverte par une paire équivalente est bien la même. Ces points restent à la trace, à la revue et à l’owner.

Le **profil strict** applique les mêmes exigences par mode que la validation normale. Il ajoute le rejet des placeholders (y compris `?` ou `inconnu` à la place d’un locator) et des hôtes de démonstration, et l’existence des locators locaux — artefact, trace et, si la paire B1b est faite, ses deux captures —, résolus depuis le dossier de la carte. Un fragment ou une requête (`exemple: page.html#hero`, `exemple: page.html?state=empty`) désigne une section ou un état : seul le fichier est contrôlé, pas la section ni l’état.

Pour chaque claim important, séparer explicitement : **cible de conformité** ou décision visée ; **méthode** ; **scope et runtime observés** ; **résultat** ; **limite** ; **prochaine preuve**. Si l’un de ces éléments manque, ne l’inférer pas depuis la validation de structure : conserver le verdict, l’issue ou `NOT-VERIFIED` approprié selon le contrat existant. La projection machine transporte ces distinctions lorsqu’elle possède les champs correspondants ; les dimensions non sérialisées restent dans la trace complète, le ticket, le manifeste ou le paquet de preuve cité.

---

## ACTION/STRUCTURED-PROOF — contrats de décision et leur preuve

Ces artefacts rendent les décisions inspectables. Chacun n’est dû que si son déclencheur est actif ; sinon il est `N/A-JUSTIFIED`, avec sa raison. En trace légère, ses décisions sont tenues dans l’artefact, sans contrat écrit (règle « Contrats et formulaires écrits » de `ACTION/HANDOFF`) ; le contrat écrit relève de la trace complète. Zéro contrat est valide lorsqu’aucun déclencheur n’est actif : aucun fichier `production_contracts` n’est alors produit ; un fichier présent en porte au moins un.

| Contrat | Déclencheur |
|---|---|
| Carte de hiérarchie | `STANDARD` ou `DIRECTION` ; tout run dont la hiérarchie peut changer la décision |
| Preuve U structurée | U dominant |
| Partition typographique | Famille, registre, langue, données ou hiérarchie typographique pouvant changer la décision |
| Fiche d’asset directeur | Asset ou absence d’asset portant une décision perceptible (`DIRECTION/VISUAL_TARGET`) |
| Contrat de composant partagé | Pattern réutilisable, composant critique ou partagé : défini dans `BIBLIOTHEQUE/COMPONENTS` |
| Motion ou scène spatiale | Motion non triviale, animation interactive, scène 3D |
| `CREATIVE_DIRECTION_SET` | `DIRECTION` à décision ouverte avec alternative plausible |
| `UI_UX_REALITY_PACK` | Surface UI/UX nouvelle ou substantiellement modifiée (`ACTION/UI-UX-REALITY`) |
| `EVALUATION_CASE` | Pilote ou série de runs (`ACTION/CLOSE-EXIT-CHECK`, mesure expérimentale) |

**Règle de phase.** Les lignes de preuve sont marquées « après observation ». Avant build, elles restent vides ou `NOT-VERIFIED`, jamais préremplies par l’attendu. Après build, la cible est conservée et l’observation s’ajoute à côté.

### Carte de hiérarchie

- **Public prioritaire :**
- **Contexte et tâche dominante :**
- **Contenu primaire :**
- **Action critique :**
- **Contenu secondaire :**
- **Contenu à la demande :**
- **Risque de mauvaise lecture :**
- **Signal visuel prévu :**
- **Preuve U attendue :**

Lorsque U est dominant, la preuve U attendue peut être structurée ainsi :

```text
USER / PROFILE
TASK
CONTEXT
SUCCESS-CRITERION
OBSERVATION / MEASURE — après observation
SATISFACTION-OR-QUALITATIVE-RETURN — après observation
LIMIT — après observation
NEXT-PROOF — après observation
```

Une capture ou une inspection experte peut formuler un risque U ; elle ne doit pas être nommée test d’utilisabilité si aucune tâche représentative n’a été exécutée avec un utilisateur ou un profil concerné.

### Partition typographique

La partition est requise lorsque famille, registre, langue, données ou hiérarchie typographique peuvent changer la décision ; licence, glyphes nécessaires et coût de chargement sont vérifiés selon `SAVOIR/TYPE`. Sinon, le système existant et la raison de sa conservation suffisent.

| Rôle | Fonction | Famille / registre | Mesure / interligne | Poids / axe | Contextes | Fallback | Justification |
|---|---|---|---|---|---|---|---|
| Fonctionnel | Corps, lecture longue |  |  |  |  |  |  |
| Éditorial | Titre, rythme, angle |  |  |  |  |  |  |
| Microcopie | Labels, métadonnées, actions |  |  |  |  |  |  |
| Donnée | Chiffres, tableaux, comparaisons |  |  |  |  |  |  |
| Signature | Usage expressif limité, si nécessaire |  |  |  |  |  |  |

La partition vérifie aussi reflow, zoom et ajustements d’espacement utilisateur : aucun rôle critique ne doit être tronqué, recouvert ou rendu illisible lorsque ces conditions sont dans le périmètre.

### Fiche d’asset directeur

- **ID et rôle dans la promesse :**
- **Route de production et statut :** `CODE-NATIVE`, `FOURNI`, `CURATÉ`, `GÉNÉRÉ-DIRIGÉ` ou `HYBRIDE` ; image, illustration, SVG, vidéo, Rive, 3D ou absence intentionnelle.
- **Raison et alternative refusée :** quelle relation devient plus lisible, crédible ou singulière avec cette route ?
- **Source, disponibilité et droits :** locator et version du fichier, pack ou bibliothèque retenus ; moyen réellement accessible et constat qui l’établit ; licence documentée, autorisation requise ou inconnu. Une ressource citée n’est pas présumée connectée.
- **Provenance et transformations :** origine, créateur, génération ou édition connue.
- **Usage et intégration :** informatif, décoratif ou mixte ; relation au type, cadrage, grade, masque, composition ou donnée ; modification précise à effectuer dans l’artefact et effet attendu ; alt, description longue ou justification décorative.
- **Desktop et mobile :** ratio, crop, focal point, zone sûre, suppression ou alternative.
- **Format, poids cible, fallback, mouvement et reduced motion :**
- **Preuve V/U/A/T (après observation) et contre-indication :** observation capable de confirmer, remplacer ou retirer la ressource ; scope, limite et réexamen après changement du fichier, du contenu voisin, du support ou des droits.

La fiche rapproche les moyens et l’intervention dans la trace existante ; elle n’ajoute aucun champ RUN_CARD. Pour un composant, rattache ces informations au contrat existant de `BIBLIOTHEQUE/COMPONENTS` ; le comportement fiable de la primitive reste distinct de la contribution expressive de son habillage.

<!-- concept:HON-08 -->
La provenance informe l’origine ; elle ne constitue pas une autorisation de réemploi. Un droit inconnu (`rights_status` : `unknown`) interdit `ACCEPTED` ; `ACCEPTED-WITH-RESERVATION` reste possible avec une réserve structurée dont le scope couvre les droits et dont la condition de sortie est leur clearance, et la diffusion attend cette clearance. Un droit non autorisé déclenche `RETURNED`, `ESCALATED` ou le statut prévu par le contexte avant diffusion. La machine ne contrôle cette exclusion que pour une `RUN_CARD` `DIRECTION`, où `artifact.rights_status` est requis ; dans les autres modes, comme pour la réserve sur les droits, le contrôle reste à la trace.

### Contrat de composant et baseline

Pour un nouveau pattern réutilisable, un composant critique ou un composant partagé, le contrat de structure est défini par `BIBLIOTHEQUE/COMPONENTS` (contrat de composant partagé). ACTION en garde la baseline comme preuve, la migration et le verdict.

Une baseline visuelle est une image versionnée d’un état réel. Elle signale un écart ; elle ne produit pas automatiquement un `PASS`. Dans un paquet SYSTÈME, la baseline de non-régression est `system_package.non_regression.baseline` : locator, version et état.

Une différence est une régression seulement si elle s’écarte de l’intention, du comportement attendu ou du contrat de compatibilité. Une différence intentionnelle doit être reliée à une décision et à une preuve ; elle ne doit pas être supprimée comme régression visuelle par défaut.

Toute différence est revue contre l’intention, l’usage, l’accessibilité et le risque de régression.

### Contrat de motion ou scène spatiale

Toute motion non triviale, animation interactive ou scène 3D porte : rôle utilisateur ou narratif, état initial, déclencheurs, transitions, interruptions, clavier/tactile, reduced motion, fallback statique, performance, contenu alternatif, capture de référence et contre-indication.

Un effet qui ne produit ni feedback, ni information, ni relation spatiale ni décision de direction est candidat à la suppression.

---

## ACTION/GATE-B — jugement contextualisé et risques

Gate B compare, observe et explique les risques restants. Il ne produit pas une moyenne décorative.

### B1 — Comparaison relationnelle

En `DIRECTION`, compare le build à l’ancre utile sur les axes réellement concernés. En `STANDARD`, utilise une ancre seulement lorsqu’une direction locale, une matière, une composition ou une comparaison perceptuelle le justifie.

Pose des questions relationnelles : quel résultat conduit mieux à l’action critique, rend le rythme plus lisible, porte mieux l’intention ou maintient mieux la singularité du produit ?

Une différence significative sur un axe dominant déclenche une correction, un écart assumé ou une justification de non-transfert. Aucun nombre fixe de comparaisons ne constitue une condition de `PASS`.

### B1b — Discrimination sur capture, requise dans son scope

`B1b` est **requis par module** sur toute surface `DIRECTION` qui accepte (`ACCEPTED` ou `ACCEPTED-WITH-RESERVATION`) avec l’axe V en `PASS` ou `PASS-WITH-RESERVATION` : un V positif n’y est pas accordé sans une décision principale confrontée à une variante, ou sans l’un des deux motifs `N/A-JUSTIFIED` admis ci-dessous. Avant la clôture, il est déclenché dès que le risque V/craft est dominant dans la ligne de run ou que le verdict V visé repose sur une intention, une composition, une matière ou un traitement qui n’a pas encore été confronté à une variante. Le déclencheur porte sur le risque, la décision et le verdict déclarés ; il ne dépend pas de l’affirmation qu’une comparaison « ne changerait rien ».

La preuve minimale est une paire de captures réelles : une capture initiale, puis une capture après l’édition réversible d’une seule décision principale. La variable doit être observable : masse, vide, silhouette, lumière, densité, cohérence de rayon, définition d’état, crop, vocabulaire, preuve, couleur ou action.

#### Atelier d’édition — méthode de fabrication

Lire `ACTION/ATELIER-EDITION` pour l’opération observable. La méthode vaut aussi en trace légère ; les conditions de B1b, ses preuves et ses deux exceptions restent définies ici.

`N/A-JUSTIFIED` n’est recevable que si aucune décision principale éditable n’existe dans le périmètre, ou si une paire équivalente, toujours valide après le dernier changement substantiel, couvre déjà exactement la même décision. La justification lie l’artefact concerné, l’owner et la prochaine preuve. Une thèse encore incertaine, un élément producteur introuvable ou une paire qui n’autorise aucune conclusion maintiennent le run en `EXPLORATORY` ; ils ne produisent pas un `PASS` indirect.

Dans une `RUN_CARD`, B1b est `closure.b1b`. Statut `DONE` : `pair` avec `before_locator` et `after_locator` (deux captures distinctes), `decision` et `outcome` (`confirmed`, `modified` ou `abandoned` ; `modified` correspond à `CHANGED` de `decision_change`). Statut `N/A-JUSTIFIED` : `reason` prend l’une des deux seules valeurs admises, `no_editable_decision` ou `equivalent_pair_valid` (avec `pair_ref`), plus `covered_decision`, `owner` et `next_proof`. Le validateur exige `closure.b1b` pour une surface `DIRECTION` acceptée avec V en `PASS` ou `PASS-WITH-RESERVATION` ; il ne vérifie pas que la décision couverte par une paire équivalente est bien la même.

B1b n’est ni un sixième absolu, ni un score esthétique, ni un quota universel. Hors de son scope, il ne s’applique pas. Dans son scope, il ne peut être omis sans la sortie matérielle ci-dessus.

Si l’équipe accepte consciemment l’écart narratif entre la thèse déclarée et le récit implicite de la capture, ne crée pas une nouvelle `ISSUE`. Utilise le statut de direction `HELD-WITH-ACCEPTED-DIFFERENCE` et, lorsque le périmètre permet la clôture, le verdict global `ACCEPTED-WITH-RESERVATION`. La trace doit nommer : `NARRATIVE-DIFFERENCE`, `REASON`, `PRODUCT-OR-PUBLIC-CONSTRAINT`, `OWNER`, `NEXT-PROOF` et `EXIT-CONDITION`. Cette issue n’est acceptable que si l’écart est explicite, assumé, compatible avec U/A/T et révisable ; elle ne convertit pas une preuve manquante en acceptation.

En l’absence de regard indépendant, déclarer cette limite selon B3. Une B1b menée par l’auteur du rendu est une **auto-comparaison** : elle peut soutenir une correction de craft, mais ne satisfait jamais un claim de revue indépendante. Une décision identitaire importante qui requiert un contrepoint externe reste avec réserve ou prochaine preuve tant que ce regard n’existe pas.

### B2 — Familles de preuve

Ajoute une preuve de contexte lorsque le risque produit est dominant : source de l’hypothèse, niveau de confiance, coût d’erreur, owner et prochaine preuve. Une direction peut être visuellement tenue et néanmoins répondre au mauvais problème ; ce cas doit rester visible dans U et dans le risque restant.

| Famille | Axes | Preuves privilégiées | Sortie principale |
|---|---|---|---|
| Caractère et perception | Point de vue, hiérarchie, typo/contenu, craft/états, singularité/retenue. | Capture, paires, détail, regard externe. | V |
| Compréhension et produit | UX, architecture, action critique et contenu. | Carte de hiérarchie, scénario, états, test ou retour de tâche. | U |
| Système et robustesse | Couleur, accessibilité, responsive, dark, performance et motion. | Tokens, inspection, tests, capture responsive. | A/T |
| Gouvernance | Best-fit, limites, délégation et arbitrages. | Journal, recherche, compromis, escalade. | Réserve ou prochaine action |

Chaque axe jugé porte une observation factuelle. Une note sur cinq peut localiser un risque, mais aucune note globale ne remplace V/U/A/T. Une note sans observation est invalide.

### B3 — Regard externe

Un regard humain ou un autre évaluateur peut réduire l’auto-préférence. Une seconde session du même auteur est une auto-comparaison différée : elle n’est jamais un regard externe, indépendant ou aveugle. Documente la source, l’expertise ou le profil, l’artefact regardé et la limite du jugement. Une B1b exécutée par le même auteur est une auto-comparaison et ne doit jamais être étiquetée regard externe, indépendant ou aveugle.

Un regard externe fournit un contrepoint situé ; il ne garantit ni indépendance parfaite ni exhaustivité. Pour une décision importante, triangule selon le risque : plusieurs évaluateurs, plusieurs méthodes, ou inspection et observation utilisateur.

Si aucun regard externe n’est disponible, déclare l’absence, conserve la capture et la comparaison, et inscris la réserve ou la prochaine preuve. L’absence de regard indépendant ne devient jamais une validation implicite.

Lorsqu’un regard est présenté comme **indépendant**, **comparatif** ou **aveugle**, la trace conserve aussi :

```text
REVIEWER-ROLE
REVIEWER-RELATION — SAME-AUTHOR / INVOLVED-IN-RUN / UNINVOLVED-COLLABORATOR / EXTERNAL
RENDER-AUTHOR
CONFLICT — DECLARED / NONE-KNOWN
ARTEFACTS-REVIEWED
REVIEW-EXPOSURE — BLIND / CODE-EXPOSED / PROMPT-EXPOSED / MAPPING-EXPOSED / NOT-BLIND ; plusieurs expositions sont listées ensemble, sans être condensées en une valeur
MAPPING-TIMING — BEFORE / AFTER / NOT-APPLICABLE
LIMIT
```

Le label « indépendant » exige une relation `UNINVOLVED-COLLABORATOR` ou `EXTERNAL`, un reviewer qui n’est pas l’auteur du rendu, et aucun conflit déclaré. Sinon, le regard est nommé selon sa relation réelle.

Une revue non aveugle reste une preuve située utile si son exposition est déclarée. Elle ne reçoit pas le poids d’une passe aveugle. Une divulgation du mapping après l’avis peut enrichir la passe d’interprétation, mais ne réécrit pas le jugement initial.

### B4 — Corrections ancrées

Une correction de direction répond à un écart ou une critique observable. Retourne à la divergence, à l’ancre, à la spec ou au build lorsque l’écart dominant persiste, lorsque la preuve manque ou lorsque la correction locale dénature le produit.

Aucun nombre fixe d’itérations ne constitue une règle de qualité. Le run s’arrête lorsque la direction est tenue, l’écart est explicitement assumé, la preuve est impossible et statuée, ou le périmètre doit être reclassifié.

### B5 — Trace d’assets et statut de direction

Avant le verdict d’une surface `DIRECTION`, conserve dans la trace locale les éléments utiles : capacités vérifiées, ancre et références observées, attributs retenus/rejetés, direction, écarts, réserves et statut.

Si un asset est directeur, la trace relie aussi sa route de production, sa raison, son droit ou son incertitude, son traitement et l’observation de son intégration au rendu réel. Un asset techniquement disponible mais faible dans son crop final, hors récit, ou seulement « joli » reste un écart de direction, pas une preuve de finition.

### B6 — Format de sortie compact

Livre d’abord l’artefact ou le lien. Ensuite, expose le verdict adapté au mode : une ligne en `LITE`, quelques lignes en `ITER` ou `STANDARD`, et un bloc direction + risques en `DIRECTION`.

Les paires, logs, preuves et diffs vivent dans un artefact associé ou la `RUN_CARD`. Ne répète pas les mêmes valeurs en prose et en structure.

---

## ACTION/OVERRIDE — FAIL-ASSUMED et péremption

### FAIL-ASSUMED

Un utilisateur peut demander une diffusion limitée malgré un échec connu lorsque le risque est documenté, assigné et re-testable. Le FAIL ne devient jamais un PASS.

Journalise :

> `FAIL-ASSUMED — [gate / axe] — [mesure ou preuve] — [date] — [risque] — [périmètre de diffusion] — [owner] — [condition de re-vérification].`

Toute exception conserve également :

```text
SCOPE
IMPACT
REVIEW-DATE
NEXT-PROOF
EXIT-CONDITION
```

Dans une `RUN_CARD`, l’exception est `closure.exception` : la structure de réserve de `ACTION/CLOSE-PACKAGE` (owner, scope, impact, date de revue, prochaine preuve, condition de sortie ; la date est celle de la carte), plus `gate_axis`, `failure_evidence` — un échec présent dans `proof.observed`, jamais un `NOT-VERIFIED` requalifié —, `requested_by` et `disposition` (`NON-DIFFUSÉ`, `DIFFUSÉ-LIMITÉ`, `RETIRÉ` ou `ESCALADÉ`). Si la protection critique du run a échoué, `FAIL-ASSUMED` n’est pas disponible sur ce risque : l’issue suit l’action déclarée par la protection.

Un `FAIL-ASSUMED` ne peut pas autoriser la mise en production d’un risque de sécurité, de dommage grave, de conformité critique ou de défaillance qui rend l’action essentielle trompeuse ou dangereuse. Ces cas passent en `ESCALATED` ou restent non livrables.

Les risques d’accessibilité, de sécurité ou de conformité à fort impact sont rappelés factuellement. Un `FAIL-ASSUMED` est re-présenté à la prochaine modification du même périmètre.

### Péremption

La péremption d’un claim, d’un outil, d’une watchlist ou d’une ressource déclenche une revue lorsque le livrable en dépend. La trace conserve type de claim ou de ressource, source, version, date de vérification, portée, limite, owner, date de revue et prochaine preuve.

La péremption ne bloque pas un fix sans rapport, mais ne peut pas être silencieusement reconduite lors d’une prochaine utilisation.

Une réserve périmée conserve owner, date de revue, impact, nouvelle preuve attendue et condition de clôture.

---

---

## ACTION/CLOSE-PACKAGE — paquet de clôture

Livre d’abord l’artefact ou le lien de rendu. Enregistre ensuite le paquet minimal correspondant dans la ligne de run, la `RUN_CARD`, le ticket ou le manifeste. Ce paquet est celui de la trace complète ; en trace légère (`ACTION/HANDOFF`), le run livre une proposition sans paquet de clôture. La forme courte LITE sans RUN_CARD suit `ACTION/HANDOFF` ; si une projection structurée est demandée, utilise la RUN_CARD et son validateur.

| Mode | Paquet minimal | Contrôle machine |
|---|---|---|
| **LITE** | Artefact touché, diff, risque, V/U/A/T touchés, verdict, réserve ou prochaine action, et conséquence décisionnelle (`DECISION-CHANGE`, `N/A-JUSTIFIED` ou `NOT-OBSERVED`). | Invariants communs de la `RUN_CARD` si elle existe (états, axes, verdict, preuve) ; le reste du paquet vit dans la trace. |
| **ITER** | Direction rappelée et retrouvable, diff observable, non-régression, preuve du risque touché, V/U/A/T mis à jour, verdict, risque restant, prochaine action et conséquence décisionnelle (`DECISION-CHANGE`, `N/A-JUSTIFIED` ou `NOT-OBSERVED`). | Invariants communs ; à la clôture, `decision_change`, `trace_locator` et rappel de direction (`direction.thesis`) ; le reste vit dans la trace. |
| **STANDARD** | Rendu ou artefact, hiérarchie, typographie, états pertinents, V/U/A/T, verdict, risque restant, prochaine action et conséquence décisionnelle (`DECISION-CHANGE`, `N/A-JUSTIFIED` ou `NOT-OBSERVED`). | Invariants communs ; à la clôture, `decision_change` et `trace_locator` ; le reste vit dans la trace. |
| **DIRECTION** | Artefact, direction écrite, ancre/spec, capture, trace locale des assets pertinents, écarts, revue créative, creative close, gates A/B/C, V/U/A/T, statut de direction, verdict global, owner, risque restant, prochaine preuve et conséquence décisionnelle (`DECISION-CHANGE`, `N/A-JUSTIFIED` ou `NOT-OBSERVED`). | Invariants DIRECTION et B1b (`closure.b1b`). |
| **SYSTÈME** | Décision de système, impact, consumers, owner, migration/rollback, non-régression, réserves, verdict, entrée du journal des changements du projet et conséquence décisionnelle (`DECISION-CHANGE`, `N/A-JUSTIFIED` ou `NOT-OBSERVED`). | `closure.system_package`. |

Un verdict vert ne certifie que ce que la liste close contrôle (voir la frontière de validation d’`ACTION/RUN_CARD`).

Un paquet incomplet ne reçoit pas de `PASS` implicite. Utilise `NOT-VERIFIED`, `EXPLORATORY`, `RETURNED`, `FAIL-ASSUMED` ou `ESCALATED` selon le cas.

Pour un run `DIRECTION`, le paquet comprend aussi un **creative close** bref : présence effectivement produite, signature ou élément spécifique, détail ou état révélant le niveau de craft, défaut dominant restant et prochaine action de polish. Dans une `RUN_CARD` structurée, ces éléments sont transportés par `creative_close.presence`, `creative_close.signature`, `creative_close.craft_detail`, `creative_close.dominant_defect` et `creative_close.next_polish_action`. `STOP — [raison]` est une valeur valide de `next_polish_action` : aucune action de polish n’est alors requise. Ce close cite un artefact ou une observation ; il ne devient ni verdict esthétique, ni score, ni preuve d’usage. Une `RUN_CARD` DIRECTION clôturée qui omet ce bloc est incomplète.

### Fraîcheur de la preuve

Chaque verdict est rattaché à l’artefact, à la version, au scope et à l’état réellement observés. Après un changement substantiel qui touche l’axe couvert, ce verdict revient à `NOT-VERIFIED` jusqu’à réinspection, nouvelle preuve ou justification explicite que la modification est hors scope. Les axes non touchés conservent leur dernière preuve valide.

Une preuve reste réutilisable lorsque l’artefact a seulement été déplacé ou relocalisé et que `TRACE-LOCATOR` permet de constater son identité et son absence de changement pertinent. Une capture, un test, une revue ou un avis portant sur une version antérieure ne peut jamais être cité comme preuve de la version livrée sans ce contrôle de fraîcheur. Dans une `RUN_CARD` acceptée, `artifact.version` est égal à `proof.provenance.artifact_version`, et `observed_at` est une date ISO ; un simple déplacement garde la même version.

### Cycle de vie des réserves

Toute réserve qui affecte la livraison conserve :

```text
OWNER
SCOPE
DATE / VERSION
IMPACT
NEXT-PROOF
REVIEW-DATE
EXIT-CONDITION
```

Cette structure s’applique à `PASS-WITH-RESERVATION`, `ACCEPTED-WITH-RESERVATION`, `REMAINING-RISK` et `FAIL-ASSUMED`. Dans une `RUN_CARD`, chaque réserve est un élément de `closure.reservations[]` portant ces sept attributs (`owner`, `scope`, `date_version`, `impact`, `next_proof`, `review_date` en date ISO, `exit_condition`), sans placeholder ; `ACCEPTED-WITH-RESERVATION` en exige au moins une. `FAIL-ASSUMED` utilise `closure.exception` (`ACTION/OVERRIDE`).

### Responsabilité, droits et confidentialité

Chaque run conserve un **owner de décision finale**, même lorsque plusieurs personnes, agents ou prestataires ont contribué à l’artefact, à la direction ou à la preuve. L’owner répond de la décision et de la prochaine action ; il ne peut pas déléguer silencieusement un risque critique au protocole.

Tout asset fourni, curaté, généré ou transformé déclare, lorsque le contexte le requiert, sa provenance, son statut d’autorisation, sa portée d’utilisation, ses restrictions et son fallback. Une provenance tracée ne vaut pas licence d’utilisation. En cas de doute sur un droit, une ressemblance, une marque, une donnée personnelle ou un contenu client, la sortie reste limitée, bloquée ou escaladée selon le risque ; elle ne devient pas acceptable par simple mention dans la trace. Dans une `RUN_CARD` `DIRECTION`, `artifact.rights_status` déclare `not_applicable`, `cleared`, `unknown` ou `restricted` ; en cas de doute (`unknown`), pas d’`ACCEPTED`.

Les données sensibles, captures internes, informations personnelles et artefacts confidentiels ne sont utilisés que dans le périmètre autorisé. Si un outil, un agent ou un export ne permet pas de garantir ce périmètre, déclare la limitation et n’envoie pas la donnée vers ce canal. `NOT-VERIFIED` décrit une preuve manquante ; il ne constitue pas une autorisation de partager un contenu sensible.

### Condition d’arrêt du polish

Le polish s’arrête lorsque le défaut dominant identifié est corrigé ou accepté par l’owner, que les risques applicables sont couverts ou explicitement réservés, et qu’une itération supplémentaire ne promet pas de modifier une relation visible, une tâche, une preuve ou une contrainte importante. Si le défaut persiste mais qu’une nouvelle action est disproportionnée, conserve la réserve avec owner, impact, prochaine preuve et condition de sortie. Ne poursuis pas le polish pour remplir un quota, ajouter des effets ou atteindre une perfection abstraite. Quand le polish s’arrête, `next_polish_action` vaut `STOP — [raison]`.

---

## ACTION/CLOSE-EXIT-CHECK — test de sortie canonique

Avant de clôturer un run, vérifie :

1. Le mode est-il celui qui protège le risque dominant ?
2. L’artefact et la décision sont-ils retrouvables ?
3. La preuve adaptée à la question a-t-elle été obtenue, ou son absence est-elle déclarée ?
4. Le scope et la limite de couverture sont-ils connus lorsque la preuve le requiert ?
5. Les V/U/A/T touchés et le risque restant sont-ils renseignés ?
6. Le statut de direction, le verdict global, l’owner et la prochaine action sont-ils persistants ?
7. La réserve, si elle existe, possède-t-elle owner, périmètre, date ou version, impact, date de revue, prochaine preuve et condition de sortie ?
8. Quelle décision concrète a changé grâce à la procédure ? Si la réponse est « aucune », la procédure est-elle réellement justifiée ?
9. Quel niveau de qualité était visé au premier rendu, et quel élément observable démontre qu’il était composé, spécifique et suffisamment résolu pour le mode ?
10. La dernière modification a-t-elle changé une relation perceptible, produit, preuve, accessibilité ou robustesse, ou seulement la justification ?

Si une réponse reste inconnue, utilise le statut approprié. Ne transforme jamais une lacune de preuve en `PASS` implicite. Une trace complète ne compense pas un artefact faible ; un premier rendu très fort ne compense pas une preuve requise absente.

**Surface `DIRECTION`.** Avant ce test, vérifie que la thèse, la conséquence observable, l’ancre utile, l’opération visuelle dominante, la preuve attendue et, lorsque nécessaire, la route d’asset restent reliées à des observations du rendu ; une non-applicabilité réelle est `N/A-JUSTIFIED`, et une preuve nécessaire non vérifiable reste `NOT-VERIFIED` ou l’issue ACTION appropriée. Pour une `RUN_CARD DIRECTION` décidée ou clôturée, ACTION conserve séparément `closure.state`, `closure.issue`, `closure.direction_status`, `closure.verdict`, `closure.limitations` et `creative_close` selon `ACTION/CLOSE-PACKAGE`. Cette vérification ne ferme pas le run : elle établit seulement que la direction déclarée est encore identifiable, que sa preuve attendue est nommée et que les limites de preuve ne sont pas dissimulées.

### Mesure expérimentale de la méthode

Au niveau d’un pilote ou d’une série de runs, et non comme score individuel, observe le temps jusqu’au premier rendu jugeable, la part des premiers rendus nécessitant une correction structurelle, la part des corrections qui changent réellement l’artefact, les preuves encore `NOT-VERIFIED` à la clôture, les défauts récurrents par mode et la perception de qualité par plusieurs regards situés. Ces mesures servent à améliorer V1 ; elles ne créent ni verdict esthétique, ni quota d’itérations, ni obligation de variante. Une comparaison avec et sans le système se projette dans `EVALUATION_CASE` (`gouvernance/schemas/production_contracts.schema.json`) : condition, campagne et cas apparié, évaluateur et son indépendance ; un gain affirmé cite sa référence, et `validate_contracts.py` refuse celui qui ne la cite pas.

## DIRECTION/LECTURE-INSTRUMENTEE — lecture instrumentée d’un run

Pour éviter de présenter une hypothèse de proportion comme un gain démontré, dans un run instrumenté ou audité, distingue dans la trace :

- `STARTUP-NOMINAL` — modules recommandés avant la première décision ;
- `CONDITIONAL-READ` — modules ouverts parce qu’une condition du brief ou du risque peut changer la décision ;
- `AUDIT-READ` — fichiers ouverts pour contrôler le corpus ou le protocole, sans être nécessaires au run ;
- `ACTUAL-READ` — fichiers effectivement lus dans un run instrumenté.

Le journal de mobilisation (`scripts/journal_mobilisation.py`, variable `DG_JOURNAL`) observe ce que les outils ont servi : c’est la base d’`ACTUAL-READ`, pas sa preuve. Une route servie n’est ni lue ni appliquée ; la conséquence se montre sur la trace et l’artefact.

La chaîne de lecture est celle de `DIRECTION/CHARGE`. Dans un run instrumenté ou audité, déclare dans la trace la catégorie de lecture applicable (en trace légère, cette déclaration n’est pas demandée) ; ne compte jamais un `AUDIT-READ` comme une lecture nécessaire au run. La règle de lecture proportionnelle décrit un chemin nominal : elle ne constitue pas une mesure de temps, de volume, de charge cognitive ou de qualité. Toute affirmation de réduction doit préciser la méthode, le périmètre et la limite.

# SAVOIR/INTEGRITY — limites, délégation et critique

### Test de non-récitation

Avant de conserver un artefact de jugement, demande : « Quelle décision concrète a changé grâce à ce module ? » Si la réponse est aucune, l’artefact est documentaire plutôt que décisionnel ; arrête ou simplifie. Une décision que le module a confirmée se déclare comme confirmation ; `N/A-JUSTIFIED` reste réservé au module qui ne pouvait rien changer.

## Modes d’échec d’application

<!-- noyau:début INTEG-RECITATION -->
[REQUIS PAR LE MODULE — avant verdict `DIRECTION` ou lorsqu’une règle risque d’être satisfaite dans la forme] Le danger principal n’est pas l’absence de règles ; c’est l’artefact textuel qui affirme qu’une règle a été suivie sans que décision, observation ou preuve aient réellement eu lieu.
<!-- noyau:fin INTEG-RECITATION -->

Les échecs récurrents sont :

- mode choisi par confort ;
- directions seulement adjectivales ;
- fiche textuelle présentée comme ancre ;
- référence citée mais non observée ;
- test non rejoué après modification ;
- compromis vague ;
- retrait artificiel ;
- effet de matière choisi avant la direction ;
- feedback humain invoqué sans artefact regardable ;
- preuve de contexte produit supposée plutôt qu’établie ;
- style ou dial choisi sans décision réelle à modifier.

Avant un verdict `DIRECTION`, réponds par une phrase liée à un objet concret :

| Question | Bloque si… |
|---|---|
| Quelle ancre utile et quelle spec ont été réellement observées ? | Une ancre ou une spec est requise par le risque ou le contrat, mais aucune n’est exploitable ; si aucune ancre ne peut modifier la décision, justifie sa non-applicabilité. |
| Quelle décision perceptible porte la direction ? | Rien ne dépasse un défaut de stack ou une intention déclarée. |
| Quelle alternative située a été considérée ? | La décision est ouverte ou exposée à la convergence, mais aucune position distincte ni raison de non-comparaison n’est donnée. |
| Quel écart entre spec et rendu reste ? | Écart important ignoré ou justifié après coup. |
| Quelle preuve manque encore ? | `PASS` affirmé sans preuve adaptée. |
| Quelle hypothèse de contexte reste incertaine ? | Coût d’erreur élevé sans owner ni prochaine preuve. |
| Quelle décision concrète a changé grâce à cette procédure ? | Aucune décision modifiée, confirmée ou abandonnée, sans `N/A-JUSTIFIED` justifié ni `NOT-OBSERVED` déclaré (valeurs de repli d’`ACTION/STATUS`). |
| Quelle règle risque d’être satisfaite dans la lettre seulement ? | Aucun test d’échappatoire théâtrale ni artefact de conséquence observable n’a été fourni. |

## Contrôle d’intégrité

Relie au moins une réponse portant sur le risque le plus élevé à un artefact consultable : capture, spec, diff, test, code, URL, donnée ou journal.

Si le lien ne peut pas être inspecté, la réponse n’est pas une preuve. Si une capacité a été déléguée, inspecte l’artefact et le résultat ; la délégation seule ne constitue jamais une validation.

Lorsque la règle est satisfaite par le texte mais qu’aucun objet ou changement de décision n’est inspectable, renvoie le run à ACTION avec le couple canonique approprié : `N/A-JUSTIFIED` si le contrôle ou la décision est réellement non applicable ; `NOT-VERIFIED` si la preuve pertinente manque ; `EXPLORATORY` si un artefact existe mais que le périmètre ou la preuve de décision est incomplet ; `RETURNED` si une correction ou une preuve doit être reprise. SAVOIR rend visible la limite ; ACTION décide si le run peut être fermé.

## Test anti-slop procédural

> **Slop procédural :** trace ou procédure qui respecte la forme attendue sans produire de décision modifiée, d’observation inspectable, de preuve adaptée, de limite explicite ou de prochaine action utile.

Avant de conserver une étape, un tag, un profil ou une formulation, demande : **qu’est-ce qui change si cette ligne est vraie, fausse ou absente ?** Si rien ne change, supprime-la, regroupe-la dans la source propriétaire ou utilise `N/A-JUSTIFIED`. Une procédure qui exige de nommer une décision sans jamais la trancher, qui charge tous les profils, qui répète les mêmes adjectifs ou qui produit seulement des statuts rassurants est du slop procédural, même si sa trace est complète.

Le terme « slop » reste un diagnostic de mécanisme, pas un verdict esthétique. Décris toujours le symptôme observable : répétition de famille visuelle, profil choisi sans décision, claim non vérifié, champ sans effet, jargon non actionnable ou preuve recyclée.

## Limites, délégation et critique

<!-- noyau:début INTEG-LIMITES -->
[REQUIS PAR LE MODULE — capacité incertaine, direction ambiguë, asset critique ou besoin de second regard] Distingue ce qui est connu, inféré, vérifié et hors de portée.

Une capacité disponible modifie le type de preuve possible ; elle ne permet jamais d’affirmer une qualité sans examen du résultat.
<!-- noyau:fin INTEG-LIMITES -->

Toute délégation conserve délégataire, rôle, capacité déclarée, méthode, scope, artefact/résultat consulté, date/version, limite, owner de décision finale, `NEXT-PROOF` et condition de reprise ou d’escalade.

<!-- noyau:début VER-FAUX-ASSET -->
<!-- concept:HON-02 -->
Ne fais jamais passer abstraction CSS, SVG, image générée ou placeholder pour photo, illustration, logomark, son ou asset authentique. Une abstraction assumée est autorisée si son rôle est honnête, son contenu non trompeur et son effet approprié. Un faux asset de marque ne l’est pas. Proposer un signe neuf, marqué comme proposition, n’est pas un faux asset ; le présenter comme le logo existant du client en est un.
<!-- noyau:fin VER-FAUX-ASSET -->

Le modèle, le prompt ou l’outil de génération ne constituent jamais, à eux seuls, une preuve de qualité, de droit ou d’adéquation au contexte.

La curation dirigée est admise lorsqu’elle comble un besoin réel, avec type d’origine, source/provenance, statut d’autorisation, portée d’usage, transformation, limite, owner et prochaine revue dans la trace locale du run. Ne la confonds pas avec une accumulation passive.

Les rôles de critique sont des lentilles, non une simulation d’équipe. Chaque rôle identifie un problème observable, une correction, une preuve et un périmètre. Un regard humain distinct de l’auteur ou de l’owner peut apporter un contrepoint situé ; ne le qualifie pas d’indépendant sans déclarer relation, rôle, méthode, date et limites. Active `ACTION/GATE-B/B3` lorsque son scope est requis.

L’autonomie accordée à l’agent par l’utilisateur ou l’owner couvre uniquement le périmètre `DIRECTION` explicitement annoncé. Elle ne remplace ni les droits, ni l’owner final, ni une escalade requise ; le checkpoint suit `ACTION/PIPELINE-DIRECTION` (la première proposition en tient lieu, sauf action irréversible ou coûteuse).

---

## REPASSE — repasse ciblée, selon le mode

[MÉTHODE] Le niveau de formalité dépend du mode :

- cadrage et preuve de contexte ;
- direction si `DIRECTION` ;
- système si blast radius partagé ;
- contrat de composant si pattern réutilisable ou critique ;
- assemblage ;
- repasse ciblée ;
- QA et gates applicables ;
- décision et persistance.

<!-- différé:début BOUCLE-REPASSE -->
Une repasse complète est attendue en `DIRECTION`, recommandée en `STANDARD` et ciblée en `ITER` ou `LITE` sur le périmètre modifié. Cherche ce qui est resté par défaut : alignement optique, échelle, distance, état, composant, mouvement, contenu réel, breakpoint ou récupération. « Rendre plus fin » ou « harmoniser » seul n’est pas une résolution : nomme le geste et réinspecte son effet.
<!-- différé:fin BOUCLE-REPASSE -->

Le système n’installe pas mécaniquement le goût. Il soutient la finesse par des gestes précis, conditionnés et réinspectés, et rend le jugement plus difficile à simuler : références observées, décisions nommées, preuves adaptées, compromis assumés et limites déclarées.

> Ce résumé et cette méthodologie aident à lire SAVOIR. Les routes de jugement et de structure restent définies par SAVOIR et BIBLIOTHEQUE ; les routes de classification et d’exécution, ainsi que les verdicts, restent définis par DIRECTION et ACTION.

L’honnêteté sur ce qui manque fait partie de la qualité.
