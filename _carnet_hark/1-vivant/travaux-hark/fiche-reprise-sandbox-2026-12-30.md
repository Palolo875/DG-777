# Fiche de reprise — 30/12/2026 20h50 WAT

Copie de secours pour reprendre vite. L'état vivant reste `1-vivant/REPRISE.md` (premier POINT : 30/12 15h45) et `1-vivant/plan-v3-2.md`.

## Où en est le dépôt
- Dépôt `Palolo875/DG-777`, branche `carnet-hark`, tête **aa4b49b** (D86, pièce 8), poussée.
- Plan v3.2 : pièces **0 à 8 faites** (D75 à D86). Recettes toutes vertes au dernier état, dont `test_oeil` 15/15 et `test_duel` 19/19.
- **Prochaine : pièce 9 (finition, repli)** — proposition demandée à Marco le 30/12 15h41 (« J'envoie la pièce 9, finition et repli, en revue ? »), **pas encore de réponse**. Rien de rédigé, rien versé.
- Ensuite : pièce 10 (savoir servi).
- Épreuve du juge préparée à sec dans `3-preuves/bancs/etape11-chemin-studio/epreuve-oeil/` ; dossiers hors dépôt `/workspace/work/e11/epreuve-oeil` (52 dossiers d'agents, ~63 Mo). **Non jouée** : feu vert et quota requis (~94 appels, 18 pages à marquer, 12 comparaisons pour Junior).
- Essai 1 Terrific Coffee préparé à sec : `3-preuves/bancs/etape11-chemin-studio/terrific/` ; données et photos hors dépôt (`/workspace/work/e11/terrific`). Références de Junior hors dépôt (`/workspace/work/e11/references-junior`).

## Quota (vérifié 30/12 20h45)
- Plan free. Journalier **100 % utilisé**, remise **31/12 03:32 WAT**. Mensuel 45 %, remise 28/01 03:11 WAT.
- Ne rien lancer de coûteux avant la remise. `billing_status` avant tout run.

## Sandbox (remis à zéro)
```bash
pip install --user playwright numpy pillow
python3 -m playwright install chromium
# libs Chromium sans root :
apt-get -o Dir::State=/tmp/apt/state -o Dir::Cache=/tmp/apt/cache update
apt-get -o Dir::State=/tmp/apt/state -o Dir::Cache=/tmp/apt/cache download libatk1.0-0t64 libxcomposite1 libxdamage1 libatspi2.0-0t64 ...
dpkg-deb -x /tmp/apt/archives/*.deb /tmp/libs   # LD_LIBRARY_PATH=/tmp/libs/...
# V1.8 :
git show origin/main:Design_Governance_V1_GITHUB_R2026-11-15k.zip > /tmp/v18.zip
# extraire vers /tmp/v18s ; DG_V18_SCRIPTS=/tmp/v18s/scripts
git config user.name Palolo875
git config user.email 216696607+Palolo875@users.noreply.github.com
```
Détail complet dans le POINT 30/12 15h45 de `REPRISE.md`.

## Règles de Marco (rappel)
- Un sujet à la fois ; **rien versé sans accord explicite** ; pas de push sans accord ; zéro run avant l'étape 11.
- Ne jamais ouvrir `Carnet_de_gout.md` ; ne jamais modifier `main` ni V1.8.
- Chaque pièce part en revue (rôle, apport, attendu, gains, pourquoi, alternatives, avis franc) ; Marco corrige ; on verse après accord.
- Rejouer toutes les recettes avant tout versement.

## Où sont les revues
`1-vivant/travaux-hark/revues/` : pièces 5, 6, 7 (v1 et v2), 8 (v1 et v2), telles qu'envoyées à Marco.

## Points ouverts (rappel)
1. Réponse à « pièce 9 en revue ? ».
2. Feu vert épreuve du juge et run essai 1 (après quota, `billing_status` d'abord).
3. Second juge pour le verdict (≥ 3 projets).
4. Mini-contrat Retouche : déclarer chaque changement hors zone (non acté).
5. Amendement D66 « deux piliers, la vérité prime » (non acté).
6. Recherche externe pour les pièces (proposée, non faite).
7. Pièce 6 : aire affichée de l'image forte ; sans-JS « contenu essentiel » ; seuils 0,20 et 60 % non prouvés.
8. Recettes porte / détecteur à rejouer (navigateur maintenant installé).
9. Étape 11 : duel du juge non scripté dans le banc ; prix affiché après clic non vu ; `--avant` en JS.
10. Purge de l'historique git (références) : non faite, sans accord.

## Mise à jour 31/12/2026 12h50 (tête f25a8fa)
- Fait aujourd'hui : D95-D104 (revue de trouvailles terminée). Revues : revues/revues-31-12-D99-D104.md.
- Bac à sable neuf : `bash _carnet_hark/1-vivant/MISE-EN-ROUTE.sh`. Si Chromium ne démarre pas (libatk manquant) : `python3 -m playwright install-deps chromium`. Exporter `DG_V18_SCRIPTS=/tmp/v18s/scripts` avant les recettes.
- Recettes : 12 (`test_*.py` dans dg-v4/outils). test_savoir prend ≈ 20 min : le lancer seul, en tâche de fond.
- Hors dépôt, volontairement : /workspace/work/e11/terrific (données réelles d'un tiers) ; /workspace/work/e11/epreuve-oeil (régénérable : `python3 3-preuves/bancs/etape11-chemin-studio/epreuve-oeil/epreuve.py preparer --sortie …`, nouvelle clé).
- Points ouverts : feu vert pour le test agent neuf, l'épreuve du juge et le run 2 (billing_status d'abord) ; second juge (≥ 3 projets) ; mini-contrat Retouche ; amendement D66 ; prix affiché après un clic ; `--avant` en JS ; purge de l'historique git (sans accord).
