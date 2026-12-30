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

alertes() {  # D85 : la même machine que l'agent (controle.py), étape propre au harnais ; ALERTE, QUESTION et NON VÉRIFIÉ seulement
  python3 "$W/outils/controle.py" "$W" --etape "harnais-$N" --mode studio > /dev/null 2>&1 || true
  if [ -f "$W/tribunal.md" ]; then
    awk '/^## (ALERTE|QUESTION|NON VÉRIFIÉ|BLOQUANT)/{p=1; print; next} /^## /{p=0} p && /^- /' "$W/tribunal.md"
  else echo "PANNE controle.py : NON VÉRIFIÉ"; fi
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
  4) if [ -d "$W/outils" ]; then  # D87 : la note est générée ; l'agent n'écrit que notes-agent.md
       test -s "$W/notes-agent.md" || echo "alerte : notes-agent.md absent (manque, hypothèses)"
       python3 "$W/outils/controle.py" "$W" --etape harnais-4 --mode studio > /dev/null 2>&1 || true
       python3 "$W/outils/note.py" "$W" || { echo "note.py refuse : version livrée non jugée"; exit 1; }
     fi;;
esac
cp -r "$W/livrable" "$W/rendus/apres-phase-$N" 2>/dev/null || true
echo $((N+1)) > "$W/PHASE.txt"; echo "Phase $N vérifiée ; PHASE.txt = $((N+1))."
