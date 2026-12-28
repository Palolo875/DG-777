# Proposition : retri de 2-sources et 4-archives selon l'architecture du 27/12 (Hark, 27/12/2026 23h58)

Statut : APPLIQUÉE le 28/12/2026 (feu vert de Junior 10h27), avec corrections : I3-studio reste en 2-sources ; section 3 REFUSÉE (voir plus bas) ; ajouts 2-sources/references/ et 2-sources/v18-plafond/. Tag de retour : avant-retri-2026-12-28. Ancien statut : PROPOSITION, rien n'est déplacé. Junior (23h58) : « Écris et pousse ta proposition mais ne modifie pas encore. »
Base lue : carnet-hark 54fa625. Critère du tri d'origine (Junior 27/12 13h06) : utile pour bâtir la meilleure version de DG. Constat : le tri d'origine suit encore DG v4 ; l'architecture du soir (D66, pièces 1 à 6) déplace ce qui est utile.

## 1. Monter de 4-archives vers 2-sources
| Fichier | Raison |
|---|---|
| 4-archives/carte/notes-integrite.md | Extraits V1.8 gouvernance/integrite.md l. 19-42 : liste des faux-semblants (référence citée mais non observée, test non rejoué après modification, feedback invoqué sans artefact regardable…). Matière directe de la pièce 4 (œil neuf) contre le Design Theater. |
| 4-archives/carte/contre-verification-2026-12-23.md | Trous hors V1.8 encore ouverts (1.4.11 contraste non textuel, tu/vous, toasts, RTL, métadonnées ; 2.4.11 fait depuis D62 étape 2). Backlog vivant, pas de l'histoire. |
| 4-archives/carte/audit-sources-2026-12-23.md | Méthode du groupe témoin (D58) : un signe n'est actif que s'il est plus fréquent sur les sites IA que sur un témoin fait main. Utile au protocole d'admission de la pièce 6. |

## 2. Descendre de 2-sources vers 4-archives
| Fichier | Raison |
|---|---|
| 2-sources/phrases-dxx.md (81,8 Ko) | 429 phrases des 12 fiches DG v4 : atelier de v4, pas une matière où puiser. v4 a perdu (bancs 6 et 7). |
| 2-sources/couverture-fiches.md | Table de couverture des fiches v4 ; même raison. Le script couverture.py la lit : vérifier et mettre à jour son chemin au déplacement. |
| 2-sources/I3-studio.md | Hypothèse « du propre au niveau studio » issue du palier 1 (20/12), recouverte par la pièce 3 (direction artistique) figée le 27/12. |

Restent en 2-sources (avis : bien placés) : les deux zips V1.8 et V1, carte-DG-V1.8, tri-v18 et inventaire-v18 (carte de l'« or » V1.8 pour le pilier Design), recherche-2026, recherche-da-polish, I9-apprendre (pièce 6), reserve-composition-finition, vercel-command, revue-convergence, sources-junior/, sources-comparatif, inventaire-reste-23-12, discussion-pipeline-composition.

## 3. Retirer les doublons de 4-archives/historique/sauvegarde-hark/ (accord explicite requis)
- bancs-locaux-2026-12-22 (152 Ko) et bancs-locaux-2026-12-23 (4,0 Mo) : copies de 3-preuves/bancs/etape4-6 (déjà signalé dans 00-LIRE-ICI).
- dg_carnet/ (68 Ko) : vieilles versions du carnet, présentes dans l'historique git.
- Avant retrait : tag `avant-retri-2026-12-27` ; vérifier fichier par fichier que la copie existe bien dans 3-preuves ou dans git avant de retirer. Gain : ~4,2 Mo sur 4,6.

## 4. Ce qui manque (à ajouter, pas à déplacer)
- sources-comparatif-2026-12-27.md (1,3 Ko) résume sans garder les sources ; le score Rams vient d'un vendeur qui note le code, pas le rendu (à lire comme indice faible).
- Le marché converge vers « texte court + vérificateur » et DG est en retard sur le nombre de contrôles (10). Garder comme vivier de contrôles, avec date de lecture et licence : les règles d'Impeccable (détecteur + hook), le contrôle navigateur de Taste (gate), à côté de vercel-command. frontend-design est déjà copié dans 3-preuves/bancs/etape7/bras-F.

## 5. Après accord
1. Tag de retour. 2. `git mv` des sections 1 et 2 (historique suivi). 3. Chemins des scripts (couverture.py, preparer.sh) vérifiés. 4. Section 3 seulement sur accord séparé. 5. 00-LIRE-ICI.md et REPRISE mis à jour.

## Correction du 28/12/2026 (Hark)
La section 3 était fausse : sauvegarde-hark/ n'est pas un doublon. Comparaison md5 : 38 fichiers sur 85 seulement se retrouvent à l'identique dans 3-preuves. Uniques : bancs-locaux-2026-12-22/a4/prompt.txt et bancs-locaux-2026-12-23/a5/prompt.txt (prompts des bras A4 et A5), a5/test_shots.py, etape6/RESULTATS-provisoire.md, b6/page.py, captures a6 et p6 ; consigne-A6.txt et consigne-B6.txt diffèrent de 3-preuves/bancs/etape6/. Rien n'est retiré.
Fait : notes-integrite, contre-verification-2026-12-23, audit-sources-2026-12-23 → 2-sources/ ; phrases-dxx, couverture-fiches → 4-archives/v4/ (couverture.py mis à jour, 61/61, code 0).
