#!/usr/bin/env bash
# Prépare le bras « DG amélioré » du palier 1 (test de fumée). Ne modifie ni main ni la V1.8.
# Usage (depuis la racine du dépôt, branche carnet-hark) : bash _carnet_hark/3-preuves/bancs/palier1/preparer.sh [/tmp/p1]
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
cp "$RACINE/_carnet_hark/1-vivant/dg-v4/SKILL.md" "$SKILL/SKILL.md"
cp "$RACINE"/_carnet_hark/1-vivant/dg-v4/outils/{porte,refs,mesure,medianes,compteur,oeil,controle,detecteur,verif_mode_emploi}.py "$RACINE/_carnet_hark/1-vivant/dg-v4/outils/MODE-EMPLOI.md" "$SKILL/scripts/"
# 2b. Fiches (routes de l'index du cœur, D50) et index long
mkdir -p "$SKILL/fiches"
cp "$RACINE"/_carnet_hark/1-vivant/dg-v4/fiches/*.md "$SKILL/fiches/"
cp "$RACINE/_carnet_hark/1-vivant/dg-v4/index.txt" "$SKILL/index.txt"
cp "$RACINE/_carnet_hark/1-vivant/dg-v4/reserve-v18.md" "$SKILL/reserve-v18.md"   # D58 : réserve, non routée
# 2c. Liste datée des marqueurs de vague (D35, [VEILLE 2026-12]) à côté de refs.py ; absente → arrêt (pas de repli sur V1.8)
cp "$RACINE/_carnet_hark/1-vivant/dg-v4/convergence.md" "$SKILL/scripts/convergence.md" || { echo "convergence.md absente : ARRÊT"; exit 1; }
python3 -c "import numpy, PIL, scipy" 2>/dev/null || pip install -q numpy pillow scipy  # parcours.py finition (porte.py) ; scipy : regard.py, appelé par parcours.py critique (oeil.py) — banc étape 2
# 2d. read_route.py accepte FICHE#section (greffon du carnet, banc étape 2) ; le lecteur V1.8 reste inchangé pour les codes
python3 - "$SKILL/scripts/read_route.py" "$RACINE/_carnet_hark/1-vivant/dg-v4/outils/read_route_fiches.py" <<'PY'
import sys,pathlib
r=pathlib.Path(sys.argv[1]); s=r.read_text(encoding="utf-8"); g=pathlib.Path(sys.argv[2]).read_text(encoding="utf-8")
a='code = executer("read_route", main, sys.argv[1:])'
assert a in s and '\nif __name__ == "__main__":' in s, "read_route.py V1.8 inattendu : ARRÊT"
s=s.replace('\nif __name__ == "__main__":', "\n"+g+'if __name__ == "__main__":',1).replace(a,'code = executer("read_route", _fiche_ou_main, sys.argv[1:])')
r.write_text(s,encoding="utf-8")
PY
( cd "$SKILL" && python3 scripts/read_route.py brief#fort-enjeu | grep -q "OWNER: fiches/brief.md" && echo "read_route FICHE#section : OK" ) || { echo "read_route FICHE#section : ÉCHEC"; exit 1; }
# 2e. parcours.py references : délai par adresse 15 s au lieu de 30 (greffon du carnet, chantier B, 23/12) ; V1.8 reste intact
python3 "$RACINE/_carnet_hark/1-vivant/dg-v4/outils/references_timeout.py" "$SKILL/scripts/parcours.py" || { echo "greffon references_timeout : ARRÊT"; exit 1; }
# 3. Garde-fous
if find "$SKILL" -iname '*carnet*gout*' | grep -q .; then echo "Carnet_de_gout présent : ARRÊT"; exit 1; fi
python3 -c "import playwright" 2>/dev/null || { pip install -q playwright && python3 -m playwright install --with-deps chromium; }
( cd "$SKILL" && python3 scripts/read_route.py --trouver typographie >/dev/null && echo "read_route --trouver : OK" )
# 4. Chaque renvoi FICHE#section de l'index existe
python3 - "$SKILL" <<'PY'
import re,sys,pathlib
k=pathlib.Path(sys.argv[1]); f={p.stem:set(re.findall(r"^## (\S+)",p.read_text(),re.M)) for p in (k/"fiches").glob("*.md")}
t=(k/"SKILL.md").read_text()+(k/"index.txt").read_text()
bad=[m.group(0) for m in re.finditer(r"([a-z0-9-]+)#([a-z0-9-]+)",t) if m.group(2) not in f.get(m.group(1),())]
print("renvois de l'index :", "OK" if not bad else "MANQUANTS "+", ".join(bad)); sys.exit(1 if bad else 0)
PY
python3 "$RACINE/_carnet_hark/1-vivant/dg-v4/outils/test_controle_pannes.py" >/dev/null || { echo "controle.py : test de panne en échec : ARRÊT"; exit 1; }
python3 "$RACINE/_carnet_hark/1-vivant/dg-v4/outils/test_controle_traces.py" >/dev/null || { echo "controle.py : test des traces D55 en échec : ARRÊT"; exit 1; }
python3 "$SKILL/scripts/verif_mode_emploi.py" "$SKILL/scripts" || { echo "MODE-EMPLOI.md désynchronisé : ARRÊT"; exit 1; }
echo "Prêt : agent dans $BASE/dg-run (vide sauf .claude/ et livrable/), skill dans $SKILL"
