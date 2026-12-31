"""horloge.py — heure figée pour tout rendu de la machine (D93, correctif 2 du run 1).
Importé par chaque outil qui ouvre chromium : Date.now() et new Date() rendent DG_HEURE (défaut 2026-01-01T12:00:00,
la même heure que les captures de finition) ; les minuteries tournent normalement (set_fixed_time, pas pause).
Une page qui affiche l'heure, « ouvert maintenant » ou un compte à rebours donne ainsi le même texte à chaque tour :
les clés du tribunal ne changent plus avec l'heure du contrôle. DG_HEURE=reel garde l'horloge réelle.
Limite : check_render.py de V1.8 (appelé par porte.py) n'est pas figé."""
import os

HEURE = os.environ.get("DG_HEURE", "2026-01-01T12:00:00")

if HEURE != "reel":
    try:
        from playwright.sync_api._generated import Browser
        if not getattr(Browser, "_dg_horloge", False):
            _page, _ctx = Browser.new_page, Browser.new_context

            def new_page(self, *a, **k):
                p = _page(self, *a, **k); p.clock.set_fixed_time(HEURE); return p

            def new_context(self, *a, **k):
                c = _ctx(self, *a, **k); c.clock.set_fixed_time(HEURE); return c

            Browser.new_page, Browser.new_context, Browser._dg_horloge = new_page, new_context, True
    except ImportError:
        pass
