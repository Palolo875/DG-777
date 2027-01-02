# Lot 6 — sortir des fichiers du paquet agent, après avoir sauvé les pépites : liste ordonnée des décisions

Proposition seulement. Base : `travail-v18` à `c43ff30` (D162 publiée, prochaine décision D163). Aucun fichier du dépôt modifié, rien de commité, rien de poussé, aucun test lancé (les tests longs de fin de lot tournaient dans `/workspace/DG-777`). Les chemins du paquet partent de `_travail_v18/base-v18/`.
Principes appliqués : améliorer V1.8, jamais la reconstruire ; aucun fichier retiré n’est supprimé, il reste conservé hors du paquet agent ; chaque sortie garde tous les validateurs et tests verts et ne perd aucune règle utile à l’agent ; Kola est un exemple parmi d’autres, pas la définition de DG.
Les numéros D163 et suivants sont proposés ; ils ne sont pas encore au journal.

## En clair

- **Étape 1, D163 :** sauver les deux pépites de `gouvernance/verification.md` qui ne sont nulle part ailleurs (:62 reflow et zoom, :72 recadrage bureau et mobile). Les autres pépites relevées sont déjà sauvées, ou voyagent avec le déplacement des routes de la trace complète (D164).
- **D144 se fait en quatre petites décisions vérifiables :** déplacer les routes de la trace complète (D164), sortir les quatre renvois et deux références (D165), sortir les cinq fichiers de trace complète avec leurs liens (D166), puis traiter le journal de mobilisation et son test (D167).
- **Les cinq « dépendants » nommés par D144 ne sortent pas tous.** `validate_reading_map.py`, `validate_run_card.py`, `validate_contracts.py` et `validate_all.py` contrôlent ou lancent des contrôles du reste du paquet ; `test_audit_regressions.py` importe les deux premiers. Les sortir casserait la vérification. Seul `test_journal_mobilisation.py` peut suivre le journal.
- **Les planches (D143) restent** jusqu’à la mesure de la phase 8 ; **les guides et sommaires (D160) restent** aussi : deux guides servent d’outil à l’agent, et les sortir demanderait de réécrire des validateurs pour un gain de lecture nul.
- **Le « 123 fichiers » de l’inventaire n’est pas une liste de sorties décidées.** Il comprend les tests, les validateurs, les supports, les licences et la maintenance. Le reste de ces 123 est gardé, au journal.

## Périmètre relevé

- `_travail_v18/REPRISE-V18.md:50-55` : lot 6 = « sortir 123 fichiers du paquet agent, après avoir sauvé les pépites » ; D144 (les 12 fichiers de gouvernance et leurs dépendants, routes de la trace complète à déplacer avant) ; D143 (planches, mesure en phase 8) ; D160 (étudier la sortie des guides et sommaires humains, reprendre `SKILL.md:201`).
- `_travail_v18/tri/inventaire.md:140` et `:179` : pépites à sauver. `/workspace/dg-propositions/audit-pistes.md:66-67` : pépites de `verification.md` encore à sauver ; pipeline déjà dans `agent/regles-conservees.md`.
- Le paquet compte aujourd’hui **164 fichiers suivis, 3 271 027 o** ; le manifeste liste 164 entrées `local` et 170 `github` (les 6 de plus sont absents de cette copie : `.github/workflows/validate.yml`, `.gitignore`, `scripts/build_distributions.sh`, `scripts/preparer_livraison.py`, `scripts/principes.py`, `scripts/test_preparer_livraison.py`).
- **CI :** `.github/workflows/validate.yml` n’existe dans aucune branche du dépôt ; une copie est dans `_travail_v18/tri/github/.github/workflows/validate.yml`, et elle lance `python3 scripts/validate_all.py --require-browser`. `scripts/test_audit_regressions.py:226` ne le cite que comme nom de la distribution GitHub. Garder `validate_all.py` garde donc la CI.
- **Où conserver les fichiers sortis :** `_travail_v18/hors-agent/`, en gardant les chemins relatifs (dossier proposé par D144, `/workspace/dg-propositions/D144.md`, §5 ; il n’existe pas encore). Copier chaque fichier **avant** de le réduire ou de le sortir, pour que l’archive garde le texte entier. Le carnet `_carnet_hark/` garde déjà les copies d’origine de V1.8 dans `_travail_v18/tri/local/` et `tri/github/`.

## Décisions, dans l’ordre

| # | Décision | Effet sur le paquet | Fichiers du paquet | Manifeste local / github |
|---|---|---|---|---|
| 1 | **D163** — sauver les pépites de `verification.md:62` et `:72` | environ +310 o de texte, à la demande ; 0 o sur SKILL.md et les lectures plafonnées | 164 → 164 | 164 / 170 |
| 2 | **D164** — déplacer les routes de la trace complète dans `agent/regles-conservees.md` | environ −1 000 o net (renvois) ; +59 775 o dans `regles-conservees.md` ; lectures plafonnées identiques si les textes sont identiques | 164 → 164 | 164 / 170 |
| 3 | **D165** — sortir `integrite.md`, `pipeline.md`, `principes.md`, `structure.md`, `canonical_minimum.md`, `flow.md` | −4 821 o de fichiers, plus les lignes de liens et de manifeste | 164 → 158 | 164 → 158 / 170 → 164 |
| 4 | **D166** — sortir `cloture.md`, `travail.md`, `verification.md`, `statuts.md`, `machine_projection.md` | −9 535 o de renvois restants, plus liens, supports régénérés et manifeste | 158 → 153 | 158 → 153 / 164 → 159 |
| 5 | **D167** — journal de mobilisation et son test | recommandé : 0 o, gardés jusqu’après la phase 8 ; variante : −32 153 o | 153 → 153 (ou 151) | inchangé (ou −2 / −2) |
| 6 | **D168** — journal regroupé, 0 o | planches gardées jusqu’à la phase 8 ; guides et sommaires gardés ; reste des 123 gardé ; `validate_all.py` et les validateurs gardés | inchangé | inchangé |

Solde recommandé : **164 → 153 fichiers** (−11), environ −15 000 o de fichiers sortis, plus les pépites. Les validateurs et tests restent tous dans le paquet.

---

## 1. D163 — Sauver les pépites (étape 1)

Proposition complète : `/workspace/dg-propositions/D163.md`.

| Pépite | Où elle est | Déjà sauvée ailleurs ? | Sort |
|---|---|---|---|
| pipeline l. 55, trois statuts de source | ancien `gouvernance/pipeline.md:55` | oui, `agent/regles-conservees.md:66` | rien à faire |
| pipeline l. 61, défendre la solution la plus simple | ancien `pipeline.md:61` | oui, `agent/regles-conservees.md:72` | rien à faire |
| pipeline l. 91, comparer des observations, pas « plus beau » | ancien `pipeline.md:91` | oui, `agent/regles-conservees.md:102` | rien à faire |
| structure, tests de non-généricité et de silhouette | ancien `gouvernance/structure.md:66-67` | oui, `agent/regles-conservees.md:168-169` | rien à faire |
| verification l. 62, reflow, zoom et espacement | `gouvernance/verification.md:62` (208 o) | non : `design/savoir/typographie.md:19` ne parle que de la signature typographique ; `design/savoir/contexte.md:15` donne les seuils d’espacement, pas la règle des rôles critiques | **copier** dans `typographie.md`, après :19 |
| verification l. 72, recadrage bureau et mobile | `gouvernance/verification.md:72` (92 o) | non : `design/savoir/images-et-sources.md:125` dit « le recadrage mobile prévu », sans point focal, zone sûre ni alternative ; `agent/regles-conservees.md:150` cite le point focal sans le mobile | **copier** dans `images-et-sources.md`, après :125 |
| verification B1b, paire avant/après | `gouvernance/verification.md:111-129` (3 789 o) | en partie : `design/produit/finition.md:41` et `:45` portent l’atelier et le scope de B1b, pas la paire ni ses conditions | **sauvé par D164**, qui déplace `ACTION/GATE-B` en entier |
| verification B3, regard externe | `gouvernance/verification.md:144-167` (1 990 o) | en partie : `scripts/parcours.py:3358` rappelle « auto-comparaison, pas un regard externe » ; le témoin SAME-AUTHOR de D86 est un outil de banc hors paquet | **sauvé par D164** |
| EVALUATION_CASE et `maintenance/evolution.md` l. 98 | `verification.md:19` ; `maintenance/evolution.md:98` | `evolution.md:98` est une procédure de maintenance, exigée par SOC-01 (`scripts/validate_design_governance.py:404`, :420) ; `maintenance/` n’est pas proposé à la sortie | rien à faire ; EVALUATION_CASE voyage avec `ACTION/STRUCTURED-PROOF` (D164) |
| research_brief, « décision changée » | `gouvernance/schemas/research_brief.schema.json:20`, :30 | `design/savoir/images-et-sources.md:15` et `agent/regles-conservees.md:131` portent déjà « décision changée » ; les schémas ne sont pas proposés à la sortie | rien à faire |
| `agent/repondre.md:27`, questions de critique | `agent/repondre.md:27` | le fichier reste ; la phrase est aussi compilée dans `SKILL.md:122` | rien à faire |
| `standard.md:25` et `:74` | `design/direction/standard.md:25`, `:74` | `standard.md` est gardé par D143 ; :25 est aussi dans `SKILL.md:28` | rien à faire |

- **Risque :** une copie crée un doublon quand D164 déplace `verification.md` en entier. Accepté : deux phrases courtes, dans des fichiers lus pour la typographie et les images, là où l’agent en a besoin sans ouvrir la trace complète.
- **Liées :** D144, D143, D86, D153.

## 2. D144 — les 12 fichiers de gouvernance

### 2.1 Les fichiers

| Fichier | Octets | Routes ou rôle | État |
|---|---:|---|---|
| `gouvernance/cloture.md` | 11 770 | `ACTION/CLOSE-PACKAGE`, `ACTION/CLOSE-EXIT-CHECK`, `DIRECTION/LECTURE-INSTRUMENTEE` | trace complète |
| `gouvernance/integrite.md` | 350 | renvoi vers `agent/regles-conservees.md` | renvoi seul |
| `gouvernance/pipeline.md` | 278 | renvoi | renvoi seul |
| `gouvernance/principes.md` | 286 | renvoi | renvoi seul |
| `gouvernance/statuts.md` | 7 006 | `ACTION/STATUS` ; blocs `REGISTRES-LIGNE` (:46-48) et `REGISTRES` (:50-52) | trace complète, noyau |
| `gouvernance/structure.md` | 251 | renvoi | renvoi seul |
| `gouvernance/travail.md` | 22 367 | `ACTION/PRECONDITION`, `ACTION/RUN_CARD` ; concepts HON-06, HON-05, HON-04, VAL-01 | trace complète |
| `gouvernance/verification.md` | 19 091 | `ACTION/STRUCTURED-PROOF`, `ACTION/GATE-B` (B1 à B6), `ACTION/OVERRIDE` ; concept HON-08 | trace complète ; B2 servi en STANDARD et LITE, B6 en LITE (`agent/chemins.md:105`, :107) |
| `references/canonical_minimum.md` | 1 823 | aide-mémoire si les sources manquent | lien `SKILL.md:9`, :200 |
| `references/flow.md` | 2 231 | vue courte du chemin | lien `SKILL.md:198` |
| `references/machine_projection.md` | 7 631 | projection `RUN_CARD` | lien `SKILL.md:199` ; lu par `scripts/validate_reading_map.py:203` |
| `scripts/journal_mobilisation.py` | 19 354 | journal passif, actif avec `DG_JOURNAL` | import protégé par les cinq outils |

Total actuel des 12 : 92 438 o (127 717 o avant D144).

### 2.2 Les dépendants nommés par D144

| Fichier | Octets | Qui en dépend | Proposition |
|---|---:|---|---|
| `scripts/validate_reading_map.py` | 43 176 | contrôle les cartes de lecture et les façades de tout le paquet ; importé par `scripts/test_audit_regressions.py:23` et `scripts/test_read_route.py:545` | **garder** ; adapter :203 si `machine_projection.md` sort |
| `gouvernance/outils/validate_run_card.py` | 67 525 | lancé par `scripts/validate_all.py:306`, :333-356 ; importé par `scripts/test_audit_regressions.py:22` ; contrôlé par `scripts/validate_structure.py:387-392` | **garder** avec les schémas |
| `gouvernance/outils/validate_contracts.py` | 27 908 | lancé par `validate_all.py:307`, :332 ; `scripts/test_audit_regressions.py:792` | **garder** |
| `scripts/test_journal_mobilisation.py` | 12 799 | lancé par `validate_all.py:316` ; teste le journal | suit le journal (D167) |
| `scripts/validate_all.py` | 26 193 | lance tous les validateurs et tests ; appelé par la CI ; cité par `maintenance/README.md:102-110`, `CONTRIBUTING.md:23` | **garder** |

Sortir ces validateurs retirerait des contrôles au reste du paquet, contre le principe de sûreté. D144 les nommait comme dépendants parce qu’ils lisent la gouvernance ; ils lisent aussi tout le reste.

### 2.3 Références relevées

**Codes de route** (résolus par titre, `scripts/read_route.py:1-10`, :57) : SKILL.md:48, :50, :136, :183-186, :189 ; `agent/chemins.md:55`, :63, :105, :107, :113, :158, :190-222. Ils restent valides tant que chaque titre de route existe une seule fois dans `agent/`, `design/`, `gouvernance/` ou `maintenance/`.

**Liens directs vers les fichiers :**
- `gouvernance/README.md:18`, :21, :24, :25 (les quatre renvois) et ses lignes vers les autres fichiers de gouvernance ;
- guides : `guides/2-comprendre.md:29`, :85, :88 ; `guides/3-maitriser.md:127`, :150, :160 ; `guides/glossaire.md:83`, :84, :96, :97, :103, :110 ;
- supports : `supports/parcours.md:40`, :47, :61, :68 ; `supports/boucle.md:47`, :75 ; `supports/parcours.json:57`, :68, :95, :106, :176, :187 ; `supports/boucle.json:65`, :110, :180 ; HTML régénérés ;
- références : `SKILL.md:9`, :198-200 ; `references/README.md:8`, :9, :11 ; `README.md:92` ; `guides/3-maitriser.md:176` ; `references/examples.md:5` ;
- un lien relatif cassé fait échouer `scripts/validate_design_governance.py:216`, :221.

**Scripts et tests :**
- `scripts/validate_reading_map.py:203` lit `machine_projection.md` ; LCF-26 (:690) et LCF-41 (:704) contrôlent son texte ; LCF-31 (:367) lit l’en-tête de `references/examples.md:5`, qui cite `machine_projection.md`. Les familles ACTION sont construites à partir des routes (:193), donc un déplacement à texte identique les laisse vraies.
- `scripts/build_core.py` : blocs `REGISTRES-LIGNE` et `REGISTRES` de `statuts.md:46-52`, à déplacer ensemble avec leur route.
- `scripts/test_audit_regressions.py:1199-1205` lit `gouvernance/travail.md` et `gouvernance/integrite.md` ; :1198 attend `OWNER: agent/regles-conservees.md`.
- Journal : `scripts/read_route.py:1316`, `scripts/check_render.py:1396`, `scripts/planche.py:156`, `scripts/regard.py:906`, `scripts/parcours.py:3639`, chacun avec `except ImportError` ; `scripts/test_audit_regressions.py:1278` vérifie cette protection.
- `scripts/validate_structure.py:156` cite « listes closes (gouvernance/statuts) » comme libellé seulement.

### 2.4 Ordre sûr

**D164 — Déplacer les routes de la trace complète.** Copier d’abord `cloture.md`, `statuts.md`, `travail.md` et `verification.md` dans `_travail_v18/hors-agent/`. Déplacer, texte identique, `ACTION/CLOSE-PACKAGE`, `ACTION/CLOSE-EXIT-CHECK`, `DIRECTION/LECTURE-INSTRUMENTEE`, `ACTION/STATUS` (avec `REGISTRES-LIGNE` et `REGISTRES`), `ACTION/PRECONDITION`, `ACTION/RUN_CARD`, `ACTION/STRUCTURED-PROOF`, `ACTION/GATE-B` et ses sous-routes B1 à B6, `ACTION/OVERRIDE`, dans `agent/regles-conservees.md`. `SAVOIR/INTEGRITY` reste en dernier, car c’est un titre de niveau 1 (D144). Les quatre fichiers gardent titre, introduction et renvoi, sans titre de route.
- Octets : corps déplacés 11 659 + 6 924 + 22 228 + 18 964 = 59 775 o vers `regles-conservees.md` (36 065 o aujourd’hui) ; les quatre fichiers deviennent des renvois d’environ 300 o chacun. Net estimé : environ −1 000 o. 0 fichier, 0 entrée de manifeste.
- Ce qui casse sinon : sortir ces fichiers avant ce déplacement rend introuvables `ACTION/STATUS`, `ACTION/CLOSE-PACKAGE`, `ACTION/RUN_CARD`, `ACTION/GATE-B/B2` et `B6`, servis ou cités par SKILL.md et par STANDARD et LITE.
- Tests d’abord : chaque route déplacée est servie à l’identique (comparaison de la sortie de `read_route.py` avant et après) ; STANDARD et LITE identiques ; aucun titre en double.
- Risques : niveau des titres ; concepts HON-04, HON-05, HON-06, HON-08 et VAL-01 définis une seule fois ; `regles-conservees.md` passe à environ 96 000 o, lu seulement à la demande.

**D165 — Sortir les quatre renvois, `canonical_minimum.md` et `flow.md`.** Ces six fichiers ne portent plus aucune route.
- Avant : copier les six dans `_travail_v18/hors-agent/` (`canonical_minimum.md` et `flow.md` entiers).
- Liens : `gouvernance/README.md:18`, :21, :24, :25 ; `SKILL.md:9` (retirer « et s’appuyer sur [references/canonical_minimum.md](references/canonical_minimum.md) »), :198, :200 ; `references/README.md:8`, :11 ; `README.md:92` ; `guides/3-maitriser.md:176`. `references/flow.md:11` renvoie à `guides/2-comprendre.md`, sans effet inverse.
- SKILL.md : −86 −81 −134 = −301 o environ (mesure de D144 : 86, 81 et 134 o), soit 32 702 → environ 32 401 o. Aucun bloc compilé touché.
- `canonical_minimum.md` est le secours quand les sources manquent : la phrase de `SKILL.md:9` garde « Si les sources sont indisponibles, le dire ».
- Tests : `test_core_budget.py` si une taille de SKILL.md y est figée ; grep des six chemins.

**D166 — Sortir les cinq fichiers de trace complète.** `cloture.md`, `travail.md`, `verification.md`, `statuts.md` (renvois depuis D164) et `machine_projection.md`.
- Avant : copier `machine_projection.md` entier dans l’archive.
- Liens des guides et supports listés en 2.3, repointés vers `agent/regles-conservees.md` avec la même ancre ; supports régénérés par `supports/generer.py`.
- `machine_projection.md` : `SKILL.md:199` (−170 o environ) ; `validate_reading_map.py:203` lit la copie archivée seulement si elle est dans le paquet, sinon déplacer le texte de la projection dans `regles-conservees.md` (+7 631 o) ou adapter LCF-26 et LCF-41. **Choix ouvert.** `references/examples.md:5` cite `machine_projection.md` (LCF-31) : garder la mention ou adapter LCF-31.
- Tests : `test_audit_regressions.py:1199-1205` lit `travail.md` et `integrite.md` : le faire lire `agent/regles-conservees.md` et retirer la lecture d’`integrite.md`.
- `gouvernance/README.md` (2 773 o), `gouvernance/schemas/` (34 fichiers, 110 416 o) et `gouvernance/outils/` restent : ils servent la validation de la `RUN_CARD`.

**D167 — Journal de mobilisation.** Recommandé : le garder jusqu’après la phase 8. Il note les routes servies pendant un run (`scripts/journal_mobilisation.py:1-8`) ; c’est un moyen de mesure pour la phase 8, qui doit aussi dire si les planches sont ouvertes (il ne voit pas les images ouvertes directement, limite à vérifier). Variante : le sortir avec `test_journal_mobilisation.py` (−32 153 o, −2 fichiers, −2 entrées par liste), retirer sa ligne de `validate_all.py:316` et de `scripts/README.md:9`, :17 ; les cinq outils continuent sans lui grâce à `except ImportError`.

## 3. D143 — les 6 planches

- `design/principes/*.png` : 163 235 o, 6 fichiers ; manifeste local :42-47, github :212-217.
- `REPRISE-V18.md:54` et `:57` : la sortie éventuelle attend la mesure de la phase 8.
- Renvois qui devraient changer si elles sortaient : `design/savoir/typographie.md:36`, `design/savoir/qualite-creative.md:293`, :297, `design/savoir/composition.md:76`, `guides/2-comprendre.md:19`, `scripts/README.md:20`, PLA-01 (`scripts/validate_design_governance.py:478-493`), `scripts/test_audit_regressions.py:1124-1133`.
- **Proposition :** elles restent ; D168 le note au journal. 0 o.

## 4. D160 — guides et sommaires humains

| Fichier | Octets | Ce qui le lit ou le contrôle |
|---|---:|---|
| `guides/1-utiliser.md` | 4 435 | ouvert une fois au démarrage de Kola (`tri/kola-calls.txt:12`) ; ENT-01 (`scripts/validate_structure.py:331`, :349) |
| `guides/2-comprendre.md` | 27 975 | **carte des sujets lue par `read_route.py --trouver`** (`scripts/read_route.py:59`, :981-990) ; `SKILL.md:201` ; `validate_structure.py:377`, :413, :1014 |
| `guides/3-maitriser.md` | 19 704 | `SKILL.md:201` ; `validate_structure.py:400`, :412, :1041 ; `test_core_budget.py:451`, :497, :860 |
| `guides/README.md` | 1 064 | `validate_structure.py:1327` |
| `guides/glossaire.md` | 26 228 | GLOSSAIRE (`validate_structure.py:12`, :538, :561, :1009-1013) ; LCF qui lisent le glossaire (`validate_reading_map.py:197`) |
| `guides/reference.md` | 23 321 | généré par `scripts/reference.py`, contrôlé par DOC-03 (`validate_structure.py:63`, :1389) |
| Sommaires : `agent/README.md`, `design/README.md`, `design/direction/README.md`, `design/formes/README.md`, `design/produit/README.md`, `design/savoir/README.md`, `references/README.md` | 10 170 | `agent/README.md` ouvert au démarrage de Kola (`tri/kola-calls.txt:10`) ; `design/README.md` contrôlé par `validate_design_governance.py:391` ; `agent/README.md:9` lie `regles-conservees.md` (DOC-02) |

- `SKILL.md:201` réserve ces lectures aux personnes, mais dit aussi que l’agent les ouvre si une personne le demande. Les sortir retirerait cette possibilité.
- `guides/2-comprendre.md` n’est pas seulement humain : `--trouver` s’en sert pour placer en tête le propriétaire d’un sujet (`read_route.py:21`). Sans lui, la carte des sujets est vide (`:985-986`), sans erreur, donc une perte silencieuse.
- Aucun de ces fichiers n’est dans une lecture plafonnée : les sortir ne réduit aucune lecture obligatoire.
- **Proposition :** les garder ; D168 le note au journal. Si Junior veut quand même les sortir, commencer par les sommaires de `design/` et `references/README.md`, jamais par `2-comprendre.md`, le glossaire ni `reference.md`.

## 5. Le reste des 123 et les fichiers morts

- Tests (`scripts/test_*.py`), validateurs, `scripts/build_core.py`, `scripts/reference.py`, `supports/` (29 fichiers, 774 544 o), `maintenance/` (3 fichiers, 64 180 o), fichiers de licence et README de la racine (8 fichiers, 54 131 o) : classés HORS AGENT par l’inventaire, mais ce sont la vérification, la fabrication des supports et la documentation du dépôt. D158 a gardé les outils. Les sortir du dossier casserait `validate_all.py` ou les contrôles de supports. **Gardés.**
- `maintenance/versions.md` sert la route `CHANGELOG` (`scripts/read_route.py:10`, :61).
- **Fichiers morts :** aucun fichier du paquet n’est sans référence, hors manifeste. Les plus isolés sont les quatre renvois de gouvernance, cités seulement par `gouvernance/README.md` (traités en D165), et `scripts/horloge.py`, importé par `porte.py:27`, `fini.py:20` et `contrat.py:14`.
- `gouvernance/README.md` reste tant que `gouvernance/schemas/` et `gouvernance/outils/` restent (`validate_design_governance.py:391`, :523-526).

## Choix ouverts pour Junior

- **D163.** Recommandé : copier :62 et :72 dans les savoirs, et laisser B1b et B3 au déplacement de D164. Variante : copier aussi un résumé court de B1b et B3 dans `design/produit/finition.md`, au prix d’un doublon.
- **D165 et D166.** Recommandé : deux décisions séparées. Variante : une seule sortie des onze fichiers, moins de décisions mais un diff plus difficile à vérifier.
- **`machine_projection.md`.** Recommandé : déplacer son texte dans `agent/regles-conservees.md` avant de sortir le fichier, pour que LCF-26 et LCF-41 gardent leur source dans le paquet. Variante : le garder dans le paquet.
- **D167.** Recommandé : garder le journal jusqu’après la phase 8. Variante : le sortir maintenant.
- **Liens de SKILL.md.** Recommandé : retirer les liens vers les fichiers sortis (−301 o en D165, −170 o en D166). Variante : les remplacer par le code de route correspondant, sans gain d’octets garanti.
- **Archive.** Recommandé : `_travail_v18/hors-agent/`. Variante : `_carnet_hark/4-archives/`.

**Et si on faisait mieux ?** Au lieu de sortir les fichiers un par un, définir dans le manifeste une liste « paquet agent » plus courte, et laisser la distribution choisir. Cela demanderait de changer `validate_design_governance.py` et la fabrication des distributions, donc une reconstruction partielle : à écarter tant que la sortie physique, fichier par fichier, reste vérifiable.
