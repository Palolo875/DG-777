# Reprise — travaux DG base V1.8

Sauvegarde du 1er janvier 2027 (16h30, heure de Douala), sur la branche `travail-v18`, créée depuis `carnet-hark` au commit `f7e2d43`. C'est une copie de sauvegarde : les branches existantes ne sont pas modifiées.

## Objectif

Repartir de V1.8 = `Design_Governance_V1_LOCAL_R2026-11-25k` (164 fichiers), l'alléger lot par lot et y greffer ce que la v4 a prouvé. La v4 n'est pas prouvée pour l'instant ; Junior a décidé le 1/1 à 15h26 de se concentrer sur V1.8.

Méthode : partir d'abord de ce que le dépôt contient déjà (recherches, comparatifs, décisions), compléter uniquement les trous par une recherche fraîche, et avancer pas à pas en discutant chaque décision.

Plan de travail : [Plan de travail DG · base V1.8](https://cursor.com/canvas/store-7f2a4ce6-be06-4d3e-85cd-439beba340ce/e896fcd5-2a71-4e64-9203-04bfe636fb89).

## Contenu

- [`base-v18/`](base-v18/SKILL.md) : copie de travail actuelle, lisible directement.
- [`base-v18.bundle`](base-v18.bundle) : historique Git complet de cette copie (de `16369c7`, V1.8 telle quelle, à `c68501b`).
- [`tri/`](tri/inventaire.md) : inventaire (`inventaire.md`, `inventaire.tsv`), savoirs du dépôt (`savoirs-depot.md`), recherche fraîche (`recherche-fraiche.md`), greffes de la v4 (`greffes-v4.md`), avant/après du lot 1 (`lot1-diff.md`) et fichiers intermédiaires.

## Restaurer pour reprendre

Depuis la racine d'un clone de DG-777 sur la branche `travail-v18` :

```sh
git clone _travail_v18/base-v18.bundle /workspace/dg-v18-base
cp -a _travail_v18/tri /workspace/dg-v18-tri
cd /workspace/dg-v18-base
git remote remove origin
git log --oneline
```

Le bundle restaure l'historique avec la même arborescence que `base-v18/`. Les commandes ci-dessus recréent les chemins locaux d'origine (à ne lancer que si ces dossiers n'existent pas déjà). Les fichiers de la v4 restent dans `_carnet_hark/1-vivant/dg-v4/`.

La transcription complète du run Kola V1.8 vit hors du dépôt. `tri/` en contient seulement des extraits (`kola-*.txt`, `kola-calls.json`). Le résultat et la trace de ce run sont dans [`_carnet_hark/3-preuves/bancs/test1-studio-autonome/run-1/kola-v18/`](../_carnet_hark/3-preuves/bancs/test1-studio-autonome/run-1/kola-v18/RESULTAT.md).

## Plan de travail en 8 phases

1. **Lot 1 — cœur** (en cours) : ce que l'agent lit à chaque run. §3, §4 et §8 sont réécrits ; reste à trancher la fiche de direction et à réduire le reste du cœur.
2. **Lot 2 — vérité et finition** : copier et adapter les outils du contrôle final (voir [`A-FAIRE-lot2.md`](A-FAIRE-lot2.md)).
3. **Lot 3 — idée et divergence**.
   - Défaut de Kola, non traité par D142 (D127 decisions.md:195 ; D128 ; idées restées des dispositions du premier écran, _carnet_hark/3-preuves/bancs/test1-studio-autonome/run-1/kola/B/esquisses/carte.md:4, :9, :14) : ajouter dans design/savoir/qualite-creative.md:108 que le dispositif n’est pas seulement une disposition du premier écran ; coût en octets à mesurer au lot 3 ; aucune obligation de trace.
   - D142 : ajouter, à la demande dans CFT-01 (design/savoir/qualite-creative.md, près de « Idée par rapprochement », l. 100), la phrase facultative sur la transposition (195/196 o) : « Une idée peut aussi transposer une relation prise à un autre domaine sur un fait vérifié du brief ; elle s’ajoute aux faits croisés du brief, sans les remplacer, et passe les mêmes tests. »
4. **Lot 4 — outils**.
5. **Lot 5 — savoir restant**.
   - D151 : corriger references/recettes.md:379, qui renvoie à fini.py pour vérifier que la page ne contient aucune image donnée pour une vraie photo du client ; l’en-tête de fini.py (:3-16) ne décrit pas ce contrôle, qui reste visuel.
   - D143 : corriger la tension entre design/direction/standard.md:105 et D111 : retirer « , sans plafond » (−14 o) et adapter scripts/test_audit_regressions.py:1161.
6. **Lot 6 — sortir 123 fichiers du paquet agent**, après avoir sauvé les pépites.
   - D144 : au lot 6, sortir les 12 fichiers de gouvernance (cloture, integrite, pipeline, principes, statuts, structure, travail, verification, canonical_minimum, flow, machine_projection, journal_mobilisation), y compris integrite.md, pipeline.md, principes.md et structure.md, déjà réduits à un renvoi. Les sortir avec les validateurs et tests qui en dépendent : scripts/validate_reading_map.py, gouvernance/outils/validate_run_card.py, gouvernance/outils/validate_contracts.py, scripts/test_journal_mobilisation.py et scripts/validate_all.py. Avant de sortir cloture.md, travail.md, verification.md, statuts.md et machine_projection.md, déplacer les routes de la trace complète qui doivent rester lisibles ; elles n’ont pas été déplacées par D144, pour que ces fichiers continuent de servir la trace complète. agent/regles-conservees.md reste dans le paquet.
   - D143 : les 6 planches de principes (163 235 o, 5,26 % des 158 fichiers du paquet agent ; aucune ouverte à Kola) peuvent sortir du paquet avec leurs renvois : design/savoir/typographie.md:36, design/savoir/qualite-creative.md:293 et :297, design/savoir/composition.md:76, guides/2-comprendre.md:19, scripts/README.md:20, PLA-01 (scripts/validate_design_governance.py:478-493), scripts/test_audit_regressions.py:1124-1133, scripts/package_manifest.json:41-46 et :205-210. Avant de les sortir, mesurer au prochain run autorisé (phase 8) si elles sont ouvertes. Les fichiers restent conservés hors du paquet agent. Le lot 6 précède la phase 8 dans ce plan : la sortie éventuelle des planches attend donc la mesure de la phase 8.
7. **Phase 7 — vérifier** la nouvelle base.
8. **Phase 8 — prouver**, avec l'accord de Junior : un run contre le modèle seul, jugé à l'aveugle. Mesurer aussi si les 6 planches de principes sont ouvertes, avant toute sortie de ces planches (D143).

## Décisions prises (lot 1)

- **§3, photo absente** : composer sans elle, jamais « photo à fournir » dans la page ; signaler l'absence dans `## Manque`.
- **§3, contenu absent** (règle 1, D72 ; choix délégué) : rien d'inventé pour une vraie destination ; composer sans et lister dans `## Manque`. Contenus d'exemple permis seulement pour un produit fictif déclaré.
- **§4, sans rangs** : divergence sans rangs ni probabilités.
- **§4, divergence combinée** (1/1, 16h16) : inventaire du sujet, puis cinq directions d'une ligne, chacune tirée d'un fait du sujet. Choix de l'idée sur texte par la personne ; sans personne, l'agent note « choisie sans humain, non vérifiée » et garde les deux suivantes. Rendu de l'idée contre l'ordinaire, à armes égales. Si l'idée ne tient pas à l'écran, repli sur l'idée suivante, puis sur l'ordinaire. Tirage facultatif.
- **§8, contrôle final** : après `verifier`, lancer `porte.py`, `fini.py` et `contrat.py` ; retour à la dernière version saine si un tour empire. Ces trois outils restent à copier au lot 2.

## État actuel

D136 (remise en ordre du lot 1) est appliquée le 1/1/2027.

- `SKILL.md` : 32 931 / 33 000 o, après restauration de « Observe à taille réelle et au zoom, pas seulement en vignette. » dans le §8.
- D137 (décisions 3 et 6) appliquée le 1/1/2027 : fiche de direction en sept lignes, dessin honnête sans photo utilisable. `SKILL.md` : 32 702 / 33 000 o.
- D138 (décision 4) appliquée le 1/1/2027 : plafonds de lecture en octets, vocabulaire et catalogues à la demande. Somme DIRECTION 123 362 o. `SKILL.md` : 32 702 / 33 000 o.
- D139 (décision 5) appliquée le 1/1/2027 : profils STYLE à la demande, CFT-02 et TENSION gardés. ESQUISSES 20 793 o. Somme DIRECTION 118 631 o. `SKILL.md` : 32 702 / 33 000 o.
- D140 (décision 7) appliquée le 2/1/2027 : livraison par la trace de l’agent, exemples alignés, signal de verdict. SKILL.md : 32 702 / 33 000 o.
- D141 (décision 8) appliquée le 2/1/2027 : un seul tirage par page, relu par le chantier ; les leviers restent si --poles manque ; un style imposé par le client prime sur le tirage. SKILL.md : 32 702 / 33 000 o.
- D142 (décision 9) tranchée le 2/1/2027 : décision de journal, sans effet sur le paquet. La transposition s’ajoute à la juxtaposition ; elle ne la remplace pas. Défaut de Kola inscrit au lot 3. SKILL.md : 32 702 / 33 000 o.
- D143 (décision 10) tranchée le 2/1/2027 : décision de journal, sans effet sur le paquet. standard.md et les 6 planches de principes restent pour l’instant ; corrections inscrites aux lots 5 et 6. SKILL.md : 32 702 / 33 000 o.
- D144 (décision 11) appliquée : commit 1 seulement. Règles de integrite.md, pipeline.md, principes.md et structure.md déplacées dans agent/regles-conservees.md. Les 12 fichiers restent jusqu’au lot 6. Trace complète conservée. SKILL.md : 32 702 / 33 000 o.
- `build_core.py --check` : conforme.
- `validate_structure.py` (venv avec scipy) : passe.
- `validate_reading_map.py` : passe.
- `validate_supports.py` : passe.
- `test_core_budget.py` : 22 cas, passe.
- Contrôles rapides des tests modifiés : le cas mobile de `test_audit_regressions` passe ; les contrôles statiques de `test_parcours` passent.
- À relancer en fin de lot : `test_parcours.py` et `test_audit_regressions.py` en entier (navigateur), et `test_read_route.py`.
- D145 : `porte.py`, `fini.py`, `contrat.py`, `mesure.py` et `horloge.py` sont dans `base-v18/scripts/`. `A-FAIRE-lot2.md` est déplacé sous `_travail_v18/`, hors du paquet, et conservé. Les deux signalements de `validate_design_governance.py` doivent disparaître.
- `base-v18.bundle` reste l’historique jusqu’à `c68501b` ; la copie de travail à jour est `base-v18/`.

## Décisions en attente, dans l'ordre

3. **Fiche de direction** : tranchée par D137, sept lignes de D133.
4. Taille cible de la lecture obligatoire : tranchée par D138, plafonds en octets et blocs à la demande.
5. Profils STYLE, CFT-02 et TENSION : tranchée par D139, profils STYLE à la demande, CFT-02 et TENSION gardés.
6. Sans photo : tranchée par D137, dessin honnête (D134), atmosphère seulement en fond secondaire.
7. Livraison : tranchée par D140, trace écrite par l’agent ; note.py reste un candidat du lot 2.
8. `tirage`, `chantier` et leviers : tranchée par D141, outils gardés, un seul tirage par page.
9. L3 : tranchée par D142, décision de journal, sans effet sur le paquet ; la transposition s’ajoute à la juxtaposition, elle ne la remplace pas.
10. `standard.md` et les 6 planches de principes : tranchée par D143, décision de journal, sans effet sur le paquet ; gardés pour l’instant.
11. Sortir les 12 fichiers de gouvernance du paquet agent : tranchée par D144, commit 1 seulement. Les routes de integrite.md, pipeline.md, principes.md et structure.md sont dans agent/regles-conservees.md. Les 12 fichiers restent jusqu’au lot 6. La trace complète reste dans le paquet.

- D146, décision 2 du lot 2, approuvée avec les corrections de Bot Review et le test : décision de journal, plus un test dans scripts/test_core_budget.py. porte.py garde ses seuils par défaut, 5 tailles de texte et 4 couleurs de texte (porte.py:32). medianes.py, refs.py et convergence.md ne sont pas copiés : leurs 30 795 o restent dans le carnet (_carnet_hark/1-vivant/dg-v4/), rien n’est supprimé. Aucun run ne prouve qu’une page a été perdue à cause de ces seuils, mais ce compte signale aussi des pages préférées : Kola A recevait 4 alertes (10 tailles et 6 couleurs à 390 px, 12 tailles et 6 couleurs à 1440 px) et a pourtant été préférée (D127) ; selon D95, B7, dernière dans les deux lots, était la plus sobre (5 puis 6 tailles, 4 couleurs). Écart à D16 (decisions.md:22) : D16 fixe les seuils sur la médiane des références quand il y en a, et seulement sans références sur 5 / 4 ; D146 applique 5 / 4 par défaut dans tous les cas. porte.py ne compte que le premier écran, tandis que parcours finition (parcours.py:531) compte la page entière et regroupe les couleurs par pas de 8 : les chiffres ne sont donc pas à aligner. verifier --refs ne remplace pas medianes.py. --seuils T,C[,A] est une option manuelle de porte.py et ne doit pas être présentée comme une commande de medianes.py. Note pour D147 : les alertes restent des alertes, ni bloquantes ni retirées ; elles déclenchent l’œil séparé en STANDARD à partir de 2 alertes (porte.py:726). SKILL.md et les lectures plafonnées inchangés. Prochaine décision : D147.

- D147, décision 3 du lot 2, approuvée avec les corrections de Bot Review. `porte.py` écrit par défaut `porte-verdict-<page>.json` à côté de la page, avec le nom de la page ; `--sortie` reste disponible. `fini.py` écrit `fini-verdict-<page>.json` à côté de la page, avec le nom de la page, et `--json` garde sa sortie standard. `parcours.py trace` imprime à chaque trace une ligne de verdict machine pour la page de la trace : le `recette.json` de `verifier` (`parcours-<page>/recette.json`), le verdict de `porte.py` et celui de `fini.py`. La fraîcheur est comparée à cette page seulement, ce qui corrige le défaut où la page HTML la plus récente du dossier servait de référence. Une sortie absente, illisible ou périmée donne « non vérifié ». Une entrée `non_verifie` de `porte.py` donne aussi « non vérifié », par exemple « parcours.py finition : ImportError » sans numpy, sauf la phrase exacte « états : etats.py n'a pas tourné (ModuleNotFoundError) », ignorée parce que `etats.py` n'est pas dans le paquet. Seuls les vrais bloquants comptent : RETURN de `verifier`, bloquant de `porte.py`, bloquant de `fini.py`. Les alertes restent des alertes, et l'œil séparé en STANDARD à partir de 2 alertes (`porte.py:726`) ne change pas. `contrat.py` reste hors du compte. Le signal D140 compare aussi les verdicts de `porte.py` et `fini.py` quand la trace dit « aucun bloquant » ; il reste non bloquant, `trace` sort avec le code 0, et la trace reste en six lignes. Les exemples disent « verdict machine recopié » : `references/examples.md:43`, `:47`, `:62`, `:66` et `guides/3-maitriser.md:119`. L'aide de `--seuils` (`porte.py:451`) et `porte.py:24` ne présentent plus `medianes.py` ni `refs.py` comme source ; `medianes.py` n'est pas copié. Si la trace est un fichier séparé et que le dossier contient plusieurs pages HTML, la page est ambiguë et la ligne dit « non vérifié ». SKILL.md et les lectures plafonnées sont inchangés. Prochaine décision : D148.

- D148, décision 4 du lot 2, approuvée avec les corrections de Bot Review : décision de journal, 0 o dans le paquet. `note.py` n’est pas copié et reste un candidat dans `_carnet_hark/1-vivant/dg-v4/outils/note.py` ; il dépend du tribunal v4 (`tribunal.json`, `finition.json`, `controle.empreinte`). La livraison reste celle de D140 : réponse visible et trace en six lignes écrites par l’agent. La ligne de verdict D147 donne les bloquants, les alertes et les contrôles non vérifiés de `verifier`, `porte.py` et `fini.py` ; elle n’est pas un contrôle de la version livrée. Deux limites de D147, corrigées par D150 : la fraîcheur ne regarde que la date de modification du HTML (`parcours.py:2850`), donc une modification de CSS ou de JS n’est pas vue ; une sortie absente cache les bloquants des autres outils (`parcours.py:2887-2888`). D147 ne retire aucune affirmation de l’agent et ne lit pas `juge-statut.json` ; `note.py` fait ces deux choses. Le registre D131 reste hors du paquet ; le reprendre seulement comme signal non bloquant si un run montre qu’une demande de l’œil séparé est restée ouverte. `finition.md:55` n’en couvre qu’une partie.

- D149, décision 5 du lot 2, approuvée avec les corrections de Bot Review : décision de journal, 0 o dans le paquet. `verite.py` reste un candidat hors du paquet, dans `_carnet_hark/1-vivant/dg-v4/outils/verite.py`. Il compare les faits de la page aux sources ; D147 ne le recoupe pas. Ne pas l’écarter sur la foi de `_travail_v18/tri/inventaire.md:192` : D90 a corrigé sa trop grande sévérité sur la forme. L’essai a lieu à la phase 8, avec l’accord de Junior, hors du dépôt, dans un dossier temporaire, sans copier les données du run 1, et avec toutes les sources fournies. Compter séparément : les faux bloquants, les inventions manquées, et les faux « non vérifié » sur les noms propres (Kola V1.8, `_carnet_hark/3-preuves/bancs/test1-studio-autonome/run-1/kola-v18/gardes/tribunal.md:25-31` : 4).
- Renumérotation du lot 2 (`/workspace/dg-propositions/lot2-plan.md`, hors dépôt) : le nouveau D150 corrige les deux limites de D147. L’ancien D150, où nommer les commandes, devient D151. L’ancien D151 (dernière version saine) devient D152 ; l’ancien D152 (photo à 120 px) devient D153 ; l’ancien D153 (marquage des faits et registre D131) devient D154.
- Phase 8, D149 : essai de `verite.py` avec l’accord de Junior, hors du dépôt, dans un dossier temporaire, sans copier les données du run 1, avec toutes les sources fournies ; compter séparément faux bloquants, inventions manquées et faux « non vérifié » sur les noms propres.

- D150, correction des deux limites de D147, approuvée avec les corrections de Bot Review : 0 o sur SKILL.md et sur les lectures plafonnées, manifestes inchangés (164 en local, 170 sur GitHub). Une fonction unique `empreinte_page` dans `scripts/parcours.py` (chargée par `porte.py` et `fini.py` depuis le `parcours.py` voisin) calcule un SHA-256 brut (un changement CRLF/LF compte) de la page et de ses fichiers locaux liés (`<link>`, `<script>`, `<img>`, `<source src/srcset>`, `<video>`, `<audio>`, `<iframe>`, `<object data>`, `<embed src>`, SVG `<image>/<use>`, `<base href>` local uniquement, CSS `@import`/`url()`, imports JS statiques), triés par chemin relatif, dédoublonnés, sans `?query`/`#fragment`, avec suivi des liens symboliques (contenu de la cible), protection contre les cycles, et enregistrement des fichiers ou liens cassés comme absents (casse significative). Les fichiers `porte-verdict-*.json`, `fini-verdict-*.json`, `recette.json`, `.porte-*` et `parcours-<page>/` ne sont jamais hachés, même référencés. Chaque JSON de verdict (`porte`, `fini` et `recette.json` écrit par `verifier`) porte ce champ `empreinte` : un `RETURN` de `check_render.py` (code 1) reçoit l’empreinte, un code 2 laisse l’ancienne `recette.json` intacte sans nouvelle empreinte. Un ancien JSON sans empreinte donne « non vérifié — … : empreinte absente ». Si une sortie manque, est illisible ou périmée, la ligne nomme quand même les bloquants des autres sorties fraîches (ex. « non vérifié — porte : sortie absente ; fini : 5 bloquants »), et un bloquant passe toujours avant « non vérifié » dans le signal D140. Limites préexistantes conservées sans modification : une page hors du dossier de la trace (`page_de_trace`), `verifier --sortie` hors de `parcours-<page>/` (`trace` lit le dossier par défaut), ainsi que les chargements dynamiques (`fetch`, chemins calculés) et ressources externes. Relecture du code par Bot Review, correctifs avant publication : si la commande de recette lève une exception, l’ancienne `recette.json` est restaurée ; `porte.py` et `fini.py` gardent le chemin de page donné, sans suivre les liens symboliques, comme `empreinte_page`, pour qu’une page atteinte par un alias ne reste pas périmée ; les références commençant par `/` et une `<base href>` absolue sont ignorées, et une base externe ne fait rien résoudre localement ; les imports JS et `@import` minifiés sont suivis, les imports en commentaire JS sont ignorés ; un `srcset` contenant une URL `data:` n’est pas coupé à sa virgule ; les antislashs sont normalisés ; une page absente donne le code 2 avec un message clair dans `porte.py` et `fini.py`. Tests renforcés : `url()`, `srcset` et `import()` vérifiés chacun, empreinte absente vérifiée séparément pour `verifier`, `porte` et `fini`, `DG_V18_SCRIPTS` et `PYTHONPATH` piégés.

- D151, décision 7 du lot 2, approuvée par Junior avec le choix proposé par Bot Review (§10 de la proposition) : 0 o sur SKILL.md et sur les lectures plafonnées. Les commandes du contrôle final sont imprimées par `parcours.py trace`, parce qu’aucune lecture de l’agent ne mène à `scripts/README.md` : `SKILL.md:110` et `design/produit/finition.md:41` nomment les outils sans renvoi, et `scripts/README.md` n’est cité que par `README.md:98`, ouvert à la demande (`SKILL.md:201`). La section de `scripts/README.md` proposée est donc abandonnée. Si le verdict d’un outil pour la page est absent, la trace imprime sur la sortie standard, après le verdict machine et hors des six lignes, la commande exacte de cet outil pour cette page : `parcours.py verifier`, `porte.py` avec `--mode app` ou `--mode site` obligatoire, ou `fini.py`. Il en va de même pour un verdict périmé, illisible, venu d’une autre page ou sans empreinte ; aucun rappel pour un verdict frais. Chemins absolus des scripts et de la page résolus à l’exécution, sans suivre le lien symbolique éventuel de la page (D150). La limite de 3 tours de `porte.py` n’est mentionnée que si elle est atteinte : à la place de la commande, la trace dit de ne pas relancer (code 3 au 4e appel). Code de sortie inchangé, 0 pour une trace conforme ; alertes non bloquantes. L’aide de `porte.py --sortie` ne cite plus `controle.py` (D85), absent du paquet, et dit que l’option est facultative. `references/recettes.md:379` n’est pas corrigé : il renvoie à `fini.py` pour vérifier que la page ne contient aucune image donnée pour une vraie photo du client, contrôle que l’en-tête de `fini.py` (:3-16) ne décrit pas et qui reste visuel. Correction inscrite au lot 5, savoir restant. Non éprouvé en run.

- D152, décision 8 du lot 2, approuvée avec les limites notées par Bot Review : décision de journal, 0 o dans le paquet. Garder `design/direction/boucle.md:22` (`SKILL.md:106`) et `check_render.py --baseline`. C’est à l’agent de revenir à la dernière version saine ; `--baseline` compare deux mesures et ne restaure rien : `compare_baseline` (`scripts/check_render.py:1234`) ne reçoit aucune page. V1.8 ne restaure pas automatiquement, contrairement à la v4 (`_carnet_hark/3-preuves/bancs/test1-studio-autonome/run-1/kola/B/constitution.md:23` : « la machine remet le dernier rendu sain »). Aucun texte du paquet ne laisse croire à une restauration par `--baseline`. Limite : rien ne dit où garder une copie saine de la page et de ses fichiers liés. Aucune régression entre deux tours n’a été trouvée sur Kola.

- D153, décision 9 du lot 2, approuvée avec les limites notées par Bot Review : décision de journal, 0 o dans le paquet. Garder les trois alertes mobiles de `fini.py` (`scripts/fini.py:13-14`) : image principale réduite en bande à 390 px, action d’en-tête visible à 1440 px et masquée à 390 px, lien d’évitement qui dépasse hors focus. Ne pas ajouter le seuil de D80, bloquant de `sujet.py` : 120 px à 390 px, et il exige un dossier `matiere/`. Le défaut de Kola (`images/bafoussam.webp`, 390×112 px) est déjà signalé par l’alerte de bande de `fini.py`. D80 ne l’aurait pas vu : pas de dossier `matiere/`, et la photo est une image CC0 de Wikimedia Commons. Les « 120 » de `scripts/fini.py:11`, :34 et :39 concernent les blocs vides. Essayer D80 seulement si un run laisse passer une petite photo qui n’est pas une bande, avec l’accord de Junior.

- D154, décision 10 du lot 2, approuvée avec les limites notées par Bot Review : décision de journal, 0 o dans le paquet. D76 est portée par `SKILL.md:60`, `design/direction/cadrer.md:39` et `design/savoir/connexions.md:25` : « seuls le fourni et le sourcé s’affichent comme vrais ». Limite : les quatre étiquettes exactes de D76 (fourni / sourcé avec lien / connu du modèle / supposé) ne sont exigées fait par fait nulle part dans le paquet. `TRUTH/*` (`design/direction/diriger.md:187-189`) est un autre vocabulaire. Aucune ligne ajoutée. Le registre D131 reste hors du paquet (D148).

**Prochaine étape : tests longs de fin du lot 2, exécutés l’un après l’autre.** Les décisions du lot 2 sont terminées avec D154. Lancer d’abord `test_read_route.py`, puis les suites navigateur `test_parcours.py`, `test_audit_regressions.py`, `test_check_render.py` et `test_regard.py`.

## Restes à aligner

- Phase 8, comparaison à l’aveugle : inclure un brief austère sans photo où aucun dessin n’est attendu, et vérifier que chaque ancien champ de la fiche de direction est rempli.
- Phase 8, D138 : pour chaque bloc passé à la demande (vocabulaire perceptuel de SAVOIR/STATE ; entrées SUPPORT, GRID et SCENE), noter s’il a été rouvert, et quand : avant les esquisses, pendant la construction, ou seulement après un défaut.
- Titres : D140 garde « Ce qui manque pour la vraie version » pour la réponse visible et `## Manque` pour la note à part. Ils ne sont pas fusionnés.
- `SKILL.md` l. 64 et `premier-objet.md` l. 19 : « ou marquées comme exemple et cohérentes » peut se lire comme une autorisation d’exemple sur une destination réelle. Non modifié par D136 (coût en octets du cœur).

## Garde-fous

- Aucun run payant sans l'accord de Junior.
- Rien n'est poussé sur le dépôt sans l'accord de Junior.
