#!/usr/bin/env bash
# Remettre un bac à sable neuf en état de faire tourner les outils et les recettes de DG (31/12/2026, D88).
# Usage : bash _carnet_hark/1-vivant/MISE-EN-ROUTE.sh   (depuis la racine du clone, branche carnet-hark)
set -euo pipefail
R=$(git rev-parse --show-toplevel)
pip install -q playwright pillow numpy
python3 -m playwright install --with-deps chromium
# check_render.py et parcours.py de V1.8 (lus par porte.py dans /tmp/v18/scripts) : zip V1.8 du dépôt
# (2-sources/Design_Governance_V1_LOCAL_R2026-11-25k.zip). Le zip de main (…GITHUB_R2026-11-15k) est la V1.0.0.
ZIP="$R/_carnet_hark/2-sources/Design_Governance_V1_LOCAL_R2026-11-25k.zip"
test -s "$ZIP" || { echo "paquet V1.8 absent : $ZIP"; exit 1; }
rm -rf /tmp/v18s && mkdir -p /tmp/v18s
unzip -q "$ZIP" -d /tmp/v18s && ln -sfn /tmp/v18s /tmp/v18
grep -q "V1.8" /tmp/v18s/CHANGELOG.md || { echo "le zip extrait n'est pas V1.8"; exit 1; }
cd "$R/_carnet_hark/1-vivant/dg-v4/outils"
python3 savoir.py verifier
echo "Prêt. Recettes : test_controle.py, test_finition.py, test_savoir.py, test_portee.py, test_sujet.py, test_reparations.py."
echo "Pour reprendre : 00-LIRE-ICI.md, puis le premier POINT de 1-vivant/REPRISE.md."
