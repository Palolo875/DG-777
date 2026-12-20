#!/usr/bin/env bash
# Prépare le bras « DG amélioré » du palier 1 (test de fumée). Ne modifie ni main ni la V1.8.
# Usage (depuis la racine du dépôt, branche carnet-hark) : bash _carnet_hark/banc/palier1/preparer.sh [/tmp/p1]
set -euo pipefail
RACINE=$(git rev-parse --show-toplevel)
BASE=${1:-/tmp/p1}
SKILL="$BASE/dg-run/.claude/skills/dg"
rm -rf "$BASE"; mkdir -p "$SKILL" "$BASE/dg-run/livrable"
# 1. Savoir V1.8 (lu seulement par les routes de l'index) : paquet R2026-11-25k, sans son SKILL.md
git -C "$RACINE" show origin/claude/chat-session-bfv0no:Design_Governance_V1_GITHUB_R2026-11-25k.zip > "$BASE/v18.zip"
unzip -q "$BASE/v18.zip" -d "$SKILL"
rm -f "$SKILL/SKILL.md" "$BASE/v18.zip"
# 2. Cœur DG amélioré + outils du carnet dans scripts/
cp "$RACINE/_carnet_hark/coeur/SKILL.md" "$SKILL/SKILL.md"
cp "$RACINE"/_carnet_hark/coeur/outils/{porte,refs,mesure,medianes,compteur}.py "$SKILL/scripts/"
python3 -c "import numpy, PIL" 2>/dev/null || pip install -q numpy pillow  # parcours.py finition, branché dans porte.py
# 3. Garde-fous
if find "$SKILL" -iname '*carnet*gout*' | grep -q .; then echo "Carnet_de_gout présent : ARRÊT"; exit 1; fi
python3 -c "import playwright" 2>/dev/null || { pip install -q playwright && python3 -m playwright install --with-deps chromium; }
( cd "$SKILL" && python3 scripts/read_route.py SAVOIR/TYPE >/dev/null && echo "read_route : OK" )
echo "Prêt : agent dans $BASE/dg-run (vide sauf .claude/ et livrable/), skill dans $SKILL"
