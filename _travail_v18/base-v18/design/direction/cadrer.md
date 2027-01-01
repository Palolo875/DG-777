# Direction — cadrer

Partir d’une demande, même vague, et cadrer ce qui peut changer le résultat.

## DIRECTION/EXTERNAL-START — activation portable sur brief vague

Cette vue rend V1 activable lorsqu’un agent externe reçoit un brief court, une skill ou les fichiers du paquet dans une conversation. Elle s’applique aussi lorsqu’un brief interne est suffisamment vague pour que la première scène, le grounding ou le réemploi puisse changer la décision ; elle ne remplace pas le fast path de `LITE` ou `ITER`. Elle n’impose aucun profil ni style. Elle est une **vue de démarrage**, pas un questionnaire. Propriétaires et modules : ordre de lecture minimal de `DIRECTION/START`.

Après `DIRECTION/START`, avant le premier code ou le premier rendu d’une surface `DIRECTION`, l’agent tient seulement les décisions qui peuvent changer l’artefact :

```text
RUN-PRIORITY
1. TRUTH — retirer, sourcer ou marquer tout claim, chiffre, logo, témoignage,
   disponibilité, intégration, personne, action ou résultat non observé.
2. DIRECTION — retenir support, tension, scène, typographie, modal et parti
   parce qu’ils servent ce brief ; « premium », « beau » ou « moderne » ne suffisent pas.
3. FIRST-OBJECT — matérialiser la cible : promesse → objet de preuve → geste,
   avant les éléments génériques ou décoratifs (bénéfices, navigation, cartes,
   polish), sauf si la navigation, la recherche ou les cartes sont elles-mêmes
   l’objet de preuve.
4. FINISH — corriger seulement le défaut dominant qui empêche lecture, action,
   contraste, état, mobile ou vérité ; ne pas polir une erreur de niveau supérieur.
NO-GO — faux réalisme, dashboard décoratif, cartes avant mécanisme, ou retour
        automatique au dernier style, asset ou rendu disponible.
```

Cet ordre arbitre les priorités ; ce n’est pas un ordre de construction. La compilation de `DIRECTION/VISUAL_TARGET` décide quoi construire, la séquence de composition du noyau dit comment ; les ordres du système sont situés ensemble dans `SAVOIR/FRAME` (« L’ordre de décision »).

<!-- noyau:début BRIEF -->
**Prise de brief.** Au plus trois demandes, en un seul échange, par gain de plafond : contenu réel (textes, chiffres, preuves, noms), marque, asset principal ou route autorisée, destination si elle est incertaine.
- L’accord pour une génération ou un outil branché sur le compte de la personne se demande dans le même échange.
- Ce que l’agent sait de la personne (mémoire, échanges passés) ne devient une hypothèse sur le client qu’avec son accord : il le propose comme une demande ; sans accord, l’hypothèse vient du brief seul, et aucun détail personnel n’entre dans l’artefact. Brief riche : aucune demande, hors ces accords.
- Le build se fait dans le même tour, avec des hypothèses nommées ; les demandes accompagnent la proposition, sous « Ce qui manque pour la vraie version ».
- Une réponse n’est attendue avant le build que si la personne l’a demandé ou si l’action est irréversible ou coûteuse. Sans personne pour répondre : plafond déclaré, demandes listées à la livraison.
<!-- noyau:fin BRIEF -->

<!-- noyau:début CONTENU -->
<!-- concept:CNT-01 -->
**Destination réelle sans contenu.** Si la surface sert un vrai commerce, service ou personne, n’invente ni nom, ni offre, ni prix, ni horaires, ni adresse, ni numéro, ni avis, ni chiffre, ni client, même marqués comme exemple : seuls le fourni et le sourcé s’affichent comme vrais. Compose sans eux, sans emplacement vide, pour que la surface se lise comme une page et non comme un gabarit, et liste-les dans `## Manque`, note à part. L’action principale (commander, écrire, appeler, venir) passe par un canal fourni ; sans aucun canal fourni, elle est retirée plutôt que remplie d’une valeur inventée, et le manque est signalé. Un produit fictif ou non encore construit, déclaré comme tel dans la demande, peut porter des contenus d’exemple, marqués visiblement « données d’exemple » : nom, prix, mais aussi les fonctions, intégrations et conformités affirmées. Une photo manquante : compose sans elle, sans emplacement « photo à fournir » ni consigne de prise de vue ; signale-la dans `## Manque`, note à part.
<!-- noyau:fin CONTENU -->
<!-- différé:début CONTENU-SUITE -->
**Prise de brief (suite).** La réponse est une proposition, pas un compte rendu de cadrage ; le raisonnement de cadrage reste dans la trace. Si une ligne ne peut modifier ni artefact, claim, preuve, limite ou décision, elle est omise ; `N/A-JUSTIFIED` reste réservé à une non-applicabilité réelle et justifiée selon ACTION.

Une photo manquante ne devient ni un emplacement « photo à fournir » ni une consigne de prise de vue dans la page : compose sans elle, avec ce qui est vrai (texte, typographie, forme codée), et signale-la dans `## Manque`, note à part.

Seul un produit fictif déclaré porte des marqueurs visibles « données d’exemple » dans l’interface ; ce qui manque est listé dans `## Manque`, note à part, et résumé dans la réponse sous « Ce qui manque pour la vraie version ». Le marquage de vérité s’applique sans exception. Les valeurs d’exemple restent cohérentes avec le métier (unités, catégories, ordres de grandeur). Une fiction assumée, comme une affiche ou un récit, n’est pas une preuve ; un signe de preuve inventé (logo client, avis, chiffre, mention officielle) n’est jamais un décor.
<!-- différé:fin CONTENU-SUITE -->

### Traduction humaine minimale de DIRECTION/START

Pour une personne non spécialiste, les mêmes décisions peuvent être formulées sans le vocabulaire du corpus :

| Question simple | Contrat correspondant |
|---|---|
| Qu’est-ce que la personne doit comprendre, ressentir ou faire ? | `DECISION`, `JTBD`, promesse et geste. |
| Qu’est-ce qui doit être visible tout de suite ? | `FIRST-OBJECT`, preuve, foyer et hiérarchie. |
| Qu’est-ce qui rend cette proposition propre à ce produit ? | Signature située, matière, contenu, public et contrainte. |
| Qu’est-ce que nous refusons de faire ? | `MODAL` écarté par le `PARTI`, contre-choix et limites. |
| Qu’est-ce qui coûterait cher si c’était faux ? | `RISK` et Protection de niveau (`DIRECTION/START`). |
| Comment saurons-nous si cela tient ? | `NEXT-PROOF`, observation, condition d’arrêt et owner. |

Cette traduction n’ajoute ni formulaire ni mode. Elle rend seulement le chemin d’entrée compréhensible par une personne qui ne connaît pas `VISUAL_TARGET`, `DIRECTION-ATELIER` ou `N/A-JUSTIFIED`.

## DIRECTION/DOMAIN-FRAME — adapter le design au domaine

Pour une demande multi-domaines, nouvelle ou ambiguë, complète le cadrage avec les variables qui peuvent changer la structure, l’expression, la preuve ou la profondeur de recherche :

```text
domain: domaine, catégorie et sous-contexte
audience: public et situation d’usage
expertise: niveau de connaissance attendu
jtbd: tâche principale et résultat attendu
trust_model: ce qui doit inspirer confiance et ce qui pourrait la détruire
critical_actions: gestes, décisions, permissions ou récupérations sensibles
domain_conventions: conventions utiles, contraintes et conventions à contester
cultural_context: langue, codes, références et risques de mauvaise lecture
originality_tolerance: `low`, `medium`, `high` ou `unknown`, selon la marge d’écart compatible avec la tâche et le risque
proof_requirements: ce qui doit être compris, démontré, mesuré ou testé
domain_risks: risques propres au domaine et conséquences d’erreur
required_research: recherches nécessaires avant décision ou build
critical_states: états, erreurs, permissions et récupérations critiques
design_constraints: contraintes de conception, contenu, plateforme ou gouvernance
evidence_plan: méthode, scope, artefact, limite et prochaine preuve
policy_profile: `risk_triggers`, `required_controls`, `risk_coverage`, `depth_rules` et `contraindications`
```

Ce gabarit reprend exactement les propriétés de `gouvernance/schemas/domain_frame.schema.json`. Toute projection machine doit utiliser ces clés et compléter les champs requis ; aucune clé abrégée telle que `DEPTH-TRIGGER` ne doit être sérialisée. `policy_profile.depth_rules` porte les conditions qui justifient une recherche, une variante, un prototype ou une preuve supplémentaire.

Le `DOMAIN-FRAME` n’est pas une taxonomie de secteurs. Il sert à décider ce qui mérite d’être recherché et ce qui doit être adapté. Ne déduis pas l’expression du domaine par stéréotype : un produit financier n’est pas minimaliste par défaut, un produit culturel n’est pas maximaliste par défaut et un outil technique n’est pas cyberpunk par défaut. Le domaine contraint la décision ; il ne fournit pas à lui seul la direction.

La profondeur augmente lorsqu’un élément peut modifier la décision : public ou JTBD incertain, confiance critique, contexte culturel sensible, convention inconnue, forte conséquence d’erreur, contenu réel indisponible, ou écart créatif nécessitant une calibration. Lorsque ces déclencheurs sont absents et que le périmètre est stable, reste sur le chemin court. Lorsque plusieurs déclencheurs sont actifs, recherche, structure, UI/UX et preuve doivent être renforcés ensemble plutôt que compensés par une couche esthétique.
