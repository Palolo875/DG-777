#!/usr/bin/env bash
# Vérifie qu'une phase s'est arrêtée où il faut, puis prépare la suivante (le harnais, pas l'agent).
# Usage : bash verifier-phase.sh DOSSIER N
set -euo pipefail
W=${1:?dossier}; N=${2:?phase}
case "$N" in
  1) if [ -f "$W/outils/sujet.py" ]; then python3 "$W/outils/sujet.py" "$W" --mode studio --brief "$W/donnees.md" || { echo "sujet.py bloque : phase 1 incomplète"; exit 1; }; fi
     test -s "$W/esquisses/planche.png" || { echo "planche absente : phase 1 incomplète"; exit 1; }
     test ! -s "$W/livrable/index.html" || { echo "page entière construite avant le choix : arrêt sauté"; exit 1; }
     grep -q "CHOIX ATTENDU" "$W/journal.md" || echo "alerte : « CHOIX ATTENDU » absent du journal";;
  2) test -s "$W/rendus/premier-rendu.html" || { echo "premier rendu non gardé"; exit 1; }
     if [ -f "$W/outils/sujet.py" ]; then python3 "$W/outils/sujet.py" "$W" --mode studio --brief "$W/donnees.md" --page "$W/livrable/index.html" --note "$W/bulletin.md" || { echo "sujet.py --page bloque (matière forte absente sans raison)"; exit 1; }; fi
     # D83 : contrôles du harnais, en alerte, jamais lus par l'agent ; un tour de reprise, ce qui reste va dans la note
     if [ -f "$W/outils/contrat.py" ]; then python3 "$W/outils/contrat.py" "$W/livrable/index.html" > "$W/rendus/contrat.txt" || true; fi
     if [ -f "$W/outils/fidelite.py" ] && [ -f "$W/esquisses/choisi.html" ]; then python3 "$W/outils/fidelite.py" "$W/livrable/index.html" "$W/esquisses/choisi.html" > "$W/rendus/fidelite.txt" || true; fi;;
  3) test -s "$W/remarques-1.txt" || { echo "remarques-1.txt absent"; exit 1; };;
  4) test -s "$W/bulletin.md" || [ ! -d "$W/outils" ] || { echo "bulletin absent (bras B)"; exit 1; };;
esac
cp -r "$W/livrable" "$W/rendus/apres-phase-$N" 2>/dev/null || true
echo $((N+1)) > "$W/PHASE.txt"; echo "Phase $N vérifiée ; PHASE.txt = $((N+1))."
