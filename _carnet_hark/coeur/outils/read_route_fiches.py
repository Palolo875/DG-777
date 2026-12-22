# Greffon du carnet (banc étape 2, 22/12) injecté par preparer.sh dans read_route.py de V1.8 :
# « read_route.py FICHE#section » lit la section de fiches/FICHE.md (index du cœur, D50) au lieu d'échouer.
# Tout autre argument passe au lecteur V1.8 inchangé.
def _fiche_ou_main():
    import re as _re
    from pathlib import Path as _P
    _a = [x for x in sys.argv[1:] if not x.startswith('-')]
    if _a and all(_re.fullmatch(r"[a-z0-9-]+#[a-z0-9-]+", x) for x in _a):
        _d = _P(__file__).resolve().parents[1] / "fiches"
        _code = 0
        for x in _a:
            f, s = x.split('#', 1)
            q = _d / f"{f}.md"
            t = q.read_text(encoding="utf-8") if q.exists() else ""
            m = _re.search(r"^## " + _re.escape(s) + r"\s*$(.*?)(?=^## |\Z)", t, _re.M | _re.S)
            if not m:
                print(f"FICHE INTROUVABLE : {x} (fiches/{f}.md, section ## {s})"); _code = 1; continue
            print(f"OWNER: fiches/{f}.md\nHEADING: ## {s}\n---\n{m.group(1).strip()}\n")
        return _code
    return main()


