#!/usr/bin/env python3
"""Greffon du carnet (chantier B, 23/12) appliqué par preparer.sh à la COPIE de parcours.py du banc ; V1.8 reste intact.
`parcours.py references` : délai par adresse ramené de 30 s à DG_REF_TIMEOUT secondes (défaut 15, borné 5-20) :
capture de site (pg.goto) et lectures des collections (_lire_ua). Cause : 91 s perdus sur references au banc étape 3.
Usage : references_timeout.py CHEMIN/parcours.py   (arrêt, code 1, si le texte attendu de V1.8 a changé)"""
import sys, pathlib
p = pathlib.Path(sys.argv[1]); s = p.read_text(encoding="utf-8")
GOTO = 'rep = pg.goto(url, wait_until="load", timeout=30000)'
LIRE = 'with urllib.request.urlopen(req, timeout=30) as r:\n            return r.read()'
if "_DG_REF_TIMEOUT" in s:
    print("greffon references_timeout : déjà appliqué"); sys.exit(0)
if s.count(GOTO) != 1 or s.count(LIRE) != 2 or "\ndef _lire_ua(" not in s:
    print("parcours.py V1.8 inattendu (references) : ARRÊT"); sys.exit(1)
entete = ('\nimport os as _dg_os\n_DG_REF_TIMEOUT = min(20.0, max(5.0, float(_dg_os.environ.get("DG_REF_TIMEOUT", "15"))))'
          '  # greffon du carnet (chantier B)\n')
s = s.replace("\ndef _lire_ua(", entete + "\n\ndef _lire_ua(", 1)
s = s.replace(GOTO, 'rep = pg.goto(url, wait_until="load", timeout=int(_DG_REF_TIMEOUT * 1000))')
s = s.replace(LIRE, 'with urllib.request.urlopen(req, timeout=_DG_REF_TIMEOUT) as r:\n            return r.read()')
p.write_text(s, encoding="utf-8"); print(f"greffon references_timeout : appliqué ({p.name})")
