# Audit de couverture des pistes d'amélioration de DG V1.8

2 janvier 2027 (heure de Douala). Lecture seule : aucun fichier du dépôt modifié, rien poussé, aucun run.
Base : `travail-v18` à `21f02cb` (lot 5 clos, prochaine décision D161, lot 6).
Critère appliqué : une piste vaut si elle corrige une faute réelle vue dans un run (Kola) ou si elle peut plausiblement faire battre le modèle seul ; elle ne vaut pas si elle répète ce que le modèle fait déjà bien.

## En bref

- **77 pistes** relevées dans les sources cartographiées : inventaire et greffes v4, les 39 pépites, trouvailles, le chantier plafond (leviers, grille, idées Kola, notes de Junior), travaux d'analyse et de Hark, propositions, lectures du 27/12, verdicts Kola, plans des lots 2 à 5.
- **59 couvertes** : tranchées par une décision, ou déjà présentes dans le paquet V1.8 et gardées.
- **12 prévues** pour le lot 6, la phase 7, la phase 8 ou une revue ultérieure, sans être encore faites.
- **6 non couvertes**, dont **2 de valeur moyenne** et 4 de valeur faible. Aucune piste non couverte n'est de valeur haute.
- Point à surveiller, couvert mais en tension : D137 a écrit « jamais un dessin du produit réel » dans la ligne HONNÊTETÉ. Or ce qui a fait gagner le modèle seul sur Kola, ce sont justement des sachets dessinés.

Les deux pistes non couvertes de valeur moyenne :
1. **Montrer le produit sans photo** : les juges ont préféré le modèle seul parce qu'il montrait les trois cafés en sachets colorés dès le premier écran, teintes reprises plus bas. La V1.8 ouvrait sur une vue aérienne « le lieu, pas l'atelier » et un rectangle « Photo à fournir ».
2. **La commande avec total** : Junior écrit que la page crème « reste plus aboutie, surtout grâce à sa commande avec total ». Le paquet déclare le parcours d'achat hors périmètre.

## Méthode et limites

- Une « piste » est un élément concret : une pépite, une greffe, un « À TRANCHER », une proposition, une idée, ou une cause identifiée de la défaite contre le modèle seul. Les lignes de tri qui ne proposent qu'un allègement de texte sont regroupées par décision.
- `inventaire-passe1.md` est identique aux sections 1 à 6 de `inventaire.md` (seule la révision de l'après-midi s'y ajoute) : il n'apporte aucune piste de plus.
- Le dossier `plafond/` compte 73 fichiers, dont 56 copies de sources (textes d'articles et de sites). Les pistes viennent des 17 fichiers de travail.
- Les statuts de `pepites-v18.md` comparent la V1.8 à la v4. Comme la base est maintenant la V1.8, une pépite « partielle » ou « réservée » côté v4 est en général déjà dans le paquet ; j'ai vérifié sa présence.
- Tout repose sur un seul brief jugé (Kola, n = 1), en partie avec un avis informé de Junior et non aveugle pour la V1.8.

## Tableau des pistes

Légende : **C** = couverte par une décision ; **C (paquet)** = déjà dans la V1.8 et gardée ; **P** = prévue (lot 6, phase 7 ou 8) ; **NC** = non couverte.

### Inventaire, greffes v4 et décisions des lots 1 à 5

| # | Piste | Source | Statut ou décision | Valeur |
|---|---|---|---|---|
| 1 | Photo manquante : composer sans, jamais « photo à fournir » dans la page | tri/inventaire.md:68, :148-162 | C — D136 | Faute réelle de Kola, corrigée |
| 2 | Contrôle final : porte.py, fini.py, contrat.py | tri/inventaire.md:126 ; tri/greffes-v4.md:16-18 | C — D145 | Faute réelle (2 bloquants manqués) |
| 3 | Retirer rangs et probabilités | tri/inventaire.md:69, :172 | C — D136 | Utile, fait |
| 4 | Garder ou sortir tirage et chantier | tri/inventaire.md:128, :171 | C — D141 | Faible |
| 5 | Profils STYLE, CFT-02, TENSION | tri/inventaire.md:95, :100-101 | C — D139 | Faible |
| 6 | Sortir les 12 fichiers de gouvernance | tri/inventaire.md:130 | P — D144, lot 6 | Allègement |
| 7 | 6 planches de principes | tri/inventaire.md:131, :178 | P — D143, mesure en phase 8 | Faible, effet non mesuré |
| 8 | standard.md | tri/inventaire.md:132, :177 | C — D143, D159 | Faible |
| 9 | Règle 8 : page finie, note à part | tri/inventaire.md:187 | C — D140 | Faute réelle |
| 10 | Règle 5 : retour à la dernière version saine | tri/inventaire.md:188 | C — D152 | Faible |
| 11 | Photo ≥ 120 px (D80) | tri/inventaire.md:189, :224 | C — D153 | Doublon de l'alerte de fini.py |
| 12 | Fiches v4 vérifiables | tri/inventaire.md:190-191 | C — D160 | Faible |
| 13 | Écarts de la revue CONVERGENCE de décembre | decisions.md D160 ; 2-sources/revue-convergence-2026-12.md | P — « prochaine revue » (D160) | Faible |
| 14 | connexions.md, contexte.md, fondements.md | tri/inventaire.md:139 | C — D160 | Faible |
| 15 | porte.py : seuils, medianes.py, refs.py | lot2-plan.md D146 | C — D146 | Faible |
| 16 | Ligne de verdict machine (la trace disait « aucun bloquant » à tort) | tri/greffes-v4.md:22 | C — D147, D150, D151 | Faute réelle |
| 17 | note.py | tri/greffes-v4.md:22 | C — D148, candidat hors paquet | Faible |
| 18 | verite.py | tri/greffes-v4.md:21 | P — D149, essai en phase 8 | Faible |
| 19 | Où nommer les trois commandes | lot2-plan.md D151 | C — D151 | Faible |
| 20 | Marquage des faits (D76) et registre D131 | tri/greffes-v4.md:33, :37 | C — D154 | Faible |
| 21 | Défauts mobiles de Kola (bande 112 px, WhatsApp, lien d'évitement) | defauts-harnais.md n°7 | C — D153 (alertes fini.py) | Faute réelle |
| 22 | Dispositif qui n'est pas qu'une disposition du premier écran | REPRISE-V18.md:40 | C — D155 | Faute réelle (bras v4) |
| 23 | Phrase sur la transposition | REPRISE-V18.md:41 | C — D142, D156 (journal) | Faible, réfutée sur Kola (P8) |
| 24 | direction.py, sujet.py, oeil.py, duel.py | tri/greffes-v4.md:20, :24-26 | C — D156 | Faible |
| 25 | Polices des feuilles CSS locales | lot4-plan.md D157 | C — D157 | Faute réelle |
| 26 | Options --largeurs / --sortie de check_render.py | lot4-plan.md D158 | C — D158 (journal) | Faible |
| 27 | 17 outils v4 restants | lot4-plan.md D159 | C — D158 | Faible |
| 28 | recettes.md:379 et standard.md:105 | REPRISE-V18.md lot 5 | C — D159 | Faible |
| 29 | Échéance CONVERGENCE | lot5-plan.md D160 | C — D160 (janvier gardé) | Faible |
| 30 | Guides et sommaires humains | lot5-plan.md | P — D160, étude au lot 6 | Allègement |
| 31 | Pépites à sauver avant les sorties (pipeline :55, :61, :91) | tri/inventaire.md:140, :179 | C — D144, dans agent/regles-conservees.md:66, :72, :102 | Fait |
| 32 | Pépites de verification.md (:62 reflow, :72 recadrage, B1b, B3) | tri/inventaire.md:179 | P — lot 6 : encore seulement dans gouvernance/verification.md:62, :72, :111 | À sauver au lot 6 |
| 33 | Pépites de structure.md, evolution.md:98, research_brief, repondre.md:27 | tri/inventaire.md:179 ; travaux-analyse/00-synthese.md §5 | P — lot 6 | À vérifier au lot 6 |
| 34 | « Et si on faisait mieux ? » : verifier nomme SAVOIR/CONTEXT sur défaut mobile | lot5-plan.md:94 | P — après la phase 8 | Faible |
| 35 | Restes à aligner (titres D140, « marquées comme exemple ») | REPRISE-V18.md:141-146 | P — restes inscrits | Faible |

### Causes de la défaite contre le modèle seul (Kola)

| # | Piste | Source | Statut ou décision | Valeur |
|---|---|---|---|---|
| 36 | « Photo à fournir » resté dans la page | kola-v18/verdict/verdict-junior.md:9 | C — D136 | Faute réelle |
| 37 | Trois défauts mobiles vus par Junior | kola-v18/RESULTAT.md:30-33 | C — D153 | Faute réelle |
| 38 | Titres abîmés au rendu (bras v4) | kola/RESULTAT.md ; defauts-harnais.md n°6 | C — D145 (contrat.py) | Faute réelle |
| 39 | Idées restées des dispositions | kola/B/esquisses/carte.md:4, :9, :14 | C — D155 | Faute réelle |
| 40 | **Montrer le produit sans photo** : les juges préfèrent les sachets colorés dès le premier écran ; la photo V1.8 « montre la ville […], pas le café » | kola-v18/verdict/juges-resultat.txt:1-2 ; verdict-junior.md:14 | **NC** — D137 permet un dessin honnête mais n'en fait pas une attente ; la ligne HONNÊTETÉ dit « jamais un dessin du produit réel » (diriger.md:248) | **Moyenne** : cause directe citée par les deux juges ; à concilier avec l'honnêteté (dessin simplifié, assumé) |
| 41 | **Commande avec total** : « plus aboutie, surtout grâce à sa commande avec total » | kola-v18/verdict/verdict-junior.md:6 ; kola/verdict/verdict-junior.md:6 | **NC** — techniques.md:42 déclare le parcours d'achat hors périmètre ; P4 admet l'idée dans l'usage | **Moyenne** : raison d'usage donnée par Junior, deux fois ; non mesurée isolément |
| 42 | Matière réelle absente (café, atelier, Mireille Kola) | kola/verdict/verdict-junior.md:14 | C — D137 (dessin honnête), D129 (question au client) ; photos réelles impossibles sans le client | Moyenne, mais dépend du brief |
| 43 | Titre « Vous commandez en FCFA » sans envie | kola-v18/verdict/verdict-junior.md:14 | C (paquet) — ligne VOIX de la fiche, diriger.md:250 | Faible |
| 44 | Les trois cafés listés deux fois | kola-v18/verdict/verdict-junior.md:14 | C (paquet) — ligne DÉCLINAISON, diriger.md:252 ; catalogue.md:254 | Faible |
| 45 | Coût du bras v4 (3,14×) | kola/RESULTAT.md ; D126, D132 | C — V1.8 ≈ 1,11× ; coût mesuré en phase 8 | Faible pour V1.8 |

### Chantier plafond : leviers, grille, idées

| # | Piste | Source | Statut ou décision | Valeur |
|---|---|---|---|---|
| 46 | L1 fouille du sujet | plafond/leviers-plafond.md:31 | C (paquet) — qualite-creative.md:104 | — |
| 47 | L2 produire beaucoup d'idées (~30) et écarter les premières | plafond/leviers-plafond.md:44 ; chantier-plafond.md:6 | **NC** — le paquet demande cinq directions (SKILL.md:72) ; la modale joue le rôle des premières idées | Faible : la recherche mesure la diversité, pas la force ; coût en texte |
| 48 | L3 tirage et rapprochement | plafond/leviers-plafond.md:54 | C — D141, D142 | Faible |
| 49 | L4 tests éliminatoires (« se voit sans explication », « tient au-delà du premier écran », « déclinable ») | plafond/leviers-plafond.md:66 ; sources-junior/plafond-source-idee:34 | C en partie — D155 a gardé la phrase courte ; Review a écarté « tient au-delà » comme ambigu | Faible |
| 50 | L5 / M1 choisir l'idée sur texte | plafond/carte-plafond.md:221 | C — D136 (D130) | — |
| 51 | L6 divergence rendue à armes égales | plafond/leviers-plafond.md:90 | C — D136 | — |
| 52 | L7 geste fort poussé | plafond/leviers-plafond.md:100 | C (paquet) — SKILL.md:30 ; ligne GESTE FORT | — |
| 53 | L8 matière codée au service de l'idée | plafond/leviers-plafond.md:110 ; direction-plafond.md:120 | C — D137 | Voir n° 40 |
| 54 | L9 voix propre | plafond/leviers-plafond.md:120 | C (paquet) — ligne VOIX | — |
| 55 | L10 idée déclinée, pas répétée | plafond/leviers-plafond.md:130 | C (paquet) — ligne DÉCLINAISON | — |
| 56 | L11 / M4 retravailler l'idée sur le rendu | plafond/carte-plafond.md:221 | C (paquet) — boucle.md:41, :53 ; SKILL.md:110 | Faible |
| 57 | L12 choix sans sacrifier l'idée au fini | plafond/leviers-plafond.md:166 | C — D136 (D130, D135) | — |
| 58 | L13 registre des demandes de l'œil | plafond/leviers-plafond.md:176 | C — D154 (hors paquet) | Faible |
| 59 | L14 / M3 grille du désir, trois choix | plafond/grille-plafond.md:218-240 | P — grille de jugement possible en phase 8, non inscrite ; réserve de contamination (grille-plafond.md:240) | Moyenne pour juger, pas pour produire |
| 60 | L15 garder l'idée jusqu'à la livraison | plafond/leviers-plafond.md:186 | C — D156 (oeil.py non copié ; critique demande déjà l'idée lue en une seconde) | Faible |
| 61 | Idées conditionnelles, « plafond limité par le brief », fait singulier absent | sources-junior/plafond-source-idee:24-26 | C — SKILL.md:72 (D129) | — |
| 62 | Nom et culture du lieu comme source | sources-junior/plafond-source-idee:20-23 | C (paquet) — inventaire : « son nom et ce qu'il veut dire », « son lieu » (qualite-creative.md:104) | Faible |
| 63 | Fiche de direction en sept lignes | plafond/direction-plafond.md:329 | C — D137 | — |
| 64 | Honnêteté de la matière dessinée (P13) | plafond/chantier-plafond.md | C — D137 ; tension sur « jamais un dessin du produit réel » | Voir n° 40 |
| 65 | M5 juge éprouvé | plafond/carte-plafond.md:221 | P — phase 8, juge vraiment aveugle | Moyenne pour la preuve |

### Pépites, trouvailles, analyses, lectures

| # | Piste | Source | Statut ou décision | Valeur |
|---|---|---|---|---|
| 66 | 39 pépites V1.8 (inventaire, phrase d'idée, modale, trame, tics, recettes, outils) | travaux-analyse/pepites-v18.md:10-64 | C (paquet) — présentes dans la V1.8 ; recettes vérifiées dans references/recettes.md ; #2, #27, #28 écartées volontairement (D37, D58, D72) | — |
| 67 | Mouvement sous no-preference (trouvailles l. 65) | 1-vivant/trouvailles.md:65 | C (paquet) — recettes.md:87-92, :694 | Faible |
| 68 | Protocole agent neuf (trouvailles l. 123) | 1-vivant/trouvailles.md:123 | P — phase 7 (vérifier la base) | Faible |
| 69 | L'œil nomme le fait le plus fort qui n'a pas pris forme (piste c) | travaux-hark/discussion-trouvailles-2026-12-31.md:15 ; microtest/fait-utilise/RESULTATS.md:9 | **NC** — jamais testée | Faible : coûte un appel d'agent, piste b réfutée |
| 70 | États par ?etat= | travaux-analyse/pepites-v18.md:535 | C — etats.py non copié (D158) | Faible, briefs d'application |
| 71 | U+202F, contraste non textuel 1.4.11 | travaux-analyse/recherche-web.md §C | C (paquet) — parcours.py et porte.py contiennent 202F ; parcours.py:616 | — |
| 72 | Tournoi par paires ; checklist du juge | travaux-analyse/recherche-web.md §C | C — la V1.8 ne rend plus que deux écrans (D136) ; checklist non reprise | Faible |
| 73 | Banc design-bench | travaux-analyse/recherche-web.md §C | **NC** | Faible : contrôle externe, pas une amélioration du rendu |
| 74 | Mesure d'amplitude entre briefs | lectures-2026-12-27/sources.md:232-247 | **NC** — amplitude.py reste hors paquet (D158) | Faible pour un brief unique |
| 75 | Table symptôme → fiche ; savoir servi au symptôme | lectures-2026-12-27/sources.md:300-313 | C — savoir.py non copié (D158, effet non prouvé) | Faible |
| 76 | Vivier de contrôles (Impeccable, Taste) | propositions/retri-sources-archives-2026-12-27.md §4 | C — contrôles du lot 2 copiés (D145) | Faible |
| 77 | Registre de goût à partir des verdicts ; planches aveugles comme données de préférences | lectures-2026-12-27/dg-v4.md:154 ; propositions/architecture-ideale-2026-12-27-soir.md:109 | C — carnet de goût laissé (D98) | Faible |

Décompte : 77 pistes ; 59 couvertes (C, C en partie ou C (paquet)) ; 12 prévues (n° 6, 7, 13, 18, 30, 32, 33, 34, 35, 59, 65, 68) ; 6 non couvertes (n° 40, 41, 47, 69, 73, 74).

## Pistes non couvertes, classées

| Rang | Piste | Source | Valeur | Où la traiter |
|---|---|---|---|---|
| 1 | Montrer le produit sans photo (sachets dessinés, teintes reprises) | kola-v18/verdict/juges-resultat.txt:1-2 | Moyenne | Avant la phase 8 : relire la tension D137 ; sinon observer en phase 8 |
| 2 | Commande avec total (idée dans l'usage) | kola-v18/verdict/verdict-junior.md:6 | Moyenne | Phase 8 : noter si la page DG offre un dispositif d'usage utile ; décision seulement si le manque se répète |
| 3 | Produire beaucoup d'idées (L2) | plafond/leviers-plafond.md:44 | Faible | Essai sur papier, sans run, si Junior le veut |
| 4 | L'œil nomme le fait fort non mis en forme | travaux-hark/discussion-trouvailles-2026-12-31.md:15 | Faible | Phase 8 au plus tôt |
| 5 | Mesure d'amplitude entre briefs | lectures-2026-12-27/sources.md | Faible | Après la phase 8, si plusieurs briefs sont joués |
| 6 | Banc design-bench | travaux-analyse/recherche-web.md §C | Faible | Hors plan |

### Tension à relire : « jamais un dessin du produit réel »

D137 (decisions.md:205) a ajouté dans la ligne HONNÊTETÉ : « jamais un dessin posé par défaut ni un dessin du produit réel ». Le motif est juste : les sachets du modèle seul « peuvent aussi passer pour le vrai emballage ». Mais D134 demandait seulement le style d'abord (trait simple, aplats, aucune imitation) et une mention « dessin » si besoin. La formule de D137 peut être lue comme une interdiction de dessiner le produit, alors que c'est ce dessin qui a fait gagner le modèle seul aux yeux des deux juges. La ligne OBJET d'images-et-sources.md:80 permet déjà une « 3D construite si l'objet est simple ». Proposition : au lot 6 ou avant la phase 8, vérifier la lecture de cette formule, sans rien changer sans décision.

## Idées d'innovation déjà évoquées

- **Review en contradicteur** : fait.
- **Garde automatique** : fait.
- **Juge vraiment aveugle** : prévu en phase 8.
- **Bibliothèque de matière vivante** (collections de références visuelles réelles par type de sujet : Mobbin, Figma, images libres) : jamais poursuivie. Avis : **pas prioritaire sous cette forme**. Kola V1.8 a déjà regardé des références : trois sites de marques de café pour le niveau (kola-cmds.txt:41) et des recherches d'images (kola-cmds.txt:35-47). Le manque n'était pas de références de style, mais de matière qui montre le produit, et les images libres ne peuvent pas montrer le produit du client (images-et-sources.md:62). Les références de Junior ont été retirées du dépôt pour les licences (2-sources/references/LISEZMOI.md), et les références peuvent fixer la composition (leviers-plafond.md:262). Une forme utile serait plus étroite : quelques exemples, par type de sujet, de **matière dessinée honnête qui montre le produit sans photo**, avec la mention de ce qu'on emprunte et de ce qu'on n'emprunte pas. À rattacher à la piste n° 40, et à n'essayer qu'après la phase 8 si le manque se confirme.

## Idées externes (recherche courte, 5 recherches)

| Idée | Source et date | Déjà dans DG ? | Intérêt |
|---|---|---|---|
| Bibliothèque de sites réels classée par secteur, chaque fiche disant « le geste à emprunter » et « ce qu'il faut éviter », lisible par l'agent ; emprunter un geste, jamais le look | Designbook, AI Native Operators, https://ainativeoperators.ai/design-hub (mise à jour 14/12/2026) | En partie : références de calibration (SKILL.md:98), format de fiche « ce qui se transpose » (D95) | Proche de la bibliothèque de matière vivante ; même réserve que ci-dessus |
| Plan court avant le code (couleurs, polices et rôles, mise en page en ASCII), relu contre le brief : « si une partie est ce que tu produirais pour n'importe quel brief voisin, révise » ; puis critique sur capture et « retirer un accessoire » | Réécriture de frontend-design du 3/09/2026, décrite par ondelva, https://ondelva.com/blog/2026/10/claude-design-skills-frontend-design-impeccable-taste-2026 (16/10/2026) | Oui pour l'essentiel : fiche de direction (D137), test du concurrent, atelier | Faible |
| Liste datée des looks où tombent les pages IA, dont crème + serif + terracotta | Même source | Oui : liste CONVERGENCE, échéance gardée (D160) | Faible ; confirme que le look gagnant de Kola est un look par défaut |
| Les juges IA préfèrent les sites faits par IA : designers 75 % pour les sites humains, juges IA 32 % | Contra Labs (3/12/2026), rapporté par Web Designer Depot, https://webdesignerdepot.com/contra-ai-website-design-benchmark/ (21/12/2026) | En partie : phase 8 prévoit un juge vraiment aveugle | Utile pour la phase 8 : garder le verdict humain comme référence, ne pas faire trancher les juges machines seuls |
| Boucle de correction visuelle par comparaison d'un état visuel cible et courant | LiveWorkspace, arXiv:2611.12112 (10/11/2026) | Oui pour la capture et l'atelier ; vise la reproduction d'une maquette | Faible |

Aucune idée externe concrète et absente de DG ne ressort comme prioritaire. La plus utile est la prudence sur les juges machines en phase 8.
