# Lot 4 — outils : liste ordonnée des décisions

Proposition seulement. Base : `travail-v18` à `d78495e` (lot 3 clos, D156 publiée). Aucun fichier du dépôt modifié, rien de commité. Les chemins du paquet partent de `_travail_v18/base-v18/`. `kola-cmds.txt` et `kola-assistant.txt` sont dans `_travail_v18/tri/`. Le livrable et la garde de Kola sont dans `_carnet_hark/3-preuves/bancs/test1-studio-autonome/run-1/kola-v18/`.
Critère appliqué partout : corriger ou garder une règle utile, déplacer une règle redondante vers un fichier à la demande, ne rien supprimer.
Les numéros D157 et suivants sont proposés ; ils ne sont pas encore au journal.

## Périmètre relevé

- `REPRISE-V18.md:42` : lot 4 = outils, sans détail. `tri/inventaire.md:138` précise : les 15 commandes de `parcours.py`, `planche.py`, `read_route.py` et `regard.py`. Ce plan y ajoute les autres scripts de `scripts/`, de `gouvernance/outils/` et de `supports/`, et les outils v4 encore sans décision.
- `tri/savoirs-depot.md:84` et :92 rangent aussi au lot 4 `dg-v4/outils/RESULTATS.md` et le faux positif `habillage_gabarit` du banc étape 2. Ils sont traités dans D159.
- Les « lot 4 » de `tri/build.py:32-33` et :62 et de `tri/inventaire.md:69-112` viennent de l’ancien tri (D41), sur des savoirs. Ce n’est pas le périmètre actuel.
- Déjà tranché, non rouvert : `porte.py`, `fini.py`, `contrat.py`, `mesure.py` et `horloge.py` copiés (D145) ; seuils de `porte.py`, sans `medianes.py` ni `refs.py` (D146) ; `note.py` hors paquet (D148) ; `verite.py` candidat de la phase 8 (D149) ; `direction.py`, `sujet.py`, `oeil.py` et `duel.py` non copiés (D156) ; `tirage`, `chantier` et `leviers` facultatifs (D141, D156).
- Hors lot : savoirs restants au lot 5 ; sorties de fichiers au lot 6, dont les outils dépendants des 12 fichiers de gouvernance nommés par D144 (`REPRISE-V18.md:48`). Aucun fichier n’est proposé à la sortie ni au déplacement ici.
- Kola V1.8 a lancé directement `read_route.py` (31 mentions), `parcours.py` (36 mentions sur 15 commandes possibles), `planche.py` (4 mentions, dont une aide) et `check_render.py` (4) ; `regard.py` a tourné par `verifier`. Six commandes n’ont pas été appelées seules : `finition`, `mouvement`, `critique`, `recette`, `identite`, `icones` (`tri/inventaire.tsv:117`).
- Analyse syntaxique en mémoire des 29 fichiers Python du paquet : aucune erreur. Les fichiers cités par `scripts/README.md:19-20` et absents d’ici (`preparer_livraison.py`, `test_preparer_livraison.py`, `principes.py`, `build_distributions.sh`) sont marqués « Distribution GitHub seulement ». Aucun script n’est sans référence : `test_regard.py` est lancé par `validate_all.py:319-320`, et `supports/preparer_police.py` est cité par `supports/README.md:29-31`. Ne pas avoir servi à Kola ne suffit pas à rendre un outil mort.

Mesures : SKILL.md 32 702 / 33 000 o (mesuré à `d78495e`). Autres lectures plafonnées, reprises du lot 3 : tronc DIRECTION 37 794 / 39 000 ; ESQUISSES 20 793 / 27 000 ; CONSTRUCTION 27 342 / 29 000 ; STANDARD 7 796 / 7 800 ; ITER 6 200 / 6 300 ; LITE 8 835 / 8 900 ; SYSTÈME 8 555 / 8 600. `SAVOIR/CONTEXT` n’est dans aucun tronc ni aucune étape (`agent/chemins.md:106-110`).

## Décisions, dans l’ordre

1. **D157 — Compter les polices des feuilles CSS locales.** Corriger `poids()` (`scripts/parcours.py:2032-2045`) pour suivre les feuilles CSS locales et compter leurs `@font-face` et leurs fichiers de police, avec le même seuil de 300 Ko. Aligner les libellés de `parcours.py:2060`, :2170 et de `design/savoir/contexte.md:55`. Pourquoi : `parcours.py polices` écrit par défaut `polices.css` et des fichiers à côté (`parcours.py:335-341`, :348-349), mais `poids()` ne lit que le HTML. À Kola, l’agent en a conclu « Les polices ne sont pas chargées » (`kola-assistant.txt:405`), alors qu’elles l’étaient (:466). Taille : +1 773 o sur `scripts/parcours.py`, −12 o sur `design/savoir/contexte.md`, plus le test ; 0 o sur SKILL.md et les lectures plafonnées.
2. **D158 — Accepter `--largeurs` dans `check_render.py`.** Ajouter l’alias `--largeurs` à `--widths` (`scripts/check_render.py:1366`) et, si l’agent passe `--sortie`, répondre que `--json` écrit les résultats et `--captures` les captures. `--widths` reste le nom principal. Pourquoi : `parcours.py` et `regard.py` emploient `--largeurs` et `--sortie` ; Kola a passé ces deux options à `check_render.py` deux fois (`kola-cmds.txt:133`, :339) ; la seconde commande a duré 0,2 s (`kola-calls.json`, appel 183), l’agent avait ouvert `check_render.py` (`kola-calls.txt:182`), puis a relancé avec `--widths` et `--captures` (`kola-cmds.txt:342`). Taille : +427 o sur `scripts/check_render.py`, +30 o sur `guides/reference.md` régénéré, plus le test ; 0 o sur SKILL.md et les lectures plafonnées.
3. **D159 — Journal regroupé du lot 4.** Garder tous les autres outils du paquet, à la demande pour ceux qui dépendent d’un signal, et ne copier aucun des 17 outils v4 restants (137 080 o), conservés dans le carnet. Pourquoi : ils servent au run ou à la maintenance, ou bien aucun run ne montre qu’un ajout corrigerait une faute. Taille : 0 o.

## Détail de D159 — les 15 commandes de `parcours.py`

`scripts/parcours.py` fait 213 979 o. La taille indiquée est celle de la fonction principale seule ; les commandes partagent d’autres fonctions. Toutes sont déclarées à `scripts/parcours.py:3387-3457`.

| Commande | Grep (paquet) | Taille | Kola V1.8 | Proposition | Décisions |
|---|---|---:|---|---|---|
| `captures` | `parcours.py:3387` ; `SKILL.md:106` ; `design/direction/diriger.md:228` | 4 615 o (:116) | 13 appels (`kola-cmds.txt:76`, :179, :182…) | Garder | D136 |
| `polices` | `parcours.py:3394` ; `design/direction/diriger.md:39` ; `design/savoir/typographie.md:43` | 2 329 o (:312) | 7 mentions, dont le catalogue (`kola-cmds.txt:29`, :50, :102, :151) | Garder la commande ; la mesure de ses fichiers est corrigée par D157. Le dossier `fonts/fonts/` (:50, :163) venait d’une sortie dans `livrable/fonts` ; ses chemins concordaient, l’agent les a déplacés lui-même (:166-171) | D157 |
| `finition` | `parcours.py:3401` ; appelé par `verifier` (:1874) | 1 365 o (:682) | jamais seul ; par les 4 `verifier`. Signaux utiles repérés (`kola-assistant.txt:405`) | Garder, y compris le signal des points médians (`parcours.py:430`, :586). Faux positif ancien du banc étape 2, sur A·B·C daté (`etape2/RESULTATS.md:24`, :35) ; `design/savoir/composition.md:70` demande déjà de garder la marque utile. À Kola, l’agent a réécrit ses points médians sans dire qu’ils étaient justes (`kola-assistant.txt:483`) | D146 |
| `mouvement` | `parcours.py:3403` ; `SKILL.md:172` ; appelé par `verifier` (:1875) | 5 178 o (:873) | jamais seul ; par `verifier`. Page restée fixe (`trace.md:2`) | Garder | — |
| `verifier` | `parcours.py:3407` ; `diriger.md:228` ; `parcours.py:1842` | 4 322 o (:1842) | 4 appels (`kola-cmds.txt:219`, :380, :383, :402), environ 45 à 59 s chacun. Deux bloquants manqués, couverts depuis par `porte.py` et `fini.py` | Garder ; seul le relevé des polices change (D157) | D145, D147, D150, D151 |
| `references` | `parcours.py:3416` ; `diriger.md:220` ; `design/savoir/images-et-sources.md:61` | 7 812 o (:1461) | 5 appels, dont l’aide (`kola-cmds.txt:35`, :38, :41, :47). Openverse 429 déclaré dans la trace | Garder ; pas de baisse du délai (voir v4) | D146 |
| `critique` | `parcours.py:3430` ; `design/produit/finition.md:55` ; `parcours.py:2158` | 2 196 o (:1944) | jamais appelé | Garder à la demande : facultatif, seulement si un second agent est possible | D156 |
| `recette` | `parcours.py:3434` ; `SKILL.md:180` ; `references/recettes.md` lu par `parcours.py:2269` | 387 o (:2272) | jamais appelé ; l’agent a ouvert directement `references/recettes.md` (`kola-calls.txt:75`, :78-79) | Garder : raccourci vers la même source, sans copie du texte | D151 (correction de `recettes.md:379` au lot 5) |
| `tirage` | `parcours.py:3436` ; `diriger.md:217` | 1 133 o (:2305) | 1 appel (`kola-cmds.txt:29`) | Garder tel quel, décision déjà prise | D141, D156 |
| `chantier` | `parcours.py:3440` ; `scripts/README.md:37` | 4 710 o (:2772) | 1 appel (`kola-cmds.txt:29`) | Garder tel quel, décision déjà prise | D141, D156 |
| `leviers` | `parcours.py:3445` ; `diriger.md:256` | 2 156 o (:2351) | 1 appel (`kola-cmds.txt:101`) | Garder tel quel, décision déjà prise | D141, D156 |
| `typo` | `parcours.py:3447` ; `design/savoir/composition.md:72` ; message `parcours.py:3473` | 1 473 o (:2207) | 2 appels (`kola-cmds.txt:179`, :336). « nothing to correct » (`kola-assistant.txt:315`) ; plus loin, « L’outil de correction orthographique a échoué » (:334), cause non enregistrée | Garder. Le message distingue mal zéro correction et page sans `lang="fr"` (`parcours.py:2207`) ; rien ne prouve que ce soit la cause à Kola, donc pas de changement | — |
| `identite` | `parcours.py:3449` ; `design/savoir/identite.md:37` ; `scripts/test_parcours.py` | 3 290 o (:2653) | jamais appelé : le brief était une page web | Garder à la demande, pour les identités de marque | — |
| `icones` | `parcours.py:3454` ; `design/savoir/gout-et-tendances.md:75` | 1 222 o (:2245) | jamais appelé | Garder à la demande ; en cas de réseau coupé, indique déjà de dessiner l’icône ou de s’en passer (`parcours.py:3479`) | — |
| `trace` | `parcours.py:3456` ; `SKILL.md:134` ; `agent/repondre.md:48` | 985 o (:3361), plus les contrôles qu’elle appelle | 2 appels, dont l’aide (`kola-cmds.txt:289`, :436) | Garder | D140, D147, D150, D151 |

## Détail de D159 — fichiers du paquet

| Fichier | Taille | Grep (paquet) | Kola V1.8 | Proposition | Décisions |
|---|---:|---|---|---|---|
| `scripts/read_route.py` | 69 578 o | `SKILL.md:9`, :42 ; `scripts/test_read_route.py` | 31 mentions (`kola-cmds.txt:11`…:275). A essayé `--fichier` avec des routes seules (:254), puis a redirigé la sortie (:275) | Garder. L’erreur dit déjà « --fichier s’emploie avec --tronc MODE ou --etape NOM » (`read_route.py:1132-1133`) ; la redirection donne le même fichier. `--trouver` reste à la demande (D103) | D103, D138 |
| `scripts/planche.py` | 8 432 o | `design/direction/diriger.md:225` ; `design/produit/finition.md:47` ; `scripts/parcours.py:74`, :2159 ; `scripts/test_regard.py:2` | 3 planches et l’aide (`kola-cmds.txt:50`, :67, :209, :376) | Garder. Pas un doublon des planches internes de `parcours.py` : sert à comparer plusieurs pages et les variantes d’atelier | D136, D143 |
| `scripts/regard.py` | 50 857 o | `SKILL.md:168`, :176 ; `scripts/parcours.py:33`, :1869 ; `scripts/test_regard.py` | lancé par `verifier` ; la carte d’attention a montré au constructeur que la photo captait 36 % contre 4 % pour le titre (`kola-assistant.txt:473`) | Garder, contraste compris. Le fichier signale déjà que la carte est une approximation (`regard.py:830`) | D97 |
| `scripts/check_render.py` | 95 498 o | `SKILL.md:106` ; `design/direction/boucle.md:22` ; `scripts/parcours.py:1860` ; `scripts/porte.py:505` ; `scripts/test_check_render.py` | 4 appels (`kola-cmds.txt:133`, :339, :342, :386), dont deux avec des options refusées | Corriger les options (D158), garder le reste. Les débordements qu’il n’isole qu’un par un sont listés par `porte.py` (`dg-v4/outils/RESULTATS.md`, constat) | D145, D150, D152 |
| `scripts/README.md` | 8 448 o | `README.md:98` | ouvert 1 fois (`kola-calls.txt:21`) | Garder à la demande ; aucun renvoi ajouté | D151 |
| `scripts/journal_mobilisation.py` | 19 354 o | `scripts/check_render.py:1396` ; `scripts/read_route.py:1316` ; `scripts/test_journal_mobilisation.py:14` | inactif sans `DG_JOURNAL` | Garder passif jusqu’au lot 6 | D144 |
| `scripts/build_core.py` | 14 532 o | `SKILL.md:14` ; `scripts/validate_all.py` ; `scripts/test_core_budget.py:13` | jamais lancé | Garder : contrôle rapide de chaque décision | D139 |
| `scripts/reference.py` | 5 368 o | `scripts/validate_structure.py:63`, :1377 ; `scripts/test_audit_regressions.py:1390` | jamais lancé | Garder : génère `guides/reference.md`, à régénérer si D158 est retenu | — |
| Validateurs : `scripts/validate_all.py`, `validate_design_governance.py`, `validate_reading_map.py`, `validate_structure.py`, `validate_supports.py` | 26 193 ; 31 245 ; 43 176 ; 94 440 ; 4 690 o | `scripts/validate_all.py:302-321` ; `scripts/validate_supports.py:12` | jamais lancés | Garder les contrôles de maintenance ; sorties prévues de D144 seulement au lot 6 | D138, D143, D144 |
| `gouvernance/outils/validate_contracts.py` | 27 908 o | `design/savoir/images-et-sources.md:46` ; `scripts/validate_all.py:307` ; `scripts/test_audit_regressions.py:792` | jamais lancé | Garder jusqu’au lot 6 | D144 |
| `gouvernance/outils/validate_run_card.py` | 67 525 o | `references/examples.md:5` ; `references/machine_projection.md:10` ; `scripts/validate_all.py:306` | jamais lancé | Garder jusqu’au lot 6 | D144 |
| Sept tests `scripts/test_*.py` | 438 993 o au total | `scripts/validate_all.py:315-320` ; liste dans `scripts/README.md:17` | jamais lancés | Garder tous : `test_audit_regressions.py` 84 464 o, `test_check_render.py` 74 076 o, `test_core_budget.py` 79 779 o, `test_journal_mobilisation.py` 12 799 o, `test_parcours.py` 112 337 o, `test_read_route.py` 50 814 o, `test_regard.py` 24 724 o | D144 |
| `supports/generer.py`, `supports/preparer_police.py` | 21 772 ; 3 105 o | `scripts/validate_supports.py:21` ; `supports/README.md:29-31` | jamais lancés | Garder : fabrication des supports pour les personnes ; sortie éventuelle au lot 6 | — |

## Détail de D159 — outils v4 encore sans décision

Tous sont dans `_carnet_hark/1-vivant/dg-v4/outils/` et y restent. Aucun n’a été lancé par Kola V1.8 (`kola-cmds.txt` ne montre que les quatre scripts V1.8 ci-dessus). La garde après coup a lancé le tribunal v4 sur le livrable (`gardes/garde-V18.log`). Proposition pour chacun : ne pas copier, 0 o.

| Outil v4 | Taille | Grep | Preuve de run et raison | Décisions |
|---|---:|---|---|---|
| `controle.py` | 17 603 o | `dg-v4/outils/controle.py:2` ; `tri/greffes-v4.md:23` | Tribunal qui enchaîne une dizaine d’outils, dont plusieurs hors paquet. `parcours.py trace` donne déjà le verdict machine et les commandes manquantes | D147, D148, D150, D151 |
| `detecteur.py` | 21 785 o | `detecteur.py:2` ; `dg-v4/outils/MODE-EMPLOI.md` ; `decisions.md:122` | À Kola V1.8, une seule alerte : `og:image` et favicon absents (`garde-V18.log`). Plusieurs contrôles restent en essai, avec de faux positifs. Candidat hors paquet si un run montre une marge mobile trop faible | D62, D65 |
| `etats.py` | 10 202 o | `etats.py:2` ; appelé par `scripts/porte.py:731-739` s’il est présent | Aucune alerte d’état sur Kola V1.8. Son absence est déjà ignorée par le verdict. Le copier ajouterait des états provoqués (formulaire, réseau, sans JS). Candidat hors paquet pour un brief d’application | D83, D147 |
| `fidelite.py` | 4 256 o | `fidelite.py:2` ; `tri/savoirs-depot.md:143` ; `decisions.md:169` | Répond « fidèle » même quand une section a disparu (`tri/inventaire.md:236`). `parcours.py captures --contre` fait déjà la comparaison (`kola-cmds.txt:179`) | D83, D101 |
| `portee.py` | 17 259 o | `portee.py:2` ; `tri/greffes-v4.md:19` ; `tri/inventaire.md:192`, :222 | A annulé des réparations sur Kola B ; correction seulement partielle, 4 bloquants restent (`defauts-harnais.md`, n°1). Utile seulement en retouche ; Kola V1.8 était une page neuve | D68 |
| `finition.py` | 19 995 o | `dg-v4/outils/finition.py:2` | Finition par lots liée à `controle.py`, `duel.py` et `portee.py`. Doublon de `parcours.py finition` et de `design/produit/finition.md` pour ce paquet | D87, D152, D156 |
| `savoir.py` et `declencheurs.tsv` | 10 305 + 7 306 o | `savoir.py:2` ; `decisions.md:156`, :171 | Appelé par `controle.py` ; ses déclencheurs pointent vers des fiches v4. Effet non prouvé selon D103 | D88, D94, D103 |
| `jurisprudence.py` | 7 682 o | `jurisprudence.py:3` ; importe `controle` ; `decisions.md:156` | Tenue des cas entre les tâches ; éprouvé seulement en recette (D101, D103) | D88, D95, D103 |
| `compteur.py` | 7 736 o | `compteur.py:2` ; `dg-v4/outils/RESULTATS.md` ; `decisions.md:165` | Mesure détaillée seulement sur les traces Claude Code. Retiré de la boîte de l’agent par D97 ; le coût reste mesurable hors paquet à la phase 8 | D5, D56, D97 |
| `amplitude.py` | 5 681 o | `amplitude.py:2` ; `decisions.md:150` | Mesure de banc après les verdicts, hors run. Reste disponible hors paquet pour la phase 8 | D82 |
| `planche.py` (v4), `planche_ecrans.py` | 2 225 ; 1 663 o | en-têtes des deux fichiers ; `decisions.md:152` | Le premier écrit sous `/workspace/work/e7` et efface un dossier ; le second suppose `esquisses/A.html`, `B.html`, `C.html`. Outils de banc. Le `planche.py` de V1.8 couvre le run | D84, D136 |
| `couverture.py`, `fiches.py` | 3 133 ; 3 341 o | en-têtes des deux fichiers ; `decisions.md:74` | Contrôlent `coeur/index.txt`, `carte/couverture-fiches.md` et les micro-fiches v4, absentes du paquet | D42 |
| `read_route_fiches.py` | 1 059 o | `read_route_fiches.py:1` | Greffon pour lire `FICHE#section` dans les fiches v4. À revoir seulement si le lot 5 reprend ces fiches (`tri/inventaire.md:191`) | D50 |
| `references_timeout.py` | 1 526 o | `references_timeout.py:2` ; cibles actuelles `scripts/parcours.py:1055`, :1062, :1399 | Baisse le délai de 30 s à 15 s, après 91 s perdues au banc étape 3. À Kola V1.8, les 3 sites ont été capturés en 29,1 s (`kola-calls.json`, appel 34), et le délai déjà là ne montre pas de perte. Ne pas appliquer le greffon | — |
| `verif_mode_emploi.py` | 1 629 o | `verif_mode_emploi.py:2` | Vérifie `MODE-EMPLOI.md` de la v4. `scripts/reference.py --verifier` garde déjà l’aide des outils V1.8 | — |

Les 14 tests, 140 fixtures, 2 gabarits et les documents de ce dossier v4 suivent les outils auxquels ils servent : non copiés, conservés. `MODE-EMPLOI.md` et `RESULTATS.md` restent des preuves du carnet.

## Choix ouverts pour Junior

- D157 : corriger le comptage des polices (+1 761 o hors test, proposition complète dans `D157.md`), ou seulement changer le message qui a trompé l’agent.
- D158 : ajouter l’alias et le message d’erreur de `check_render.py` (+457 o hors test), ou passer ce point en journal seul dans D159 pour économiser une décision. C’est le changement le moins important des deux : l’agent a trouvé les bonnes options lui-même.
- D159 : un seul journal, recommandé, pour tout ce qui ne change pas le paquet.
