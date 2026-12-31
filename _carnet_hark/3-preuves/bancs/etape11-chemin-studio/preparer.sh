#!/usr/bin/env bash
# Étape 11 : prépare le dossier d'un bras du chemin studio. Aucun agent lancé ici.
# Usage : bash preparer.sh SOURCE_ENTREPRISE CIBLE B|A [REF1.jpg REF2.jpg]
#   SOURCE_ENTREPRISE contient brief.md (une ligne, la demande, identique pour les deux bras, D96), donnees.md (faits publics relevés, avec leurs pages) et matiere/ (photos de l'entreprise).
#   REF* : 0 à 2 images choisies par Junior parmi ses neuf (D81), hors dépôt dans DG_REFS (défaut /workspace/work/e11/references-junior), données aux DEUX bras. Sans référence : « si tu en as ».
#   SOURCE_ENTREPRISE reste hors dépôt (dépôt public, D75).
set -euo pipefail
ICI=$(cd "$(dirname "$0")" && pwd); C=$(cd "$ICI/../../.." && pwd); O="$C/1-vivant/dg-v4/outils"
SRC=${1:?source entreprise}; W=${2:?dossier cible}; BRAS=${3:?B ou A}; shift 3
[ "$#" -le 2 ] || { echo "2 références au plus (D81) : ARRÊT"; exit 1; }
test -s "$SRC/donnees.md" || { echo "donnees.md absent : ARRÊT"; exit 1; }
test -s "$SRC/brief.md" || { echo "brief.md absent (D96) : ARRÊT"; exit 1; }
ls "$SRC"/matiere/* >/dev/null 2>&1 || { echo "matiere/ vide : ARRÊT"; exit 1; }
rm -rf "$W"; mkdir -p "$W"/{matiere,references,esquisses,livrable,rendus,toute-ia}
cp "$SRC/donnees.md" "$SRC/brief.md" "$W/"; cp "$SRC"/matiere/* "$W/matiere/"
REFS=${DG_REFS:-/workspace/work/e11/references-junior}
if [ "$#" -gt 0 ]; then test -d "$REFS" || { echo "références demandées mais $REFS absent : ARRÊT (DG_REFS)"; exit 1; }
  for r in "$@"; do test -f "$REFS/$r" || { echo "référence $r absente de $REFS : ARRÊT"; exit 1; }; cp "$REFS/$r" "$W/references/"; done; fi
echo 1 > "$W/PHASE.txt"; : > "$W/journal.md"; date +%s > "$W/rendus/.debut"
if [ "$BRAS" = "B" ]; then
  python3 - "$C/1-vivant/propositions/constitution-v1.12.md" "$W/constitution.md" <<'PY'
import sys; t=open(sys.argv[1],encoding="utf-8").read(); a=t.index("## Le texte lu"); b=t.index("\n## ",a+5)
open(sys.argv[2],"w",encoding="utf-8").write(t[a:b].strip()+"\n")
PY
  cp "$ICI/consigne-studio.md" "$C/1-vivant/couts.md" "$W/"; mkdir -p "$W/outils"
  cp "$O"/{controle,porte,mesure,detecteur,verite,portee,compteur,sujet,fini,planche_ecrans,amplitude,contrat,etats,fidelite,finition,note,savoir,horloge}.py "$O/declencheurs.tsv" "$W/outils/"; cp -r "$O/../fiches" "$W/fiches"; cp "$O/gabarits/sujet.md" "$W/sujet.md"
  test -d /tmp/v18z/scripts || { mkdir -p /tmp/v18z && unzip -qo "$C/2-sources/Design_Governance_V1_LOCAL_R2026-11-25k.zip" -d /tmp/v18z; }
  for f in /tmp/v18z/scripts/*.py; do case $(basename "$f") in test_*|validate_*) ;; *) cp "$f" "$W/outils/";; esac; done
elif [ "$BRAS" != "A" ]; then echo "bras inconnu : ARRÊT"; exit 1; fi
if find "$W" -iname '*carnet*gout*' | grep -q .; then echo "Carnet_de_gout présent : ARRÊT"; exit 1; fi
[ "$BRAS" = "B" ] && echo "À FAIRE avant la phase 1 : déposer dans $W/toute-ia/ le rendu « toute IA » INDÉPENDANT (consigne-toute-ia.md, agent neuf, jamais le rendu du bras A, D96)"
[ "$BRAS" = "A" ] && rmdir "$W/toute-ia" 2>/dev/null || true
echo "Prêt : bras $BRAS dans $W (phase 1). Garde-fou après la phase 1 : bash $ICI/verifier-phase.sh $W 1"
