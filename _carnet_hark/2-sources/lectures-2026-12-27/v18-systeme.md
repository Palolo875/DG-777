# DG V1.8 — lecture critique de la moitié « système »

Périmètre : `gouvernance/`, `guides/`, `maintenance/`, `supports/`, `CHANGELOG.md`, `RELEASE_NOTES.md`, `scripts/` (+ `gouvernance/outils/`).
Source : `/workspace/projects/66e4f73b-a799-44aa-b6ed-04dbd74762af/work/v18/` (rien n'a été modifié).
Lecture : texte de `gouvernance/*.md` lu en entier ; `guides/1-utiliser`, `2-comprendre` et `3-maitriser` lus en entier ; `glossaire` lu (tables) ; `reference.md` lu pour les outils (généré, pas lu pour les routes) ; `maintenance/` lu en entier (les lignes longues de la table « Retirer une section » sont tronquées à 700 car.) ; `supports/*.md` lus, HTML/SVG non ouverts. Pour les scripts : docstrings, liste des fonctions, `main`/fonctions clés (`check_render.interpret`, `parcours.verifier`, `signaux`, `critique`, `mesures_contre_refs`, `regard` en tête). Schémas JSON : un exemple lu, les fixtures listées seulement.
**`scripts/principes.py` n'est pas dans ce paquet** : le README le marque « distribution GitHub seulement » (il régénère les six planches de `design/principes/`, Playwright + Pillow). Je n'ai pas pu le lire.
Essai fait : `validate_all.py --rapide` lancé sur une **copie dans /tmp** (supprimée ensuite) : échec, voir contradiction 8.

---

## 0. Verdict en cinq lignes

1. La valeur de cette moitié est **dans ~5 500 lignes de Python qui regardent le rendu**, pas dans les ~110 k de prose de gouvernance.
2. Le meilleur mécanisme, déjà construit, colle mot pour mot à ta boucle 1 : `parcours.py verifier` mesure → chaque **signal** pointe un **geste** lu dans `SAVOIR/STATE`. C'est déjà « le contrôle pointe le défaut, le savoir est servi au symptôme ».
3. La gouvernance (états, issues, verdicts, RUN_CARD, réserves à 7 attributs, cycle de vie) est un **processus d'équipe humaine**. Un agent qui travaille seul n'en tire rien, et la trace légère par défaut ne produit même pas la RUN_CARD.
4. ~40 % du Python (≈7 500 lignes) **protège la cohérence du corpus lui-même**. C'est l'infrastructure qui a rendu le gonflement possible sans casse, pas une aide au rendu.
5. Le système s'accuse lui-même honnêtement : « Efficacité : NOT-VERIFIED ». Il en livre le coût : 116 à 208 tours, 22 à 46 M de jetons en cache, 14 à 27 min par run DIRECTION. Sept versions en deux jours (V1.2→V1.8), toutes « aucune mesure ». **Sa propre règle de promotion (PILOT, run réel, baseline) n'a jamais été appliquée à lui-même.**

---

## 1. Carte

### gouvernance/ (305 k, dont ~110 k de prose, 95 k de validateurs, le reste en schémas/fixtures)

| Fichier | Ce qu'il fait réellement |
|---|---|
| `README.md` | Table « situation → gouvernance utile ». Affirme : « pas un formulaire à remplir systématiquement ». |
| `principes.md` | `ACTION/AUTHORITY` : une capacité n'est pas une autorisation ; `APPROVED` ≠ accepté. `SERVICE-BOUNDARY` : une proposition de cadrage n'est jamais annoncée comme construite ou vérifiée. Court et juste. |
| `statuts.md` | Le vocabulaire fermé : 7 états (`INTAKE`→`CLOSED`), 6 issues, 6 verdicts globaux, 5 statuts par axe V/U/A/T, 4 statuts de direction, 5 valeurs de `DECISION-CHANGE`. Plus des règles de compatibilité entre eux. |
| `travail.md` | Préconditions, `DECISION-INTENT` / `DECISION-CHANGE`, RUN_CARD (13 champs + table de projection de ~25 lignes), profil de capacités (`available` / `unavailable` / `not_required` + `basis` typée), **mode agent seul et preuve dégradée** (table utile), frontière de validation (`HON-04`, `VAL-01`). |
| `pipeline.md` | Pipeline DIRECTION en 8 étapes : positions, émotion → levier, alternative située, spec visuelle et ancres `GENERATED/OBSERVED/PROVIDED`, sourcing (`VERIFIED-THIS-RUN`…), choisir contre la facilité, checkpoint, vérifier le rendu. Plus la passe créative et le polish. |
| `verification.md` | Contrats de preuve (carte de hiérarchie, partition typographique, fiche d'asset, motion…), Gate B (B1 comparaison, **B1b paire avant/après sur une seule variable**, B2 familles, **B3 regard externe avec relation et exposition déclarées**, B4-B6), `FAIL-ASSUMED`, péremption. |
| `cloture.md` | Paquet de clôture par mode, fraîcheur de la preuve (verdict lié à une version), réserves à 7 attributs, droits, arrêt du polish (`STOP — raison`), test de sortie en 10 questions, **mesure expérimentale de la méthode**, lecture instrumentée (`STARTUP-NOMINAL`/`ACTUAL-READ`…). |
| `structure.md` | Contrat de route en 17 champs, calibration locale, `BIBLIOTHEQUE/GATE` : tests structurels (non-généricité « 50 produits », silhouette floutée, grille, états, mobile…). |
| `integrite.md` | Modes d'échec (« fiche textuelle présentée comme ancre », « référence citée mais non observée »…), **test de non-récitation**, **anti-slop procédural**, faux asset (`VER-FAUX-ASSET`), délégation ≠ validation. La meilleure page du module. |
| `schemas/` | `run_card.schema.json` (319 lignes), `production_contracts` (creative_direction_set, UI_UX_reality_pack, **EVALUATION_CASE**), `domain_frame`, `research_brief`, des exemples et une trentaine de fixtures valides/invalides. |
| `outils/validate_run_card.py` (1 099 l.) | Valide la forme et les invariants d'une RUN_CARD (pas d'`ACCEPTED` sans observation, droits `unknown` → pas d'`ACCEPTED`, B1b exigé en DIRECTION…) ; profil strict : pas de placeholders, locators locaux existants. **Ne prouve que la forme** (il le dit). |
| `outils/validate_contracts.py` (511 l.) | Même chose pour les contrats ; refuse un gain affirmé sans référence dans `EVALUATION_CASE`. |

### guides/ (102 k)

| Fichier | Ce qu'il fait |
|---|---|
| `README.md` | Les trois niveaux. |
| `1-utiliser.md` | Pour la personne : quoi demander, fournir, recevoir ; « sans navigateur » (déclarer non vérifié). **Bon, court, à garder tel quel comme contrat d'interface.** |
| `2-comprendre.md` | Comment l'agent raisonne (5 étapes : classer → charger → MODAL/PARTI → construire → défaut dominant), carte des sujets (~45 lignes de liens), combinaisons par résultat, angles, « quand s'arrêter de lire ». Surtout des tables de routage. |
| `3-maitriser.md` | Piloter un run : ligne `RUN — MODE — DECISION — RISK — NEXT-PROOF — STOP`, one-shot, confier à un agent (OBJECTIVE/SCOPE/AUTONOMY…), exemple de trace légère, fermer honnêtement. **Il annonce encore « V1.2.0 ».** |
| `glossaire.md` | Environ 90 termes. Utile pour lire le reste, mais c'est aussi l'inventaire de la dette de vocabulaire. |
| `reference.md` | Généré (`reference.py`) : aide de chaque outil et liste des routes. |

### maintenance/ (64 k)

| Fichier | Ce qu'il fait |
|---|---|
| `README.md` | Distributions GitHub/Local, verrous de build, validation (dépendances, commandes), résolution des routes, recette en 7 étapes pour ajouter une règle (titre à code, manifeste, noyau, plancher, guides, référence, test de mutation). |
| `versions.md` | Fiche de version : périmètre (Web éprouvé), cap, capacités, **« Efficacité : NOT-VERIFIED »**, **coût mesuré d'un run DIRECTION**. La page la plus honnête du paquet. |
| `evolution.md` | Recette documentaire, promotion/dépréciation, **contrat de gain réel** (TASK/BASELINE/MEASURE/CONTEXT/LIMIT), cycle `SEED/PILOT/ADOPTED/DEPRECATED/ABANDONED`. Surtout la table **« Retirer une section du socle »** : chaque ajout récent, ce qu'il apporte, sa limite et comment le retirer. **C'est un menu de soustraction tout prêt.** |

### supports/ (68 k de sources, ~775 k avec les sorties)

Quatre cartes (`systeme`, `parcours`, `boucle`, `lecture`), chacune en JSON source, MD, HTML interactif et SVG clair/sombre. Plus un générateur (`generer.py`), un sous-ensemble Manrope embarqué (`preparer_police.py`, woff2 de 11 k) et `validate_supports.py`, qui vérifie la fraîcheur, les empreintes et les débordements de texte. **Aucune valeur en run.** Et le contenu est périmé (`lecture.md` dit « noyau 31 500 octets », le budget est de 33 000 depuis la V1.2) : le contrôle de fraîcheur vérifie le gabarit, pas le contenu.

### CHANGELOG.md / RELEASE_NOTES.md

- `RELEASE_NOTES` : V1.8.0, R2026-11-25k. Statut « expérimentation maintenue », efficacité `NOT-VERIFIED`, une commande de contrôle.
- `CHANGELOG` : V1.1 (22 nov.) → V1.8 (26 nov.). **Une seule mesure de qualité dans tout l'historique : V1.1.1, deux paires jugées à l'aveugle, une gagnée, une perdue** (« rien n'est conclu »). Ensuite, chaque version dit « aucune mesure sur des rendus ne l'accompagne encore ». Les ajouts de V1.2 à V1.8 sont surtout des recettes de code (grilles, détails de composants, mouvement, données, verre) et des étapes de divergence (pistes, tirage, modale défendue, armes égales).

### scripts/ (18 215 lignes de Python au total, gouvernance/outils et supports compris)

Répartition (estimation par fichier) :
- **Regarder le rendu** : `check_render` 1 399 + `parcours` 3 038 + `regard` 909 + `planche` 159 ≈ **5 500 l.**, plus 2 470 l. de tests.
- **Garder le corpus** : `validate_structure` 1 483, `validate_reading_map` 764, `validate_design_governance` 598, `validate_all` 402, `build_core` 280, `reference` 121, `validate_supports` 80, validateurs RUN_CARD/contrats 1 610, `test_audit_regressions` 1 549, `test_core_budget` 171, générateur des supports ~400 ≈ **7 500 l.**
- **Servir la lecture** : `read_route` 1 279 + tests 910.
- **Observer l'agent** : `journal_mobilisation` 372 + tests 217.

| Script | Ce qu'il fait réellement |
|---|---|
| `check_render.py` | **La recette** (Playwright). Aux largeurs données, elle relève : débordement horizontal et défilement interne, erreurs JS, chevauchement/troncature de texte, `--assert` (une expression JS vraie à l'état observé), `--in-frame` (objet dans son cadre), contraste sur fond uni et **sur fond image/dégradé mesuré sur capture**, noms accessibles (candidats DOM), cibles WCAG 2.5.8, alt/lang/titre, images cassées, parcours clavier et focus, contraste du focus, CLS local, mouvement réduit, objet de preuve au premier écran. Statuts `PASS / PASS-WITH-RESERVATION / RETURN / NOT-VERIFIED`, codes de sortie 0/1/**2 = non exécutable** (jamais de faux PASS). `--baseline` distingue les défauts introduits, préexistants et disparus. `--json` garde la provenance (sha de l'artefact, méthode, horodatage). `--click` et `--wait-after-ms` permettent de mesurer après une action. |
| `parcours.py` | Monolithe de 15 sous-commandes. **`verifier`** enchaîne recette (1440/768/390), regard, captures, **finition**, mouvement, accès clavier, poids, silhouette répétée et références éventuelles. Il écrit une fiche `parcours.md` et n'affiche que **ce qui a changé depuis l'appel précédent** ; dès le 3e appel, il signale le compte. **`finition`** produit des signaux à seuils `[À ADAPTER]` : rayons ≥3, ombres ≥3, familles ≥4, tailles ≥6, couleurs de texte ≥5, teintes vives ≥3, veuves, chiffres sans figures tabulaires, texte <12 px, typographie fine française, « habillage de gabarit » (points médians, sur-titres espacés, 01/02/03, flèches, mono décoratif, mot coloré dans le titre, blocs inclinés), texte collé au bord, non-textuel <3:1. **Chaque signal porte une question et un geste lu en direct dans `SAVOIR/STATE`.** **`critique`** prépare un regard séparé : images seules (sans texte d'abord, puis réduite, écrans, mouvement) et une consigne pour un agent neuf (idée lue en une seconde, niveau, point le plus faible, trois changements vérifiables, ce qu'il ne faut pas toucher). `references` capture des sites et des collections ouvertes avec leur provenance ; `--refs` mesure la page contre la médiane des références (hauteur, part de média, sections, échelle, tailles, couleurs, mots au premier écran) et signale un écart ≥2×. Le reste : `captures --version`, `mouvement`, `typo --corriger`, `polices`, `icones`, `identite`, `tirage`, `chantier`, `leviers`, `recette`, `trace` (contrôle par regex des six lignes de la trace légère). |
| `regard.py` | Quatre instruments. (1) Attention : approximation classique déclarée faible, ONNX optionnel non livré. (2) **Contraste de chaque texte sur son fond réel** (texte rendu transparent, pixels les plus défavorables). (3) Page réduite et page sans texte. (4) **Marqueurs de vague** : il lit la liste datée de `SAVOIR/TOOLS/CONVERGENCE` et relève Inter, halo, hero + cartes, fond crème, serif d'affichage, mono…, avec une échéance. `--antecedent` compare à un rendu précédent : paire typo, teinte, registre. |
| `planche.py` | Premiers écrans côte à côte (modale + esquisses), bureau et/ou mobile ; il signale une esquisse nettement plus plate. Sert la divergence sur image. |
| `read_route.py` | Sert une section par son code, sans registre (titre qui commence par le code). Il fournit aussi `--tronc MODE` (budget 40 000 car.), `--etape`, `--connexions`, et **`--trouver`, une recherche par phrase de symptôme** (« le titre écrase la photo » → `SAVOIR/STATE`, `CFT-03`…) avec alias et groupes de symptômes. Sur un essai, il remonte 33 routes et 355 lignes : c'est bruyant. |
| `journal_mobilisation.py` | Avec `DG_JOURNAL`, journalise ce que les outils ont servi et où la sortie est allée (écran, fichier, `/dev/null`, filtre `| head`). Il signale un run DIRECTION sans planche. « Une route servie n'est pas une route lue. » |
| `build_core.py` | Compile les blocs `noyau:` dans `SKILL.md` sous le budget de 33 000 octets. `SKILL.md` en fait aujourd'hui **32 923** : il reste 77 octets. |
| `reference.py` | Génère `guides/reference.md` ; `--verifier`. |
| `validate_all.py` | Orchestre tout (`--rapide`, `--skip-browser`, `--require-browser`, `--lecture-seule`). |
| `validate_design_governance.py` | Inventaire, liens, vocabulaire, conventions. |
| `validate_structure.py` | Gardes « une chose, un lieu » : concepts balisés uniques, atteignabilité en un saut, vocabulaire retiré, **ATT-01 (toute ligne d'un fichier de règles doit être servie par une route ou par le noyau)**, planchers des obligations `[REQUIS]`. |
| `validate_reading_map.py` | Cartes de lecture, codes cités, liste close des « conditions de façade » avec mutation rouge. |
| `validate_supports.py` | Fraîcheur des cartes. |
| `test_*.py` | Tests des outils sur des pages pièges. Sans navigateur, ils sont déclarés `NOT-VERIFIED`, jamais réussis. `test_audit_regressions` : régressions de navigation et de façades. |
| `package_manifest.json` | Les fichiers de chaque distribution ; c'est aussi la source du numéro de version. |

---

## 2. Boucle 1 (justesse) : les outils à garder

Rappel de ta cible : le modèle construit, les contrôles pointent les défauts, le savoir est servi au symptôme, ≤2× le coût. Le budget mesuré de V1.8 (116–208 tours) est **incompatible** avec tout ce qui relève de la divergence. Je garde seulement ce qui est déterministe, bon marché et qui produit une phrase actionnable.

**À garder, dans cet ordre :**

1. **`check_render.py`, c'est la porte.** C'est l'outil le plus mûr : statuts fermés, code 2 honnête, `--baseline` (seuls les défauts *introduits* bloquent une itération), `--assert` et `--in-frame` pour les états calculés, provenance hashée. Il fait déjà ce que « modèle + porte » demande. Une seule chose à changer : sa sortie doit être une liste courte « défaut → où → geste », pas une table de statuts.
2. **Le mécanisme signal → geste de `parcours.py finition`.** C'est l'implémentation existante de « savoir servi au symptôme » : la mesure déclenche, la question cadre, le geste vient de la table `SAVOIR/STATE` (un symptôme, un geste). À sortir du monolithe de 3 000 lignes. Je garderais rayons, ombres, familles, tailles, couleurs de texte, teintes, chiffres tabulaires, texte <12 px, texte collé au bord, non-textuel <3:1 et typographie fine. Les seuils sont `[À ADAPTER]` et non calibrés : à étalonner sur tes bancs, sinon ce sont des opinions déguisées en mesures.
3. **Le contraste sur fond réel de `regard.py`.** La seule mesure que le modèle ne peut pas faire de tête (texte sur photo ou dégradé). À fusionner dans la porte. **Jeter la carte d'attention classique**, que l'outil lui-même déclare faible.
4. **La discipline de coût de `verifier`** : n'afficher que le delta d'un appel à l'autre, compter les appels, une seule image par version (`captures --version`). C'est directement au service du ≤2×.
5. **`typo --corriger`** : un correctif déterministe, à zéro jeton de jugement. À garder comme post-traitement automatique, pas comme signal.
6. **L'« habillage de gabarit »** (sur-titres espacés, 01/02/03, flèches, mono décoratif, mot coloré) : c'est un détecteur de tics de page générée. Il est à la frontière avec le goût mais reste bon marché. Je le garderais en *signal* dans la boucle 1, sans pouvoir bloquant.
7. **`read_route --trouver`, l'idée et non l'outil.** La recherche par phrase de symptôme est la bonne interface. Mais le résolveur de 1 279 lignes est indexé sur la structure du corpus V1.8 et renvoie 33 routes pour une phrase. Pour la boucle 1, une **table fermée symptôme → geste (≈30 lignes)**, servie par le contrôle qui a déclenché, suffit et coûte moins.

**À sortir de la boucle 1 :** `planche`, `tirage`, `chantier`, `leviers`, `identite`, la planche `mouvement` (garder seulement « texte sous seuil pendant l'entrée » et le mouvement réduit de la recette), `trace`, `journal_mobilisation` (utile au banc, pas au run), `polices` et `icones` (des utilitaires de matériaux, hors porte).

---

## 3. Ce qui pourrait servir la boucle 2 (goût)

Ce sont les pièces les plus intéressantes. Aucune n'est calibrée sur un goût précis : elles sont toutes génériques (« directeur artistique senior »).

- **`parcours.py critique` : la graine de l'évaluateur séparé.** Bonnes décisions déjà prises : images seules, aucune lecture de la direction ni de la trace, ordre imposé (sans texte → réduite → écrans), un seul point faible, trois changements vérifiables sur capture, « ce qu'il ne faut pas toucher ». Ce qui manque : la calibration. La consigne doit être remplacée par ton contrat de style, avec des exemples tirés de tes corrections.
- **`mesures_contre_refs` : un contrat de style mesurable, déjà codé.** Tu choisis des références, et la page est mesurée contre leur médiane (hauteur, part de média, sections, échelle, tailles, couleurs de texte, mots au premier écran). Un écart ≥2× est signalé. C'est exactement la partie « contrat écrit avant » qui se vérifie mécaniquement. À brancher sur *tes* références.
- **`references`** : capture avec provenance (source, auteur, licence, date) et une ligne « Change : … ; ne se transfère pas : … » à remplir. Bon format pour constituer le corpus de référence du contrat.
- **`regard --antecedent` et les marqueurs de vague** : un profil visuel (paire typo, teinte dominante, registre) et une liste datée des tics de la génération IA. C'est un détecteur anti-modal pour la clause « ce que je ne veux pas » du contrat. Attention : la liste vieillit (d'où l'échéance) et c'est un avis daté, pas une mesure.
- **Le format B1b (`verification.md`) : une paire avant/après, une seule variable éditée, la décision et son issue (`confirmed/modified/abandoned`).** C'est **le bon format pour enregistrer tes corrections comme données de préférence** : chacune de tes retouches devient une paire étiquetée. C'est la matière première de la calibration.
- **Les champs B3 : `REVIEWER-RELATION` (SAME-AUTHOR / INVOLVED / UNINVOLVED / EXTERNAL), `REVIEW-EXPOSURE` (BLIND / CODE-EXPOSED / PROMPT-EXPOSED…), `MAPPING-TIMING`.** Pour un évaluateur payant, c'est la bonne façon d'étiqueter honnêtement ce qu'il a vu. Un évaluateur qui a lu le prompt de construction n'est pas aveugle.
- **Le contrat `EVALUATION_CASE`** (avec ou sans le système, campagne, cas apparié, indépendance de l'évaluateur ; un gain refusé s'il ne cite pas sa référence) : le schéma minimal de tes bancs, déjà validé par du code.
- **`planche` et la divergence (5 directions, 3 esquisses, modale en référence)** : si elle sert quelque part, c'est ici, comme **option payante** de la boucle 2, jamais par défaut. C'est probablement le premier poste de coût des 116–208 tours.
- **La ligne « choisi par : auteur / personne / personne »** de la trace légère : elle sépare ce que tu as tranché de ce que l'agent a tranché. Indispensable pour qu'un évaluateur calibré n'apprenne que de tes décisions.

---

## 4. La gouvernance qui n'aide pas un agent en run, et pourquoi

| Élément | Pourquoi c'est un poids mort en run |
|---|---|
| Machine d'états et vocabulaire fermé (`statuts.md`) : ~33 valeurs sur 6 registres | Elle décrit un workflow multi-acteurs (intake, spec, revue, clôture, escalade). Un agent seul ne fait que construire → regarder → corriger. Les distinctions `CLOSED` ≠ réussi, `HELD` ≠ `ACCEPTED`, `NOT-VERIFIED` ≠ `NOT-OBSERVED` ≠ `N/A-JUSTIFIED` coûtent de l'attention et ne changent pas un pixel. Une seule distinction mérite d'être gardée (voir §5). |
| RUN_CARD + schéma + validateur (1 099 l.) + ~30 fixtures | Selon ses propres termes, elle n'atteste que la forme. En trace légère, le défaut, **elle n'est même pas produite**. C'est de l'outillage d'audit pour une équipe qui n'existe pas. |
| `production_contracts`, `domain_frame`, `research_brief` | Des formulaires. Seul `EVALUATION_CASE` sert, et il sert au banc, pas au run. |
| Réserves à 7 attributs (OWNER, SCOPE, DATE, IMPACT, NEXT-PROOF, REVIEW-DATE, EXIT-CONDITION), `FAIL-ASSUMED`, péremption, `disposition` | Ce sont des procédures de mise en production pour une organisation. Un agent n'a ni owner ni date de revue : il remplira ces champs de façon fictive, ce qui est exactement le « slop procédural » que `integrite.md` dénonce. |
| Contrat de route en 17 champs (`structure.md`), cycle `SEED/PILOT/ADOPTED…` | C'est de la maintenance du corpus. Zéro route PILOT, tout est SEED : le cycle n'a jamais tourné. |
| Test de sortie en 10 questions | Les questions 1 à 7 sont du contrôle de forme. Les questions 8 à 10 sont bonnes (voir §5). |
| Lecture instrumentée (`STARTUP-NOMINAL/CONDITIONAL/AUDIT/ACTUAL-READ`) | C'est de la méthodologie de banc, pas un geste de run. |
| Gardes de structure (ATT-01, concepts balisés, façades, carte de lecture, planchers) | Elles garantissent que chaque ligne ajoutée reste reliée et atteignable. Effet pervers : **elles abaissent le coût marginal d'ajouter des règles**. Le corpus a pu grossir de 7 versions en 2 jours sans casser, et sans être mesuré. |
| `supports/` entier | Une documentation pour humains, en triple format, avec une police embarquée. Elle est déjà périmée. |
| `guides/2-comprendre` et `3-maitriser` | Des tables de routage pour humains, redondantes avec `chemins.md` et le noyau. `1-utiliser` vaut la peine. |

Le fond du problème : **gouvernance/ part du principe que la qualité vient d'une trace exacte de ce qui a été vérifié.** Tes bancs disent le contraire : le modèle seul fait aussi bien que les règles. Ce qui tient le coût, c'est le contrôle exécuté, pas la trace du contrôle.

---

## 5. Idées de gouvernance utiles malgré tout (à réduire à une ligne chacune)

- **Statut honnête.** Non vérifié n'est jamais réussi. Une capacité absente se déclare et ne baisse jamais le niveau en silence (`HON-05/06`). C'est déjà dans les outils (code de sortie 2, `NOT-VERIFIED` sans navigateur). **À garder dans le code, pas dans la prose.**
- **Frontière de validation (`HON-04`)** : un validateur prouve la forme, pas la qualité. Ça vaut aussi pour ton évaluateur de goût : un score ≠ ton jugement.
- **Fraîcheur de la preuve** : un verdict est lié à une version de l'artefact ; après une modification, il redevient non vérifié. `check_render --json` stocke déjà le sha. Il suffit de refuser un résultat dont le sha ne correspond plus.
- **Règle de phase** : une ligne de preuve n'est jamais préremplie avec l'attendu. Elle s'écrit après observation.
- **Test de non-récitation / anti-slop procédural** : « qu'est-ce qui change si cette ligne est vraie, fausse ou absente ? ». C'est **le meilleur critère pour réécrire DG lui-même** : toute règle qui ne change ni le rendu ni un contrôle s'en va.
- **Faux asset et vérité de scène** : ne jamais faire passer un CSS, un SVG ou une image générée pour une photo ou un logo authentique ; tout exemple non observé est marqué comme illustratif. C'est une règle d'intégrité vis-à-vis du public, et une ligne suffit.
- **Auto-comparaison ≠ regard indépendant (B3)** : c'est l'argument central en faveur de ta boucle 2. Le système l'a écrit, mais il a construit tout le reste sur l'auto-évaluation.
- **La première proposition vaut checkpoint** ; demander avant toute action irréversible ou coûteuse.
- **Mesure expérimentale de la méthode** (`cloture.md`) : temps jusqu'au premier rendu jugeable, part des premiers rendus qui demandent une correction structurelle, **part des corrections qui changent réellement l'artefact**, preuves encore non vérifiées à la clôture. Ce sont les bonnes métriques pour tes bancs.
- **Contrat de gain réel** (baseline obligatoire), plus la table « Retirer une section du socle », à utiliser comme menu d'ablation : chaque ligne est un candidat d'A/B tout prêt.
- **Test de non-généricité** (`structure.md`) : « sans image, données et nom, cette structure pourrait-elle appartenir à 50 produits ? ». C'est une bonne question pour l'évaluateur de goût.

---

## 6. Contradictions

1. **« Aucun quota » contre des quotas.** `ACTION/MAINTENANCE` interdit « tout quota de variantes, comparaisons, itérations ». Pourtant `versions.md` impose « cinq directions et leur probabilité, trois esquisses », et la V1.2 dit « l'atelier fait **toujours** deux variantes ».
2. **« Aucune note ni score » contre B2** : « une note sur cinq peut localiser un risque ».
3. **« Un ajout se compense, il ne s'empile pas »** (carte `lecture`) contre la V1.2 : « le noyau peut atteindre 33 000 octets (31 500 auparavant) pour accueillir ces règles ». Le noyau était passé de 45 876 à 31 057 octets en V1.1 ; il est remonté à 32 923, soit 77 octets de marge. La carte affiche toujours 31 500.
4. **La gouvernance ne s'applique pas à elle-même.** Le cycle de vie exige qu'une nouvelle route entre en `PILOT` (cinq au plus), soit « exercée sur un run réel avant de quitter PILOT » et ne devienne durable qu'avec un « gain observé ou mesuré avec baseline ». Or V1.2→V1.8 (sept versions entre le 25 et le 26 novembre) ont tout versé directement au socle `SEED`, « sans gain mesuré », et « aucune section n'est à l'essai ».
5. **Honnêteté sur l'efficacité, silence sur la décision.** Le coût est mesuré (116–208 tours, 22–46 M jetons, 14–27 min), l'efficacité est déclarée `NOT-VERIFIED`, et la seule mesure de qualité donne 1 paire gagnée sur 2. Pourtant les versions s'enchaînent en *ajoutant*. Le contrat de gain réel dit qu'on ne déclare pas de gain sans baseline. Il ne dit pas qu'on s'arrête d'ajouter sans baseline, et c'est le trou.
6. **L'anti-slop procédural contre `parcours.py trace`.** `integrite.md` : « une trace qui respecte la forme sans décision est du slop ». L'outil `trace` vérifie la présence de six lignes nommées, dans l'ordre, une regex « choisi par : » et une longueur ≤600 caractères : un contrôle de forme, exactement ce que le texte dit ne rien prouver.
7. **Versions incohérentes.** `guides/3-maitriser.md` : « Design Governance V1.2.0 est une expérimentation maintenue ». `supports/lecture.md` est en V1.8 mais garde le budget de la V1.1. `validate_supports` est vert parce qu'il vérifie le gabarit, pas le contenu.
8. **« Les contrôles documentaires utilisent la bibliothèque standard »** (maintenance/README) contre l'observation : sur une copie, `validate_all.py --rapide` échoue dans `validate_structure` (garde DOC-03), parce que `reference.py` appelle `regard.py --help`, qui importe NumPy au chargement.
9. **« Un seul agent suffit ; aucune consigne ne suppose un second agent »** contre B3 et `integrite.md` : sans regard séparé, un V positif ne peut jamais être qualifié d'indépendant. Le système reconnaît que l'auto-évaluation ne suffit pas pour le goût, mais il en fait le chemin par défaut.
10. **« Créer et prouver restent deux responsabilités »** (DIRECTION / ACTION) : c'est le même agent, dans le même contexte, qui fait les deux. La séparation est documentaire.
11. **« Pas de synonymes concurrents »** (`ACTION/STATUS`) contre `PASS-WITH-RESERVATION` / `ACCEPTED-WITH-RESERVATION` / `HELD-WITH-ACCEPTED-DIFFERENCE` / `REMAINING-RISK` / `ACCEPTED-DIFFERENCE`, cinq façons de dire « c'est passé avec un écart connu ».
12. **« Pas un formulaire à remplir systématiquement »** (gouvernance/README) contre une table de projection RUN_CARD d'environ 25 lignes, des réserves à 7 champs, B3 à 8 champs et un contrat de route à 17 champs.

---

## 7. Ce que je proposerais d'en tirer pour l'architecture

- **Boucle 1 = une porte unique** : `check_render` + contraste sur fond réel + signaux de finition. Elle produit des lignes « défaut → où → geste », et le geste vient d'une table symptôme → geste fermée. Delta seulement entre deux appels. Aucune prose de gouvernance chargée. Une seule règle d'honnêteté : non vérifié ≠ réussi.
- **Boucle 2 = `critique` recalibré.** La consigne devient ton contrat de style. Les références et leurs mesures (`mesures_contre_refs`) servent de clauses vérifiables. Tes corrections sont enregistrées au format B1b (paire, variable, issue) et servent d'exemples. L'exposition de l'évaluateur est étiquetée (B3).
- **Bancs** : `EVALUATION_CASE` + les métriques de `cloture.md` + la table « Retirer une section » comme plan d'ablation.
- **À ne pas reporter** : les états et verdicts, la RUN_CARD, les réserves, le cycle de vie, les gardes de structure du corpus, les supports. Si DG v-next a besoin de gardes, une seule suffit : un budget dur, qui ne se relève pas.
