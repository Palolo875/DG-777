#!/usr/bin/env python3
"""Recette de verif_etape5.py (sans run d'agent). Lance : python3 test_verif_etape5.py
Garde-fous (Junior, 22/12 23h21) : (1) pages propres 15/15 sans faux positif, page piège en échec sur chaque contrôle planté ;
(2) panne ou élément introuvable = NON VÉRIFIÉ, code 2, jamais ÉCHEC ni RÉUSSI silencieux."""
import subprocess, sys, json, tempfile
from pathlib import Path
ICI = Path(__file__).parent
def run(page):
    j = Path(tempfile.mktemp(suffix=".json"))
    p = subprocess.run([sys.executable, str(ICI / "verif_etape5.py"), str(page), "--json", str(j)], capture_output=True, text=True)
    r = json.loads(j.read_text()) if j.exists() else {}
    return p.returncode, {c["num"]: c["statut"] for c in r.get("controles", [])}, p.stdout
ok = True
def attendu(nom, cond, info=""):
    global ok
    print(("OK   " if cond else "RATÉ ") + nom + ("" if cond else " — " + info)); ok &= cond
for page in ("propre.html", "propre-variante.html", "propre-date-3-champs.html", "propre-espacement-opacite.html"):
    code, st, out = run(ICI / "pieges" / page)
    attendu(f"{page} : 15/15 RÉUSSI, code 0", code == 0 and len(st) == 15 and all(v == "RÉUSSI" for v in st.values()), out)
code, st, out = run(ICI / "pieges" / "piege.html")
attendu("piege.html : chacun des 15 contrôles en ÉCHEC (12 comptés), code 1", code == 1 and len(st) == 15 and all(v == "ÉCHEC" for v in st.values()), out)
code, st, out = run(ICI / "pieges" / "faux-positifs.html")
attendu("faux-positifs.html : #3 et #10 en ÉCHEC (focus sur un conteneur ; « 1/3 », « 2/3 places », aria-current masqué), le reste RÉUSSI, code 0 (3 et 10 non comptés)",
        code == 0 and st.get(3) == "ÉCHEC" and st.get(10) == "ÉCHEC" and all(v == "RÉUSSI" for k, v in st.items() if k not in (3, 10)), out)
code, st, out = run(ICI / "pieges" / "panne-sans-telephone.html")
attendu("panne-sans-telephone.html : code 2", code == 2, out)
attendu("panne : contrôles 1 et 4 NON VÉRIFIÉ (jamais ÉCHEC ni RÉUSSI)", st.get(1) == "NON VÉRIFIÉ" and st.get(4) == "NON VÉRIFIÉ", out)
attendu("panne : aucun ÉCHEC inventé", "ÉCHEC" not in st.values(), out)
code, st, out = run(ICI / "pieges" / "nexiste-pas.html")
attendu("fichier absent : code 2, aucun statut", code == 2 and not st, out)
print("RECETTE", "RÉUSSIE" if ok else "RATÉE"); sys.exit(0 if ok else 1)
