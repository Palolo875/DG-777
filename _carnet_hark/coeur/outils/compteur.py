#!/usr/bin/env python3
"""Compteur d'appels : coût réel du run face au budget D5. Brouillon 1, 2026-12-20.

D5 : coût relatif au modèle seul (témoin) — LITE ~1× (lu ≤ 1,2×), STANDARD ≤ 1,5×, DIRECTION ≤ 3×.
Compte sur la trace réelle, jamais sur une estimation de l'agent :
  - tours   = réponses distinctes du modèle (message.id ; Claude Code coupe une réponse en plusieurs lignes) ;
  - appels  = blocs tool_use ;
  - minutes = premier → dernier horodatage ;
  - cache lu = somme de cache_read_input_tokens (une fois par réponse).
Le témoin est une autre trace (--temoin) ou des chiffres relevés (--temoin-tours/-appels/-minutes).
Sans trace lisible (chat, autre outil), --tours/--appels/--minutes donnent le run à la main, marqué « déclaré ».
Appelable en cours de run : il dit combien de tours restent avant dépassement.

Usage : compteur.py [RUN.jsonl] --mode lite|standard|direction (--temoin T.jsonl | --temoin-tours N [--temoin-appels N] [--temoin-minutes M])
                    [--tours N --appels N --minutes M]
Code : 0 dans le budget ; 1 DÉPASSEMENT (tours ou appels) ; 2 NON VÉRIFIÉ (trace illisible ou témoin absent).
"""
import argparse, json, math, sys
from datetime import datetime
from pathlib import Path

BUDGET = {"lite": 1.2, "standard": 1.5, "direction": 3.0}


def date(t):
    try:
        return datetime.fromisoformat(str(t).replace("Z", "+00:00"))
    except ValueError:
        return None


def lire_trace(chemin):
    """Trace Claude Code (.jsonl) → {tours, appels, minutes, cache}. Lève ValueError si rien n'est reconnu."""
    reponses, appels, heures = {}, 0, []
    for n, ligne in enumerate(Path(chemin).read_text(encoding="utf-8").splitlines(), 1):
        if not ligne.strip():
            continue
        try:
            m = json.loads(ligne)
        except json.JSONDecodeError:
            continue
        h = date(m.get("timestamp")) if m.get("timestamp") else None
        if h:
            heures.append(h)
        if m.get("type") != "assistant":
            continue
        msg = m.get("message") or {}
        cle = msg.get("id") or m.get("uuid") or f"l{n}"
        reponses[cle] = msg.get("usage") or reponses.get(cle) or {}
        contenu = msg.get("content")
        if isinstance(contenu, list):
            appels += sum(1 for c in contenu if isinstance(c, dict) and c.get("type") == "tool_use")
    if not reponses:
        raise ValueError("aucune réponse du modèle reconnue (format Claude Code attendu)")
    minutes = (max(heures) - min(heures)).total_seconds() / 60 if len(heures) > 1 else None
    cache = sum(u.get("cache_read_input_tokens", 0) for u in reponses.values())
    return {"tours": len(reponses), "appels": appels, "minutes": minutes, "cache": cache or None}


def fmt(x, unite=""):
    if x is None:
        return "?"
    return (f"{x:.1f}" if isinstance(x, float) else f"{x:,}".replace(",", " ")) + unite


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("trace", nargs="?")
    ap.add_argument("--mode", choices=list(BUDGET), required=True)
    ap.add_argument("--temoin")
    ap.add_argument("--temoin-tours", type=int)
    ap.add_argument("--temoin-appels", type=int)
    ap.add_argument("--temoin-minutes", type=float)
    ap.add_argument("--tours", type=int)
    ap.add_argument("--appels", type=int)
    ap.add_argument("--minutes", type=float)
    a = ap.parse_args()
    plafond = BUDGET[a.mode]

    try:
        if a.trace:
            run, source = lire_trace(a.trace), "trace"
        elif a.tours is not None or a.appels is not None:
            run, source = {"tours": a.tours, "appels": a.appels, "minutes": a.minutes, "cache": None}, "déclaré"
        else:
            raise ValueError("ni trace ni chiffres du run")
        if a.temoin:
            tem = lire_trace(a.temoin)
        elif a.temoin_tours or a.temoin_appels:
            tem = {"tours": a.temoin_tours, "appels": a.temoin_appels, "minutes": a.temoin_minutes, "cache": None}
        else:
            raise ValueError("témoin absent (modèle seul) : pas de coût relatif possible")
    except (OSError, ValueError) as exc:
        print(f"COMPTEUR : {exc}. NON VÉRIFIÉ.")
        return 2

    print(f"COMPTEUR · mode {a.mode.upper()} · plafond D5 {plafond}× le modèle seul · run {source}")
    depasse, compares = [], 0
    for k, unite in (("tours", ""), ("appels", ""), ("minutes", " min")):
        r, t = run.get(k), tem.get(k)
        if r is None or not t:
            print(f"- {k} : run {fmt(r, unite)}, témoin {fmt(t, unite)} → NON VÉRIFIÉ")
            continue
        ratio = r / t
        ligne = f"- {k} : run {fmt(r, unite)}, témoin {fmt(t, unite)} → {ratio:.2f}×"
        if k in ("tours", "appels"):
            compares += 1
            if ratio > plafond:
                depasse.append(f"{k} {ratio:.1f}×")
                ligne += f"  DÉPASSEMENT (plafond {plafond}×)"
            else:
                ligne += f"  reste {math.floor(t * plafond) - r} {k} avant le plafond"
        else:
            ligne += "  (indicatif, non bloquant)"
        print(ligne)
    if run.get("cache"):
        print(f"- cache lu : {fmt(run['cache'])} jetons" + (f" (témoin {fmt(tem['cache'])})" if tem.get("cache") else ""))
    if not compares:
        print("NON VÉRIFIÉ : ni tours ni appels comparables.")
        return 2
    if depasse:
        print(f"DÉPASSEMENT D5 : {', '.join(depasse)}. À écrire en tête du checkpoint (coût), "
              f"et en {a.mode.upper()} : arrêter les passes facultatives, livrer avec ce qui est vérifié.")
        return 1
    print("Dans le budget D5.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
