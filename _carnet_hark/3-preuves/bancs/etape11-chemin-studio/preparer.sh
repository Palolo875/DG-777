#!/usr/bin/env bash
# Étape 11 : prépare le dossier d'un bras du chemin studio. Aucun agent lancé ici.
# Usage : bash preparer.sh SOURCE_ENTREPRISE CIBLE B|A REF1.jpg [REF2.jpg …]
#   SOURCE_ENTREPRISE contient donnees.md (faits publics relevés, avec leurs pages) et matiere/ (photos de l'entreprise).
#   REF* : 3 à 5 images prises dans _carnet_hark/2-sources/references/.
set -euo pipefail
ICI=$(cd "$(dirname "$0")" && pwd); C=$(cd "$ICI/../../.." && pwd); O="$C/1-vivant/dg-v4/outils"
SRC=${1:?source entreprise}; W=${2:?dossier cible}; BRAS=${3:?B ou A}; shift 3
[ "$#" -ge 3 ] && [ "$#" -le 5 ] || { echo "3 à 5 références : ARRÊT"; exit 1; }
test -s "$SRC/donnees.md" || { echo "donnees.md absent : ARRÊT"; exit 1; }
ls "$SRC"/matiere/* >/dev/null 2>&1 || { echo "matiere/ vide : ARRÊT"; exit 1; }
rm -rf "$W"; mkdir -p "$W"/{matiere,references,esquisses,livrable,rendus}
cp "$SRC/donnees.md" "$W/"; cp "$SRC"/matiere/* "$W/matiere/"
REFS=${DG_REFS:-/workspace/work/e11/references-junior}; for r in "$@"; do cp "$REFS/$r" "$W/references/"; done
echo 1 > "$W/PHASE.txt"; : > "$W/journal.md"
if [ "$BRAS" = "B" ]; then
  python3 - "$C/1-vivant/propositions/constitution-v1.2.md" "$W/constitution.md" <<'PY'
import sys; t=open(sys.argv[1],encoding="utf-8").read(); a=t.index("## Le texte lu"); b=t.index("\n## ",a+5)
open(sys.argv[2],"w",encoding="utf-8").write(t[a:b].strip()+"\n")
PY
  cp "$ICI/consigne-pistes.md" "$W/"; mkdir -p "$W/outils"
  cp "$O"/{porte,mesure,detecteur,verite,compteur}.py "$W/outils/"
  test -d /tmp/v18z/scripts || { mkdir -p /tmp/v18z && unzip -qo "$C/2-sources/Design_Governance_V1_LOCAL_R2026-11-25k.zip" -d /tmp/v18z; }
  for f in /tmp/v18z/scripts/*.py; do case $(basename "$f") in test_*|validate_*) ;; *) cp "$f" "$W/outils/";; esac; done
elif [ "$BRAS" != "A" ]; then echo "bras inconnu : ARRÊT"; exit 1; fi
if find "$W" -iname '*carnet*gout*' | grep -q .; then echo "Carnet_de_gout présent : ARRÊT"; exit 1; fi
echo "Prêt : bras $BRAS dans $W (phase 1). Garde-fou après la phase 1 : bash $ICI/verifier-phase.sh $W 1"
