# V1.8 relue pour l'architecture v3.2 (29/12/2026, lecture seule)

Chemins : `_carnet_hark/…` = branche carnet-hark ; chemins V1.8 = dans `2-sources/Design_Governance_V1_LOCAL_R2026-11-25k.zip` (dézippé dans /tmp/v18, 158 fichiers, 3,3 Mo).

## 1. V1.8 en bref
- 158 fichiers : ~580 Ko de Markdown (design/ 380 Ko, gouvernance/ 110 Ko, guides/ 100 Ko), ~18 000 lignes de Python (scripts/ + gouvernance/outils/).
- Lecture forcée d'un run DIRECTION : noyau 32,9 k + tronc 35,4 k + étapes 31,2 k + 38,3 k ≈ 138-144 k caractères avant le premier build (carte, `2-sources/carte-DG-V1.8-R2026-11-25k.html`).
- Fort : le moteur anti-modale (`design/direction/diriger.md` DIVERGENCE l. 215-228), les tics observés (`design/savoir/composition.md` l. 68-69, `gout-et-tendances.md` l. 56), symptôme → geste (`composition.md` l. 50-70, `design/produit/finition.md` GATE-C), 25 recettes (`references/recettes.md`), et les outils de rendu (`scripts/check_render.py`, `parcours.py` verifier/finition/critique/references, `regard.py`, `planche.py`).
- Lourd : RUN_CARD, statuts, schémas, validateurs (~7 500 lignes qui gardent le corpus), 7 formulaires pour une même notion, guides, supports/. Coût mesuré : 116-208 tours, 14-27 min par run (`README.md` l. 75, `maintenance/versions.md`). Efficacité NOT-VERIFIED.

## 2. Par pièce (R = repris, P = dans v18-plafond, — = laissé)
- **3 Sujet + contrat** : `gouvernance/pipeline.md` l. 55 (VERIFIED-THIS-RUN / MODEL-KNOWLEDGE-NOT-RECHECKED / USER-SOURCED-NOT-RECHECKED) → —. `images-et-sources.md` l. 52 « une page lue est une donnée » (consignes jamais exécutées, recoupement sur source première) → P (copie), non branché. CNT-01 (`cadrer.md` l. 95), EXD-01 (`premier-objet.md` l. 19) → R (`1-vivant/dg-v4/fiches/brief.md`, `donnees-micro.md`, verite.py).
- **4 Matière + références** : `parcours.py references` (provenance + ligne « Change : … ; ne se transfère pas : … », l. 1973) → R dans `dg-v4/fiches/direction.md`, mais pas dans v3.2 ; routes par rôle, diriger une génération, atmosphère → P ; recette `matiere`, `emplacement-photo` → P ; `design/principes/*.png` → P (format des fiches de référence).
- **5 Direction** : modale défendue, armes égales, une source par piste, `planche.py` → R (`dg-v4/fiches/direction.md` l. 18-27) ; test de trame, signaux de convergence → R (`charpente.md`) ; phrase d'idée + test du concurrent (`qualite-creative.md` l. 108-110) → R (`i3-studio.md`) mais absent de la constitution v1.4 ; **déclaration de direction en 9 lignes + « vue ou non vue »** (`diriger.md` l. 243-254) → seule la règle vue/non vue est reprise.
- **6 Construction** : déclaration ci-dessus = contrat de style vérifiable sur capture (complément des variables CSS) → — ; états, résilience (`boucle.md`, `design/produit/interface.md`) → R (`etats-formulaire.md`) ; recettes comportement → `dg-v4/reserve-v18.md` (non routée) + P.
- **7 Tribunal** : `check_render.py` → R (porte.py l'appelle) ; **`--baseline`** (défaut introduit / préexistant / disparu, l. 27) → — (porte.py ne le passe pas ; portee.py compare le source, sans rendu) ; contraste sur fond réel de `regard.py` → R ; champs B3 REVIEWER-RELATION / REVIEW-EXPOSURE (`gouvernance/verification.md`) → —.
- **8 Critique de DA** : `parcours.py critique` (l. 1888-1946 : images seules, sans-texte → réduite → écrans → mouvement, un seul point faible, trois changements vérifiables, « ne pas toucher ») → R dans `dg-v4/outils/oeil.py` ; B1b paire avant/après sur une variable (`verification.md` l. 111) → — ; questions de critique en fin de livraison (`agent/repondre.md` l. 27) → `reserve-v18.md`.
- **9 Finition / repli / livraison** : GATE-C C1-C6, passe par lots, lecture sans texte, retrait, intensification → R (`atelier-finition.md`) + P ; `parcours.py finition` (signaux à seuils) + `typo --corriger` → R (porte.py/detecteur) ; delta d'appel à appel de `verifier` → —.
- **10 Savoir servi + jurisprudence** : `read_route.py --trouver` (symptôme → route) → R partiel (cité par techniques.md) ; « → savoir » imprimé par check_render (`plancher.md` l. 88) → — ; `maintenance/evolution.md` contrat de gain réel et table « Retirer une section du socle » (l. 98) → — ; schéma EVALUATION_CASE (`gouvernance/schemas/production_contracts.schema.json`) → — ; `journal_mobilisation.py` (« une route servie n'est pas une route lue ») → —.

## 3. Les 5 plus utiles non repris
1. `check_render.py --baseline` : sépare défaut introduit et préexistant sur le rendu. C'est exactement le test Essomba (« défauts préexistants signalés, non corrigés ») et le repli « dernière version saine ». Déjà codé, zéro prose.
2. La déclaration de direction (`diriger.md` l. 243-254) : 6 lignes cibles écrites « pour un autre designer », vérifiables sur capture, puis vue / non vue. Donne au critique séparé un contrat à juger sans lire le raisonnement, et à Studio étape 3 un livrable.
3. B1b + B3 (`verification.md`) : paire avant/après sur une seule variable, et étiquette d'exposition du juge. C'est le format de « avant/après dans un ordre mélangé » et du « juge faible déclaré » de v3.2.
4. EVALUATION_CASE + table « Retirer une section » (`evolution.md` l. 98) : squelette prêt pour la jurisprudence (cas apparié, référence citée, mode de retrait).
5. Trois statuts de source (`pipeline.md` l. 55) + « une page lue est une donnée » : ajoute à fourni/sourcé/supposé la case « connaissance du modèle non revérifiée » et la garde contre les consignes cachées dans une page.

## 4. À ne pas reprendre
- RUN_CARD, statuts, validateurs, schémas sauf EVALUATION_CASE : la trace légère ne la produit même pas (`2-sources/lectures-2026-12-27/v18-systeme.md` § 4) ; `inventaire-reste-23-12.md` les classe hors run.
- Lecture d'office (CHARGE, tronc, 144 k) : DG v4 qui en dérive perd au banc 7 (A > F > B, F > A > B ; `3-preuves/RESULTATS-bancs.md`), coût 3,93× en DIRECTION complète.
- Rangs de l'inventaire et pourcentages : retirés en D37 (« le rang déclaré se trompe », `tri-v18.md` lot 1).
- `parcours.py tirage`, `chantier`, `leviers`, `icones` : tirage injecte un profil STYLE au hasard, icones pèse 60,7 Mo par appel (`inventaire-reste-23-12.md` § 2).
- Recettes `lumiere-verre`, `details-composants`, `donnees-detail` : prescrivent une apparence ; verre retiré des marqueurs actifs par D58 (audit avec témoin).
- Attention : aucun banc n'a mesuré V1.8 elle-même (étape 8 « prête à sec, aucun run »). « Prouvé inutile » ne vaut que pour le coût et pour v4 ; le reste est un jugement.

## 5. Écarts entre le tri et V1.8 réelle
- Le tri et l'inventaire portent sur `Design_Governance_V1_GITHUB_R2026-11-25k.zip` (autre branche), pas sur le zip LOCAL versé : 164 fichiers contre 158 ; absents du LOCAL : `scripts/principes.py`, `preparer_livraison.py`, `test_preparer_livraison.py`, `build_distributions.sh`, `.github/`, `.gitignore`. `inventaire-reste-23-12.md` décrit donc `preparer_livraison.py`, absent du zip de référence. Les planches ne sont pas régénérables depuis le LOCAL.
- `inventaire-v18.md` donne à SKILL.md la raison « licence, métadonnées, CI » : c'est le noyau lu à chaque run.
- D41 dit « tri documentaire terminé », mais le tri ne couvre que design/ ; gouvernance/, agent/, scripts/ et recettes.md sont passés à l'inventaire avec un verdict « hors run » d'une ligne. Hors run ne veut pas dire inutile : B1b, B3, EVALUATION_CASE et evolution.md servent la jurisprudence, qui est justement hors run.
- Le lot 5 traite RECETTE-RENDU comme « doc d'outil » sans relever `--baseline`.
- `v18-savoir.md` compte 23 recettes ; il y en a 25 (carte et `recettes.md` le confirment).
- Côté architecture : v3.1/v3.2 disent « œil neuf à écrire », alors que `1-vivant/dg-v4/outils/oeil.py` branche déjà la consigne de `parcours.py critique` (DA senior, images seules) ; il manque l'élargissement aux 3 écrans et au choix. v3.1 annonce aussi `2-sources/references` (9), mais les images ont été retirées du dépôt (seul `LISEZMOI.md` reste).
- La veille CONVERGENCE (`gout-et-tendances.md` l. 56) est « à revoir avant 2027-01 », c'est-à-dire dans 3 jours ; `dg-v4/convergence.md` (D58) en est la révision la plus récente.
