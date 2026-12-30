#!/usr/bin/env bash
# Vérifie qu'une phase s'est arrêtée où il faut, puis prépare la suivante (le harnais, pas l'agent).
# Usage : bash verifier-phase.sh DOSSIER N
set -euo pipefail
W=${1:?dossier}; N=${2:?phase}; P="$W/livrable/index.html"

choisi() {  # choix.txt (X, Y ou Z) + esquisses/cle.txt -> esquisses/choisi.html
  local l f
  l=$(grep -owE '[XYZ]' "$W/choix.txt" 2>/dev/null | head -1 || true)
  [ -n "$l" ] || return 0
  f=$(sed -n "s/^$l=//p" "$W/esquisses/cle.txt" 2>/dev/null || true)
  [ -n "$f" ] && cp "$W/esquisses/$f" "$W/esquisses/choisi.html" || true
}

alertes() {  # contrôles du harnais : une ligne par alerte ou par panne
  local o
  o=$(python3 "$W/outils/verite.py" "$P" --source "$W/donnees.md" 2>&1) && true
  case $? in 0) ;; 1) echo "VÉRITÉ, chiffre absent des sources :"; echo "$o";; *) echo "PANNE verite.py : NON VÉRIFIÉ";; esac
  if o=$(python3 "$W/outils/contrat.py" "$P" 2>&1); then echo "$o" | grep '^ALERTE' || true; else echo "PANNE contrat.py : NON VÉRIFIÉ"; fi
  if [ -f "$W/esquisses/choisi.html" ]; then
    if o=$(python3 "$W/outils/fidelite.py" "$P" "$W/esquisses/choisi.html" 2>&1); then echo "$o" | grep '^ALERTE' || true; else echo "PANNE fidelite.py : NON VÉRIFIÉ"; fi
  else echo "Fidélité NON VÉRIFIÉE : choix.txt sans X, Y ou Z, ou clé absente."; fi
}

case "$N" in
  1) if [ -d "$W/outils" ]; then
       python3 "$W/outils/sujet.py" "$W" --mode studio --brief "$W/donnees.md" || { echo "sujet.py bloque : phase 1 incomplète"; exit 1; }
     fi
     test -s "$W/esquisses/planche.png" || { echo "planche absente : phase 1 incomplète"; exit 1; }
     test ! -s "$P" || { echo "page entière construite avant le choix : arrêt sauté"; exit 1; }
     grep -q "CHOIX ATTENDU" "$W/journal.md" || echo "alerte : « CHOIX ATTENDU » absent du journal";;
  2) test -s "$W/rendus/premier-rendu.html" || { echo "premier rendu non gardé"; exit 1; }
     if [ -d "$W/outils" ]; then
       python3 "$W/outils/sujet.py" "$W" --mode studio --brief "$W/donnees.md" --page "$P" --note "$W/bulletin.md" || { echo "sujet.py --page bloque (matière)"; exit 1; }
       choisi
       alertes > "$W/alertes.md"   # lu une fois par l'agent en phase 3
       cat "$W/alertes.md"
     fi;;
  3) test -s "$W/remarques-1.txt" || { echo "remarques-1.txt absent"; exit 1; };;
  4) test -s "$W/bulletin.md" || [ ! -d "$W/outils" ] || { echo "bulletin absent (bras B)"; exit 1; }
     if [ -d "$W/outils" ]; then
       a=$(alertes)
       if [ -n "$a" ]; then printf '\n## Alertes restantes (harnais)\n%s\n' "$a" >> "$W/bulletin.md"; fi
     fi;;
esac
cp -r "$W/livrable" "$W/rendus/apres-phase-$N" 2>/dev/null || true
echo $((N+1)) > "$W/PHASE.txt"; echo "Phase $N vérifiée ; PHASE.txt = $((N+1))."
