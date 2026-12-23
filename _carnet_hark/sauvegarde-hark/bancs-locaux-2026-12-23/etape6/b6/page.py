import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from fonts import css
N = '\u00a0'
OUT = '/workspace/work/b6/dg-run/livrable/accueil.html'
CAFES = [
    ("Arabica des Bamboutos", "Cacao, agrume", "Torréfaction moyenne", f"6{N}500"),
    ("Java de Foumbot", "Noisette, miel", "Torréfaction moyenne-claire", f"7{N}000"),
    ("Robusta du Noun", "Corsé, pour le café au lait", "", f"4{N}500"),
]
cafes = ''.join(f'''<li class="cafe"><h2 class="nom">{n}</h2><p class="notes">{t}</p><p class="meta">{r+"<br>" if r else ""}250{N}g, grains ou moulu</p><p class="prix">{p}{N}FCFA</p></li>''' for n, t, r, p in CAFES)

STYLE = css('bsd', 'bss', 'arc') + """
:root{--fond:#F3F4EF;--encre:#1B1D1A;--doux:#4D5249;--cerise:#B3261E;--vert:#5E6B4E;--trait:#1B1D1A2E}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--fond);color:var(--encre);font:400 17px/1.55 Archivo,system-ui,sans-serif}
a{color:inherit}
.w{width:min(1240px,100% - 40px);margin-inline:auto}
.d{font-family:'BS Display',Impact,sans-serif;font-weight:800;line-height:.92;letter-spacing:.005em}
header{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:16px 0}
.logo{font-size:24px;text-decoration:none;text-transform:uppercase}
nav{display:flex;gap:24px;align-items:center;font-size:14px}
nav a.n{text-decoration:none}
.cta{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;background:var(--cerise);color:#fff;font-weight:600;font-size:14px;text-decoration:none}
.hero{display:grid;grid-template-columns:auto 1fr;gap:20px 48px;align-items:end;margin-top:48px}
h1{font-size:clamp(64px,10.5vw,150px);text-transform:uppercase;margin:0;max-width:9ch;text-wrap:balance}
.hero .appui{justify-self:end;margin-bottom:12px}
.appui{font-size:24px;line-height:1.35;max-width:34ch;margin:0;color:var(--encre)}
.cafes{list-style:none;padding:0;margin:56px 0 0;display:grid;grid-template-columns:repeat(3,1fr);border-top:3px solid var(--encre)}
.cafe{display:flex;flex-direction:column;padding:20px 24px 24px 0;border-right:1px solid var(--trait)}
.cafe+.cafe{padding-left:24px}.cafe:last-child{border-right:0}
.cafe .nom{max-width:none;text-transform:none;font-family:'BS Display',Impact,sans-serif;font-weight:800;font-size:44px;line-height:.95;margin:0 0 10px}
.notes{font-size:24px;line-height:1.25;margin:0}
.meta{font-size:14px;color:var(--doux);margin:8px 0 18px}
.prix{font-weight:600;font-size:24px;margin:auto 0 0}
.apres{display:flex;flex-wrap:wrap;gap:12px 28px;align-items:center;margin:28px 0 0;font-size:14px;color:var(--doux)}
section{padding:96px 0}
h2{font-size:clamp(44px,6vw,88px);line-height:1.16;text-transform:uppercase;margin:0 0 28px;max-width:14ch}
.lot{background:var(--encre);color:var(--fond);margin-top:96px}
.lot .g{display:grid;grid-template-columns:5fr 6fr;gap:56px;align-items:start}
.marque{display:inline-block;border:4px solid var(--fond);padding:10px 16px 6px;font-family:'BS Stencil',Impact,sans-serif;font-weight:700;font-size:44px;line-height:1;text-transform:uppercase;margin-bottom:28px}
.lot p{max-width:44ch;margin:0 0 16px}
.lot .doux{color:#C9CDC3}
.schema{width:100%;height:auto;display:block}
.schema text{font-family:Archivo,sans-serif;font-size:14px;fill:var(--fond)}
.schema .pt{font-size:13px;fill:#C9CDC3}
.photo{margin:56px 0 0;aspect-ratio:3/1;border:1px dashed #C9CDC3;display:grid;place-items:center;text-align:center;padding:24px;color:#C9CDC3;font-size:14px}
.livr .g{display:grid;grid-template-columns:1fr 1fr;gap:56px}
.chiffre{display:flex;justify-content:space-between;align-items:baseline;gap:16px;border-top:1px solid var(--trait);padding:20px 0;font-size:24px;line-height:1.25}
.livr .g>div:last-child{align-self:end}
.chiffre b{font-weight:600}
.lieux{display:grid;grid-template-columns:1fr 1fr;border-top:3px solid var(--encre)}
.lieu{padding:24px 24px 0 0}.lieu+.lieu{padding-left:24px;border-left:1px solid var(--trait)}
.lieu h3,.visite h3{font-family:'BS Display',Impact,sans-serif;font-weight:800;font-size:44px;line-height:.95;margin:0 0 12px}
.lieu p{margin:0 0 6px}
.visite{margin-top:72px;display:grid;grid-template-columns:5fr 6fr;gap:56px;align-items:start;border-top:3px solid var(--encre);padding-top:24px}
.visite p{margin:0 0 8px}
.fin{border-top:3px solid var(--encre);padding:72px 0 40px}
.fin h2{max-width:18ch}
.contact{display:flex;flex-wrap:wrap;gap:16px 40px;align-items:center;margin:8px 0 56px;font-size:24px}
.ex{font-size:14px;color:var(--doux);margin:0}
.tag{font-size:14px;color:var(--doux);font-weight:400}
footer{display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px;font-size:14px;color:var(--doux);border-top:1px solid var(--trait);padding-top:20px}
@media (max-width:860px){
 nav a.n{display:none}
 .hero{grid-template-columns:1fr;margin-top:28px}.hero .appui{justify-self:start;margin:0}
 .schema text{font-size:21px}.schema .pt{font-size:18px}
 .appui{font-size:17px}
 .cafes{grid-template-columns:1fr;margin-top:36px}
 .cafe,.cafe+.cafe{padding:18px 0 20px;border-right:0;border-bottom:1px solid var(--trait)}
 .cafe .nom,.lieu h3,.visite h3{font-size:44px}
 .notes{font-size:17px}
 section{padding:64px 0}.lot{margin-top:64px}
 .lot .g,.livr .g,.lieux,.visite{grid-template-columns:1fr;gap:28px}
 .lieu+.lieu{padding-left:0;border-left:0;border-top:1px solid var(--trait)}
 .photo{aspect-ratio:4/3}
 .contact,.chiffre{font-size:17px}
 .marque{font-size:24px}
}
"""

SCHEMA = '''<svg class="schema" viewBox="0 0 480 400" role="img" aria-labelledby="sch-t"><title id="sch-t">Schéma : le café vient de Dschang, Foumbot et Bangangté et se torréfie à Bafoussam</title>
<g stroke="#8E9C7B" stroke-width="3" data-accent-role="donnee"><line x1="235" y1="160" x2="95" y2="245"/><line x1="235" y1="160" x2="330" y2="95"/><line x1="235" y1="160" x2="300" y2="300"/></g>
<circle cx="235" cy="160" r="13" fill="#F3F4EF"/><text x="258" y="150">Bafoussam</text><text class="pt" x="258" y="174">atelier, lots de 12 kg</text>
<g fill="#8E9C7B"><circle cx="95" cy="245" r="8"/><circle cx="330" cy="95" r="8"/><circle cx="300" cy="300" r="8"/></g>
<text x="40" y="275">Dschang</text><text class="pt" x="40" y="294">coopérative</text>
<text x="346" y="92">Foumbot</text><text class="pt" x="346" y="111">coopérative</text>
<text x="316" y="322">Bangangté</text><text class="pt" x="316" y="341">coopérative</text>
<text class="pt" x="0" y="392">Schéma, positions approximatives, pas à l'échelle.</text></svg>'''

BODY = f'''<div class="w"><header><a class="logo d" href="#">Kola &amp; Fils</a>
<nav><a class="n" href="#cafes">Cafés</a><a class="n" href="#atelier">L'atelier</a><a class="n" href="#boutiques">Boutiques</a><a class="cta" href="#commander" data-accent-role="marque">Commander sur WhatsApp</a></nav></header>
<main><div class="hero"><h1 class="d">Torréfié à Bafoussam</h1>
<p class="appui">Trois cafés de l'Ouest, achetés directement aux coopératives et torréfiés par lots de 12{N}kg, deux fois par semaine.</p></div>
<ul class="cafes" id="cafes">{cafes}</ul>
<p class="apres"><span>Livraison à Douala et Yaoundé : 1{N}500{N}FCFA, gratuite dès 20{N}000{N}FCFA.</span><a href="#boutiques">Ou en boutique, à Douala et à Bafoussam</a></p></main></div>

<section class="lot" id="atelier"><div class="w"><div class="g"><div>
<div class="marque">Lot de 12 kg</div>
<h2 class="d">Du coteau à l'atelier</h2>
<p>Kola &amp; Fils achète son café directement à trois coopératives de l'Ouest : Dschang, Foumbot et Bangangté. Pas d'intermédiaire entre elles et l'atelier.</p>
<p>À Bafoussam, le café est torréfié par petits lots de 12 kg, deux fois par semaine.</p>
<p class="doux">Maison fondée en 2019 par Mireille Kola.</p></div>
{SCHEMA}</div>
<div class="photo">Photo à fournir : la torréfaction d'un lot à l'atelier de Bafoussam, prise à la lumière du jour, format 3:1 (4:3 sur téléphone).</div></div></section>

<section class="livr"><div class="w g"><div><h2 class="d">Livré chez vous</h2>
<p>À Douala et à Yaoundé : commandez en ligne ou sur WhatsApp, en grains ou moulu. Le Robusta du Noun est celui qui tient tête au lait.</p></div>
<div><div class="chiffre"><span>Livraison à Douala et Yaoundé</span><b>1{N}500{N}FCFA</b></div>
<div class="chiffre"><span>Dès 20{N}000{N}FCFA de commande</span><b>Offerte</b></div>
<div class="chiffre"><span>Sachet</span><b>250{N}g, grains ou moulu</b></div></div></div></section>

<section id="boutiques"><div class="w"><h2 class="d">Deux boutiques</h2>
<div class="lieux"><div class="lieu"><h3>Bonapriso, Douala</h3><p>Rue Njo-Njo</p><p>Du mardi au samedi, 9{N}h-19{N}h</p></div>
<div class="lieu"><h3>Tamdja, Bafoussam</h3><p>Quartier Tamdja</p><p>Du lundi au samedi, 8{N}h-18{N}h</p></div></div>
<div class="visite"><div><h3>Visitez l'atelier</h3></div><div><p>Le premier samedi du mois à 10{N}h, à Bafoussam. Gratuit, sur inscription.</p><p class="tag">Prochaines dates : samedi 2 janvier et samedi 6 février 2027.</p><p><a href="#commander">S'inscrire par WhatsApp ou par courriel</a></p></div></div></div></section>

<div class="w fin" id="commander"><h2 class="d">Un message suffit pour commander</h2>
<div class="contact"><span><b>WhatsApp</b> +237{N}6{N}77{N}45{N}12{N}90</span><span><b>Courriel</b> commandes@kolaetfils.cm</span></div>
<footer><span>Kola &amp; Fils, torréfacteur à Bafoussam depuis 2019</span><span>Page de démonstration : marque, prix, horaires et coordonnées sont des données d'exemple, sans lien actif.</span></footer></div>'''

os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w').write(f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Kola &amp; Fils — café torréfié à Bafoussam</title><meta name="description" content="Trois cafés de l\'Ouest Cameroun, torréfiés à Bafoussam par lots de 12 kg."><style>{STYLE}</style></head><body>{BODY}</body></html>')
print('ok', os.path.getsize(OUT))
