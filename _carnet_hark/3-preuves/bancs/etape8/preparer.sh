#!/usr/bin/env bash
# Banc 8 : prépare A et G (P avec --p après la porte sur A). Aucun agent lancé ici.
# Usage (racine du dépôt, branche carnet-hark) : bash _carnet_hark/3-preuves/bancs/etape8/preparer.sh [--p]
set -euo pipefail
RACINE=$(git rev-parse --show-toplevel); E8="$RACINE/_carnet_hark/3-preuves/bancs/etape8"; W=/workspace/work/e8
test -s "$E8/lot/donnees.md" && test -s "$E8/lot/lot.txt" || { echo "brief non choisi (lot/donnees.md, lot/lot.txt) : ARRÊT"; exit 1; }
mkdir -p "$W/hors-depot"
v18() { git -C "$RACINE" show origin/claude/chat-session-bfv0no:Design_Governance_V1_GITHUB_R2026-11-25k.zip > /tmp/e8v18.zip; rm -rf /tmp/e8v18 && unzip -q /tmp/e8v18.zip -d /tmp/e8v18; }
t_sh() { cat > "$1/t.sh" <<T
#!/usr/bin/env bash
T0=\$(date +%s.%N); OUT=\$(mktemp)
eval "\$@" > >(tee -a "\$OUT") 2> >(tee -a "\$OUT" >&2); RC=\$?; sleep 0.05
python3 -c 'import json,sys,time;open("$1/trace.jsonl","a").write(json.dumps({"t0":float(sys.argv[1]),"t1":round(time.time(),3),"rc":int(sys.argv[2]),"octets_sortie":int(sys.argv[3]),"cmd":" ".join(sys.argv[4:])},ensure_ascii=False)+"\n")' "\$T0" "\$RC" "\$(wc -c < "\$OUT")" "\$@"
rm -f "\$OUT"; exit \$RC
T
}
FIC=$(sed -n 's/^fichier : //p' "$E8/lot/lot.txt")
if [ "${1:-}" = "--p" ]; then
  P="$W/p/run"; rm -rf "$W/p"; mkdir -p "$P/outils" "$P/livrable"; cp "$W/a/dg-run/livrable/$FIC" "$P/$FIC"; cp "$E8/lot/donnees.md" "$P/"; t_sh "$P"
  v18; cp /tmp/e8v18/scripts/*.py "$P/outils/"; cp "$RACINE"/_carnet_hark/1-vivant/dg-v4/outils/{porte,mesure}.py "$P/outils/"; echo "Prêt : P dans $P"; exit 0
fi
rm -rf "$W/a" "$W/g"
for b in a g; do mkdir -p "$W/$b/dg-run/livrable"; cp "$E8/lot/donnees.md" "$W/$b/dg-run/"; t_sh "$W/$b/dg-run"; done
S="$W/g/dg-run/.claude/skills/dg-or"; mkdir -p "$S/outils"; cp -r "$E8"/bras-G/{SKILL.md,recette.py,savoir} "$S/"
v18; cp /tmp/e8v18/scripts/*.py "$S/outils/"; cp "$RACINE"/_carnet_hark/1-vivant/dg-v4/outils/{porte,mesure}.py "$S/outils/"
# garde-fou : le savoir de G est la copie exacte de V1.8
for f in identite contexte typographie gout-et-tendances; do cmp -s "$S/savoir/$f.md" /tmp/e8v18/design/savoir/$f.md || { echo "$f modifié : ARRÊT"; exit 1; }; done
cmp -s "$S/savoir/finition.md" /tmp/e8v18/design/produit/finition.md && cmp -s "$S/savoir/recettes.md" /tmp/e8v18/references/recettes.md || { echo "finition/recettes modifiés : ARRÊT"; exit 1; }
for c in A8 G8; do test -s "$E8/lot/consigne-$c.txt" || { echo "consigne $c absente : ARRÊT"; exit 1; }; done
if find "$W" -iname '*carnet*gout*' | grep -q .; then echo "Carnet_de_gout présent : ARRÊT"; exit 1; fi
echo "Prêt : A et G dans $W. Lancer en séquentiel : A, porte sur A (--p si bloquant), puis G."
