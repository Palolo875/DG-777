# Comment reprendre

Sauvegarde du 2/1/2027 : propositions argumentées D136–D169, plans de lots, audit de couverture et rapport de phase 7. **Hors du paquet agent** (`../base-v18/`) : jamais chargé par l'agent. Ces documents conservent parfois le statut qu'ils avaient au moment de leur rédaction ; pour les décisions appliquées, voir [decisions.md](../../_carnet_hark/1-vivant/decisions.md) et [REPRISE-V18.md](../REPRISE-V18.md). Les chemins absolus cités désignent la machine de travail d'origine. Autres documents existants : `../tri/`, `../phase8/`, `../A-FAIRE-lot2.md`.

## État
Lots 1–6 clos et publiés (D136–D166). Phase 7 terminée : base saine. D167 appliquée ([réalignement](D167.md)). D168 appliquée ([titre qui nomme l'offre et commande préparée](D168.md)). **D169 appliquée** ([rompre l'ordre, garder les fonctions du genre](D169.md) ; trame seule, brief sans données inchangé) ; prochaine décision : **D170**. Ensuite : phase 8, qui exige l'accord de Junior pour les runs payants ; partir de `../base-v18/` ou d'un zip Local. Test de l'agent neuf : sauté par choix de Junior ; build GitHub reporté à une livraison GitHub (D167).

## Méthode (workflow v2)
a. Partir du dépôt et combler les manques par des recherches datées.
b. Écrire une proposition argumentée : preuves grep, coût en octets, ce qu'elle retire et ajoute, critère, décisions liées, « Et si on faisait mieux ? ».
c. Faire contre-lire par Bot Review.
d. Obtenir l'accord de Junior, fichier en main.
e. Tester d'abord, appliquer partout, puis lancer les contrôles rapides un par un ; corriger ou revenir en arrière à chaque régression.
f. Tracer la décision dans `decisions.md` et `REPRISE-V18.md`.
g. Un commit par décision, publié sans force ; vérifier que l'arbre en ligne égale l'arbre local.

## Règles
Garder ou corriger les règles utiles de V1.8 ; déplacer les redondantes vers les fichiers à la demande (`../base-v18/agent/regles-conservees.md`), sans jamais les supprimer. Les originaux sortis du paquet sont conservés dans `../hors-agent/`. Aucun run payant et aucun push sans l'accord de Junior.

## Contrôles
Depuis `_travail_v18/base-v18/scripts/`, avec `python -B`, un par un : `build_core.py --check`, `validate_structure.py`, `validate_reading_map.py`, `validate_supports.py`, `validate_design_governance.py`, `validate_all.py --rapide`, `test_core_budget.py`, `test_read_route.py`, `test_audit_regressions.py`, `test_journal_mobilisation.py` ; vérifier que les décisions sont consécutives et lancer `git diff --check`.

Tests longs, seulement en fin de lot : read_route, parcours, audit, check_render, regard, via [outils/run-tests-longs.py](outils/run-tests-longs.py) (adapter ses chemins fixes, décrits en tête). À `81a086f`, tous verts : 107 / 233 / 198 (dont 1 sauté) / 265 / 42.

Tailles et plafonds après D169 (octets) : SKILL 32 231/33 000 ; DIRECTION tronc 37 930/39 000 ; ESQUISSES 20 889/27 000 ; CONSTRUCTION 27 679/29 000 ; STANDARD 7 796/7 800 ; ITER 6 200/6 300 ; LITE 8 835/8 900 ; SYSTÈME 8 555/8 600. 153 fichiers (manifeste 153/159).

## Index
| Fichier | Sujet |
|---|---|
| [D136](D136.md) | Remise en ordre du lot 1 |
| [D137](D137.md) | Fiche de direction et matière sans photo |
| [D138](D138.md) | Taille cible de la lecture obligatoire |
| [D139](D139.md) | Profils STYLE, CFT-02 et TENSION |
| [D140](D140.md) | Livraison : trace de l'agent ou note.py |
| [D141](D141.md) | Tirage, chantier et leviers |
| [D142](D142.md) | Juxtaposition ou transposition |
| [D143](D143.md) | standard.md et les 6 planches de principes |
| [D144](D144.md) | Trace complète conservée |
| [D145](D145.md) | Copie des outils du contrôle final |
| [D146](D146.md) | Seuils de porte.py |
| [D147](D147.md) | Ligne de verdict machine |
| [D148](D148.md) | note.py |
| [D149](D149.md) | verite.py |
| [D150](D150.md) | Empreinte et bloquants masqués (limites de D147) |
| [D151](D151.md) | Où nommer les commandes du contrôle final |
| [D152](D152.md) | Retour à la dernière version saine |
| [D153](D153.md) | Photo à 120 px (D80) et défauts mobiles |
| [D154](D154.md) | Marquage des faits et registre D131 |
| [D155](D155.md) | Le dispositif n'est pas seulement une disposition du premier écran |
| [D157](D157.md) | Comptage des polices des feuilles CSS locales |
| [D159](D159.md) | Aligner deux phrases sur le comportement réel du paquet |
| [D160](D160.md) | Report de l'échéance de CONVERGENCE |
| [D161](D161.md) | Dessin honnête d'un produit physique sans photo |
| [D162](D162.md) | Palette de moyens sans photo, à la demande |
| [D163](D163.md) | Lot 6 : sauver les pépites avant toute sortie du paquet |
| [D167](D167.md) | Réaligner les mentions périmées après le lot 6 (appliquée) |
| [D168](D168.md) | Titre qui nomme l'offre et commande préparée (appliquée) |
| [D169](D169.md) | Rompre l'ordre, garder les fonctions du genre (appliquée : trame seule ; brief sans données rejeté) |
| [lot2-plan.md](lot2-plan.md) | Lot 2 : vérité et finition |
| [lot3-plan.md](lot3-plan.md) | Lot 3 : idée et divergence |
| [lot4-plan.md](lot4-plan.md) | Lot 4 : outils |
| [lot5-plan.md](lot5-plan.md) | Lot 5 : savoir restant |
| [lot6-plan.md](lot6-plan.md) | Lot 6 : sortie de fichiers du paquet après sauvegarde |
| [audit-pistes.md](audit-pistes.md) | Audit de couverture des pistes d'amélioration |
| [phase7-verification.md](phase7-verification.md) | Vérification de la nouvelle base |
| [outils/run-tests-longs.py](outils/run-tests-longs.py) | Lanceur des tests longs de fin de lot |

Les journaux D156, D158 et D166 ont été traités avec les propositions des lots concernés ; voir leurs plans et `decisions.md`.
