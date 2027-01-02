# Phase 7 — vérification de la nouvelle base

2 janvier 2027, heure de Douala. `travail-v18` à `81a086f`. Lecture seule du dépôt ; aucun run payant. Sauf précision, les chemins courts partent de `_travail_v18/base-v18/`.

**Verdict : paquet agent sain, prêt pour la phase 8 sur le plan technique.** Aucune régression fonctionnelle trouvée. Restent quelques mentions de documentation périmées, et la préparation d’une livraison GitHub n’est pas vérifiée de bout en bout.

## 1. Complément de la validation complète

La commande complète est `python3 scripts/validate_all.py --require-browser` (`scripts/validate_all.py:276-399`). Je ne l’ai pas lancée d’un seul tenant : elle aurait relancé toutes les suites déjà vertes. J’ai exécuté ses parties manquantes séparément.

| Partie | Résultat |
|---|---|
| Tests navigateur `test_parcours`, `test_check_render`, `test_regard` | Déjà verts à `81a086f` avec `--require-browser` : 233, 265 et 42 cas (`/workspace/lot1-verif/end6/`). Non relancés. |
| Contrôle de déplacement (`check_move_regression`) | **Passe** : 4 cas (déplacement, liens suivis, code en double refusé, section sans code refusée). |
| Rendu navigateur des supports | **Passe** : 4 cartes, à 390, 768 et 1440 px. |
| Build, tel que livré | **Impossible dans `base-v18/`** : export Local, sans les 6 fichiers propres à GitHub (`scripts/validate_all.py:385-388`). C’est normal pour cet export (`maintenance/README.md:12`). |
| Build avec les 6 fichiers sauvegardés | **Échoue.** Ces fichiers, dans `_travail_v18/tri/github/`, sont identiques à ceux du zip GitHub `R2026-11-15k`, antérieur à la V1.8. Le README local n’a pas les 4 passages balisés `github:` attendus. |
| Même build, README GitHub reconstitué hors dépôt | **Échoue encore** sur `travail/tirage-<page>.md`, un fichier créé pendant un run (D141). Le contrôle de `_travail_v18/tri/github/scripts/build_distributions.sh:151-153` l’exige dans le paquet. Trois occurrences : `guides/glossaire.md:34`, `scripts/README.md:37` et `:38`. Rien de tel avant D136. La commande système `zip` manque aussi sur cette machine (`build_distributions.sh:178`). |
| Build de diagnostic, avec ces points contournés hors dépôt | **Passe.** Deux archives : GitHub 159 fichiers, Local 153. Seul le README diffère de `base-v18/` dans les fichiers communs ; les 153 fichiers Local sont identiques. Second build : mêmes SHA-256 pour les deux archives. |
| Tests de préparation GitHub, jamais exécutés en Local | **Passe** : 11 tests, dont le test de build d’audit sauté précédemment (avec une commande `zip` de remplacement en Python). |

Contournements du seul build de diagnostic : ajout des marqueurs GitHub au README, tolérance pour `travail/tirage-<page>.md`, `zip` remplacé par un script Python, et validation imbriquée réduite à `--essentiel` pour éviter de relancer les suites. Ce résultat ne vaut donc pas `FULL VALIDATION PASSED`. Journaux : `/workspace/phase7/`.

## 2. Cohérence de la base

- **Comptes :** 153 fichiers suivis, 3 262 795 o ; manifeste `local` 153 et `github` 159 (`scripts/package_manifest.json`), sans doublon ni écart. `SKILL.md` : 32 231 / 33 000 o, compatible avec « environ 32 000 » (`README.md:67`). Les 85 sections annoncées (`guides/reference.md:436`, `README.en.md:25`) sont présentes et toutes résolues ; 6 planches, 4 cartes, 3 guides de niveau.
- **Liens :** 549 liens relatifs examinés. Trois ne mènent à aucun fichier, sans défaut : un exemple de code (`references/recettes.md:350`) et deux variables de modèle (`supports/page.template.html:22`, `:26`).
- **11 fichiers retirés :** aucun lien cassé vers eux. Les 11 copies hors paquet sont conservées dans `_travail_v18/hors-agent/` (73 084 o) ; les règles des huit fichiers de gouvernance se retrouvent dans `agent/regles-conservees.md`. La seule citation du nom complet dans le paquet est un test qui vérifie l’absence (`scripts/test_audit_regressions.py:1199`). Mentions périmées ou indirectes :
  - `agent/README.md:11` annonce encore « flux » et « aide-mémoire » dans `references/`, qui ne contient plus que `examples.md` et `recettes.md`.
  - `scripts/validate_structure.py:156` renvoie à `gouvernance/statuts`.
  - `guides/3-maitriser.md:173` et `maintenance/versions.md:34` situent encore trace, statuts, vérification et clôture dans `gouvernance/`. `gouvernance/README.md:13` ne renvoie qu’à `ACTION/STATUS` : le lecteur peut suivre les codes, mais pas directement.
  - Neutres : libellés internes `machine_projection` de `scripts/validate_reading_map.py:690`, `:704`, et `README.md:25`, `design/produit/README.md:13`, qui sont seulement génériques.
- **Budget périmé :** la carte de lecture dit « Le noyau tient en 31 500 octets au plus » (`supports/lecture.json:80`, `supports/lecture.md:51`, `.html:213-214`, deux SVG `-clair`/`-sombre:94`). Le plafond est 33 000 depuis V1.2.0 (`CHANGELOG.md:117`) et `SKILL.md` en fait déjà 32 231. Ce défaut existait avant D136.
- **Plafonds en caractères :** `SKILL.md:42` et les autres documents annoncent 40 000 caractères pour le tronc. Ce n’est pas une erreur : D138 a gardé ce contrôle et ajouté des plafonds en octets dans les tests (`_carnet_hark/1-vivant/decisions.md:206`).
- **Décisions et commits :** 31 commits consécutifs, un par décision de D136 à D166 ; chaque commit ajoute la ligne correspondante de `decisions.md:204-234`, sans réécrire une décision antérieure. Onze de ces décisions ne modifient aucun fichier du paquet, vingt le modifient. Les tailles relevées pour D136–D139 et D163–D166 correspondent aux commits. Le paquet est passé de 158 fichiers à 164 avec D144 (+1) et D145 (+5), puis à 153 avec D164 et D165 (−11).
- **REPRISE-V18.md :** la fin est exacte (`:50`, `:146-154` : 153 fichiers, 32 231 o, phase 7, prochaine décision D167). La section « État actuel » (`:68-89`) est un historique qui s’arrête à D145 ; `:87` demande encore de relancer des tests longs déjà passés. De même, le lot 1 est « en cours » (`:37`), trois outils « restent à copier » (`:66`), et `:80` et `:101` disent que les 12 fichiers restent jusqu’au lot 6. Les indications « Prochain lot » de `:128`, `:134`, `:140` sont dépassées mais se lisent comme un historique chronologique. La restauration (`:16`, `:23-31`) par le bundle donne toujours l’ancien `c68501b`, ce que `:89` précise.

## 3. Restes à aligner et pistes de l’audit

Restes de `REPRISE-V18.md` :

| Ligne | Sujet | État |
|---|---|---|
| `:158` | Brief austère sans photo et anciens champs de la fiche de direction | **Phase 8.** Le brief austère figure au protocole D162. |
| `:159` | Réouverture des blocs D138 | **Phase 8.** |
| `:160` | Titres D140 distincts | **Clos par choix volontaire** de D140 : les deux titres restent, chacun à sa place (`SKILL.md:57`, `:60`). Rien à aligner. |
| `:161` | « ou marquées comme exemple et cohérentes » | **Ouvert, faible** : texte inchangé (`SKILL.md:64`, `design/direction/premier-objet.md:19`). La règle générale protège la destination réelle (`SKILL.md:60`, « même marqués comme exemple »). |

Pistes prévues de `audit-pistes.md` (12) :

| N° | Piste | État |
|---|---|---|
| 6 | Sortir les 12 fichiers de gouvernance | **Couvert** : 11 sortis (D163–D165) ; `journal_mobilisation` gardé par D166, qui révise D144. |
| 7 | 6 planches de principes | **Phase 8** : mesurer leur ouverture avant toute sortie (D143, D166). |
| 13 | Écarts de la revue CONVERGENCE | **Ouvert**, volontairement reporté à la prochaine revue (D160). Échéance 2027-01 conservée (`design/savoir/gout-et-tendances.md:56`). |
| 18 | Essai de `verite.py` | **Phase 8** (D149). |
| 30 | Guides et sommaires humains | **Couvert** : gardés par D166. |
| 32 | Pépites de `verification.md` | **Couvert** : reflow, recadrage, B1b et B3 dans `agent/regles-conservees.md:500`, `:510`, `:549`, `:582`. |
| 33 | Pépites de `structure.md`, `evolution.md`, `research_brief`, `repondre.md` | **Couvert** : `structure.md` conservé dans `agent/regles-conservees.md` ; les autres sources restent dans le paquet. |
| 34 | Nommer `SAVOIR/CONTEXT` sur défaut mobile | **Ouvert**, après la phase 8, comme prévu. |
| 35 | Restes à aligner | **Partiel** : titres clos ; ligne `:161` ouverte ; deux points en phase 8. |
| 59 | Grille du désir M3 | **Phase 8**, facultatif : toujours non inscrite au protocole retenu ; retirer ou isoler d’abord les exemples Kola (`_carnet_hark/1-vivant/plafond/grille-plafond.md:239`). |
| 65 | Juge éprouvé, vraiment aveugle | **Phase 8** : le juge n’a pas été éprouvé (`_carnet_hark/1-vivant/plafond/carte-plafond.md:228`). |
| 68 | Protocole agent neuf | **Ouvert** : demande un agent sans contexte ; non exécuté ici. Fiche archivée `_carnet_hark/4-archives/carte/test-agent-neuf-direction.md:1-3`. Peut précéder la phase 8 avec l’accord de Junior (2 tests au plus). |

Pistes non couvertes (6) :

| N° | Piste | État |
|---|---|---|
| 40 | Montrer le produit sans photo | **Couvert pour la règle** par D161 (`design/direction/diriger.md:44`, `:248`) ; **phase 8** pour observer les dessins honnêtes. |
| 41 | Commande avec total | **Phase 8** : observation inscrite en D161 (`decisions.md:229`) ; le parcours d’achat reste hors périmètre (`design/savoir/techniques.md:42`). |
| 47 | Produire beaucoup d’idées | **Ouvert, faible** : toujours cinq directions (`SKILL.md:72`) ; essai sur papier seulement si Junior le veut. |
| 69 | L’œil nomme le fait fort non mis en forme | **Ouvert, faible** ; au plus tôt une observation facultative en phase 8. |
| 73 | Banc design-bench | **Ouvert, faible** ; hors plan. |
| 74 | Amplitude entre briefs | **Ouvert**, après la phase 8 ; `amplitude.py` reste hors du paquet (D158). |

## 4. Préparation de la phase 8

- [ ] **Accord de Junior et budget** : nécessaire avant tout run payant (`REPRISE-V18.md:165`). Fixer le nombre de bras : DG contre le modèle seul (`:57`), plus la variante D162 : 12 runs pour six briefs et deux bras, ou une version réduite ; ajouter le modèle seul sur au moins deux ou trois briefs (`_travail_v18/phase8/palette-sans-photo-D162.md:55`).
- [ ] **Rédiger les briefs** : seules six catégories sont définies (`palette-sans-photo-D162.md`, § Protocole) : site commercial sans photo, application mobile, tableau de bord, marque, éditorial, **austère sans photo où aucun dessin n’est attendu** ; un septième avec de bonnes photos est facultatif. Écrire les briefs et fournir les mêmes données à tous les bras, dont les prix pour la commande. Kola ne doit pas être le seul cas.
- [ ] **Juge humain** : désigner la personne, masquer les bras, mélanger l’ordre, présenter des captures à 1440 et 390 px. Le verdict humain fait référence.
- [x] **Variante D162** : texte (+3 331 o) et renvoi (+45 o) prêts ; les deux emplacements correspondent encore à la base. Reste à créer la copie d’essai et à figer les seuils d’uniformité (`:64`).
- [ ] **Relevé des lectures** : activer `DG_JOURNAL` avant chaque run ; sans cette variable, rien n’est écrit (`scripts/journal_mobilisation.py:1-11`). Il ne voit que les routes servies : enregistrer aussi les ouvertures directes d’images pour savoir si les 6 planches sont ouvertes (`design/principes/*.png`). Noter quand les quatre blocs D138 sont rouverts.
- [ ] **Fiche de direction et honnêteté** : vérifier que chaque ancien champ de la fiche est rempli ; observer sur capture les dessins honnêtes (D161) et, sur le site commercial, une commande au total exact.
- [ ] **`verite.py`** : outil présent dans `_carnet_hark/1-vivant/dg-v4/outils/verite.py`. L’essayer hors dépôt, dans un dossier temporaire, sans les données du run 1, avec toutes les sources. Compter à part faux bloquants, inventions manquées et faux « non vérifié » sur les noms propres. **Seuils à fixer avec Junior** (`decisions.md:217`).

**Ce qui manque pour lancer :** l’accord et le budget, les textes des briefs, le juge désigné et le dispositif d’enregistrement des images ouvertes directement. Rien de cela n’est un défaut du paquet.

## 5. Candidat D167 — alignement documentaire (non appliqué)

Correction minimale, regroupée, **0 o sur `SKILL.md`** :

1. `supports/lecture.json:80` : remplacer « 31 500 » par « 33 000 », puis régénérer avec `python3 supports/generer.py`. **0 o** pour le texte (même nombre de caractères).
2. `agent/README.md:11` : « Les références de la skill (exemples et projection machine, recettes) sont dans … ». **−9 o**.
3. `scripts/validate_structure.py:156` : `gouvernance/statuts` → `ACTION/STATUS`. **−6 o**.
4. `guides/3-maitriser.md:173` : pointer vers `agent/regles-conservees.md`. **+19 o**. Facultatif : `maintenance/versions.md:34`, limiter la description de `gouvernance/` à « schémas `RUN_CARD` et contrats de production, exemples, fixtures et validateurs ». **−55 o**.
5. `REPRISE-V18.md` : ajouter en tête de « État actuel » une ligne vers l’état final (`:150-154`) et retirer la consigne périmée de `:87`. Hors paquet : **0 o**.

Estimation sans régénération : **+4 o** sur les trois textes du paquet et le code, ou **−51 o** avec `versions.md`. Laissé de côté pour cette correction minimale : l’ambiguïté de `SKILL.md:64`, déjà couverte par `:60`.

**Avant une livraison GitHub**, séparément : récupérer la source canonique GitHub à jour (README balisé et six outils de la V1.8), ou reconstituer ces fichiers hors du paquet agent. Si l’on garde l’ancien build, lui faire ignorer les chemins à paramètre `<…>` créés pendant un run : 0 o dans le paquet Local. Installer aussi la commande `zip` sur la machine de build.
