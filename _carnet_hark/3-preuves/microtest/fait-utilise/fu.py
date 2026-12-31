import json,sys,re,unicodedata
from pathlib import Path
from playwright.sync_api import sync_playwright
def plat(s): return "".join(c for c in unicodedata.normalize("NFD",s.lower()) if unicodedata.category(c)!="Mn")
F=json.load(open("forts.json"))["faits"]
B=Path(sys.argv[1])
with sync_playwright() as p:
    b=p.chromium.launch()
    for n in ["A7","B7","F7","P7"]:
        f=next(iter((B/n).rglob("accueil.html")),None) or next(iter((B/n).rglob("*.html")),None)
        if not f: print(n,"pas de page"); continue
        pg=b.new_page(viewport={"width":390,"height":844}); pg.goto(f.resolve().as_uri()); pg.wait_for_timeout(800)
        t=pg.evaluate("()=>document.body.innerText+' '+[...document.querySelectorAll('[alt],[aria-label]')].map(e=>e.getAttribute('alt')||e.getAttribute('aria-label')).join(' ')")
        T=plat(re.sub(r"\s+"," ",t)); res=[]
        for x in F:
            k=sum(1 for m in x["mots"] if plat(m) in T)
            res.append(x["id"]+("✓" if k>=x["min"] else "✗"))
        print(n, f.relative_to(B), " ".join(res), "absents:", sum("✗" in r for r in res))
    b.close()
