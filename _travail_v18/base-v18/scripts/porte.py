#!/usr/bin/env python3
"""Porte de fin du cœur DG amélioré (D10, D30, D33, D34). Brouillon 5.6, 2026-12-28 (essai 11 : --etape, menu absent, image agrandie, menu sur photo ; RECETTE-PORTE-ESSAI11.md) ; 5.5, 2026-12-24 (D62 : focus 2.4.11 bloquant ; barre fixe exemptée seulement si opaque : dégradé opaque, opacité × alpha) ; 5.4, 2026-12-22 (résilience D10 : texte doublé, assets retirés en alertes ; 320 px sur contenu réel en bloquant ; portée HON-07 ; rayons emboîtés ; tailles/couleurs au premier écran par mesure.py ; milliers D20/D32, unités et exclusions de Junior ; gabarit et typo fine de V1.8 branchés ; collisions texte-contrôle).

Appelle check_render.py de V1.8 sans le modifier, puis trie :
  BLOQUANTS = cassé mécanique : tout RETURN de check_render (contraste, test littéral, JS, structure...) ;
              débordements horizontaux tous listés (V1.8 n'en isole qu'un par tour) ;
              focus masqué au clavier (WCAG 2.4.11, D62 étape 2) : Tab sur 40 éléments, l'élément focalisé recouvert même en partie par un fixe ou collant étranger.
  ALERTES   = style face aux plafonds, à chaque largeur du mode, PREMIER ÉCRAN, instrument partagé mesure.py :
              > 5 tailles de texte, > 4 couleurs de texte (ou seuils --seuils donnés à la main, axes compris),
              accents sans rôle déclaré, rayons emboîtés faux (enfant arrondi à ≤ 24 px du bord d'un conteneur arrondi :
              rayon intérieur ≈ rayon extérieur − écart, tolérance max(4 px, 25 %) ; champs, boutons, badges < 32 px et pilules exclus). Un élément coloré porte, lui ou un parent,
              data-accent-role="personne|statut|donnee|marque" (liste fermée ; une autre valeur = rôle inconnu ;
              marque : une seule famille de teinte OKLCH (±15°) par page, ses valeurs claires et foncées admises, D48).
  MILLIERS  = montants à devise ou unité (km, kg, m², %, pts, pers ; N°, id, # et années hors devise exclus) : groupés et non groupés mêlés, ou deux familles de séparateurs → bloquant (D20/D32) ;
              séparateur rendu < 0,12 em (lu « 9375 » alors que le texte dit « 9 375 ») → alerte.
  V1.8      = parcours.py finition (lecture seule) : « Habillage de gabarit » et « Typographie fine » → alertes ;
              la correction typo (`parcours.py typo --corriger`) se fait à l'étape 4, jamais ici.
Couleurs converties par le navigateur (canvas 1×1), quel que soit le format (rgb, oklch, color(display-p3)...) ;
format non converti → NON VÉRIFIÉ. Toute mesure qui plante → NON VÉRIFIÉ, jamais un silence.
Sortie courte ; code 0 sans bloquant, 1 avec bloquant, 2 si check_render n'a pas pu s'exécuter.
Compteur de tours par page (3 max) : au 3e tour avec bloquant, NON RÉSOLU en tête du checkpoint ; un 4e appel est refusé (code 3), jamais exécuté.

Usage : porte.py PAGE.html --mode app|site [--seuils T,C] [--assert EXPR ...] [--v18 CHEMIN_SCRIPTS] [--etape E] [--sortie FICHIER.json]
--seuils T,C[,A] fixe à la main les seuils de tailles, de couleurs et d'axes ; défaut 5,4.
"""
import argparse, colorsys, json, os, re, subprocess, sys, tempfile, time
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); import horloge  # noqa: F401  D93 : heure figée pour tout rendu
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import mesure  # instrument partagé de mesure du premier écran (premier écran, px entiers, couleurs converties)

PLAFOND_TAILLES, PLAFOND_COULEURS, PLAFOND_AXES = 5, 4, None
ROLES = ("personne", "statut", "donnee", "marque")  # marque : D48, une seule teinte par page

JS = r"""() => {
  const vw = document.documentElement.clientWidth;
  const cv = document.createElement('canvas'); cv.width = cv.height = 1;
  const cx = cv.getContext('2d', {willReadFrequently: true});
  // couleur CSS quelconque -> [r,g,b,a] lu sur canvas ; null si le format n'est pas compris
  const enRgb = c => { cx.clearRect(0, 0, 1, 1); cx.fillStyle = '#010203'; cx.fillStyle = c;
    if (cx.fillStyle === '#010203' && !/^#010203$/i.test(c)) return null;
    cx.fillRect(0, 0, 1, 1); return [...cx.getImageData(0, 0, 1, 1).data]; };
  const coupe = e => { for (let a = e; a && a !== document.body; a = a.parentElement) {
      const s = getComputedStyle(a);
      if (s.overflowX !== 'visible' || s.clip !== 'auto' || (s.clipPath && s.clipPath !== 'none')) return true; }
    return false; };
  const nom = e => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (e.classList.length ? '.' + [...e.classList].join('.') : '');
  const vis = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && +s.opacity > 0; };
  const out = {deborde: [], colores: [], inconnues: [], rayons: [], rayons_vus: 0};
  // rayons emboîtés : enfant arrondi collé près du bord d'un conteneur arrondi -> rayon attendu = R - écart
  const ISOLES = new Set(['input', 'button', 'select', 'textarea', 'img', 'svg', 'video', 'canvas', 'label']);
  const rayon = (s, r) => Math.min(parseFloat(s.borderTopLeftRadius) || 0, r.height / 2, r.width / 2);
  const pilule = (s, r) => (parseFloat(s.borderTopLeftRadius) || 0) >= Math.min(r.height, r.width) / 2 - 1;
  const cadre = s => { const b = c => c && enRgb(c) && enRgb(c)[3] > 0;
    return b(s.backgroundColor) || (s.borderTopWidth !== '0px' && b(s.borderTopColor)) || (s.boxShadow && s.boxShadow !== 'none'); };
  for (const e of document.body.querySelectorAll('*')) {
    const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    if (r.width > 0 && r.right > vw + 1 && s.position !== 'fixed' && !coupe(e)) {
      const p = e.parentElement;
      if (!(p && p !== document.body && p.getBoundingClientRect().right > vw + 1)) out.deborde.push(nom(e) + ' ' + Math.round(r.right) + '>' + vw);
    }
    if (!vis(e)) continue;
    const texte = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    const porteur = e.closest('[data-accent-role]');
    const role = porteur ? porteur.getAttribute('data-accent-role') : null;
    for (const c of [texte ? s.color : null, s.backgroundColor, s.borderTopWidth !== '0px' ? s.borderTopColor : null]) {
      if (!c) continue;
      const v = enRgb(c);
      if (v === null) { out.inconnues.push(c); continue; }
      if (v[3] > 0) out.colores.push([v.slice(0, 3), role]);
    }
  }
  for (const e of document.body.querySelectorAll('*')) {
    if (ISOLES.has(e.tagName.toLowerCase()) || !vis(e)) continue;
    const s = getComputedStyle(e), r = e.getBoundingClientRect();
    if (!(parseFloat(s.borderTopLeftRadius) > 0) || !cadre(s) || pilule(s, r) || r.height < 32) continue;
    let p = e.parentElement, ps, pr;
    for (; p && p !== document.body; p = p.parentElement) {
      ps = getComputedStyle(p); pr = p.getBoundingClientRect();
      if (parseFloat(ps.borderTopLeftRadius) > 0 && cadre(ps) && vis(p)) break; }
    if (!p || p === document.body || pilule(ps, pr)) continue;
    // écart au coin le plus proche du conteneur ; au-delà de 24 px les coins ne se lisent plus ensemble
    const ecart = Math.min(Math.max(r.left - pr.left, r.top - pr.top), Math.max(pr.right - r.right, pr.bottom - r.bottom),
                           Math.max(r.left - pr.left, pr.bottom - r.bottom), Math.max(pr.right - r.right, r.top - pr.top));
    if (ecart < 0 || ecart > 24) continue;
    out.rayons_vus++;
    const R = rayon(ps, pr), ri = rayon(s, r), attendu = Math.max(R - ecart, 0);
    if (Math.abs(ri - attendu) > Math.max(4, R * 0.25))
      out.rayons.push(nom(e) + ' ' + Math.round(ri) + 'px dans ' + nom(p) + ' ' + Math.round(R) + 'px, écart ' + Math.round(ecart) + ' → attendu ~' + Math.round(attendu));
  }
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT), vus = new Set();
  while (w.nextNode()) {
    const t = w.currentNode; if (!t.textContent.trim()) continue;
    const e = t.parentElement; if (vus.has(e) || getComputedStyle(e).position === 'fixed' || coupe(e)) continue;
    const rg = document.createRange(); rg.selectNodeContents(t);
    const right = Math.max(...[...rg.getClientRects()].map(x => x.right), 0);
    if (right > vw + 1 && e.getBoundingClientRect().right <= vw + 1) { vus.add(e); out.deborde.push(nom(e) + ' (texte) ' + Math.round(right) + '>' + vw); }
  }
  // milliers (D20/D32) : montants suivis ou précédés d'une devise ; groupés ou non, séparateur et sa largeur rendue
  out.milliers = [];
  const NUM = /\d{1,3}(?:[ \u00a0\u202f.,'\u2019]\d{3})+(?:[.,]\d+)?|\d+(?:[.,]\d+)?/g;
  // devises et unités (unités reprises de la version de Junior, 20/12 22h25) ; jamais un numéro (N°, id, #)
  const APRES = /^[ \u00a0\u202f]?(?:€|\$|£|%|(?:FCFA|F[ \u00a0]?CFA|XAF|XOF|EUR|USD|GBP|CHF|CAD|MAD|km|kg|m²|pts|pers\.?)(?![A-Za-zÀ-ÿ]))/i,
        AVANT = /(?:€|\$|£)[ \u00a0\u202f]?$/, NUMERO = /(?:[nN][°o]|\bid\s*[:#]?|#)\s*$/i;
  const w2 = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (w2.nextNode()) {
    const t = w2.currentNode, s = t.textContent, e = t.parentElement;
    if (!s.trim() || !vis(e)) continue;
    for (const m of s.matchAll(NUM)) {
      const i = m.index, j = i + m[0].length;
      if (NUMERO.test(s.slice(Math.max(0, i - 6), i))) continue;
      if (!(APRES.test(s.slice(j, j + 8)) || AVANT.test(s.slice(Math.max(0, i - 3), i)))) continue;
      const g = m[0].match(/^\d{1,3}([ \u00a0\u202f.,'\u2019])\d{3}/);
      const entier = m[0].replace(/[.,]\d+$/, '');
      if (!g && !(/^\d{4,}$/.test(entier))) continue;
      if (!g && /^(19|20)\d\d$/.test(entier) && !/[.,]/.test(m[0]) && !/^[ \u00a0\u202f]?(?:€|\$|£|FCFA|F[ \u00a0]?CFA|XAF|XOF|EUR|USD|GBP|CHF|CAD|MAD)/i.test(s.slice(j, j + 8))) continue;  // année (1900-2099) hors devise
      let ratio = null;
      if (g) { const rg = document.createRange(); rg.setStart(t, i + m[0].indexOf(g[1], 1)); rg.setEnd(t, i + m[0].indexOf(g[1], 1) + 1);
        ratio = rg.getBoundingClientRect().width / (parseFloat(getComputedStyle(e).fontSize) || 16); }
      out.milliers.push({txt: m[0], sep: g ? g[1] : null, ratio});
    }
  }
  return out;
}"""

JS_STRESS = r"""() => {
  // Résilience (D10) : contenu long (chaque texte doublé) et assets absents (images et fonds retirés).
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const nodes = []; let n;
  while ((n = w.nextNode())) { const p = n.parentElement; if (p && !/^(SCRIPT|STYLE|NOSCRIPT)$/.test(p.tagName) && n.nodeValue.trim().length > 1) nodes.push(n); }
  for (const t of nodes) t.nodeValue = t.nodeValue + ' ' + t.nodeValue.trim();
  for (const i of document.querySelectorAll('img')) { i.removeAttribute('srcset'); i.removeAttribute('src'); }
  for (const e of document.querySelectorAll('*')) { if (getComputedStyle(e).backgroundImage.includes('url(')) e.style.backgroundImage = 'none'; }
  return nodes.length;
}"""

JS_COLLISION = r"""() => {
  const vw = document.documentElement.clientWidth;
  const vis = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && +s.opacity > 0; };
  const fixe = e => { for (let a = e; a && a !== document.body; a = a.parentElement) { const p = getComputedStyle(a).position;
    if (p === 'fixed' || p === 'sticky') return a; } return null; };
  const ctl = [...document.querySelectorAll('button,a[href],[role=button],input,select,textarea')].filter(vis);
  const vh = window.innerHeight;
  // bande exemptée (22/12, Junior) : pleine largeur, collée au bord haut ou bas ET réellement opaque et visible ;
  // cherchée du contrôle jusqu'à son ancêtre fixe : un conteneur fixe transparent n'exempte pas le bouton qu'il porte
  // D62 étape 3 : alpha d'une couleur, quelle que soit sa syntaxe (rgba/hsla à virgules, « / a », %)
  const a1 = c => { if (!c || c === 'transparent') return 0;
    const m = c.match(/\/\s*([\d.]+)(%?)\s*\)$/) || c.match(/^(?:rgba|hsla)\([^)]*,\s*([\d.]+)(%?)\s*\)$/);
    return m ? (+m[1]) / (m[2] ? 100 : 1) : 1; };
  const alpha = s => a1(s.backgroundColor);
  // fond image : une image (url) couvre ; un dégradé couvre seulement si toutes ses couleurs sont opaques
  const fondImage = b => { if (!b || b === 'none') return false; if (/url\(/.test(b)) return true;
    const cs = b.match(/(?:rgba?|hsla?|color|oklch|oklab|lab|lch)\([^()]*\)|transparent/g) || [];
    return cs.length > 0 && cs.every(c => a1(c) >= 0.9); };
  const opaque = a => { const s = getComputedStyle(a);
    if (s.visibility !== 'visible' || s.display === 'none') return false;
    let op = 1; for (let x = a; x; x = x.parentElement) op *= +getComputedStyle(x).opacity;
    return fondImage(s.backgroundImage) ? op >= 0.9 : op * alpha(s) >= 0.9; };  // D62 étape 3 : opacité × alpha combinés
  const geo = a => { const r = a.getBoundingClientRect();
    return r.left <= 1 && r.right >= vw - 1 && (r.top <= 1 || r.bottom >= vh - 1); };
  const barre = (c, f) => { for (let a = c; a; a = a.parentElement) { if (geo(a) && opaque(a)) return true; if (a === f) break; }
    return false; };
  const res = {statique: [], flottant: [], masque: [], masque_haut: []};  // D85 : barre du haut au défilement maximal = lisible en remontant
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (w.nextNode()) {
    const t = w.currentNode; if (!t.textContent.trim()) continue;
    const e = t.parentElement; if (!vis(e) || e.closest('button,a[href],[role=button],label,nav,[role=tablist]')) continue;
    const tf = fixe(e), rg = document.createRange(); rg.selectNodeContents(t);
    for (const tr of rg.getClientRects()) { if (!tr.width) continue;
      for (const c of ctl) { const cr = c.getBoundingClientRect();
        const dx = Math.max(cr.left - tr.right, tr.left - cr.right, 0), dy = Math.max(cr.top - tr.bottom, tr.top - cr.bottom, 0);
        const txt = t.textContent.trim().slice(0, 30), nom = c.tagName.toLowerCase() + (c.classList.length ? '.' + c.classList[0] : '');
        if (!fixe(c) && !tf && Math.hypot(dx, dy) < 2) res.statique.push(txt + ' ↔ ' + nom);
        else if (fixe(c) && !tf && dx === 0 && dy === 0)  // seule exemptée : bande pleine largeur, collée au bord, opaque et visible (pli de défilement) ; tout autre élément fixe = flottant (22/12, Junior : plus de seuil en % de largeur)
          (barre(c, fixe(c)) ? (fixe(c).getBoundingClientRect().top <= 1 ? res.masque_haut : res.masque) : res.flottant).push(txt + ' sous ' + nom);
      } } }
  return res; }"""


# Essai 1 Terrific (28/12) : trois défauts vus par Junior, pas par la porte.
JS_ESSAI11 = r"""() => {
  const vw = innerWidth, vh = innerHeight, out = {liens: 0, bascule: false, agrandies: [], nav_photo: []};
  const vis = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    return r.width > 1 && r.height > 1 && s.visibility !== 'hidden' && s.display !== 'none' && +s.opacity > 0.05 && r.right > 0 && r.left < vw; };
  const navs = [...document.querySelectorAll('header nav, nav, [role=navigation]')];
  const liens = new Set();
  navs.forEach(n => n.querySelectorAll('a[href]').forEach(a => { if (vis(a) && a.getBoundingClientRect().top < vh) liens.add(a); }));
  out.liens = liens.size;
  const zone = [...document.querySelectorAll('header, nav, [role=navigation], [role=banner]')];
  out.bascule = zone.some(z => [...z.querySelectorAll('button, summary, [aria-expanded], [aria-controls], label[for]')].some(vis))
             || [...document.querySelectorAll('button[aria-expanded], [aria-controls]')].some(b => vis(b) && b.getBoundingClientRect().top < 120);
  const ecran = vw * vh;
  document.querySelectorAll('img').forEach(im => {
    if (!im.complete || !im.naturalWidth || !vis(im) || /blur\(/.test(getComputedStyle(im).filter)) return;  // fond flouté exprès : exclu
    const r = im.getBoundingClientRect(), s = getComputedStyle(im), fx = r.width / im.naturalWidth, fy = r.height / im.naturalHeight;
    const k = s.objectFit === 'cover' ? Math.max(fx, fy) : s.objectFit === 'contain' || s.objectFit === 'scale-down' ? Math.min(fx, fy) : Math.max(fx, fy);
    const aire = Math.max(0, Math.min(r.right, vw) - Math.max(r.left, 0)) * Math.max(0, Math.min(r.bottom, vh * 3) - Math.max(r.top, 0));
    if (k > 1.25) out.agrandies.push({src: (im.getAttribute('src') || '').split('/').pop().slice(0, 40), k: +k.toFixed(2),
      grande: aire >= 0.25 * ecran, nat: im.naturalWidth + '×' + im.naturalHeight, rendu: Math.round(r.width) + '×' + Math.round(r.height)});
  });
  const transparent = e => { for (let x = e; x && x !== document.documentElement; x = x.parentElement) {
      const s = getComputedStyle(x); if (s.backgroundImage !== 'none') return false;
      const m = s.backgroundColor.match(/[\d.]+/g); if (m && (m.length < 4 || +m[3] > 0.6)) return false;
      if (s.backdropFilter && s.backdropFilter !== 'none') return false; }
    return true; };
  const photos = [...document.querySelectorAll('img')].filter(i => vis(i) && !/blur\(/.test(getComputedStyle(i).filter) && i.getBoundingClientRect().width * i.getBoundingClientRect().height > 0.15 * ecran);
  liens.forEach(a => { const r = a.getBoundingClientRect(); if (r.top > vh) return;
    if (photos.some(i => { const q = i.getBoundingClientRect(); return r.left < q.right && r.right > q.left && r.top < q.bottom && r.bottom > q.top; }))
      out.nav_photo.push((a.textContent || '').trim().slice(0, 24) + (transparent(a) ? ' (sans fond)' : ' (pastille)')); });
  return out;
}"""


def teinte_oklch(hexa):
    """Angle de teinte OKLCH (degrés) d'une couleur #rrggbb (OKLab, Björn Ottosson 2020)."""
    import math
    def lin(c):
        c /= 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(int(hexa[i:i + 2], 16)) for i in (1, 3, 5))
    l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    s_ = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    A = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s_
    B = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s_
    return math.degrees(math.atan2(B, A)) % 360


def chromatique(t):
    h, l, s = colorsys.rgb_to_hls(*[x / 255 for x in t])
    return s > 0.35 and 0.15 < l < 0.85


# D59 (23/12) : 4 alertes de qualité, jamais bloquantes
JS_QUALITE = r"""() => {
  const vis = e => { const r = e.getBoundingClientRect(); const s = getComputedStyle(e);
    return r.width > 1 && r.height > 1 && s.display !== 'none' && s.visibility !== 'hidden'; };
  const nom = e => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + ' « ' + e.textContent.trim().slice(0, 30) + ' »';
  // saut de titre
  const sauts = []; let prec = 0;
  for (const h of document.querySelectorAll('h1,h2,h3,h4,h5,h6')) { if (!vis(h) || h.closest('[aria-hidden="true"]')) continue;
    const n = +h.tagName[1]; if (prec && n > prec + 1) sauts.push(`h${prec} → h${n} ${nom(h)}`); prec = n; }
  // texte justifié (blocs de 80 caractères au moins)
  const just = [];
  for (const e of document.body.querySelectorAll('*')) { const s = getComputedStyle(e);
    if (!/justify/.test(s.textAlign) || !vis(e)) continue;
    const t = [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim();
    if (t.length >= 80) just.push(nom(e)); }
  // texte invisible au repos (après défilement complet) : opacité effective < 0,1
  const exclu = e => e.closest('[hidden],[aria-hidden="true"],[role=tooltip],[role=dialog],[role=menu],[role=alertdialog],dialog:not([open]),[popover],details:not([open]) > :not(summary),.tooltip,[data-state=closed],[inert]');
  const srOnly = e => { const s = getComputedStyle(e); const r = e.getBoundingClientRect();
    return (s.clip && s.clip !== 'auto') || /inset|rect/.test(s.clipPath) || (r.width <= 2 && r.height <= 2); };
  const invis = [];
  for (const e of document.body.querySelectorAll('*')) {
    const t = [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim();
    if (t.length < 3 || !vis(e) || exclu(e) || srOnly(e)) continue;
    let o = 1; for (let a = e; a && a !== document.documentElement; a = a.parentElement) o *= +getComputedStyle(a).opacity;
    if (o < 0.1) invis.push(nom(e)); }
  return {sauts, just, invis};
}"""


def decalage_survol(pg, maxi=30):
    """Survol de chaque lien ou bouton visible : changement de taille de mise en page (offsetWidth/Height, pas transform)
    ou voisin déplacé de plus de 1 px. Transitions coupées pour lire l'état final."""
    pg.add_style_tag(content="*,*::before,*::after{transition:none!important;animation:none!important}")
    n = pg.evaluate("""() => { let i = 0; for (const e of document.querySelectorAll('a, button, [role=button]')) {
        const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2 || getComputedStyle(e).visibility === 'hidden') continue;
        e.setAttribute('data-dg-h', i++); if (i >= %d) break; } return i; }""" % maxi)
    lire = """i => { const e = document.querySelector(`[data-dg-h="${i}"]`); const p = e.parentElement;
        const v = [...(p ? p.children : [])].filter(x => x !== e).slice(0, 12).map(x => [x.offsetLeft, x.offsetTop]);
        return {w: e.offsetWidth, h: e.offsetHeight, v, t: e.textContent.trim().slice(0, 30)}; }"""
    out = []
    for i in range(n):
        try:
            pg.mouse.move(0, 0); av = pg.evaluate(lire, i)
            pg.hover(f'[data-dg-h="{i}"]', timeout=800); pg.wait_for_timeout(30); ap = pg.evaluate(lire, i)
        except Exception:
            continue
        bouge = abs(ap["w"] - av["w"]) > 1 or abs(ap["h"] - av["h"]) > 1 or any(abs(x[0] - y[0]) > 1 or abs(x[1] - y[1]) > 1 for x, y in zip(av["v"], ap["v"]))
        if bouge:
            out.append(f"« {av['t']} » ({av['w']}×{av['h']} → {ap['w']}×{ap['h']})")
    pg.mouse.move(0, 0)
    return out

def focus_masque(pg, maxi=40):
    """WCAG 2.4.11 (D62 étape 2) : Tab au clavier sur les maxi premiers éléments focalisables ; après le défilement
    du navigateur, l'élément focalisé ne doit être recouvert, même en partie, par aucun élément fixe ou collant
    (en-tête, pied, bannière, bouton flottant) qui n'est ni lui ni son ancêtre. Recouvert = un point de l'élément
    (grille 5×3) renvoie, par elementFromPoint, un élément d'un fixe/collant étranger."""
    js = r"""() => { const e = document.activeElement; if (!e || e === document.body) return null;
      const r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return {vu: false};
      const fixe = x => { for (let a = x; a && a !== document.documentElement; a = a.parentElement) {
        const p = getComputedStyle(a).position; if (p === 'fixed' || p === 'sticky') return a; } return null; };
      const f0 = fixe(e); let par = null;
      for (let i = 0; i < 5 && !par; i++) for (let j = 0; j < 3 && !par; j++) {
        const x = r.left + (i + 0.5) * r.width / 5, y = r.top + (j + 0.5) * r.height / 3;
        if (x < 0 || y < 0 || x >= innerWidth || y >= innerHeight) continue;
        const h = document.elementFromPoint(x, y); if (!h || h === e || e.contains(h) || h.contains(e)) continue;
        const f = fixe(h); if (f && f !== f0 && !f.contains(e)) par = f; }
      if (!par) return {vu: true};
      const nom = x => x.tagName.toLowerCase() + (x.classList.length ? '.' + x.classList[0] : '');
      return {vu: true, t: (e.innerText || e.value || e.getAttribute('aria-label') || nom(e)).trim().slice(0, 30), sous: nom(par)}; }"""
    pg.evaluate("window.scrollTo(0, 0)"); pg.evaluate("() => document.activeElement && document.activeElement.blur()")
    out, vus = [], set()
    for _ in range(maxi):
        pg.keyboard.press("Tab")
        try:
            r = pg.evaluate(js)
        except Exception:
            continue
        if r is None:
            break
        if r.get("sous") and r["t"] not in vus:
            vus.add(r["t"]); out.append(f"« {r['t']} » sous {r['sous']}")
    return out

def svg_faux(page, detail):
    """D85 : vrai si chaque paire « a » et « b » est faite de textes SVG dont l'encre ne se touche pas :
    trois captures de la zone commune (a seul, b seul, aucun), pixels d'encre de a et de b comparés."""
    paires = re.findall(r"(\d+) px : « (.+?) » et « (.+?) » \((\d+)×(\d+) px\)", detail)
    if not paires:
        return False
    import io
    import numpy as np
    from PIL import Image
    from playwright.sync_api import sync_playwright
    prep = """([a, b]) => { const els = [...document.querySelectorAll('svg text, svg tspan')];
      const ea = els.find(e => e.textContent.includes(a)), eb = els.find(e => e.textContent.includes(b));
      if (!ea || !eb) return null; ea.setAttribute('data-d85', 'a'); eb.setAttribute('data-d85', 'b');
      ea.scrollIntoView({block: 'center'}); const ra = ea.getBoundingClientRect(), rb = eb.getBoundingClientRect();
      const x = Math.max(0, Math.min(ra.left, rb.left) - 2), y = Math.max(0, Math.min(ra.top, rb.top) - 2);
      return {x, y, width: Math.max(ra.right, rb.right) - x + 4, height: Math.max(ra.bottom, rb.bottom) - y + 4}; }"""
    vue = """k => { for (const e of document.querySelectorAll('[data-d85]')) e.style.visibility = (e.getAttribute('data-d85') === k) ? 'visible' : 'hidden'; }"""
    with sync_playwright() as p:
        nav = p.chromium.launch()
        try:
            for L, a, b, ox, oy in paires:
                pg = nav.new_page(viewport={"width": int(L), "height": mesure.hauteur(int(L))})
                pg.emulate_media(reduced_motion="reduce")
                pg.goto(Path(page).resolve().as_uri(), wait_until="load"); pg.wait_for_timeout(1200)
                if not pg.evaluate(prep, [a, b]):
                    pg.close(); return False
                pg.wait_for_timeout(800)
                clip, img = pg.evaluate(prep, [a, b]), {}
                for k in ("a", "b", "-"):
                    pg.evaluate(vue, k); pg.wait_for_timeout(100)
                    img[k] = np.asarray(Image.open(io.BytesIO(pg.screenshot(clip=clip, animations="disabled"))).convert("L"), int)
                pg.close()
                encre_a = np.abs(img["a"] - img["-"]) > 40
                encre_b = np.abs(img["b"] - img["-"]) > 40
                if (encre_a & encre_b).sum() > 2:
                    return False
        finally:
            nav.close()
    return True


def mesurer(page, largeurs):
    """Une seule ouverture du navigateur pour toutes les largeurs du mode."""
    from playwright.sync_api import sync_playwright
    par_largeur = {}
    with sync_playwright() as p:
        nav = p.chromium.launch()
        try:
            for L in largeurs:
                pg = nav.new_page(viewport={"width": L, "height": mesure.hauteur(L)})
                pg.goto(Path(page).resolve().as_uri(), wait_until="load")
                pg.wait_for_timeout(800)
                par_largeur[L] = pg.evaluate(JS)
                par_largeur[L]["ecran"] = mesure.premier_ecran(pg)
                haut = pg.evaluate(JS_COLLISION)
                pg.evaluate("window.scrollTo(0, document.documentElement.scrollHeight)"); pg.wait_for_timeout(200)
                bas = pg.evaluate(JS_COLLISION)
                par_largeur[L]["collision"] = {"statique": haut["statique"], "flottant": haut["flottant"],
                                               "fin_masquee": bas["masque"] + bas["flottant"] + haut["masque_haut"]}  # D85 : sous la barre du bas en fin de page, ou sous la barre du haut à scroll 0 (aucune position ne le montre)
                try:  # D59 : défilement complet par pas pour déclencher les apparitions, puis relevé ; survol à la plus grande largeur
                    t0 = time.perf_counter()
                    pg.evaluate("async () => { const h = document.documentElement.scrollHeight; for (let y = 0; y <= h; y += innerHeight / 2) { scrollTo(0, y); await new Promise(r => setTimeout(r, 60)); } }")
                    pg.wait_for_timeout(600)
                    q = pg.evaluate(JS_QUALITE)
                    if L == max(largeurs):
                        pg.evaluate("window.scrollTo(0, 0)"); t1 = time.perf_counter()
                        q["survol"] = decalage_survol(pg); q["ms_survol"] = round((time.perf_counter() - t1) * 1000)
                    q["ms"] = round((time.perf_counter() - t0) * 1000)
                    par_largeur[L]["qualite"] = q
                except Exception as exc:
                    par_largeur[L]["qualite"] = {"erreur": type(exc).__name__}
                try:  # essai 11 : menu, images agrandies, menu posé sur une photo (scroll 0)
                    pg.evaluate("window.scrollTo(0, 0)"); pg.wait_for_timeout(150)
                    par_largeur[L]["essai11"] = pg.evaluate(JS_ESSAI11)
                except Exception:
                    pass  # absence → NON VÉRIFIÉ dans main()
                try:  # D62 étape 2 : focus non masqué (2.4.11)
                    t2 = time.perf_counter(); par_largeur[L]["focus"] = focus_masque(pg)
                    par_largeur[L]["ms_focus"] = round((time.perf_counter() - t2) * 1000)
                except Exception:
                    pass  # absence de "focus" → NON VÉRIFIÉ dans main()
                pg.close()
                # résilience (D10) : même largeur, texte doublé et assets retirés ; débordements seulement
                try:
                    pg = nav.new_page(viewport={"width": L, "height": mesure.hauteur(L)})
                    pg.goto(Path(page).resolve().as_uri(), wait_until="load"); pg.wait_for_timeout(500)
                    pg.evaluate(JS_STRESS); pg.wait_for_timeout(300)
                    par_largeur[L]["resil"] = pg.evaluate(JS)["deborde"]
                    pg.close()
                except Exception as exc:
                    par_largeur[L]["resil"] = None
            # 320 px (reflow, équivalent du zoom 400 % à 1280 px) : contenu réel, débordements seulement
            try:
                pg = nav.new_page(viewport={"width": 320, "height": 700})
                pg.goto(Path(page).resolve().as_uri(), wait_until="load"); pg.wait_for_timeout(500)
                par_largeur["320"] = pg.evaluate(JS)["deborde"]
                pg.close()
            except Exception:
                par_largeur["320"] = None
        finally:
            nav.close()
    return par_largeur


def sans_js(page):
    """Texte visible sans JavaScript / avec (D58) : None si la mesure échoue."""
    from playwright.sync_api import sync_playwright
    page = str(page)
    url = Path(page).resolve().as_uri() if "://" not in page else page
    n = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for js in (False, True):
            c = b.new_context(java_script_enabled=js, viewport={"width": 1280, "height": 800})
            pg = c.new_page(); pg.goto(url, wait_until="load", timeout=30000)
            if js: pg.wait_for_timeout(500)
            n[js] = len((pg.evaluate("() => document.body ? document.body.innerText : ''") if js else pg.inner_text("body")).strip())
            c.close()
        b.close()
    return n[False], n[True]


def _empreinte_page(page):
    """Charge la fonction unique empreinte_page depuis le parcours.py voisin (D150)."""
    import importlib.util
    voisin = Path(__file__).resolve().parent / "parcours.py"
    existant = sys.modules.get("parcours")
    if existant is not None and getattr(existant, "__file__", None) and Path(existant.__file__).resolve() == voisin:
        return existant.empreinte_page(page)
    spec = importlib.util.spec_from_file_location("_dg_parcours_empreinte", voisin)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.empreinte_page(page)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("page")
    ap.add_argument("--mode", choices=["app", "site"], required=True, help="app : 390 px ; site/dashboard : 390 et 1440 px (D33)")
    ap.add_argument("--assert", dest="asserts", action="append", default=[], metavar="EXPRESSION",
                    help="test littéral : expression JavaScript vraie à l'état observé (répétable), ex. "
                         "--assert \"document.body.innerText.includes('312 500')\" ; transmise à check_render.py ; fausse = bloquant")
    ici = Path(__file__).resolve().parent  # installé dans scripts/ d'un paquet V1.8 : check_render.py est à côté
    ap.add_argument("--v18", default=None, help="dossier de check_render.py, seulement si ce fichier manque à côté de porte.py")
    ap.add_argument("--seuils", help="T,C[,A] : seuils tailles,couleurs[,axes] donnés à la main ; défaut 5,4")
    ap.add_argument("--sortie", help="écrit une copie supplémentaire du verdict en JSON (bloquants, alertes, non vérifié, états) ; facultatif, porte.py écrit déjà porte-verdict-<page>.json à côté de la page")
    ap.add_argument("--etape", help="étape du travail (ex. construction, remarques-1) : 3 tours par page ET par étape ; un nouveau tour de remarques est une nouvelle étape, jamais un --reset")
    a = ap.parse_args()
    voisin = ici / "check_render.py"
    if voisin.is_file():
        a.v18 = str(ici)  # D145 : le voisin l'emporte ; DG_V18_SCRIPTS et --v18 sont ignorés
    else:
        demande = a.v18 or os.environ.get("DG_V18_SCRIPTS")
        if not demande or not (Path(demande) / "check_render.py").is_file():
            print(f"PORTE {Path(a.page).name} : check_render.py introuvable à côté de porte.py. NON VÉRIFIÉ.")
            raise SystemExit(2)
        a.v18 = demande

    global PLAFOND_TAILLES, PLAFOND_COULEURS, PLAFOND_AXES
    if a.seuils:
        v = [int(float(x)) for x in a.seuils.split(",")]
        PLAFOND_TAILLES, PLAFOND_COULEURS = v[0], v[1]
        PLAFOND_AXES = v[2] if len(v) > 2 else None
    # Chemin absolu sans suivre les liens symboliques, comme empreinte_page et trace (D150).
    page = Path(os.path.abspath(a.page))
    if not page.is_file():
        print(f"PORTE {a.page} : page introuvable. NON VÉRIFIÉ.", file=sys.stderr)
        return 2
    emp = _empreinte_page(page)
    etiq = "".join(c for c in (a.etape or "") if c.isalnum() or c in "-_")[:40]
    compteur = page.parent / (f".porte-{page.stem}-{etiq}.json" if etiq else f".porte-{page.stem}.json")
    deja = json.loads(compteur.read_text())["tour"] if compteur.exists() else 0
    if deja >= 3:
        # D10 / D46 : jamais de 4e tour, même de contrôle (bogue du micro-run Z + I3, « tour 4/3 »).
        print(f"PORTE {page.name} · REFUSÉE : 3 tours déjà faits pour cette page (tour 4/3 interdit).")
        print("Ne relance pas la porte. Au checkpoint : ce qui a changé après le tour 3 est NON VÉRIFIÉ par la porte ;"
              " un bloquant présent au tour 3 reste NON RÉSOLU. Un nouveau run se fait dans un nouveau dossier (--reset retiré, D85).")
        return 3
    tour = deja + 1
    compteur.write_text(json.dumps({"tour": tour}))
    largeurs = [390] if a.mode == "app" else [390, 1440]

    fd, js = tempfile.mkstemp(suffix=".json"); os.close(fd)
    try:
        cmd = [sys.executable, str(Path(a.v18) / "check_render.py"), str(page),
               "--widths", ",".join(map(str, largeurs)), "--json", js]
        for e in a.asserts:
            cmd += ["--assert", e]
        subprocess.run(cmd, capture_output=True, text=True)
        checks = json.loads(Path(js).read_text())["checks"]
    except (OSError, ValueError, KeyError):
        print(f"PORTE {page.name} : check_render n'a pas pu s'exécuter. NON VÉRIFIÉ.")
        return 2
    finally:
        Path(js).unlink(missing_ok=True)
    bloquants = [dict(c) for c in checks if c["status"] == "RETURN"]
    non_verifie = []
    requalifie = []  # D85 : chevauchement de boîtes de texte SVG sans encre touchée = alerte, pas bloquant
    for c in list(bloquants):
        if c["check"].startswith("Chevauchement") and "tronqué" not in c["detail"]:
            try:
                if svg_faux(page, c["detail"]):
                    bloquants.remove(c); requalifie.append(f"Chevauchement de boîtes de texte SVG, encre non touchée (D85) : {c['detail'][:160]}")
            except Exception:
                pass

    try:
        m = mesurer(page, largeurs)
    except Exception as exc:
        m = {}
        non_verifie.append(f"débordements et style ({type(exc).__name__})")

    # page vide sans JavaScript (D58 ; Design Lounge 30/11/2026 : 70 % des sites IA contre 2 % faits main) :
    # bloquant pour un site (vitrine, contenu), alerte pour une app interactive
    vide_alerte = None
    try:
        sj, aj = sans_js(page)
        if aj >= 200 and sj < 0.2 * aj:
            fait = f"{sj} caractères visibles sans JavaScript contre {aj} avec → rendre le contenu en HTML, JavaScript en plus"
            if a.mode == "site":
                bloquants.append({"check": "Page vide sans JavaScript (D58)", "detail": fait})
            else:
                vide_alerte = fait
    except Exception as exc:
        non_verifie.append(f"page sans JavaScript ({type(exc).__name__})")

    # résilience (D10) et 320 px : alertes, jamais bloquantes (contenu simulé) ; mesure ratée → NON VÉRIFIÉ
    r320 = m.pop("320", None) if isinstance(m, dict) else None
    resil_alertes = []
    if m and r320 is None:
        non_verifie.append("320 px (reflow, zoom 400 %)")
    elif r320:
        # 22/12 (Junior) : contenu réel, donc bloquant ; un conteneur en overflow-x auto/scroll (tableau comparatif) est exclu par coupe()
        bloquants.append({"check": "Débordement à 320 px (reflow, zoom 400 %, WCAG 1.4.10)", "detail": f"{len(r320)} élément(s) : " + " ; ".join(r320[:6]) + " → etats-formulaire#mobile"})
    for L, d in m.items():
        rs = d.get("resil")
        if rs is None:
            non_verifie.append(f"{L} px : résilience (texte long, assets absents)")
        elif rs:
            resil_alertes.append(f"{L} px, texte doublé et images retirées : {len(rs)} débordement(s), ex. {' ; '.join(rs[:3])}")
    # débordements : tous les éléments, à chaque largeur
    tous = [f"{L} px : {x}" for L, d in m.items() for x in d["deborde"]]
    if tous:
        detail = f"{len(tous)} élément(s) : " + " ; ".join(tous[:6])
        ov = [c for c in bloquants if c["check"].startswith("Débordement horizontal")]
        if ov:
            ov[0]["detail"] = detail
        else:
            bloquants.append({"check": "Débordement horizontal (porte)", "detail": detail})

    # milliers (D20/D32) : format hétérogène dans une même page = fait local déterministe → bloquant ;
    # séparateur rendu quasi invisible (< 0,12 em, ex. U+202F de Manrope ≈ 0,09 em) → alerte
    vus_m = {}
    for L, d in m.items():
        for x in d.get("milliers", []):
            vus_m.setdefault(x["txt"], x)
    fam = lambda c: "espace" if c in " \u00a0\u202f" else {"'": "apostrophe", "\u2019": "apostrophe"}.get(c, c)
    groupes = [x for x in vus_m.values() if x["sep"]]
    nus = [x["txt"] for x in vus_m.values() if not x["sep"]]
    familles = sorted({fam(x["sep"]) for x in groupes})
    if (groupes and nus) or len(familles) > 1:
        ex = ([f"non groupé : {nus[0]}"] if nus else []) + [f"groupé ({fam(x['sep'])}) : {x['txt']}" for x in groupes[:2]]
        bloquants.append({"check": "Milliers hétérogènes (D20/D32)", "detail": f"{len(nus)} montant(s) non groupé(s), séparateurs {', '.join(familles) or 'aucun'} ; " + " ; ".join(ex).replace("\u202f", "\u2009").replace("\u00a0", " ")})
    fins = [x for x in groupes if x["ratio"] is not None and x["ratio"] < 0.12]
    milliers_alerte = None
    if fins:
        pire = min(fins, key=lambda x: x["ratio"])
        milliers_alerte = (f"{len(fins)} montant(s) au séparateur de milliers quasi invisible (pire : {pire['ratio']:.2f} em, U+{ord(pire['sep']):04X}) : "
                           "U+00A0 ou une police dont l'espace fine se voit")

    alertes, roles_vus, a_corriger = [], {}, []
    if vide_alerte:
        alertes.append(f"PAGE VIDE SANS JAVASCRIPT (D58, app) {vide_alerte}")
    alertes += [f"RÉSILIENCE (D10) {x} → etats-formulaire#troncature, etats-formulaire#mobile" for x in resil_alertes]
    alertes += requalifie
    # D59 : saut de titre, texte justifié, texte invisible au repos, décalage au survol (alertes)
    vus = set()
    for L, d in m.items():
        q = d.get("qualite") or {}
        if "erreur" in q:
            non_verifie.append(f"alertes D59 à {L} px ({q['erreur']})"); continue
        for cle, lib, ren in (("sauts", "SAUT DE TITRE", "typo#titre"), ("just", "TEXTE JUSTIFIÉ", "typo#lecture-echelle"),
                              ("invis", "TEXTE INVISIBLE AU REPOS (opacité, apparition au défilement ratée)", "techniques#mouvement"),
                              ("survol", "DÉCALAGE AU SURVOL (le flux bouge)", "etats-formulaire#etats")):
            v = q.get(cle) or []
            if v and (cle, tuple(v)) not in vus:
                vus.add((cle, tuple(v)))
                alertes.append(f"{lib} (D59) à {L} px : {len(v)} : " + " ; ".join(v[:4]) + f" → {ren}")
        if q.get("ms_survol") is not None:
            print(f"TEMPS D59 : {q['ms']} ms à {L} px, dont survol {q['ms_survol']} ms")
    if milliers_alerte:
        alertes.append(milliers_alerte)
    # collisions texte-contrôle (I3, D39) : fin de page masquée sous une barre fixe = bloquant ; texte collé à un contrôle
    # ou caché au premier écran (scroll 0) sous un bouton flottant = bloquant depuis le banc étape 2 ; texte collé à un contrôle = alerte
    fin, stat, flot = [], [], []
    for L, d in m.items():
        c = d.get("collision", {})
        fin += [f"{L} px : {x}" for x in c.get("fin_masquee", [])]
        stat += [f"{L} px : {x}" for x in c.get("statique", [])]
        flot += [f"{L} px : {x}" for x in c.get("flottant", [])]
    if fin:
        bloquants.append({"check": "Texte masqué en fin de page sous un élément fixe", "detail": " ; ".join(dict.fromkeys(fin))})
    if flot:  # banc étape 2 (22/12, Junior) : texte ou montant masqué au premier écran (scroll = 0) par un élément fixe ou flottant = bloquant
        bloquants.append({"check": "Texte masqué au premier écran (scroll 0) sous un élément fixe ou flottant",
                          "detail": " ; ".join(list(dict.fromkeys(flot))[:4])})
    foc, foc_nv = [], []
    for L, d in m.items():
        if "focus" not in d: foc_nv.append(f"{L} px")
        foc += [f"{L} px : {x}" for x in d.get("focus", [])]
    if foc_nv and m:
        non_verifie.append("focus non masqué 2.4.11 (" + ", ".join(foc_nv) + ")")
    if foc:  # D62 étape 2 : élément focalisé au clavier recouvert, même en partie, par un élément fixe ou collant = bloquant
        bloquants.append({"check": "Focus masqué au clavier (WCAG 2.4.11)",
                          "detail": " ; ".join(list(dict.fromkeys(foc))[:4]) + " → scroll-padding ou marge sous l'élément fixe"})
    if stat:
        alertes.append("texte collé à un contrôle : " + " ; ".join(list(dict.fromkeys(stat))[:4]))
    # signaux V1.8 branchés (lot 1, 20/12 22h52) : lecture seule ; parcours.py finition, deux gestes seulement
    GESTES_V18 = {"Habillage de gabarit": "garde la marque qui encode une information du contenu, retire les autres",
                  "Typographie fine": "étape 4 : `parcours.py typo PAGE --corriger` (la porte ne réécrit jamais la page)"}
    try:
        sys.path.insert(0, str(Path(a.v18)))
        import parcours
        vus_v18 = set()
        for x in parcours.finition(page, largeurs):
            if x["geste"] in GESTES_V18 and x["geste"] not in vus_v18:
                vus_v18.add(x["geste"])
                ligne = f"{x['geste']} ({x['largeur']} px) : {x['mesure'][:160]} → {GESTES_V18[x['geste']]}"
                # typo fine = correction mécanique par outil : ni bloquante, ni comptée pour l'œil séparé
                (a_corriger if x["geste"] == "Typographie fine" else alertes).append(ligne)
    except Exception as exc:
        non_verifie.append(f"habillage de gabarit et typographie fine (parcours.py finition : {type(exc).__name__})")
    for L, d in m.items():
        ec = d["ecran"]
        nt, nc, na = ec["tailles"], ec["couleurs"], ec["axes"]
        if nt > PLAFOND_TAILLES:
            alertes.append(f"{L} px, premier écran : {nt} tailles de texte (plafond {PLAFOND_TAILLES})")
        if nc > PLAFOND_COULEURS:
            alertes.append(f"{L} px, premier écran : {nc} couleurs de texte (plafond {PLAFOND_COULEURS})")
        if PLAFOND_AXES is not None and na > PLAFOND_AXES:
            alertes.append(f"{L} px, premier écran : {na} axes d'alignement (plafond {PLAFOND_AXES})")
        if ec["inconnues"]:
            non_verifie.append(f"{L} px : couleur de texte non convertie, ex. {ec['inconnues'][0][:40]}")
        if d["inconnues"]:
            non_verifie.append(f"{L} px : {len(set(d['inconnues']))} format(s) de couleur non converti(s), ex. {d['inconnues'][0][:40]}")
        for t, role in d["colores"]:
            if chromatique(t):
                roles_vus.setdefault("#%02x%02x%02x" % tuple(t), set()).add(role)
    # rayons : une seule alerte toutes largeurs confondues (un même défaut vu à 390 et 1440 compte une fois)
    rayons = {}
    for L, d in m.items():
        for x in d.get("rayons", []):
            rayons.setdefault(x.split(" → ")[0].rsplit(", écart", 1)[0], f"{x} ({L} px)")
    if rayons:
        vus = max(d.get("rayons_vus", 0) for d in m.values())
        alertes.append(f"{len(rayons)} rayon(s) emboîté(s) faux sur ~{vus} contrôlé(s) (R intérieur ≈ R extérieur − écart) : " + " ; ".join(list(rayons.values())[:3]))
    sans_role = sorted(k for k, r in roles_vus.items() if None in r)
    inconnu = sorted(k for k, r in roles_vus.items() if any(x and x not in ROLES for x in r))
    if sans_role:
        alertes.append(f"{len(sans_role)} accent(s) sans rôle déclaré : {', '.join(sans_role[:5])}")
    if inconnu:
        alertes.append(f"{len(inconnu)} accent(s) au rôle hors liste (personne, statut, donnee, marque) : {', '.join(inconnu[:5])}")
    # D48 : une seule teinte « marque » par page, regroupée par famille de teinte OKLCH (±15°), jamais par code hex :
    # un accent assombri ou éclairci pour tenir 4,5:1 reste la même teinte (21/12, contre-relecture de Junior)
    teintes = []
    for k, r in roles_vus.items():
        if "marque" in r:
            h = teinte_oklch(k)
            if not any(min(abs(h - t), 360 - abs(h - t)) <= 15 for t in teintes):
                teintes.append(h)
    if len(teintes) > 1:
        marques = sorted(k for k, r in roles_vus.items() if "marque" in r)
        alertes.append(f"{len(teintes)} teintes déclarées marque (une seule par page, D48) : {', '.join(marques[:5])}")

    # essai 11 (28/12) : menu présent à chaque largeur (site), image agrandie, menu posé sur une photo sans fond
    e11 = {L: d.get("essai11") for L, d in m.items()}
    if m and any(v is None for v in e11.values()):
        non_verifie.append("menu, images agrandies (essai 11) à " + ", ".join(f"{L} px" for L, v in e11.items() if v is None))
    vus_e = {L: v for L, v in e11.items() if v}
    if a.mode == "site" and vus_e and max(v["liens"] for v in vus_e.values()) >= 2:
        for L, v in sorted(vus_e.items()):
            if v["liens"] < 2 and not v["bascule"]:
                bloquants.append({"check": "Menu absent (essai 11)", "detail": f"{L} px : {v['liens']} lien de navigation visible au premier écran et aucun bouton pour l'ouvrir, alors qu'une autre largeur en montre {max(x['liens'] for x in vus_e.values())}"})
    ag = {}
    for L, v in vus_e.items():
        for x in v["agrandies"]:
            k = (x["src"], x["grande"] and x["k"] > 1.6)
            ag.setdefault(k, f"{x['src']} ×{x['k']} à {L} px ({x['nat']} → {x['rendu']})")
    fortes = [s for (src, f), s in ag.items() if f]
    faibles = [s for (src, f), s in ag.items() if not f and not any(src == s2 for (s2, f2) in ag if f2)]
    if fortes:
        bloquants.append({"check": "Image agrandie au-delà de sa taille (floue, essai 11)", "detail": " ; ".join(fortes[:3]) + " → image source plus grande, ou cadre plus petit"})
    if faibles:
        alertes.append("IMAGE AGRANDIE (> ×1,25, essai 11) : " + " ; ".join(faibles[:3]))
    nph = sorted({f"{L} px : {x}" for L, v in vus_e.items() for x in v["nav_photo"]})
    if nph:
        alertes.append(f"MENU POSÉ SUR UNE PHOTO (essai 11) : {len(nph)} lien(s), ex. " + " ; ".join(nph[:3]) + " → vérifier à l'œil qu'il ne couvre ni visage ni sujet ; sinon barre pleine largeur ou voile")

    print(f"PORTE {page.name} · mode {a.mode} · {', '.join(map(str, largeurs))} px · tour {tour}/3" + (f" · étape {etiq}" if etiq else ""))
    print(f"BLOQUANTS ({len(bloquants)})" + ("" if bloquants else " : aucun"))
    for c in bloquants:
        print(f"- {c['check']} : {c['detail'][:300]}")
    print(f"ALERTES ({len(alertes)}) → corriger ou justifier en une ligne, jamais refus" if alertes else "ALERTES : aucune")
    for x in alertes:
        print(f"- {x}")
    for x in a_corriger:
        print(f"À CORRIGER (outil, étape 4, non compté) : {x}")
    declares = {k: sorted(x for x in r if x) for k, r in roles_vus.items() if any(r)}
    if declares:
        print("RÔLES : " + " ; ".join(f"{k} → {'/'.join(v)}" for k, v in sorted(declares.items())))
    for x in non_verifie:
        print(f"NON VÉRIFIÉ : {x}")
    les_etats = {}
    try:  # D83 : états provoqués par le harnais (etats.py), jamais bloquants ; un tour de reprise, puis la note
        sys.path.insert(0, str(Path(__file__).resolve().parent)); import etats
        les_etats = etats.mesurer(str(page))
        for k, v in les_etats.items():
            print(f"ÉTAT {k} : {v}")
    except Exception as x:
        print(f"ÉTATS NON VÉRIFIÉ : etats.py n'a pas tourné ({type(x).__name__})")
        non_verifie.append(f"états : etats.py n'a pas tourné ({type(x).__name__})")
    verdict = {"page": page.name, "empreinte": emp, "tour": tour, "largeurs": largeurs, "bloquants": bloquants, "alertes": alertes,
               "non_verifie": non_verifie, "etats": les_etats}
    (page.parent / f"porte-verdict-{page.stem}.json").write_text(json.dumps(verdict, ensure_ascii=False), encoding="utf-8")
    if a.sortie:
        Path(a.sortie).write_text(json.dumps(verdict, ensure_ascii=False), encoding="utf-8")
    print("PORTÉE (HON-07) : la porte prouve un rendu mesuré à ces largeurs dans Chromium, pas l'indépendance du jugement ni qu'une tâche réussit.")
    print("ŒIL SÉPARÉ : " + ("à déclencher en STANDARD (≥2 alertes)" if len(alertes) >= 2 else "non déclenché (0-1 alerte)")
          + " ; toujours en DIRECTION et sur flux sensible")
    if bloquants and tour >= 3:
        print("NON RÉSOLU : bloquant persistant après 3 tours. Arrête la boucle et mets-le en tête du checkpoint.")
    elif bloquants:
        print("→ corrige, recapture, relance la porte.")
    return 1 if bloquants else 0


if __name__ == "__main__":
    sys.exit(main())
