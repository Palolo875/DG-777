#!/usr/bin/env python3
"""aveugle.py — cache quel bras est A et quel bras est B jusqu'au verdict (D118, défaut 9)."""
import argparse, json, random, shutil, sys
from pathlib import Path

def charger(p):
    return json.loads(Path(p).read_text(encoding="utf-8")) if Path(p).is_file() else {}

def _etiquettes(k):
    return tuple(k["bras"].keys())

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    s = ap.add_subparsers(dest="cmd", required=True)
    t = s.add_parser("tirer")
    t.add_argument("projet"); t.add_argument("a"); t.add_argument("b")
    t.add_argument("--cle", required=True); t.add_argument("--graine", default=None)
    t.add_argument("--lettres", nargs=2, default=["X", "Y"], metavar=("L1", "L2"))
    e = s.add_parser("envoyer"); e.add_argument("projet"); e.add_argument("--cle", required=True); e.add_argument("--quoi", required=True); e.add_argument("--vers", required=True)
    w = s.add_parser("ecrire"); w.add_argument("projet"); w.add_argument("--cle", required=True); w.add_argument("--etiquette", required=True); w.add_argument("--fichier", required=True); w.add_argument("--depuis", required=True)
    r = s.add_parser("reveler"); r.add_argument("projet"); r.add_argument("--cle", required=True)
    a = ap.parse_args(argv); cle = charger(a.cle)
    if a.cmd == "tirer":
        if a.projet in cle: print(f"clé déjà tirée pour {a.projet} : ARRÊT"); return 2
        l1, l2 = a.lettres[0].strip(), a.lettres[1].strip()
        if not l1 or not l2 or l1 == l2 or "/" in l1 or "/" in l2:
            print(f"lettres invalides ({l1!r}, {l2!r}) : deux étiquettes distinctes requises : ARRÊT"); return 2
        rnd = random.Random(a.graine); paire = [("A", a.a), ("B", a.b)]; rnd.shuffle(paire)
        cle[a.projet] = {l1: paire[0][1], l2: paire[1][1], "bras": {l1: paire[0][0], l2: paire[1][0]}}
        Path(a.cle).write_text(json.dumps(cle, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{a.projet} : bras tirés ({l1}/{l2}, clé dans {a.cle}, ne pas l'ouvrir avant le verdict)"); return 0
    if a.projet not in cle: print(f"pas de clé pour {a.projet} : ARRÊT"); return 2
    k = cle[a.projet]; ets = _etiquettes(k)
    if a.cmd == "envoyer":
        for et in ets:
            src = Path(k[et]) / a.quoi
            if not src.exists(): print(f"{et} : {a.quoi} absent : ARRÊT"); return 2
            dst = Path(a.vers) / a.projet / et / src.name; dst.parent.mkdir(parents=True, exist_ok=True)
            (shutil.copytree(src, dst, dirs_exist_ok=True) if src.is_dir() else shutil.copy2(src, dst))
        print(f"envoyé : {a.vers}/{a.projet}/{' et '.join(ets)} ({a.quoi})"); return 0
    if a.cmd == "ecrire":
        if a.etiquette not in ets:
            print(f"étiquette inconnue {a.etiquette!r} (attendu : {', '.join(ets)}) : ARRÊT"); return 2
        shutil.copy2(a.depuis, Path(k[a.etiquette]) / a.fichier); print(f"{a.fichier} déposé dans le bras {a.etiquette}"); return 0
    if a.cmd == "reveler":
        print(f"{a.projet} : " + ", ".join(f"{et} = {k['bras'][et]}" for et in ets)); return 0

if __name__ == "__main__":
    sys.exit(main())
