# Inventaire et tri de DG V1.8 — pour repartir de V1.8 comme base

Préparé le 1/1/2027 (heure de Douala). Lecture seule : rien n'a été modifié dans le dépôt, rien n'a été poussé, aucun run payant.
Paquet de référence : `2-sources/Design_Governance_V1_LOCAL_R2026-11-25k.zip` (celui du run Kola). Carte : `2-sources/carte-DG-V1.8-R2026-11-25k.html`. Tableau complet des 164 fichiers : `inventaire.tsv`.

Statut de ce document : **propositions**, aucune n'est décidée. Chaque proposition donne sa preuve. « À TRANCHER PAR JUNIOR » veut dire que les preuves ne suffisent pas.

## 1. Ce qui a été lu, et les limites

- Carte : 164 fichiers (agent 52, humain 40, atelier 72). Le zip LOCAL en contient 158 : les 6 fichiers de la carte absents du zip LOCAL sont `.github/workflows/validate.yml`, `.gitignore`, `scripts/build_distributions.sh`, `scripts/preparer_livraison.py`, `scripts/principes.py`, `scripts/test_preparer_livraison.py`. Ils sont marqués « absents du zip LOCAL ».
- Écart notable avec le zip GITHUB_R2026-11-15k (151 fichiers) : son `SKILL.md` fait 45 250 o contre 32 923 o. Sa règle de vitesse n'a pas les étapes ESQUISSES et CONSTRUCTION, et sa règle « Destination réelle sans contenu » cite les photos parmi les contenus manquants. 67 fichiers communs diffèrent. L'ancien tri dit avoir travaillé sur un « GITHUB_R2026-11-25k.zip » ; ce nom n'existe pas dans `2-sources/`, où le zip GITHUB est daté 11-15k. Point non résolu, sans effet sur ce tri, qui porte sur le LOCAL.
- Transcription du run Kola V1.8 (572 messages, 244 appels d'outils) : **les résultats d'outils n'y sont pas enregistrés** (seulement leur type), et les arguments des `grep` et des recherches sont vides. On sait donc quels fichiers ont été ouverts ou quelles commandes lancées, pas ce qui a été lu dans un fichier ouvert en entier, ni quels motifs ont été cherchés. « Ouvert » ne veut pas dire « lu en entier ».
- Les fichiers tronc, esquisses et construction ont été régénérés ici avec le `read_route.py` du zip LOCAL. Leurs totaux correspondent à la carte (35 438, 31 158 et 38 259 caractères).

## 2. Chiffres globaux

### Les 164 fichiers de la carte

| Proposition | Fichiers | Octets |
|---|---|---|
| GARDER | 12 | 210 497 |
| RÉDUIRE | 13 | 283 934 |
| MODIFIER | 8 | 447 147 |
| SUPPRIMER | 1 | 12 446 |
| HORS AGENT | 123 | 1 982 285 |
| À TRANCHER PAR JUNIOR | 7 | 184 434 |
| **Total** | **164** | **3 120 743** |

### Le paquet agent (52 fichiers « agent » de la carte + `scripts/README.md`, ouvert à Kola)

| Proposition | Fichiers |
|---|---|
| GARDER | 12 |
| RÉDUIRE | 13 |
| MODIFIER | 8 |
| SUPPRIMER | 1 (`design/savoir/connexions.md`) |
| HORS AGENT | 12 (8 textes de `gouvernance/`, `references/canonical_minimum.md`, `references/flow.md`, `references/machine_projection.md`, `scripts/journal_mobilisation.py` ; 127 515 o) |
| À TRANCHER PAR JUNIOR | 7 (`design/direction/standard.md` + les 6 planches `design/principes/*.png`) |

Usage au run Kola, sur ces 53 fichiers : 27 oui, 1 partiel (`regard.py`, jamais appelé seul mais importé par `verifier`), 25 non. Sur les 164 : 29 oui, 1 partiel, 134 non.

### Octets lus par l'agent avant même un signal, en DIRECTION

| Lecture obligatoire | Octets du fichier servi |
|---|---|
| `SKILL.md` | 32 923 |
| tronc DIRECTION (fichier `tronc.txt`) | 41 920 |
| étape ESQUISSES | 33 969 |
| étape CONSTRUCTION | 41 292 |
| **Total** | **150 104** |

À Kola, l'agent a aussi ouvert au démarrage, hors de ces lectures : `agent/chemins.md` (43 189 o, en entier), `design/savoir/qualite-creative.md` (49 151 o, en entier), `references/examples.md` (12 499 o), `scripts/README.md` (8 077 o), `guides/1-utiliser.md` (4 417 o), `agent/README.md` (608 o), plus `DIRECTION/START/TREE` (3 683 o servis) et `--mode DIRECTION` (3 151 o servis).

**Après proposition : non chiffrable aujourd'hui.** Les réductions proposées sont des réductions de contenu, et aucune taille cible n'a été décidée. Le seul chiffre sûr est le retrait des 12 fichiers HORS AGENT du paquet agent (127 515 o) : ils n'étaient pas dans les lectures obligatoires, donc ce retrait ne change pas les 150 104 o. Le gain de lecture viendra du lot 1 (SKILL §2, §9, §10 et les routes marquées RÉDUIRE), une fois les tailles cibles fixées par Junior.

## 3. LOT 1 — ce que l'agent lit à chaque run DIRECTION

Tailles : octets du bloc tel qu'il est servi (en-tête compris). Les totaux de la carte sont en caractères, d'où l'écart.

### SKILL.md (32 923 o, lu 3 fois à Kola)

| Section | Octets | Rôle | Kola | Ancien tri | Proposition | Raison |
|---|---|---|---|---|---|---|
| En-tête + intro | 1 791 | nom, description, renvoi à `canonical_minimum.md` | lu | — | RÉDUIRE | Renvoie à un fichier proposé HORS AGENT ; à ajuster si le paquet agent est allégé. |
| 1. Rôle et posture | 3 778 | posture senior, première idée, vrai produit d'abord, pousser le geste, cinq absolus | lu | posture reprise par la v4 | GARDER | Porte « vrai produit d'abord » et « pousser le geste ». Retenue et typo lisible sont des forces vues par Junior. Les absolus 2 à 4 (statuts EXPLORATORY, gates) peuvent être raccourcis. |
| 2. Classer, puis charger | 2 163 | règle de vitesse, tronc, étapes, sans outils, listes closes | lu ; suivi (tronc, étapes) | — | RÉDUIRE | Mécanique utile et suivie. « Listes closes » et RUN_CARD relèvent de la trace complète. |
| 3. Avant de construire — contenu réel et premier objet | 4 173 | prise de brief, contenu d'exemple, promesse → objet de preuve → geste, données cohérentes, atteindre avant de déclarer | lu ; brief appliqué | lot 2 : prise de brief gardée (1 ligne), CNT-01 en micro-fiche | MODIFIER | §3 renvoie à CNT-01 (`cadrer.md` l. 44), qui prescrit l'emplacement « photo à fournir ». La page Kola a gardé ce bloc (bloquant « à fournir »). Remplacer par la règle 1 v4 : composer sans l'absent, le dire dans `## Manque`. Nuance : la consigne du run disait aussi « emplacements marqués ou rien ». |
| 4. Diverger, puis déclarer la direction | 1 752 | divergence sur image, cinq directions avec probabilité et rang, déclaration | lu ; appliqué | lot 1 D37 : rangs retirés (« le rang déclaré se trompe ») ; lot 2 : extraction sans % ni rangs | MODIFIER | La règle impose encore probabilités et rangs. La trace Kola écrit « idée : rang 3 », et Junior a vu « sans idée forte ». Le lien de cause n'est pas prouvé (n = 1). |
| 5. Test de trame | 328 | écrire la trame que toute IA produirait, puis la rompre ou la garder | lu | lot 4 : test de trame gardé | GARDER | Court, gardé par l'ancien tri. |
| 6. Composition, typographie et couleur | 2 421 | singularité, contrôles, mobile, craft, typo, couleur, convergence | lu | lot 1 : échelle restreinte, TYPE-VOIX gardés | GARDER | Typo lisible = force vue par Junior. |
| 7. Moyens et vérité | 1 328 | ancre, références réelles, pas de faux asset, vérité de la scène | lu ; `references` lancé 5 fois | lot 3 : routes par rôle gardées | GARDER | Photo sourcée de Bafoussam = force vue par Junior. La règle sur l'emplacement marqué est dans les routes, pas ici. |
| 8. Boucle d'édition | 1 989 | boucle, revue 4 questions, atelier sur capture, finition jusqu'à `verifier` vide | lu ; atelier fait, `verifier` 4 fois | lot 5 : atelier gardé en DIRECTION | MODIFIER | La fin de boucle s'arrête quand `verifier` est vide. Or l'agent a conclu « aucun bloquant » alors que la garde v4 en a trouvé 2. Ajouter la règle 5 v4 (retour à la dernière version saine) est possible ; son effet sur V1.8 n'est pas mesuré. |
| 9. Proposition, sortie et trace | 4 952 | réponse en 4 rubriques, trace légère en six lignes, trace complète, RUN_CARD | lu ; trace livrée au format six lignes ; `trace` lancé 2 fois | `repondre.md` « déjà couvert » par cette section | RÉDUIRE | La trace légère a servi. La partie trace complète / RUN_CARD n'a pas servi à Kola. `trace` ne contrôle que la forme : la ligne « aucun bloquant » était fausse. |
| 10. Lire les détails selon le signal | 7 445 (+ 803 de références conditionnelles = 8 248 dans la carte) | index de toutes les routes | lu | lot 4 : erreur d'index « formulaire → CONTRACTS » relevée | RÉDUIRE | Indexe aussi la gouvernance (CLOSE-PACKAGE, RUN_CARD, MAINTENANCE, AUTHORITY). L'erreur « formulaire » tient toujours. |

### Tronc DIRECTION (41 920 o servis, lu à Kola)

| Bloc | Octets | Rôle | Ancien tri | Proposition | Raison |
|---|---|---|---|---|---|
| En-tête, sommaire, ligne du mode | 4 572 | sommaire et table de chargement | — | RÉDUIRE | La ligne du mode répète en un paragraphe la liste des routes déjà donnée par le sommaire. |
| ACTION/RUN-DIRECTION | 2 192 | entrée, faire, sortie, clôture du mode | — | RÉDUIRE | Sortie et clôture parlent de CLOSE-PACKAGE, DECIDED, CLOSED, verdicts : trace complète. |
| DIRECTION/CREATIVE-BOOT | 5 968 | décisions avant le premier pixel, atteindre avant de déclarer, pas de figuratif de mémoire | lot 2 : prose coupée, HON-03 et MODAL gardés en lignes | RÉDUIRE | Formulaire de 11 champs ; les deux règles gardées par l'ancien tri restent utiles (essais par couche, sources d'images). |
| DIRECTION/VISUAL_TARGET | 6 231 | table de la cible, compilation, test de l'ancre, SPECCED | lot 2 : couper, ancre redirigée | RÉDUIRE | L'ancien tri le coupait ; la déclaration de direction est déjà dans SKILL §4. Garder le test d'utilité de l'ancre. À TRANCHER PAR JUNIOR si la table de cible a servi à la justesse. |
| DIRECTION/FIRST-OBJECT | 5 794 | premier objet, CTA honnête, contrat positif | lot 2 : gardé réduit ; EXD-01 et CTA honnête gardés | RÉDUIRE | Raisons de l'ancien tri encore valables. |
| SAVOIR/TYPE | 5 786 | typographie, équilibre du titre, échelle, preuve typographique | lot 1 : preuve typographique coupée | RÉDUIRE | Couper « Preuve typographique » (taxonomie). Typo lisible = force à Kola. |
| ACTION/FIRST-RENDER | 2 004 | qualité attendue au premier rendu, table par mode | lot 5 : doublon, garder 1 ligne | RÉDUIRE | Doublon de la posture (ancien tri). |
| ACTION/GATE-A/CONTROLES | 4 805 | 14 contrôles, profils de surface | lot 5 : mesurés par check_render, profils vers la porte | MODIFIER | Aucun contrôle ne vise le texte sous un élément fixe, « à fournir », ni le recadrage mobile. Ce sont les défauts de Kola. Compléter avec porte.py / controle.py. |
| BIBLIOTHEQUE/SEQUENCE | 4 568 | séquence de la page, cartes, structure mobile | lot 4 D41 : gardée entière | GARDER | Décision de Junior (D41). La partie « recomposer une idée » en mobile touche le défaut de la photo à 112 px, sans preuve qu'elle l'aurait évité. |

### Étape ESQUISSES (33 969 o servis, lue à Kola)

| Bloc | Octets | Ancien tri | Proposition | Raison |
|---|---|---|---|---|
| En-tête + sommaire | 1 242 | — | GARDER | Court. |
| BIBLIOTHEQUE/TENSION | 1 773 | lot 4 : couper, doublon des axes CFT-02 | À TRANCHER PAR JUNIOR | L'ancien tri le coupait comme doublon, mais CFT-02 est dans la même étape. Si CFT-02 est réduit, le doublon disparaît peut-être. |
| BIBLIOTHEQUE/SUPPORT | 3 315 | lot 4 : micro-fiche charpente | RÉDUIRE | Catalogue « surtout logiciel et B2B » (ancien tri). |
| BIBLIOTHEQUE/GRID | 4 821 | lot 4 : micro-fiche charpente | RÉDUIRE | Même raison. La trace Kola déclare GRID/HIERARCHICAL. |
| BIBLIOTHEQUE/SCENE | 4 182 | lot 4 : micro-fiche charpente | RÉDUIRE | Même raison. |
| BIBLIOTHEQUE/SIGNATURE | 944 | lot 4 : 2 phrases gardées | RÉDUIRE | Court ; garder les 2 phrases retenues. |
| SAVOIR/STYLE | 13 172 | lot 3 : profils hors-run ; vocabulaire observable gardé | RÉDUIRE | Plus gros bloc de l'étape. La trace déclare « profil STYLE/EDITORIAL_PRECISION », venu de `chantier`. Profils : À TRANCHER PAR JUNIOR. |
| SAVOIR/CRAFT/CFT-02 | 4 520 | lot 1 : couper sauf 1 phrase | À TRANCHER PAR JUNIOR | Aussi servi à part à Kola. Il donne les axes pour distinguer les esquisses ; l'ancien tri le coupait parce que « les 3 directions » de la v4 l'absorbaient. Cette raison tombe si V1.8 redevient la base. |

### Étape CONSTRUCTION (41 292 o servis, lue à Kola)

| Bloc | Octets | Ancien tri | Proposition | Raison |
|---|---|---|---|---|
| En-tête + sommaire | 1 270 | — | GARDER | Court. |
| SAVOIR/STATE | 18 233 | lot 1 : « Jugement visuel situé » coupé ; 5 gestes extraits ; états en micro-fiche | RÉDUIRE | Plus gros bloc du lot 1 ; reservi 2 fois à Kola. |
| SAVOIR/CRAFT/CFT-05 | 7 528 | lot 1 : gardé à la demande en lignes courtes ; roue chromatique coupée | RÉDUIRE | Raisons encore valables. |
| SAVOIR/CRAFT/CFT-03 | 4 073 | lot 1 : extrait ; texte sur image à la demande | RÉDUIRE | Raisons encore valables. |
| BIBLIOTHEQUE/OBJECT | 4 639 | lot 4 : « objet du métier » gardé ; table des routes et contrat coupés | RÉDUIRE | Pépite gardée par l'ancien tri. |
| BIBLIOTHEQUE/SECTIONS | 5 549 | lot 4 D41 : micro-fiche à la demande | GARDER | Pépite « la plus utile du lot » selon l'ancien tri ; sections ordinaires. |

## 4. Constats qui pèsent sur le tri

1. **La trace de chantier vient de V1.8 lui-même.** `cadrer.md` l. 44 et la recette `emplacement-photo` (`references/recettes.md` l. 375-380) prescrivent la mention « photo à fournir ». La page livrée reprend la classe `emplacement-photo` et l'`aria-label` « Photo à fournir ». L'agent a écrit : « La méthode autorise les emplacements marqués ». La consigne du run disait aussi « emplacements marqués ou rien ». Les règles 1 et 8 de la v4 remplaceraient ces trois passages (cadrer, recette, et le contrôle qui ne le voit pas).
2. **Les rangs sont encore dans le cœur.** SKILL §4 et DIVERGENCE demandent probabilités et rangs, retirés par D37. La trace écrit « idée : rang 3 ».
3. **La vérification finale ne voit pas les défauts relevés.** `verifier` (check_render + regard) a été lancé 4 fois ; l'agent a conclu « aucun bloquant ». La garde v4 a trouvé 2 bloquants. Les trois défauts mobiles vus par Junior n'ont été vus par aucun contrôle. Pour le mobile, l'agent a lui-même réduit la photo (« La photo mobile sera réduite à 118px ») pour garder le bouton dans le cadre, et écrit « le header mobile gardera WhatsApp […] ou le masquera ».
4. **L'agent a ouvert des fichiers entiers en plus des routes** : `agent/chemins.md` (43 189 o) et `qualite-creative.md` (49 151 o). Le chargement par routes n'empêche pas ces lectures.
5. **`critique` n'a pas été appelé** (regard séparé). L'œil neuf de la v4 occuperait cette place, mais son coût et son effet ne sont pas mesurés sur V1.8.

## 5. Décisions à trancher par Junior

1. **Photo manquante** : garder l'emplacement marqué « photo à fournir » (V1.8, `cadrer.md`, recette) ou passer à la règle 1 v4 (composer sans, note à part) ? Preuve : bloquant « à fournir » à Kola, et Junior l'a cité comme ce qui bloque.
2. **Contrôle final** : greffer porte.py / controle.py à la place ou en complément de `verifier`, pour attraper « à fournir » et le texte sous un élément fixe ? Et ajouter le retour à la dernière version saine ?
3. **Rangs et probabilités** de la divergence : les retirer, comme D37, alors que le lien avec l'idée faible n'est pas prouvé ?
4. **`tirage` et `chantier`** : les garder (ils ont donné grille et profil à Kola) ou les sortir, comme le tri du 23/12 (« Hors run », profil tiré au hasard) ?
5. **Profils STYLE** de l'étape ESQUISSES (13 172 o) et **CFT-02** : réduire ou garder, maintenant que la raison « absorbé par les 3 directions v4 » ne tient plus forcément ?
6. **Les 12 fichiers « agent » de gouvernance et de trace complète** : les sortir du paquet agent ? Et garder ou non la trace complète comme option ?
7. **Les 6 planches `design/principes`** : jamais ouvertes à Kola, mais gardées dans l'extrait « plafond » du 28/12 comme références montrées.
8. **`design/direction/standard.md`** (21 199 o, STANDARD servi à Kola) : pas de décision de section retrouvée dans l'ancien tri.

## 6. Ordre proposé pour les lots suivants

1. **Lot 1** (ce document) : SKILL.md, tronc, étapes. À valider d'abord, car il fixe les lectures obligatoires.
2. **Lot 2 — vérité et finition de livraison** : `cadrer.md` (CNT-01), `references/recettes.md` (`emplacement-photo`), `images-et-sources.md`, `finition.md`, `plancher.md`, `check_render.py`, `parcours.py verifier`. C'est là que se greffent les règles 1 et 8 et porte.py.
3. **Lot 3 — idée et divergence** : `diriger.md` (DIVERGENCE), `qualite-creative.md` (CFT-00/01/02), `choisir.md`, `styles.md`, commandes `tirage`, `chantier`, `leviers`.
4. **Lot 4 — outils** : les 15 commandes de `parcours.py`, `planche.py`, `read_route.py`, `regard.py`.
5. **Lot 5 — savoir à la demande** : le reste de `design/savoir/`, `design/direction/`, `contexte.md`, `boucle.md`, `standard.md`, planches de principes.
6. **Lot 6 — sortie du paquet agent** : les 123 fichiers HORS AGENT (humain, atelier, gouvernance), en récupérant d'abord les pépites relevées le 23/12 (pipeline l. 61 et 91, verification l. 62 et 72, structure : 2 tests).

---

# Révision du 1/1/2027 (après-midi) — à partir des savoirs du dépôt

Catalogue : `savoirs-depot.md`. Trous et recherche fraîche : `recherche-fraiche.md`. Version précédente gardée : `inventaire-passe1.md` et `inventaire-passe1.tsv`. Dans `inventaire.tsv`, trois colonnes ajoutées : `proposition_passe1`, `preuve_depot`, `revision`. Lecture seule sur le dépôt, rien poussé, aucun run.

## R1. Photo manquante : défaut retenu, révisable

Décision par défaut (Junior n'a pas tranché) : **règle 1 de la v4** — composer sans l'élément absent, le signaler dans `## Manque`, jamais d'emplacement « photo à fournir » dans la page livrée. Le dépôt la soutient :
- D72 (29/12) : « contenu absent : on compose sans, manques en tête de note … plus d'emplacement “à fournir” visible en produit réel » (`1-vivant/decisions.md`).
- `1-vivant/trouvailles.md` l. 40 : emplacement-photo LAISSÉ (contredit v1.5, D72). `pepites-v18.md` #28 : ÉCARTÉ VOLONTAIREMENT (D72).
- `1-vivant/dg-v4/fiches/brief.md` l. 26-29 : la règle, avec la source V1.8 « cadrer.md · CNT-01 », « Remplacé par D72 ».
- Bancs : étape 6, « son cadre photo vide pèse contre lui » ; banc 7 lot 2, B7 « visuellement inachevée (3 cadres gris “Photo à fournir”) » ; `4-archives/carte/propositions-apres-etape6.md` : jugé « maquette inachevée » par les deux juges, les sachets illustrés d'A6 ont mieux résolu l'absence.
- `1-vivant/jurisprudence.md` J001 : « Photo à fournir » et cadres vides (Terrific) → fini.py (D85).
- Constitution v1.13, Studio 1 : « Sans photo : dessin en code, typographie ou forme. »

Passages à modifier, tous marqués **défaut, révisable** :
1. `design/direction/cadrer.md` l. 44 (CNT-01) : MODIFIER.
2. `references/recettes.md`, recette `emplacement-photo` (l. 369-380) : MODIFIER.
3. SKILL.md §3 : MODIFIER (le renvoi à CNT-01).
4. `design/savoir/images-et-sources.md` l. 68 (« ou un emplacement marqué ») : MODIFIER.

## R2. Propositions qui changent ou se précisent

Aucune étiquette GARDER / RÉDUIRE / MODIFIER / SUPPRIMER / HORS AGENT ne change. Ce qui change, ce sont des raisons fausses ou incomplètes :

| Élément | Avant | Après révision | Preuve du dépôt |
|---|---|---|---|
| `scripts/parcours.py`, `styles.md` | « chantier/tirage ont fourni grille et profil STYLE (trace : GRID/HIERARCHICAL, STYLE/EDITORIAL_PRECISION) » | **Raison corrigée.** Le tirage du chantier a donné GRID/HIERARCHICAL et RAW_BRUTALISM à l'esquisse B, qui n'a pas été gardée. La direction gardée déclare GRID/HIERARCHICAL et EDITORIAL_PRECISION. Le tirage n'a donc pas fourni le profil gardé. | transcription Kola (`kola-assistant.txt` l. 121, 142, 169) ; `kola-v18/trace.md` l. 3 |
| `tirage` et `chantier` (décision 4) | « les garder (ils ont donné grille et profil à Kola) ou les sortir » | **Reste À TRANCHER**, mais l'argument « ils ont servi à Kola » tombe. Pour : Reverse_1, « levier le plus fort de l'idée » (3 runs, probable). Contre : B7d 3,93× (LAISSÉ), inventaire-reste 23/12 « Hors run » (profil au hasard), lecture 29/12 « à ne pas reprendre ». Google Labs : ~3× variété, préférence 35,3 → 38,8 %. | `claude-suivi/Reverse_1_runs_23_24.md` ; `trouvailles.md` l. 47 et 55 ; `inventaire-reste-23-12.md` §2 ; `plafond/leviers-plafond.md` L3 |
| SKILL §4, rangs | MODIFIER, « lien de cause non prouvé (n = 1) » | MODIFIER **confirmé** : D37, « le rang déclaré se trompe » (Convergences_observees), Reverse_1 (rangs sans effet visible), recherche-web #2 (rang auto-déclaré non calibré). | cité |
| `scripts/check_render.py`, `plancher.md` | compléter par porte.py / controle.py | **Précisé** : garder check_render et l'envelopper comme le fait porte.py ; ajouter fini.py (« à fournir ») et `--baseline` (défaut introduit / préexistant, utile au repli sur la dernière version saine). Les 3 défauts mobiles de Kola (photo 112 px, WhatsApp absent de l'en-tête mobile, lien d'évitement 2 px) ne sont vus par aucun contrôle, v4 comprise. | lecture 29/12 §3 ; `defauts-harnais.md` n°7 ; `vercel-command` (lien d'évitement « mesurable, non relevé ») ; D80 (photo affichée ≥ 120 px, sujet.py) |
| `scripts/regard.py` | GARDER | GARDER comme dépendance de `verifier` ; sa carte d'attention est laissée (D97). Garder le contraste sur fond réel. | D97 ; v18-systeme §2 |
| `gout-et-tendances.md` | GARDER, revoir la liste | GARDER, remplacer la liste CONVERGENCE par `dg-v4/convergence.md` (D58, groupe témoin). | D58 ; lecture 29/12 §5 |
| `references/recettes.md` | réécrire emplacement-photo | + rayer `lumiere-verre` et `details-composants` (D58), en gardant le contrôle de repli 4,5:1. | pepites #27 |
| `standard.md` | À TRANCHER, aucune décision retrouvée | Reste À TRANCHER ; deux pépites à sauver avant toute réduction : « Un vrai produit d'abord » (l. 25), ligne « Change : … ; ne se transfère pas : … » (l. 74, REPRIS). | v18-savoir §2.1 ; trouvailles l. 33 |
| Planches `design/principes` | À TRANCHER | Reste À TRANCHER ; jamais ouvertes en run ; D95 en fait le format des exemples de jurisprudence (hors run) ; effet non mesuré. | D95 ; pepites #21 |
| Lot 6, pépites à sauver | pipeline l. 61 et 91, verification l. 62 et 72, structure 2 tests | + pipeline l. 55 (trois statuts de source), verification B1b et B3, EVALUATION_CASE et `maintenance/evolution.md` l. 98, research_brief (« décision changée »). | lecture 29/12 §3 ; contre-verification §1 |

## R3. Ce que la v4 apporte de prouvé, et où le greffer

| Apport v4 | Preuve | Greffe dans V1.8 |
|---|---|---|
| porte.py (enveloppe check_render, liste tous les débordements, texte sous un fixe, NON VÉRIFIÉ jamais silencieux) | étape 4 : 1,4×, aveugle ; étape 6 : 1,75× ; banc 7 lot 1 : 1,54× ; Kola V1.8 : trouve le texte masqué | lot 2 : fin de `verifier`, GATE-A/CONTROLES, §8 |
| fini.py (« à fournir », image cassée, bloc vide) | J001 ; tribunal Kola V1.8 : bloquant « à fournir » | lot 2 : `verifier`, GATE-A |
| Règle 1 (composer sans l'absent, ## Manque) | D72, bancs étape 6 et 7 lot 2 | lot 1 §3 ; lot 2 cadrer, recettes, images-et-sources (défaut, révisable) |
| Règle 8 (livrer une page finie, note à part) | avis de Junior sur Kola V1.8 | lot 2 : finition, repondre |
| Règle 5 (retour à la dernière version saine) + `--baseline` de check_render | recherche-web (Self-Refine, Huang) ; lecture 29/12 | lot 1 §8 ; lot 2 |
| Sujet : photo fournie affichée ≥ 120 px (D80) | outil sujet.py ; NN/g cité | lot 2, candidat pour la photo 112 px ; non vérifié sur Kola |
| Fiches vérifiables (etats-formulaire, typo, media-image) | lecture dg-v4 §2 | lot 5, à la demande |
| À ne pas greffer : 19 agents, portee.py (annule des réparations, défaut harnais n°1), verite.py trop strict sur la forme (étape 11), seuils de sobriété (réfutés), refs.py (sommeil, D95) | test 1, étape 11, seuils-references | — |

## R4. Lot 1 révisé

| Bloc | Proposition | Preuve du dépôt |
|---|---|---|
| SKILL §3 | MODIFIER : règle 1 v4 (**défaut, révisable**) | D72 ; brief.md l. 26-29 |
| SKILL §4 | MODIFIER : retirer rangs et probabilités (confirmé) | D37 ; Convergences_observees ; recherche-web #2 |
| SKILL §8 | MODIFIER : fin de boucle sur un contrôle qui voit « à fournir » et le texte sous un fixe ; repli sur la dernière version saine (règle 5) | tribunal Kola V1.8 ; constitution règle 5 |
| SKILL §1, §2, §9, §10, en-tête | inchangés | recherche-2026 #1 (cœur court) soutient la réduction |
| GATE-A/CONTROLES | MODIFIER, précisé (fini.py, texte sous fixe, --baseline) | voir R2 |
| VISUAL_TARGET | RÉDUIRE ; garder la déclaration « vue ou non vue » si elle n'est pas déjà dans §4 | lecture 29/12 §3 (déclaration de direction non reprise) |
| SEQUENCE | GARDER (D41) ; la fiche v4 sequence-sections l. 20 dit « se recompose au lieu de se comprimer » | D41 ; dg-v4/fiches/sequence-sections.md |
| SAVOIR/STYLE | RÉDUIRE ; profils À TRANCHER ; raison corrigée (le profil gardé ne vient pas du tirage) | voir R2 |
| STATE, tics | RÉDUIRE ; garder la table symptôme → geste et les catalogues de tics | v18-savoir §2.2 ; pepites #14 |
| Autres blocs du lot 1 | inchangés | — |

Taille : toujours 150 104 o de lecture obligatoire avant proposition ; aucune taille cible décidée.

---

# Mise à jour du 1/1/2027 15h30 — dépôt f7e2d43, v4 comme source de greffes

Source : clone `/workspace/dg777`, branche carnet-hark, commit f7e2d43 (POINT REPRISE 1/1/2027 15h00). Lecture seule, rien poussé, aucun run. Version d'avant : `avant-maj-f7e2d43/`. Décision de Junior (15h26) : on ne prouve pas la v4 pour l'instant ; V1.8 est la base ; la v4 devient une source de pièces à greffer. Détail des greffes : `greffes-v4.md`.

## M1. Constats devenus faux ou incomplets

| Où | Avant | Maintenant | Preuve |
|---|---|---|---|
| §3 GATE-A, §4 constat 3, R2 ligne check_render/plancher | « Les trois défauts mobiles de Kola ne sont vus par aucun contrôle, v4 comprise. » | **Faux depuis 3b15b40.** fini.py a trois alertes mobiles : image principale en bande à 390 px, action d'en-tête visible à 1440 et masquée à 390, lien d'évitement qui dépasse hors focus. Selon defauts-harnais, les trois sortent sur Kola V1.8, aucune sur Kola B. Ce sont des **alertes**, pas des bloquants. Non rejoué ici (Playwright absent). | `3-preuves/bancs/test1-studio-autonome/run-1/defauts-harnais.md` n°7 ; `1-vivant/dg-v4/outils/fini.py` l. 13-14, 47-71 |
| R3 « À ne pas greffer : portee.py » | portee.py annule des réparations (défaut n°1) | **À nuancer.** `portee.py --ecran` juge les règles CSS sur les éléments atteints à l'écran. Correction **partielle** : sur la réparation annulée de Kola B, 4 bloquants restent. portee.py sert la retouche ; pour une page neuve V1.8, greffe seulement si une retouche est en jeu. | defauts-harnais n°1 ; `portee.py` en-tête |
| R3 sujet.py ≥ 120 px « candidat pour la photo 112 px » | candidat non vérifié | Remplacé comme candidat par l'alerte « bande image » de fini.py (largeur ≥ 200, hauteur < 160, rapport ≥ 2,4, image non panoramique). | `fini.py` l. 47-52 |
| Défauts du harnais | 9 défauts ouverts | 8 corrigés (1 partiellement), le n°5 tranché par D132 (le rendu toute-IA compte dans le coût). test_sans_personne.py non relancé seul (dépassait 10 min). | defauts-harnais ; `1-vivant/REPRISE.md` POINT 15h00 |

## M2. Nouveaux savoirs utiles au tri

- **D129** idées conditionnelles : une idée qui demande un fait absent devient une question fermée ; sans personne, « plafond limité par le brief ».
- **D130** (amende D82) : l'idée se choisit sur texte (idee.md) ; on ne rend que l'idée retenue et l'ordinaire ; le duel vérifie seulement que l'idée tient à l'écran ; repli sur l'idée suivante. **D135** corrige l'application : le duel ne recale plus l'idée parce que les juges préfèrent l'ordinaire.
- **D131** registre demandes.md (défaut / idée / matière ; faite ou refusée avec raison) ; note.py refuse une livraison avec une demande ouverte.
- **D132** coût toute-IA compté ; L15 : l'œil final dit l'idée qu'il voit sans lire la phrase d'idée (idee_vue).
- **D133** fiche de direction en sept lignes dans idee.md (matière, honnêteté, geste fort, système, voix, déclinaison, mobile), avant le premier rendu ; direction.py vérifie que les lignes sont remplies. Limite : appelée en fin de phase 1, après les premiers écrans.
- **D134** matière dessinée : le style d'abord ; mention « dessin » seulement si le dessin peut passer pour le réel. La constitution v1.13 l. 37 prime sur V1.8 diriger.md l. 44.
- Notes PDF de Junior (`2-sources/sources-junior/plafond-source-idee-2027-01-01.txt`) : le test « fait → dispositif » produit surtout de l'usage ; le rapprochement (L3) a été réduit à une juxtaposition interne au brief ; ajouter le nom et la culture du lieu, et dire quand le brief n'a aucun fait singulier. Transposition : classement de Junior E, B, puis rien ; D en réserve.
- `plafond/direction-plafond.md` : la déclaration de direction V1.8 avait neuf lignes (diriger.md l. 240-252) ; rien de la direction n'est prouvé, aucune direction tirée d'une idée n'a été rendue.
- `plafond/protections-plafond.md` : fidelite.py répond « fidèle » même quand une section entière a disparu ; les protections doivent remplacer des étapes, pas en ajouter (coût).

## M3. Lot 1 : ce qui bouge

Aucune étiquette du lot 1 ne change. Deux ajouts à discuter :
- SKILL §4 et la divergence : conflit entre les cinq directions rendues de V1.8 (avec rangs) et le choix de l'idée sur texte (D130). À trancher au lot 3, mais §4 est lu à chaque run.
- Déclaration de direction (SKILL §4, VISUAL_TARGET) : conflit entre les 9 lignes V1.8 et la fiche en 7 lignes (D133).
