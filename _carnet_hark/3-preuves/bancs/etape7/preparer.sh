#!/usr/bin/env bash
# Banc 7 : prépare UN lot (A, F, B ; P seulement avec --p après la porte sur A). Aucun agent lancé ici.
# Usage (racine du dépôt, branche carnet-hark) : bash _carnet_hark/3-preuves/bancs/etape7/preparer.sh N [--p]   (N = 1, 2 ou 3)
set -euo pipefail
RACINE=$(git rev-parse --show-toplevel); E7="$RACINE/_carnet_hark/3-preuves/bancs/etape7"
N=${1:?numéro de lot}; LOT=$(ls -d "$E7"/lot"$N"-* | head -1); W=/workspace/work/e7/l$N
mkdir -p /workspace/work/e7/hors-depot   # clé aveugle et relevés : jamais dans le dépôt avant les verdicts
traceur() {  # $1 = dossier de travail de l'agent ; trace.jsonl à côté
cat > "$1/t.sh" <<EOF
#!/usr/bin/env bash
# Trace d'appels (banc 7, lot $N) : chaque commande passe ici ; octets de sortie relevés.
T0=\$(date +%s.%N); OUT=\$(mktemp)
eval "\$@" > >(tee -a "\$OUT") 2> >(tee -a "\$OUT" >&2); RC=\$?; sleep 0.05
python3 -c 'import json,sys,time;open("$1/trace.jsonl","a").write(json.dumps({"t0":float(sys.argv[1]),"t1":round(time.time(),3),"rc":int(sys.argv[2]),"octets_sortie":int(sys.argv[3]),"cmd":" ".join(sys.argv[4:])},ensure_ascii=False)+"\n")' "\$T0" "\$RC" "\$(wc -c < "\$OUT")" "\$@"
rm -f "\$OUT"; exit \$RC
EOF
}
if [ "${2:-}" = "--p" ]; then
  FIC=$(sed -n 's/^fichier : //p' "$LOT/lot.txt"); P="$W/p/run"; rm -rf "$W/p"; mkdir -p "$P/outils" "$P/livrable"
  cp "$W/a/dg-run/livrable/$FIC" "$P/$FIC"; cp "$LOT/donnees.md" "$P/"; traceur "$P"
  git -C "$RACINE" show origin/claude/chat-session-bfv0no:Design_Governance_V1_GITHUB_R2026-11-25k.zip > /tmp/e7v18.zip
  rm -rf /tmp/e7v18 && unzip -q /tmp/e7v18.zip -d /tmp/e7v18 && cp /tmp/e7v18/scripts/*.py "$P/outils/"
  cp "$RACINE"/_carnet_hark/1-vivant/dg-v4/outils/{porte,mesure}.py "$P/outils/"
  echo "Prêt : P (lot $N) dans $P"; exit 0
fi
rm -rf "$W"; mkdir -p "$W"
for b in a f b; do mkdir -p "$W/$b/dg-run/livrable"; cp "$LOT/donnees.md" "$W/$b/dg-run/"; traceur "$W/$b/dg-run"; done
# F : skill frontend-design copiée telle quelle (Apache 2.0, bras-F/SOURCE.md)
mkdir -p "$W/f/dg-run/.claude/skills/frontend-design"; cp "$E7"/bras-F/{SKILL.md,LICENSE.txt} "$W/f/dg-run/.claude/skills/frontend-design/"
( cd "$E7/bras-F" && sed -n 's/^\([0-9a-f]\{64\}\)  bras-F\//\1  /p' SOURCE.md | sha256sum -c --quiet ) || { echo "bras F modifié : ARRÊT"; exit 1; }
# B : paquet DG v4 par le préparateur du palier 1 (mêmes garde-fous ; il copie detecteur.py depuis le 24/12)
bash "$RACINE/_carnet_hark/3-preuves/bancs/palier1/preparer.sh" "$W/b-prep" > "$W/preparer-b.log" 2>&1 || { tail -3 "$W/preparer-b.log"; echo "paquet DG : ARRÊT"; exit 1; }
mv "$W/b-prep/dg-run/.claude" "$W/b/dg-run/"; rm -rf "$W/b-prep"
python3 "$W/b/dg-run/.claude/skills/dg/scripts/verif_mode_emploi.py" "$W/b/dg-run/.claude/skills/dg/scripts" >/dev/null || { echo "MODE-EMPLOI désynchronisé : ARRÊT"; exit 1; }
# Garde-fous communs : aucun dossier ne voit le dépôt ni un run précédent ; consignes présentes
for b in A7 F7 B7; do test -s "$LOT/consigne-$b.txt" || { echo "consigne $b absente : ARRÊT"; exit 1; }; done
if find "$W" -iname '*carnet*gout*' | grep -q .; then echo "Carnet_de_gout présent : ARRÊT"; exit 1; fi
echo "Prêt : lot $N ($(basename "$LOT")) dans $W : a, f, b ; P après porte sur A (--p). Lancer en séquentiel : A, puis F, puis B."
