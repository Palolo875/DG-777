# Architecture de DG, v3 figée (28/12/2026)

Dessin : `architecture-v3-figee.png` (régénérer : `python3 architecture-v3-figee.py`, matplotlib).
Origine : assemblage par mode proposé par Hark (27/12 23h50) sur les six pièces figées de `architecture-ideale-2026-12-27-soir.md`, corrigé en deux tours par Junior (28/12 00h05 et 01h20). Junior : « Après ça, je figerais le dessin. Une v3 t'apprendra moins qu'un premier run réel. »

## Principe
Deux piliers, la vérité prime (libellé proposé par Junior ; D66 dit « égaux » : amendement à confirmer). Six pièces, trois modes. La constitution choisit le mode et annonce son coût.

## Les trois modes
- **Retouche (R)** : mini-contrat (ce qui change, ce qui ne bouge pas, faits marqués, aucun prix ni avis ajouté), changement minimal. Saute l'étape 3 (direction artistique) et l'étape 5 (finition). Œil neuf seulement si la composition change.
- **Simple (S)** : un concept construit.
- **Pistes (P)** : 3 esquisses 390 / 1440 à l'étape 3 ; la personne choisit sur un dessin.

## Le chemin (étiquettes = modes qui passent)
1. Constitution (≈ 2 Ko, toujours lue) — R S P.
2. Sujet + contrat — R S P. S, P : faits fourni / sourcé / supposé, contrat 5 lignes. R : mini-contrat.
3. Direction artistique — S P. Références, version « toute IA » + clichés, 3 concepts divergents ; S en construit un, P montre 3 esquisses.
4. Construction — R S P. S, P : états vide, erreur, chargement, mouvement réduit. R : changement minimal.
5. Tribunal — R S P. Machine : bloquants, ≤ 3 tours ; œil neuf : ≤ 3 défauts ; la machine repasse. Encore bloquant après 3 tours → sortie ÉCHEC (livré avec ÉCHEC déclaré). La personne n'intervient pas ici.
6. Finition — S P. Détail signature, lots au symptôme, un tour ; un lot qui casse est annulé.
7. Contrôle final : la machine repasse — R S P. Bloque → repli sur la version d'avant finition ; passe → livraison ; bloque encore → ÉCHEC.
8. Livraison — PROUVÉ / NON VÉRIFIÉ / ÉCHEC + suppositions. La personne juge le goût ; chaque demande = choix ou réparation.
Hors run : jurisprudence (cas → catégorie juste / métier / contexte / goût ; « juste » devient contrôle dès 1 cas reproductible ; métier / contexte à 3 cas, 2 briefs, 2 personnes ; goût jamais promu ; inutile en 20 runs → expire). Elle nourrit la machine (nouveaux contrôles) et le savoir servi (nouveaux exemples).

## Ce qui existe / ce qui reste à écrire
- Existe : machine (porte.py, detecteur.py, asserts, compteur), constitution v1.1 (à revalider avec D66).
- À écrire : œil neuf (agent séparé, voit les captures, pas le raisonnement) ; déclencheurs du savoir servi. Tant que l'œil neuf n'existe pas, tout ce qu'il devait juger sort NON VÉRIFIÉ.

## Règle de fond (Junior, 28/12 00h05)
Chaque pièce se juge avec et sans elle, dans l'ensemble, pas seulement contre le modèle seul. Le modèle seul reste le témoin de l'ensemble. Proposition de Hark pour le coût : retirer par groupes d'abord, puis pièce par pièce seulement dans le groupe qui compte.
Conséquence : le banc 9 (C contre A) dit si la constitution aide en solo, pas si elle apporte aux autres pièces.

## Premier run réel (proposé, non lancé)
Junior (01h20) : commencer petit, constitution + machine, sur cinq ou six retouches, contre le modèle seul ; ajouter ensuite l'œil neuf.
Proposition de Hark (attente feu vert) : 2 bras (modèle seul / constitution + machine) × 6 retouches = 12 runs ; chaque retouche porte un piège de fait (teste le mini-contrat) ; pages de départ : celles des bancs 6 et 7. Aucun run sans feu vert de Junior et vérification de billing_status.

## Historique des corrections
- 28/12 00h05 (v1 → v2) : contrôle final après finition ; Retouche garde un mini-contrat et saute 3 et 5 (pas 2 et 3) ; chaque mode a son chemin ; esquisses revenues ; sortie ÉCHEC ; « deux piliers, la vérité prime » ; règle avec / sans ; pointillé bleu ne traverse plus « La personne ».
- 28/12 01h20 (v2 → v3) : repli après le contrôle final ; « la personne tranche » retiré du tribunal ; Construction distingue S, P de R, mouvement réduit revenu.
