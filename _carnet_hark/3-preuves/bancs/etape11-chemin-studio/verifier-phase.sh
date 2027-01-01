#!/usr/bin/env bash
# Vérifie qu'une phase s'est arrêtée où il faut, puis prépare la suivante (le harnais, pas l'agent).
# Usage : bash verifier-phase.sh DOSSIER N
set -euo pipefail
ICI=$(cd "$(dirname "$0")" && pwd)
W=${1:?dossier}; N=${2:?phase}; P="$W/livrable/index.html"
PRESENCE="personne"
[ -s "$W/presence.txt" ] && PRESENCE=$(tr -d '\r\n' < "$W/presence.txt")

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

# D89 : temps par phase (le harnais ; les appels de l'agent ne sont pas comptés ici)
date +%s >> "$W/rendus/.temps" 2>/dev/null || true
cout() {
  python3 - "$W" <<'PY'
import sys, pathlib
W = pathlib.Path(sys.argv[1]); t = [int(x) for x in (W / "rendus/.temps").read_text().split()]
d = (W / "rendus/.debut"); t0 = int(d.read_text()) if d.exists() else t[0]
lignes = [f"Durée totale : {(t[-1] - t0) // 60} min (horloge du harnais, de la préparation à la fin de la phase 4)."]
lignes += [f"Phase {i + 1} : fin à +{(x - t0) // 60} min" for i, x in enumerate(t)]
lignes.append("Appels de l'agent : non comptés par le harnais (NON VÉRIFIÉ).")
(W / "cout.txt").write_text("\n".join(lignes) + "\n", encoding="utf-8")
PY
}

case "$N" in
  1) if [ -d "$W/outils" ]; then
       python3 "$W/outils/sujet.py" "$W" --mode studio --brief "$W/donnees.md" || { echo "sujet.py bloque : phase 1 incomplète"; exit 1; }
     fi
     if [ -s "$W/idee.md" ]; then  # P9, P12 : idée choisie sur texte, puis fiche de direction avant le premier rendu
       python3 "$W/outils/direction.py" "$W" || { echo "fiche de direction incomplète dans idee.md : phase 1 incomplète (P12)"; exit 1; }
       test -s "$W/esquisses/A.html" || { echo "ordinaire A absent : phase 1 incomplète"; exit 1; }
       test -s "$W/esquisses/I.html" || { echo "idée retenue I absente : phase 1 incomplète"; exit 1; }
     else
       test -s "$W/esquisses/planche.png" || { echo "planche absente : phase 1 incomplète"; exit 1; }
     fi
     test ! -s "$P" || { echo "page entière construite avant le choix : arrêt sauté"; exit 1; }
     grep -q "CHOIX ATTENDU" "$W/journal.md" || echo "alerte : « CHOIX ATTENDU » absent du journal"
     [ "$PRESENCE" = "sans-personne" ] && echo "Suite sans-personne : python3 $ICI/sans-personne.py preparer-choix $W";;
  2) test -s "$P" || { echo "livrable absent : phase 2 incomplète"; exit 1; }
     if [ "$PRESENCE" = "sans-personne" ]; then
       python3 "$ICI/sans-personne.py" verifier-gardes "$W" 2 || exit 1
     fi
     rm -rf "$W/rendus/premier-rendu"; cp -r "$W/livrable" "$W/rendus/premier-rendu"  # D89 : le harnais garde le premier rendu, images comprises
     if [ -d "$W/outils" ]; then
       python3 "$W/outils/sujet.py" "$W" --mode studio --brief "$W/donnees.md" --page "$P" --note "$W/notes-agent.md" || { echo "sujet.py --page bloque (matière)"; exit 1; }
       choisi
       alertes > "$W/alertes.md"   # lu une fois par l'agent en phase 3
       cat "$W/alertes.md"
     fi
     [ "$PRESENCE" = "sans-personne" ] && echo "Suite sans-personne : python3 $ICI/sans-personne.py preparer-critique $W 1";;
  3) if [ "$PRESENCE" = "sans-personne" ]; then
       python3 "$ICI/sans-personne.py" verifier-gardes "$W" 3 || exit 1
       python3 "$ICI/sans-personne.py" clore-phase "$W" 3 || exit 1
     else
       test -s "$W/remarques-1.txt" || { echo "remarques-1.txt absent"; exit 1; }
     fi;;
  4) if [ "$PRESENCE" = "sans-personne" ]; then
       python3 "$ICI/sans-personne.py" verifier-gardes "$W" 4 || exit 1
       python3 "$ICI/sans-personne.py" clore-phase "$W" 4 || exit 1
     else
       [ -s "$W/remarques-2.txt" ] || echo "info : remarques-2.txt absent (1 seul tour de critique)"
     fi
     if [ -d "$W/outils" ]; then  # D87 : la note est générée ; l'agent n'écrit que notes-agent.md
       test -s "$W/notes-agent.md" || echo "alerte : notes-agent.md absent (manque, hypothèses)"
       python3 "$W/outils/controle.py" "$W" --etape harnais-4 --mode studio > /dev/null 2>&1 || true
       cout
       python3 "$W/outils/note.py" "$W" || { echo "note.py refuse : version livrée non jugée"; exit 1; }
     fi;;
esac
if [ "$PRESENCE" = "sans-personne" ]; then rm -rf "$W/rendus/apres-phase-$N"; fi
cp -r "$W/livrable" "$W/rendus/apres-phase-$N" 2>/dev/null || true
echo $((N+1)) > "$W/PHASE.txt"; echo "Phase $N vérifiée (présence=$PRESENCE) ; PHASE.txt = $((N+1))."
