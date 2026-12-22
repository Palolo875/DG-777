#!/usr/bin/env python3
"""Commande unique de contrôle (C2, 2026-12-22, Junior) : un appel au lieu de trois.

Enchaîne, sur la même page et la même largeur :
  1. medianes.py (si --ref) : seuils de retenue tirés des références (D16), passés à la porte ;
  2. porte.py : bloquants mécaniques et alertes (compte 1 tour sur 3, comme un appel direct) ;
  3. refs.py (si --ref) : marqueurs de vague du rendu contre les références (D35).
Chaque outil garde son verdict, imprimé dans son bloc. refs.py et medianes.py tournent à chaque appel : la page change.

Contrat de sortie des sous-outils (sinon PANNE → NON VÉRIFIÉ, code 2, stderr affiché ; 22/12, Junior) :
  medianes 0/1/2 avec en-tête « MÉDIANES » et ligne « → porte.py --seuils » ; porte 0/1/2/3 avec en-tête « PORTE » ;
  refs 0/1/2 avec en-tête « REFS ». Traceback dans stderr, code hors liste, en-tête absent = panne.
  Une panne n'est jamais lue comme un verdict : pas de code 0, pas de « D35 inversion demandée ».
  Médianes en panne alors que des références sont données : la porte tourne avec --seuils 5,4 ANNONCÉ, jamais en silence.

Traces du plancher de désirabilité (D55, 22/12) : en STANDARD et DIRECTION, traces.md (à côté de la page, ou --traces)
  porte trois lignes « Références : », « Typo : », « Capture : ». Seule leur existence est vérifiée, jamais leur qualité.
  Références : 2 URL ou plus, ou « absence — raison ». Typo : « police — raison » (absence refusée : un choix existe toujours).
  Capture : « fichier regardé — constat concret » (défaut ou point vérifié ; « RAS », « propre », « ok »… refusés ;
  fichier .png cité : doit exister), ou « absence — raison ».
  Ligne manquante ou vide, ou absence sans raison : BLOQUANT. Absence annoncée : passe, affichée au résumé. LITE : non requises.

Usage : controle.py PAGE.html --mode app|site [--niveau lite|standard|direction] [--traces FICHIER] [--ref URL ...] [--origine-refs agent|humain] [--assert EXPR ...] [--reset]
Largeur des références : 390 en app, 1440 en site.
Code : 0 rien à corriger ; 1 bloquant (porte ou traces) ; 2 NON VÉRIFIÉ (un outil n'a pas pu mesurer ou est en panne) ; 3 tour refusé.
La ligne D35 dit si refs.py demande l'inversion (version des références principale) : c'est une décision, pas un bloquant.
"""
import argparse, os, re, subprocess, sys
from pathlib import Path

ICI = Path(os.environ.get("DG_CONTROLE_OUTILS") or Path(__file__).resolve().parent)
CONTRAT = {"medianes.py": ((0, 1, 2), "MÉDIANES"), "porte.py": ((0, 1, 2, 3), "PORTE"), "refs.py": ((0, 1, 2), "REFS")}


def lancer(nom, args):
    """Renvoie (code, sortie, panne). panne = texte (stderr compris) quand le contrat n'est pas tenu."""
    codes_ok, entete = CONTRAT[nom]
    try:
        r = subprocess.run([sys.executable, str(ICI / nom), *args], capture_output=True, text=True, timeout=300)
    except Exception as exc:  # outil absent, délai dépassé...
        return 2, "", f"{nom} n'a pas pu s'exécuter ({type(exc).__name__}: {exc})"
    out, err = r.stdout.strip(), r.stderr.strip()
    raison = ("Traceback dans stderr" if "Traceback (most recent call last)" in err
              else f"code {r.returncode} hors contrat {codes_ok}" if r.returncode not in codes_ok
              else f"en-tête « {entete} » absent" if not out.startswith(entete) else None)
    if raison:
        return 2, out, f"{nom} en PANNE ({raison}, code {r.returncode})" + (f"\nstderr :\n{err}" if err else "\nstderr : vide")
    if r.returncode == 2 and err:
        out += "\nstderr :\n" + err
    return r.returncode, out, None


SEP = re.compile(r"\s+[—–-]\s+")
URL = re.compile(r"https?://\S+")
VAGUE = re.compile(r"(ras|r\.a\.s|rien|rien à signaler|rien à dire|ok|okay|propre|rendu propre|bon|bien|tout va bien|parfait|conforme|aucun (problème|défaut|souci)|vu|regardée?|nickel|correct)", re.I)


def verifier_traces(chemin):
    """Renvoie (bloquants, absences, ok) : listes de textes. Existence seulement (D55)."""
    chemin = Path(chemin)
    if not chemin.exists():
        return [f"traces absentes : {chemin.name} introuvable (Références, Typo, Capture)"], [], []
    lignes = {}
    for l in chemin.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\s*[-*]?\s*(Références|Typo|Capture)\s*:\s*(.*)$", l, re.I)
        if m:
            lignes.setdefault(m.group(1).capitalize().replace("References", "Références"), m.group(2).strip())
    bloq, abs_, ok = [], [], []
    for cle in ("Références", "Typo", "Capture"):
        v = lignes.get(cle, "")
        if not v:
            bloq.append(f"{cle} : trace manquante sans explication"); continue
        if v.lower().startswith("absence"):
            parts = SEP.split(v, maxsplit=1)
            if cle == "Typo":
                bloq.append("Typo : absence refusée (note la police choisie et sa raison ; police système permise si justifiée)")
            elif len(parts) < 2 or not parts[1].strip():
                bloq.append(f"{cle} : absence sans raison")
            else:
                abs_.append(f"{cle} : {parts[1].strip()}")
            continue
        if cle == "Références":
            n = len(URL.findall(v))
            (ok if n >= 2 else bloq).append(f"Références : {n} lue(s)" + ("" if n >= 2 else " (2 au moins, ou « absence — raison »)"))
            continue
        parts = SEP.split(v, maxsplit=1)
        if len(parts) < 2 or not parts[0].strip() or not parts[1].strip():
            bloq.append(f"{cle} : « {'police' if cle == 'Typo' else 'fichier regardé'} — {'raison' if cle == 'Typo' else 'constat'} » attendu"); continue
        if cle == "Capture" and (VAGUE.fullmatch(re.sub(r"[\s.!…]+$", "", parts[1].strip())) or len(parts[1].strip()) < 12):
            bloq.append(f"Capture : constat vague « {parts[1].strip()} » (nomme un défaut ou un point vérifié)"); continue
        if cle == "Capture":
            png = re.search(r"\S+\.png\b", parts[0])
            if png and not (chemin.parent / png.group(0)).exists() and not Path(png.group(0)).exists():
                bloq.append(f"Capture : {png.group(0)} introuvable"); continue
        ok.append(f"{cle} : {parts[0].strip()}")
    return bloq, abs_, ok


def main():
    ap = argparse.ArgumentParser(description="porte + refs + medianes en un appel (C2).")
    ap.add_argument("page")
    ap.add_argument("--mode", choices=["app", "site"], required=True)
    ap.add_argument("--ref", action="append", default=[], metavar="URL", help="référence lue (répétable) ; sans --ref : porte seule, seuils 5,4")
    ap.add_argument("--origine-refs", choices=["agent", "humain"], default="agent", help="qui a choisi les références (plafond 5/4 si agent)")
    ap.add_argument("--assert", dest="asserts", action="append", default=[], metavar="EXPRESSION", help="test littéral transmis à porte.py (répétable)")
    ap.add_argument("--reset", action="store_true", help="remet le compteur de tours de la porte à zéro (nouvelle page)")
    ap.add_argument("--niveau", choices=["lite", "standard", "direction"], default="standard", help="mode du run (défaut standard) ; lite : traces non requises")
    ap.add_argument("--traces", metavar="FICHIER", help="fichier des traces D55 (défaut : traces.md à côté de la page)")
    a = ap.parse_args()
    largeur = "390" if a.mode == "app" else "1440"
    codes, pannes, seuils = {}, [], None
    print(f"CONTROLE {Path(a.page).name} · mode {a.mode} · références : {len(a.ref)}")
    refs_args = [x for r in a.ref for x in ("--ref", r)]

    t_bloq, t_abs = [], []
    if a.niveau == "lite":
        print("\n## traces (D55)\nnon requises (LITE).")
    else:
        t_bloq, t_abs, t_ok = verifier_traces(a.traces or Path(a.page).resolve().parent / "traces.md")
        print(f"\n## traces (D55, niveau {a.niveau}, existence seulement)\n"
              + "\n".join([f"BLOQUANT : {x}" for x in t_bloq] + [f"ABSENCE ANNONCÉE : {x}" for x in t_abs] + [f"ok : {x}" for x in t_ok]))

    if a.ref:
        c, out, panne = lancer("medianes.py", [a.page, *refs_args, "--origine-refs", a.origine_refs, "--largeur", largeur])
        m = re.search(r"porte\.py --seuils (\d+,\d+(?:,\d+)?)", out) if not panne else None
        if not panne and not m:
            panne = "medianes.py en PANNE (ligne « → porte.py --seuils » absente)"
        codes["medianes"] = 2 if panne else c
        if panne:
            pannes.append("medianes")
            seuils = "5,4"
            print(f"\n## medianes : NON VÉRIFIÉ\n{panne}" + (f"\nsortie :\n{out}" if out else "")
                  + "\n→ porte lancée avec --seuils 5,4 (repli annoncé : seuils des références NON VÉRIFIÉS)")
        else:
            seuils = m.group(1)
            garde = [l for l in out.splitlines() if l.startswith(("MÉDIANES", "- ", "SEUILS", "NON VÉRIFIÉ", "→")) and "seuil de" not in l]
            print(f"\n## medianes (code {c} ; ses alertes sont reprises par la porte)\n" + "\n".join(garde or [out]))

    porte_args = [a.page, "--mode", a.mode] + (["--seuils", seuils] if seuils else []) + [x for e in a.asserts for x in ("--assert", e)] + (["--reset"] if a.reset else [])
    c, out, panne = lancer("porte.py", porte_args)
    codes["porte"] = 2 if panne else c
    if panne:
        pannes.append("porte")
        print(f"\n## porte : NON VÉRIFIÉE\n{panne}" + (f"\nsortie :\n{out}" if out else ""))
    else:
        print(f"\n## porte (code {c}{', seuils ' + seuils if seuils else ', seuils 5,4 par défaut'})\n{out}")
        if c == 3:
            print("\nRÉSUMÉ : tour refusé (4e appel). NON RÉSOLU en tête du checkpoint."
                  + (f" Traces BLOQUANTES : {len(t_bloq)}." if t_bloq else ""))
            return 3

    if a.ref:
        c, out, panne = lancer("refs.py", [a.page, *refs_args, "--largeur", largeur])
        codes["refs"] = 2 if panne else c
        if panne:
            pannes.append("refs")
            print(f"\n## refs : NON VÉRIFIÉ\n{panne}" + (f"\nsortie :\n{out}" if out else ""))
        else:
            print(f"\n## refs (code {c})\n{out}")
    else:
        print("\n## refs\nnon lancé (aucune --ref) : marqueurs de vague NON VÉRIFIÉS.")

    nv = [k for k, v in codes.items() if v == 2] + ([] if a.ref else ["refs"])
    d35 = "inversion demandée" if codes.get("refs") == 1 else ("NON VÉRIFIÉ" if "refs" in nv else "rien à inverser")
    etat_porte = {1: "BLOQUANT", 2: "NON VÉRIFIÉE"}.get(codes["porte"], "sans bloquant")
    print(f"\nRÉSUMÉ : porte {etat_porte} ; D35 {d35} ; NON VÉRIFIÉ : {', '.join(nv) if nv else 'aucun'}"
          + (f" ; PANNE : {', '.join(pannes)}" if pannes else "")
          + (" ; traces " + ("non requises (LITE)" if a.niveau == "lite" else f"BLOQUANTES ({len(t_bloq)})" if t_bloq else "complètes")
             + (f" ; ABSENCE ANNONCÉE (au checkpoint) : {', '.join(x.split(' :')[0] for x in t_abs)}" if t_abs else "")))
    if pannes:
        return 2
    if codes["porte"] == 1 or t_bloq:
        return 1
    return 2 if nv else 0


if __name__ == "__main__":
    sys.exit(main())
