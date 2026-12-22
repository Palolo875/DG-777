#!/usr/bin/env python3
"""Compteur d'appels : coût réel du run face au budget D5. Brouillon 1, 2026-12-20.

D5 : coût relatif au modèle seul (témoin) — LITE ~1× (lu ≤ 1,2×), DIRECTION ≤ 3× : bloquant sur tours ou appels.
D56 (22/12, amende D5) : STANDARD ≤ 2× la DURÉE du témoin, mêmes conditions ; tours, appels, octets et tokens (entrée/sortie, si la trace les donne) affichés à côté, à titre de contrôle.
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
                    [--octets N --temoin-octets N] [--tokens-entree N --tokens-sortie N --temoin-tokens-entree N --temoin-tokens-sortie N]
Code : 0 dans le budget ; 1 DÉPASSEMENT (tours ou appels ; en STANDARD : durée) ; 2 NON VÉRIFIÉ (trace illisible ou témoin absent).
"""
import argparse, json, math, sys
from datetime import datetime
from pathlib import Path

BUDGET = {"lite": 1.2, "standard": 2.0, "direction": 3.0}
BLOQUE = {"lite": ("tours", "appels"), "standard": ("minutes",), "direction": ("tours", "appels")}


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
    t_in = sum(u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0) for u in reponses.values())
    t_out = sum(u.get("output_tokens", 0) for u in reponses.values())
    return {"tours": len(reponses), "appels": appels, "minutes": minutes, "cache": cache or None,
            "tokens_entree": t_in or None, "tokens_sortie": t_out or None}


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
    ap.add_argument("--octets", type=int, help="octets lus et écrits du run (contrôle, jamais bloquant)")
    ap.add_argument("--temoin-octets", type=int)
    for x in ("tokens-entree", "tokens-sortie", "temoin-tokens-entree", "temoin-tokens-sortie"):
        ap.add_argument("--" + x, type=int, help="contrôle, jamais bloquant" if x == "tokens-entree" else None)
    a = ap.parse_args()
    plafond = BUDGET[a.mode]

    try:
        if a.trace:
            run, source = lire_trace(a.trace), "trace"
        elif a.tours is not None or a.appels is not None or a.minutes is not None:
            run, source = {"tours": a.tours, "appels": a.appels, "minutes": a.minutes, "cache": None}, "déclaré"
        else:
            raise ValueError("ni trace ni chiffres du run")
        if a.temoin:
            tem = lire_trace(a.temoin)
        elif a.temoin_tours or a.temoin_appels or a.temoin_minutes:
            tem = {"tours": a.temoin_tours, "appels": a.temoin_appels, "minutes": a.temoin_minutes, "cache": None}
        else:
            raise ValueError("témoin absent (modèle seul) : pas de coût relatif possible")
    except (OSError, ValueError) as exc:
        print(f"COMPTEUR : {exc}. NON VÉRIFIÉ.")
        return 2

    critere = "durée (D56)" if a.mode == "standard" else "tours ou appels (D5)"
    print(f"COMPTEUR · mode {a.mode.upper()} · plafond {plafond}× le modèle seul sur {critere} · run {source}")
    run["octets"], tem["octets"] = a.octets, a.temoin_octets
    for k in ("tokens_entree", "tokens_sortie"):
        run[k] = getattr(a, k) if getattr(a, k) is not None else run.get(k)
        tem[k] = getattr(a, "temoin_" + k) if getattr(a, "temoin_" + k) is not None else tem.get(k)
    depasse, compares = [], 0
    for k, unite in (("tours", ""), ("appels", ""), ("minutes", " min"), ("octets", " o"), ("tokens_entree", " tok"), ("tokens_sortie", " tok")):
        r, t = run.get(k), tem.get(k)
        if r is None or not t:
            if k not in ("octets", "tokens_entree", "tokens_sortie") or r is not None or t:
                print(f"- {k} : run {fmt(r, unite)}, témoin {fmt(t, unite)} → NON VÉRIFIÉ" + ("  (critère D56 : durée)" if k in BLOQUE[a.mode] else ""))
            continue
        ratio = r / t
        ligne = f"- {k} : run {fmt(r, unite)}, témoin {fmt(t, unite)} → {ratio:.2f}×"
        if k in BLOQUE[a.mode]:
            compares += 1
            if ratio > plafond:
                depasse.append(f"{k} {ratio:.1f}×")
                ligne += f"  DÉPASSEMENT (plafond {plafond}×)"
            else:
                reste = t * plafond - r
                ligne += f"  reste {reste:.1f} min avant le plafond" if k == "minutes" else f"  reste {math.floor(reste)} {k} avant le plafond"
        else:
            ligne += "  (contrôle, non bloquant)"
        print(ligne)
    if run.get("cache"):
        print(f"- cache lu : {fmt(run['cache'])} jetons" + (f" (témoin {fmt(tem['cache'])})" if tem.get("cache") else ""))
    if not compares:
        print("NON VÉRIFIÉ : " + ("durée non comparable (D56)." if a.mode == "standard" else "ni tours ni appels comparables."))
        return 2
    if depasse:
        print(("ÉCHEC SUR LE COÛT (D56) : " if a.mode == "standard" else "DÉPASSEMENT D5 : ") + f"{', '.join(depasse)}. À écrire en tête du checkpoint (coût), "
              f"et en {a.mode.upper()} : arrêter les passes facultatives, livrer avec ce qui est vérifié.")
        return 1
    print("Dans le budget " + ("D56." if a.mode == "standard" else "D5."))
    return 0


if __name__ == "__main__":
    sys.exit(main())
