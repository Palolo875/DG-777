# Lire ici : où est quoi (tri du 27/12/2026, retri du 28/12/2026)
Pour reprendre : ce fichier, puis le premier POINT de 1-vivant/REPRISE.md, puis 1-vivant/decisions.md.
Critère du tri (Junior, 27/12 13h06) : ce qui est utile pour bâtir la meilleure version de DG. Rien n'est supprimé : tout a été déplacé (git mv), l'historique suit (`git log --follow`).

## 1-vivant/ : ce qu'on lit pour avancer
- **plan-v3-2.md : plan de travail, pièce par pièce (D74) ; suivre son tableau « Suivi »**
- **trouvailles.md : registre de tout ce qui sert DG (pièce par pièce, où, preuve, statut), D73**
- REPRISE.md (point de reprise), carnet.md, decisions.md (registre D1-D74)
- ideal.md, couches-v0.md, dg-cible-v0.md (architecture)
- asserts.md, critere-reussite.md, grille-5-axes.md, corrections-junior.md (future mémoire de goût)
- propositions/ : **architecture-v3-2-2026-12-28.md (base actuelle, D71, sur la v3.1)** ; architecture-v3-1-figee-2026-12-28.md + architecture-v3-1.png (D68) ; **constitution-v1.5.md (actuelle, D72)** ; arbitrages-conflits-2026-12-29.md (D72) ; constitution-v1.4.md (D71) ; constitution-v1.3.md (D70) ; constitution-v1.2.md ; architecture-v3-figee-2026-12-28.md (D67) ; constitution-v1.1.md ; architecture du 27/12 (texte + schéma), non tranchée ; architecture-ideale-2026-12-27-soir.md (discussion du soir, D66, pièces 1 à 6) ; constitution-v0.md
- dg-v4/ : l'ancien coeur/ (SKILL, 12 fiches, outils, 75 fixtures)

## 2-sources/ : la matière où l'on puise
- Design_Governance_V1_LOCAL_R2026-11-25k.zip (V1.8, copié depuis claude/livraison) et Design_Governance_V1_GITHUB_R2026-11-15k.zip (V1)
- reserve-composition-finition.md (et dg-v4/reserve-v18.md), sources-junior/, recherche-2026.md
- tri-v18.md, inventaire-v18.md, inventaire-reste-23-12.md
- references/ (9 références de Junior, 28/12, avec lecture) ; v18-plafond/ (extrait V1.8 : recettes, principes PNG, images-et-sources, formes, finition)
- notes-integrite.md, contre-verification-2026-12-23.md, audit-sources-2026-12-23.md (remontés des archives le 28/12)
- I3-studio, I9-apprendre, revue-convergence, discussion-pipeline-composition, recherche-da-polish, vercel-command

- lectures-2026-12-27/ : 4 lectures critiques du 27/12 (2-sources, DG v4, V1.8 savoir et système)

## 3-preuves/ : ce qui a été mesuré
- RESULTATS-bancs.md : un banc par ligne
- test-logo/ : test d'échange du 27/12 (21 pages masquées, masque.py)
- bancs/ (l'ancien banc/), microtest/, jugement-aveugle/

## 4-archives/ : fini, gardé
- carte/ : coupes-*, test-agent-neuf-*, verif-*, relecture-129, plan-d62, propositions, écarts, anciens index, notes et audits
- historique/ : journal-projet.md, archive/, sauvegarde-hark/ (PAS un doublon : 47 fichiers sur 85 sont uniques, dont les prompts A4 et A5 ; ne rien retirer) ; v4/ : phrases-dxx.md, couverture-fiches.md (28/12)

## Le meilleur pour DG
- Contrôle : dg-v4/outils/detecteur.py, porte.py, fixtures/ ; 1-vivant/asserts.md
- Dans le zip V1.8 : parcours.py, references/recettes.md (25 recettes), principes.py + 6 PNG (exemples annotés)
- dg-v4/reserve-v18.md, 1-vivant/corrections-junior.md, 2-sources/recherche-2026.md, 2-sources/sources-junior/
- 3-preuves/RESULTATS-bancs.md

## Chemins changés
- coeur/ → 1-vivant/dg-v4/ ; banc/ → 3-preuves/bancs/ ; carte/ → éclaté (voir ci-dessus).
- Les scripts (preparer.sh, couverture.py) ont été mis à jour. Les chemins cités dans les textes (REPRISE, carnet, décisions) gardent les anciens noms : lire avec la table ci-dessus.
