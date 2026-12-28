import asyncio, json, random, sys, pathlib
from playwright.async_api import async_playwright
B="/workspace/projects/66e4f73b-a799-44aa-b6ed-04dbd74762af/work/DG-777/_carnet_hark/3-preuves/bancs/"
pages={"e2-A":"etape2/A/ecran-accueil.html","e2-B":"etape2/B/ecran-accueil.html",
"e3-Afrais":"etape3/temoin-A-frais/ecran-accueil.html","e3-nouveauB":"etape3/nouveau-B/ecran-accueil.html",
"e4-P":"etape4/aveugle/P.html","e4-Q":"etape4/aveugle/Q.html","e5-A5":"etape5/A5/inscription.html",
"e6-A6":"etape6/resultats/livrables/A6-accueil.html","e6-B6":"etape6/resultats/livrables/B6-accueil.html","e6-P6":"etape6/resultats/livrables/P6-accueil.html",
"l1-A7":"etape7/lot1-tableau-de-bord/resultats/A7/tableau-de-bord.html","l1-B7":"etape7/lot1-tableau-de-bord/resultats/B7/tableau-de-bord.html","l1-F7":"etape7/lot1-tableau-de-bord/resultats/F7/tableau-de-bord.html","l1-P7":"etape7/lot1-tableau-de-bord/resultats/P7/tableau-de-bord.html",
"l2-A7":"etape7/lot2-atelier/resultats/A7/accueil.html","l2-B7":"etape7/lot2-atelier/resultats/B7/accueil.html","l2-F7":"etape7/lot2-atelier/resultats/F7/accueil.html","l2-P7":"etape7/lot2-atelier/resultats/P7/accueil.html","l2-B7d":"etape7/lot2-atelier/resultats-B7d/accueil.html",
"p1-dghark":"palier1/dg-hark/ecran-accueil.html","p1-dgi3":"palier1/dg-i3/ecran-accueil.html"}
JS=r"""()=>{const f=s=>s.replace(/[A-ZÀ-ÖØ-Þ]/g,'X').replace(/[a-zß-öø-ÿœ]/g,'x').replace(/[0-9]/g,'0');
const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){n.nodeValue=f(n.nodeValue);}
document.querySelectorAll('[placeholder]').forEach(e=>e.placeholder=f(e.placeholder));
document.querySelectorAll('input,textarea').forEach(e=>{if(e.value)e.value=f(e.value)});
document.querySelectorAll('[alt],[title],[aria-label]').forEach(e=>{['alt','title','aria-label'].forEach(a=>e.hasAttribute(a)&&e.setAttribute(a,''))});
document.title='x';}"""
async def main():
    random.seed(7); ids=list(pages); random.shuffle(ids)
    key={f"page-{i+1:02d}":k for i,k in enumerate(ids)}
    json.dump(key,open("/workspace/projects/66e4f73b-a799-44aa-b6ed-04dbd74762af/work/test-logo/cle.json","w"),indent=1)
    pathlib.Path("captures").mkdir(exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for anon,k in key.items():
            for w,h,full,suf in [(1440,900,True,"bureau"),(390,844,False,"mobile")]:
                pg=await b.new_page(viewport={"width":w,"height":h})
                try:
                    await pg.goto("file://"+B+pages[k],wait_until="load",timeout=15000)
                except Exception as e: print("warn",k,e)
                await pg.wait_for_timeout(800)
                await pg.evaluate(JS); await pg.wait_for_timeout(300)
                if full:
                    H=await pg.evaluate("document.documentElement.scrollHeight")
                    await pg.screenshot(path=f"captures/{anon}-{suf}.png",clip={"x":0,"y":0,"width":w,"height":min(H,2700)},full_page=True)
                else:
                    await pg.screenshot(path=f"captures/{anon}-{suf}.png")
                await pg.close()
        await b.close()
asyncio.run(main())
