# Glossaire

Les mots du système, expliqués simplement. Le glossaire n’ajoute aucune règle : chaque terme renvoie à la section qui fait foi. Chaque lien mène à la section qui fait foi ; les valeurs en capitales (`NOT-VERIFIED`) sont celles qu’écrivent les fiches de travail.

Trois groupes : [le design](#les-mots-du-design), [le travail](#les-mots-du-travail), [la trace et la vérification](#la-trace-et-la-vérification). Le glossaire sert à tous les niveaux. Pour commencer sans aucun vocabulaire, lisez plutôt le [niveau 1](1-utiliser.md).

## Les mots du design

| Terme | Signification simple |
|---|---|
| **Direction** | La position de design qui relie le produit, le contenu, la forme, la matière, la structure, l’action et les états. |
| **Direction artistique (DA)** | Le point de vue visuel qui rend une promesse, un contenu et un contexte reconnaissables ; ce n’est pas une simple ambiance ou une référence. |
| **Thèse** | La position de design en une phrase : ce que la proposition affirme sur le produit et sur la personne à qui elle s’adresse. |
| **Craft** | La qualité de construction qu’on perçoit : hiérarchie, composition, typographie, matière, contenu, états et comportement. |
| **Finition (polish)** | La résolution précise des détails du rendu réel : un défaut mène à un geste concret, choisi pour ce cas, puis regardé de nouveau ([craft, composants et états](../design/savoir/composition.md#savoirstate--craft-composants-et-états)), sans accumuler d’effets décoratifs. |
| **Créativité située** | Un écart, une relation ou une reformulation qui apporte une réponse propre au projet et utile ; pas la nouveauté pour elle-même. |
| **Goût situé** | La sélection, la proportion et la retenue adaptées au contexte ; pas une préférence universelle. |
| **Spécificité** | Ce qui relie le rendu au produit et à son contexte, au point qu’un modèle générique ne pourrait pas le remplacer sans perte. |
| **Ancre** | Une référence réellement regardée (observée, fournie ou générée) qui calibre une décision visuelle ; on note sa provenance (source, auteur, licence, date), ce qu’on en retient et ce qu’on écarte. `scripts/parcours.py references` relève la provenance ([ancre et sourcing visuel](../design/savoir/images-et-sources.md#savoirsource--ancre-et-sourcing-visuel)). |
| **Voies d’ancrage (`ANCHOR-*`)** | `ANCHOR-OBSERVED` : référence réellement regardée ; `ANCHOR-PROVIDED` : fournie par la personne ou le projet ; `ANCHOR-GENERATED` : hypothèse générée, utile pour comparer, sans autorité par défaut. |
| **Creative Boot** | Le lancement créatif : un cadrage court avant le premier pixel d’une décision visuelle ouverte (promesse, objet de preuve, geste, `MODAL`, `PARTI`, trame modale, tension, `FABRICATION` et premier objet). |
| **`MODAL`** | Ce que n’importe quelle IA produirait par défaut pour ce brief (structure, palette, typographie, images), nommé pour pouvoir le garder ou s’en écarter en connaissance de cause. |
| **`PARTI`** | La décision prise face au `MODAL` : le garder ou s’en écarter, à quel endroit, et pour quelle raison liée à la thèse. |
| **Trame modale** | L’ordre de sections que n’importe quelle IA produirait pour un brief. Le test de trame la nomme, puis la rompt ou la justifie par la tâche. Dans la trace et le cadrage, « trame » désigne toujours la trame modale ; la texture imprimée ou générée s’écrit « trame d’impression ». |
| **`FABRICATION`** | Le bilan des moyens réels (images, marque, polices, composants, génération, contenu) et du niveau atteignable, couche par couche, avant de construire. |
| **Plafond** | Le niveau qu’une couche peut atteindre avec les moyens disponibles. Un plafond sous le niveau visé ne se déclare qu’après avoir essayé la route que l’environnement offre ; l’agent dit alors ce qu’il a essayé et ce qui le relèverait. |
| **Carte des moyens** | Les sources gratuites, rangées par couche (bases techniques, typographie, couleur, icônes, composants, mouvement, données, textures, images, 3D, références), avec leurs restrictions connues. Des sources, pas des styles ; une ressource nommée n’est ni atteinte ni vérifiée ([ressources par couche](../design/savoir/gout-et-tendances.md#moyens--ressources-par-couche)). Une technique que l’agent ne maîtrise pas de mémoire se cherche avant d’être codée ([techniques, tests et stack](../design/savoir/techniques.md#savoirtech--techniques-tests-et-stack)). |
| **Objet de preuve** | L’élément de la première scène qui rend la promesse crédible : de préférence un composant, une donnée, un état ou une interaction du produit. |
| **Premier objet** | L’élément qui rend la direction visible et utile dans la première proposition : objet, scène, composant, interaction ou relation de contenu. |
| **Défaut dominant** | Le défaut qui pèse le plus sur la qualité perçue ou sur l’usage ; c’est lui qu’on corrige en premier. |
| **Boucle d’amélioration** | Après la première proposition : regarder le rendu réel, isoler le défaut dominant, modifier le rendu, regarder de nouveau et décider. Une critique écrite seule ne corrige rien. |
| **Divergence sur image (planche)** | Pour un premier écran dont la décision visuelle est ouverte : plusieurs directions, tirées chacune d’une piste différente du sujet (sa forme, son nom, son lieu, son rituel, son opposé…), esquissées là où le produit vit, puis comparées côte à côte sur une planche, la modale en référence, avant d’en retenir une ; moins d’esquisses quand un seul axe reste ouvert ([direction divergente, déclenchement](../design/direction/diriger.md#directiondivergence--direction-divergente-déclenchement), `scripts/planche.py`). |
| **Modale au second degré** | L’idée astucieuse que tout agent trouverait pour ce brief, au-delà du défaut visible. Nommée, elle ne gagne qu’en battant les autres directions ([direction divergente, déclenchement](../design/direction/diriger.md#directiondivergence--direction-divergente-déclenchement)). |
| **Tirage** | `python3 scripts/parcours.py tirage` tire au sort deux pistes du sujet et une dimension de registre ; l’une des trois esquisses en part et passe le même test du lien que les autres ([direction divergente, déclenchement](../design/direction/diriger.md#directiondivergence--direction-divergente-déclenchement)). |
| **Leviers** | `python3 scripts/parcours.py leviers tension,précision` sert, avant le build, les leviers de départ et le piège réflexe des pôles de caractère choisis (un par paire, deux au plus), avec l’ordre de composition ; des points de départ, jamais des mesures ([traduire un caractère en leviers](../design/formes/choisir.md#bibliothequeread--responsabilités-et-convention-de-route)). |
| **Déclaration de direction** | Avant de construire la suite, l’agent nomme la direction (un nom tiré du sujet), sa vision en une phrase, son registre d’expression et son mouvement, puis la cible concrète, dont chaque ligne est ensuite marquée vue ou non vue sur la capture ; c’est une intention, que la capture confirme ou non ([direction divergente, déclenchement](../design/direction/diriger.md#directiondivergence--direction-divergente-déclenchement)). |
| **Cible concrète** | Les six dernières lignes de la déclaration (niveau, asset, composant, finition, mouvement, mobile), écrites avec des mots qui se vérifient sur la capture ; après la capture, chaque ligne est marquée vue ou non vue ([direction divergente, déclenchement](../design/direction/diriger.md#directiondivergence--direction-divergente-déclenchement)). |
| **Séquence** | L’enchaînement de la page après le premier écran : arc, rythme des sections, moment fort, transitions, fin. Elle s’écrit en une ligne avant de construire la suite, puis se vérifie sur la page réduite ([comment la page s’enchaîne](../design/formes/catalogue.md#bibliothequesequence--comment-la-page-senchaîne)). |
| **Registre d’expression** | La manière d’exprimer une direction, nommée en forme composée : une base et un modificateur pris dans deux dimensions de `SAVOIR/STYLE` (composition, matière, représentation, époque et culture, densité, interaction, voix), par exemple « éditorial industriel ». Ligne `REGISTRE` de la direction déclarée. |
| **Atelier sur capture** | Un tour de la boucle sur une surface `DIRECTION` : nommer l’idée lisible sans le texte, tester le retrait (une variante sans les accessoires, comparée à la vue), corriger le défaut dominant ; intensifier seulement si la capture montre une décision timide ([opération observable](../design/produit/finition.md#actionatelier-edition--opération-observable)). Un signal du premier écran non corrigé se garde ici, comparé à la vue. À distinguer de `DIRECTION-ATELIER` ([module de direction située](../design/direction/diriger.md#directiondirection-atelier--module-officiel-de-direction-située)), qui organise la direction elle-même. |
| **Test de retrait** | Une variante au même niveau de finition, sans les accessoires (grain, ombre, motif, ornement, marqueur) : ce qui ne manque pas à la vue part ([opération observable](../design/produit/finition.md#actionatelier-edition--opération-observable)). |
| **Identité de marque** | Le signe ou la marque verbale et le système qui les porte : déclinaisons, noir et inversé, palette, voix, règles d’usage, une application. Ailleurs, « surface d’identité » désigne une surface de premier contact ([signe, déclinaisons et épreuves](../design/savoir/identite.md#savoiridentity--signe-déclinaisons-et-épreuves)). |
| **Planche d’épreuve d’identité** | Le signe posé dans ses conditions réelles, à taille réelle : de 16 à 256 px, en noir, en gris, inversé, sur photo, en avatar, en onglet, en en-tête, retourné ; avec des signaux mesurés (`python3 scripts/parcours.py identite`). |
| **Profil de surface** | Le type de surface (vitrine, application, scène, hors Web) qui fixe les contrôles d’accessibilité à faire d’office. |
| **Vérité de scène** | La règle qui marque comme illustratif tout exemple, chiffre ou témoignage non observé, et qui le signale au public en langage produit. |
| **Marquage de vérité (`TRUTH/*`)** | Étiquette interne posée près d’une affirmation ou d’un objet : `OBSERVED` ou `ILLUSTRATIVE` (factualité, exclusive), cumulable avec `MECHANISM` (nature). Elle n’apparaît jamais dans l’interface. |
| **Slop** | Une production générique, répétitive ou trompeuse, faite avec peu de soin ; le slop procédural est une trace remplie sans décision réelle. |

## Les mots du travail

| Terme | Signification simple |
|---|---|
| **Décision** | Le choix concret que le travail doit permettre de prendre, de confirmer ou d’abandonner. Exemple : garder la structure d’un bouton tout en améliorant sa lisibilité. |
| **Risque** | Le coût possible d’une mauvaise décision : apparence, usage, accessibilité, technique ou système partagé. |
| **Tâche visée (JTBD)** | *Job to be done* : la tâche ou le progrès concret que la personne cherche à accomplir dans le contexte déclaré. |
| **Portée d’un changement (*blast radius*)** | Tout ce qu’un changement peut toucher : personnes, écrans, composants ou décisions qui en dépendent. |
| **Mode** | Le chemin de travail adapté à la demande : retouche (`LITE`), itération (`ITER`), écran cadré (`STANDARD`), direction ouverte (`DIRECTION`) ou système de design (`SYSTÈME`). Le niveau de trace (légère ou complète) se choisit à part, selon que le run est persistant, partagé ou audité. |
| **Chemin court (`FAST-PATH`)** | Une version courte pour un changement local ou une décision presque tranchée. Elle allège la forme, jamais la preuve requise ni l’honnêteté du statut. |
| **Tronc** | Les routes lues à chaque run d’un mode, sous un budget de lecture ; le reste de la ligne du mode se lit quand son signal apparaît ([classer, puis charger](../agent/chemins.md#directioncharge--classer-puis-charger), `read_route.py --tronc MODE`). |
| **Noyau** | Ce que l’agent lit à chaque demande : la skill (`SKILL.md`), compilée depuis les sections propriétaires sous un budget de taille. Ce qu’elle ne contient pas se lit par sa route, quand son signal apparaît. |
| **Cadrage d’entrée (façade d’activation)** | Le cadrage court avant les sections détaillées : chemin, risque principal, décision à changer, prochaine preuve et responsable. Ce n’est ni un nouveau chemin, ni une nouvelle vérification. |
| **Skill** | Le paquet d’instructions que l’agent charge pour travailler : ici, la gouvernance de design, son noyau et ses routes. Le mot reste en anglais : c’est celui des outils d’installation. |
| **Brief** | La demande de départ, avec ce qu’elle dit du produit, de la personne visée et de la décision attendue. Un brief vague reçoit une prise de brief et un rendu dans le même tour. |
| **Build** | La construction du paquet ou d’un rendu à partir de ses sources ; le mot reste en anglais dans les commandes. |
| **Run** | Un travail délimité, avec une décision, un risque, un rendu et une preuve. Il s’arrête à une proposition (trace légère) ou à une clôture (trace complète). |
| **Première proposition** | Le premier rendu, présenté avec sa thèse et ce qu’il faut décider. Il vaut point de contrôle, sauf action irréversible ou coûteuse. |
| **Livraison** | La remise d’un rendu à une personne : la première proposition (trace légère ; elle vaut point de contrôle) ou la remise acceptée (trace complète). Les preuves qui s’appliquent au chemin sont dues dans les deux cas ; seule leur écriture s’allège en trace légère. |
| **Artefact** | Le résultat concret qu’on peut inspecter : code, écran, capture, composant, test, différence ou autre livrable. |
| **Responsable (owner)** | La personne ou l’équipe responsable de la décision, de la reprise ou de la remontée. |
| **Périmètre (scope)** | Ce que la construction ou la preuve couvre réellement : vues, états, appareils, utilisateurs, données ou tâches. |
| **Limite** | Ce que le travail ne permet pas d’affirmer honnêtement. Une limite n’est pas un échec caché ; elle rend le niveau de confiance lisible. |
| **Source propriétaire** | La section qui fait foi pour une règle. Un guide peut la résumer, jamais la remplacer. |
| **Code de route (locator)** | Le repère stable d’une section, par exemple `SAVOIR/TYPE` ; le lecteur la sert avec `python3 scripts/read_route.py SAVOIR/TYPE`. Dans les guides, une section se cite par son titre, en lien. Par extension, tout repère stable vers un fichier, une trace ou un rendu. |
| **Carte de lecture (`READING_MAP`)** | Les vues qui orientent la lecture : le [niveau 2](2-comprendre.md) (sujets, combinaisons, angles) et les [connexions](../design/savoir/connexions.md). Elles ne créent aucune règle. |

## La trace et la vérification

Ces mots servent surtout quand un travail doit être tracé, vérifié formellement ou livré (module de [gouvernance](../gouvernance/README.md)).

| Terme | Signification simple |
|---|---|
| **Trace légère** | La trace par défaut d’un run ni persistant, ni partagé, ni audité : six lignes au plus (ligne de run ; direction déclarée, avec son registre et son mouvement, et thèse ; modal, trame et parti ; plafond atteint, essais par couche et contenus marqués ; défaut dominant restant, rendu comme revue de présence lorsque la qualité perceptuelle est en jeu ; prochaine preuve). Le run livre une proposition, sans verdict ni clôture. |
| **Trace complète** | La trace d’un run persistant, partagé, audité ou dont on demande l’acceptation : réponse et trace ([sortie minimale commune](../agent/repondre.md#actionhandoff--sortie-minimale-commune)), dossier de clôture, vérifications écrites et fiche selon [paquet de clôture](../gouvernance/cloture.md#actionclose-package--paquet-de-clôture). La forme courte LITE définie par [sortie minimale commune](../agent/repondre.md#actionhandoff--sortie-minimale-commune) est complète sans RUN_CARD ; elle ne se confond pas avec la trace légère. Montrer ou envoyer une proposition pour avis ne suffit pas à rendre un run persistant ou partagé. |
| **RUN_CARD** (fiche de travail) | La version structurée et persistante d’un run, produite quand les règles de [carte de run minimale](../gouvernance/travail.md#actionrun_card--carte-de-run-minimale) exigent ce format. Son exigence dépend du niveau de trace et du mode ; une proposition en trace légère ne produit pas de RUN_CARD. Les formes de clôture restent définies par [paquet de clôture](../gouvernance/cloture.md#actionclose-package--paquet-de-clôture). Elle porte décision, risque, rendu, preuve, limite et clôture. |
| **Preuve d’état** | La preuve prise à l’état où un contenu compte, après clic et attente, plutôt qu’à l’état initial : un texte calculé recoupé avec ses valeurs, l’objet de l’état clé vérifié dans son cadre ([créer puis apprendre](../design/direction/boucle.md#directiondouble-loop--créer-puis-apprendre), [rendre la direction vérifiable](../design/produit/preuve-visuelle.md#actionvisual_proof--rendre-la-direction-vérifiable)). |
| **Preuve** | Ce qui permet de confirmer ou d’infirmer une décision dans un périmètre déclaré : observation, capture, test, mesure, comparaison ou retour adapté. |
| **Recette** | Un contrôle automatisé et versionné qui observe un rendu HTML dans un navigateur. La recette de rendu (`scripts/check_render.py`) relève les fautes mesurables : débordement, contraste, clavier, cibles. Une recette verte ne juge ni la direction, ni le goût, ni l’usage. Voir [recette de rendu check_render.py](../design/produit/plancher.md#actionrecette-rendu--recette-de-rendu-check_renderpy). |
| **Recette de procédé** | À distinguer de la recette de rendu : un procédé de code éprouvé pour une difficulté connue (graphique lisible du bureau au mobile, grand chiffre vivant, moment orchestré, focus sur tout fond, contrôles ordinaires), avec ce que la direction décide et ce qui se vérifie (`python3 scripts/parcours.py recette NOM`). |
| **Commande de regard** | Un instrument (`scripts/regard.py`) qui donne des signaux sur un rendu : où l’attention va d’abord, si le foyer déclaré est celui que l’œil trouve, quel contraste a chaque texte sur le fond réellement peint, quels marqueurs de vague datés le premier écran porte et, avec `--antecedent`, ce qu’il reprend d’un rendu précédent. Des signaux, pas des verdicts. |
| **Parcours par défaut** | La commande qui enchaîne en une passe la recette de rendu, la commande de regard, les captures, des signaux de finition mesurables et une planche de mouvement, puis écrit une seule fiche (`scripts/parcours.py verifier`) ; chaque signal pose une question et cite son geste. Elle capture aussi chaque version de la boucle, télécharge des polices ouvertes et prépare un regard séparé. Des signaux, pas des verdicts. |
| **Page réduite** | La page entière ramenée à une largeur de lecture d’ensemble par `verifier`, pour juger la séquence et repérer les sections de même silhouette ([direction divergente, déclenchement](../design/direction/diriger.md#directiondivergence--direction-divergente-déclenchement)). |
| **Regard séparé** | Facultatif, si l’environnement le permet : une critique faite par un second agent sur images seules, sans lire la direction ni la trace : l’idée lue sans le texte, le point le plus faible, trois changements vérifiables sur capture ([opération observable](../design/produit/finition.md#actionatelier-edition--opération-observable)). La critique se juge sur capture : ce qu’elle confirme s’applique, ce qu’elle contredit s’écarte avec sa raison. |
| **Journal de mobilisation** | Un relevé passif de ce que les outils du paquet ont servi pendant un run et de ce qui a été lancé (`DG_JOURNAL`, `scripts/journal_mobilisation.py`). Il voit ce qui a été servi et où la sortie est allée ; il ne voit ni la lecture ni l’attention de l’agent. |
| **Contrôle (Gate A, B, C)** | Une vérification ciblée, avec une preuve ou une condition adaptée. Gate A, Gate B et Gate C désignent des familles de vérifications ; elles ne donnent pas une note globale. |
| **Axes V/U/A/T** | Les questions de preuve : caractère visuel ; compréhension et usage observables dans la tâche déclarée ; accessibilité ou conformité ; robustesse technique. |
| **Listes closes** | Les modes, contrôles, axes, états, issues, verdicts, statuts de direction et champs de `RUN_CARD` ne prennent que les valeurs tenues par leurs sections propriétaires ([états, issues et verdicts](../gouvernance/statuts.md#actionstatus--états-issues-et-verdicts)). Une vue, un outil ou un module du paquet s’y rattache sans en créer, sauf si sa section le dit. |
| **B1b** | La formalisation de l’atelier sur capture ([opération observable](../design/produit/finition.md#actionatelier-edition--opération-observable)). L’atelier lui-même est une étape de la boucle sur toute surface `DIRECTION`, même en trace légère : test de retrait et défaut dominant, comparés à la vue. B1b exige en plus la paire de captures avant/après, seulement dans son périmètre ([discrimination sur capture, requise dans son périmètre](../gouvernance/verification.md#b1b--discrimination-sur-capture-requise-dans-son-scope)). |
| **État (`STATE`)** | L’étape du cycle de vie du run, de `INTAKE` à `CLOSED`. Il ne signifie pas que le résultat est accepté. À ne pas confondre avec [craft, composants et états](../design/savoir/composition.md#savoirstate--craft-composants-et-états), qui traite des états d’une interface, ni avec le statut de direction. |
| **Issue (`ISSUE`)** | La condition qui affecte le run, par exemple `BLOCKED`, `RETURNED` ou `EXPLORATORY`. |
| **Verdict (`VERDICT`)** | La conclusion globale sur le périmètre observé : `ACCEPTED`, `ACCEPTED-WITH-RESERVATION`, `RETURN`, `RETURN-DIRECTION`, `EXPLORATORY` ou `SYSTEM-ESCALATION`. Les résultats par axe peuvent utiliser `PASS`, `PASS-WITH-RESERVATION`, `RETURN`, `NOT-VERIFIED` ou `N/A-JUSTIFIED`, mais ce ne sont pas des verdicts globaux. |
| **Statut de direction** | La fidélité de la direction dans le rendu : `HELD`, `HELD-WITH-ACCEPTED-DIFFERENCE`, `PARTIALLY-HELD` ou `LOST-IN-BUILD`. Il ne remplace pas le verdict global. |
| **`DECISION-INTENT`** | La décision que le travail doit permettre de trancher, posée au lancement. |
| **`DECISION-CHANGE`** | La décision effectivement changée, confirmée ou abandonnée grâce à une observation. Sinon, les valeurs de repli de [états, issues et verdicts](../gouvernance/statuts.md#actionstatus--états-issues-et-verdicts) s’appliquent : `N/A-JUSTIFIED` lorsqu’aucune conséquence n’était applicable, avec la raison ; `NOT-OBSERVED` lorsqu’une conséquence attendue n’a pas été observée. |
| **`TRACE-LOCATOR`** | Le repère qui permet de retrouver la trace persistante du run : ticket, manifeste, fichier, espace de travail ou autre emplacement déclaré. |
| **`SPECCED`** | Étape du cycle du run : la direction, la hiérarchie, le contrat ou l’ancre nécessaires sont assez précis pour passer à la construction (`BUILDING`). Ce n’est ni un verdict, ni une preuve de qualité. |
| **`CLOSED`** | La trace et les rendus sont enregistrés. Cela ne veut pas dire automatiquement « réussi » ou « vérifié ». |
| **`NOT-VERIFIED`** | Non vérifié : une propriété importante n’a pas été vérifiée dans le périmètre ou avec les moyens disponibles. |
| **`NOT-OBSERVED`** | Non observé : une conséquence, un changement ou un résultat attendu n’a pas été observé dans le périmètre déclaré. |
| **`N/A-JUSTIFIED`** | Sans objet, justifié : une preuve ou une vérification ne s’applique pas, avec une justification explicite. |
| **`FAIL-ASSUMED`** | Un échec connu et observé, assumé explicitement ([FAIL-ASSUMED et péremption](../gouvernance/verification.md#actionoverride--fail-assumed-et-péremption)) ; jamais pour une preuve ou une ancre absente, qui reste `NOT-VERIFIED`. |

## Exemples express

Ces exemples montrent les termes en usage ; ils ne créent aucune règle.

| Terme | Exemple concret |
|---|---|
| **Décision** | « Garder la structure du formulaire, mais rendre le premier geste compréhensible sur mobile. » |
| **Preuve** | « Comparer le rendu avant/après à 390 px, puis vérifier le focus clavier dans le périmètre déclaré. » |
| **NOT-VERIFIED** | « Le contraste a été inspecté ; aucun test avec lecteur d’écran n’a été exécuté. » |
| **DECISION-CHANGE** | « `CHANGED` — après observation à 390 px, la décision « deux CTA de même poids » est remplacée par un CTA principal unique (observation : capture avant/après). » |
| **N/A-JUSTIFIED** | « Aucun test de préférence n’est applicable : la décision porte ici uniquement sur la robustesse du composant. » |
| **CLOSED** | « La trace et les rendus sont enregistrés. `CLOSED` ne dit rien du verdict : un run peut être clos en `RETURN`. Clos en `ACCEPTED-WITH-RESERVATION`, il porte une réserve complète (responsable, portée, date ou version, impact, prochaine preuve, date de revue, condition de sortie). Une protection critique restée `NOT-VERIFIED` exclut `ACCEPTED`, pas la réserve ; une protection en échec (`FAIL`) exclut tout verdict accepté. » |

Pour commencer sans vocabulaire : le [niveau 1](1-utiliser.md#commencer) ; pour l’ensemble des guides : [leur sommaire](README.md).
