# Prédiction fixée avant mesure (31/12 03h58) : la page classée dernière (B7) a plus de tailles / familles / couleurs de texte que la première.
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
JS="""()=>{const s=new Set(),f=new Set(),c=new Set();for(const e of document.querySelectorAll('body *')){
 const t=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim().length>1); if(!t)continue;
 const r=e.getBoundingClientRect(); if(r.width<1||r.height<1)continue; const st=getComputedStyle(e);
 if(st.visibility==='hidden'||st.display==='none')continue;
 s.add(Math.round(parseFloat(st.fontSize))); f.add(st.fontFamily.split(',')[0].replace(/["']/g,'').trim()); c.add(st.color);}
 return [s.size,f.size,c.size,[...s].sort((a,b)=>a-b).join(' ')]}"""
with sync_playwright() as p:
    b=p.chromium.launch()
    for lot in sys.argv[1:]:
        for n in ["A7","F7","B7","P7"]:
            fs=[x for x in (Path(lot)/n).glob("*.html")]
            if not fs: continue
            pg=b.new_page(viewport={"width":1440,"height":900}); pg.goto(fs[0].resolve().as_uri()); pg.wait_for_timeout(800)
            r=pg.evaluate(JS); print(Path(lot).parent.name, n, fs[0].name, "tailles",r[0],"familles",r[1],"couleurs texte",r[2],"|",r[3]); pg.close()
    b.close()
