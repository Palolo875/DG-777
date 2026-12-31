#!/usr/bin/env python3
"""Bras à l'aveugle pour les projets du verdict (D96). Le harnais, jamais l'agent ni Junior, garde la clé.
  tirer   PROJET DOSSIER_A DOSSIER_B --cle FICHIER   tire au hasard qui est X et qui est Y, écrit la clé (refuse d'écraser)
  envoyer PROJET --cle FICHIER --quoi CHEMIN --vers DOSSIER   copie CHEMIN (relatif au dossier du bras) des deux bras sous X/ et Y/
  ecrire  PROJET --cle FICHIER --etiquette X|Y --fichier NOM --depuis FICHIER   dépose une remarque / un choix de Junior dans le bon bras
  reveler PROJET --cle FICHIER   affiche la clé (après le verdict seulement)
Clé : JSON {projet: {"X": dossier, "Y": dossier, "bras": {"X": "A"|"B", ...}}}."""
import argparse, json, random, shutil, sys
from pathlib import Path

def charger(c):
    return json.loads(Path(c).read_text(encoding="utf-8")) if Path(c).exists() else {}

def main(argv=None):
    ap = argparse.ArgumentParser(); s = ap.add_subparsers(dest="cmd", required=True)
    t = s.add_parser("tirer"); t.add_argument("projet"); t.add_argument("a"); t.add_argument("b"); t.add_argument("--cle", required=True); t.add_argument("--graine", type=int)
    e = s.add_parser("envoyer"); e.add_argument("projet"); e.add_argument("--cle", required=True); e.add_argument("--quoi", required=True); e.add_argument("--vers", required=True)
    w = s.add_parser("ecrire"); w.add_argument("projet"); w.add_argument("--cle", required=True); w.add_argument("--etiquette", choices=["X", "Y"], required=True); w.add_argument("--fichier", required=True); w.add_argument("--depuis", required=True)
    r = s.add_parser("reveler"); r.add_argument("projet"); r.add_argument("--cle", required=True)
    a = ap.parse_args(argv); cle = charger(a.cle)
    if a.cmd == "tirer":
        if a.projet in cle: print(f"clé déjà tirée pour {a.projet} : ARRÊT"); return 2
        rnd = random.Random(a.graine); paire = [("A", a.a), ("B", a.b)]; rnd.shuffle(paire)
        cle[a.projet] = {"X": paire[0][1], "Y": paire[1][1], "bras": {"X": paire[0][0], "Y": paire[1][0]}}
        Path(a.cle).write_text(json.dumps(cle, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{a.projet} : bras tirés (clé dans {a.cle}, ne pas l'ouvrir avant le verdict)"); return 0
    if a.projet not in cle: print(f"pas de clé pour {a.projet} : ARRÊT"); return 2
    k = cle[a.projet]
    if a.cmd == "envoyer":
        for et in ("X", "Y"):
            src = Path(k[et]) / a.quoi
            if not src.exists(): print(f"{et} : {a.quoi} absent : ARRÊT"); return 2
            dst = Path(a.vers) / a.projet / et / src.name; dst.parent.mkdir(parents=True, exist_ok=True)
            (shutil.copytree(src, dst, dirs_exist_ok=True) if src.is_dir() else shutil.copy2(src, dst))
        print(f"envoyé : {a.vers}/{a.projet}/X et Y ({a.quoi})"); return 0
    if a.cmd == "ecrire":
        shutil.copy2(a.depuis, Path(k[a.etiquette]) / a.fichier); print(f"{a.fichier} déposé dans le bras {a.etiquette}"); return 0
    if a.cmd == "reveler":
        print(f"{a.projet} : X = {k['bras']['X']}, Y = {k['bras']['Y']}"); return 0

if __name__ == "__main__":
    sys.exit(main())
