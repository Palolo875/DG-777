#!/usr/bin/env bash
# Trace d'appels (bras modèle seul + porte, étape 4, 2026-12-22) : chaque commande passe ici ; octets de sortie relevés (estimation des tokens d'entrée).
T0=$(date +%s.%N); OUT=$(mktemp)
eval "$@" > >(tee -a "$OUT") 2> >(tee -a "$OUT" >&2); RC=$?; sleep 0.05
python3 -c 'import json,sys,time;open("/workspace/work/d4/run/trace.jsonl","a").write(json.dumps({"t0":float(sys.argv[1]),"t1":round(time.time(),3),"rc":int(sys.argv[2]),"octets_sortie":int(sys.argv[3]),"cmd":" ".join(sys.argv[4:])},ensure_ascii=False)+"\n")' "$T0" "$RC" "$(wc -c < "$OUT")" "$@"
rm -f "$OUT"; exit $RC
