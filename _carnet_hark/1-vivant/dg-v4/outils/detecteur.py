#!/usr/bin/env python3
"""Détecteur v0 « personne n'a choisi » (D62 étape 4, 2026-12-24). ALERTES seulement, jamais bloquant, séparé de porte.py.
Par défaut : contrôles 3, 7 et 8 (D65, 26/12). Les contrôles 1, 2, 4, 5 sont en essai (--essai) : recette sur 22 planches (banc/) sans défaut
réel prouvé (1, 2 : aucune occurrence ; 4 : signale aussi A6 gagnante ; 5 : seulement la famille A frais, à juger par Junior).

Cinq contrôles, mesurés dans Chromium à 390 et 1440 px (contenu réel, page au repos) :
  1 FAUX GRAS / ITALIQUE : texte en graisse ≥ 600 ou en italique dans une police web chargée dont les chasses
    restent celles du romain 400 (le navigateur fabrique le gras ou l'italique). Polices système ignorées.
  2 IMAGE SOUS-DÉFINIE : image matricielle affichée ≥ 48 px dont la largeur naturelle < 2 × la largeur rendue
    (floue sur écran dense). SVG ignorés.
  3 MARGE LATÉRALE < 16 px (390 px seulement) : texte ou contrôle visible à moins de 16 px du bord gauche ou droit
    de la fenêtre, sauf dans un élément pleine largeur qui a son propre fond (bandeau, barre).
  4 FILETS PARTOUT : un parent dont ≥ 3 enfants frères visibles portent tous un filet (bordure haute ou basse ≥ 1 px)
    → la séparation n'a pas été choisie ; garder l'espace ou un seul filet.
  5 VALEURS DE KIT : ≥ 3 valeurs par défaut d'un kit connu dans la page (couleurs Tailwind 500/600/700, ombres
    Tailwind « shadow »/« shadow-md », bleu #007bff de Bootstrap).
  6 MÉTADONNÉES (--mode site seulement, actif) : un site livré sans <title> non vide, sans meta description, sans
    og:image ou sans favicon (<link rel~=icon>) → l'aperçu de partage et l'onglet sont ceux d'un brouillon.
  9 ORDRE DES BARRES (essai, 26/12) : une valeur plus petite porte une barre plus longue.
  10 TOTAL ≠ SOMME (essai, 26/12) : ligne « Total » différente de la somme des lignes sœurs, sans explication.
Sortie courte ; code 0 (alertes ou rien), 2 si la mesure n'a pas pu se faire (NON VÉRIFIÉ).
Usage : detecteur.py PAGE.html [--mode app|site] [--essai] [--json]
"""
import argparse, json, sys
from pathlib import Path

KIT = {  # Tailwind v3 (500, 600, 700) des teintes les plus courantes + Bootstrap 4 primaire
    "rgb(59, 130, 246)", "rgb(37, 99, 235)", "rgb(29, 78, 216)",      # blue
    "rgb(99, 102, 241)", "rgb(79, 70, 229)", "rgb(67, 56, 202)",      # indigo
    "rgb(139, 92, 246)", "rgb(124, 58, 237)", "rgb(109, 40, 217)",    # violet
    "rgb(16, 185, 129)", "rgb(5, 150, 105)", "rgb(4, 120, 87)",       # emerald
    "rgb(34, 197, 94)", "rgb(22, 163, 74)", "rgb(21, 128, 61)",       # green
    "rgb(239, 68, 68)", "rgb(220, 38, 38)", "rgb(185, 28, 28)",       # red
    "rgb(245, 158, 11)", "rgb(217, 119, 6)", "rgb(180, 83, 9)",       # amber
    "rgb(100, 116, 139)", "rgb(71, 85, 105)", "rgb(51, 65, 85)",      # slate
    "rgb(107, 114, 128)", "rgb(75, 85, 99)", "rgb(55, 65, 81)",       # gray
    "rgb(15, 23, 42)", "rgb(17, 24, 39)",                             # slate-900, gray-900
    "rgb(0, 123, 255)",                                               # Bootstrap 4 primary
}
ESSAI = {"faux", "image", "filets", "kit", "ordre", "total"}  # D65 (26/12) : barre (7) et coupe (8) passent par défaut ; ordre (9) et total (10) en essai
_ESSAI_ANCIEN = {"faux", "image", "filets", "kit"}  # recette du 24/12 : seul 3 (marge) a trouvé un défaut réel (Contact à 6 px, A6/P6)
OMBRES_KIT = ("rgba(0, 0, 0, 0.1) 0px 1px 3px 0px, rgba(0, 0, 0, 0.1) 0px 1px 2px -1px",
              "rgba(0, 0, 0, 0.1) 0px 4px 6px -1px, rgba(0, 0, 0, 0.1) 0px 2px 4px -2px")

JS = r"""async (args) => {
  const [L, KIT, OMBRES] = args; const vw = document.documentElement.clientWidth;
  const vis = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && +s.opacity > 0; };
  const nom = e => e.tagName.toLowerCase() + (e.classList.length ? '.' + e.classList[0] : '');
  const txt = e => (e.innerText || e.getAttribute('alt') || '').trim().replace(/\s+/g, ' ').slice(0, 30);
  const out = {faux: [], image: [], marge: [], filets: [], kit: []};
  await document.fonts.ready;
  // 1 faux gras / italique
  // police web chargée : gras ou italique fabriqué = mêmes chasses que le romain 400 (Chromium épaissit ou penche sans changer
  // les avances) ; une vraie graisse ou un vrai italique change les chasses. Mesure au canvas, une fois par famille et style.
  const web = new Set([...document.fonts].filter(f => f.status === 'loaded').map(f => f.family.replace(/["']/g, '').toLowerCase()));
  const cv = document.createElement('canvas').getContext('2d'), ech = 'Budget commun 137 500 FCFA, dépenses ÉQUILIBRÉES';
  const larg = (fam, g, st) => { cv.font = `${st} ${g} 40px "${fam}", monospace`; return cv.measureText(ech).width; };
  const lourd = {}, penche = {};  // face déclarée ≥ 600 ou italique : le navigateur la prend, rien n'est fabriqué
  for (const f of document.fonts) { if (f.status !== 'loaded') continue; const fam = f.family.replace(/["']/g, '').toLowerCase();
    if (f.weight.split(' ').some(x => +x >= 600 || x === 'bold')) lourd[fam] = true; if (f.style !== 'normal') penche[fam] = true; }
  const memo = {}, vusF = new Set();
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (w.nextNode()) { const e = w.currentNode.parentElement; if (!w.currentNode.textContent.trim() || !e || !vis(e)) continue;
    const s = getComputedStyle(e), fam = s.fontFamily.split(',')[0].replace(/["']/g, '').trim();
    if (!web.has(fam.toLowerCase())) continue; const g = +s.fontWeight, it = s.fontStyle !== 'normal';
    if (g < 600 && !it) continue;
    const k = fam.toLowerCase() + (g >= 600 ? ' ' + g : '') + (it ? ' italique' : '');
    if (!(k in memo)) { const r = larg(fam, 400, 'normal');
      const fl = fam.toLowerCase();
      memo[k] = (g >= 600 && !lourd[fl] && Math.abs(larg(fam, g, 'normal') - r) < 0.5) || (it && !penche[fl] && Math.abs(larg(fam, g >= 600 ? g : 400, 'italic') - larg(fam, g >= 600 ? g : 400, 'normal')) < 0.5); }
    if (memo[k] && !vusF.has(k)) { vusF.add(k); out.faux.push(`${k} (« ${txt(e)} »)`); } }
  // 2 image sous-définie
  for (const im of document.images) { if (!vis(im) || !im.naturalWidth || /\.svg(\?|$)/i.test(im.currentSrc || im.src)) continue;
    const r = im.getBoundingClientRect(); if (r.width < 48) continue;
    if (im.naturalWidth < 2 * r.width) out.image.push(`${im.getAttribute('alt') || (im.currentSrc || im.src).split('/').pop().slice(0, 40)} : ${im.naturalWidth} px pour ${Math.round(r.width)} px affichés`); }
  // 3 marge latérale (390 px)
  if (L <= 400) {
    const fond = e => { for (let a = e; a && a !== document.body; a = a.parentElement) { const s = getComputedStyle(a), r = a.getBoundingClientRect();
      const plein = r.left <= 1 && r.right >= vw - 1; const f = (s.backgroundColor !== 'rgba(0, 0, 0, 0)' && s.backgroundColor !== 'transparent') || s.backgroundImage !== 'none';
      if (plein && f && a !== document.documentElement) { const pad = Math.min(parseFloat(s.paddingLeft), parseFloat(s.paddingRight)); return pad >= 0; } } return false; };
    const vusM = new Set();
    const cands = [];  // texte seulement : la boîte d'un onglet de barre peut toucher le bord, pas son libellé
    const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    while (tw.nextNode()) { const t = tw.currentNode; if (t.textContent.trim()) cands.push(t); }
    for (const c of cands) { let r, e;
      if (c.nodeType === 3) { const rg = document.createRange(); rg.selectNodeContents(c); r = rg.getBoundingClientRect(); e = c.parentElement; }
      else { r = c.getBoundingClientRect(); e = c; }
      if (!e || !vis(e) || r.width < 1 || r.height < 1 || r.right < 0 || r.left > vw) continue;
      const g = r.left, d = vw - r.right; if (g >= 16 && d >= 16) continue;
      if (e.closest('[aria-hidden=true]')) continue;
      let fx = false; for (let a = e; a && a !== document.body; a = a.parentElement) { const p = getComputedStyle(a).position;
        if ((p === 'fixed' || p === 'sticky') && a.getBoundingClientRect().bottom >= innerHeight - 1) { fx = true; break; } }
      if (fx && e.closest('nav,[role=tablist]')) continue;  // barre d'onglets fixée en bas : cellules réparties, pas une marge
      if (getComputedStyle(e).overflowX === 'auto' || e.closest('[style*=overflow]')) continue;
      // le texte d'un bandeau pleine largeur à fond propre compte quand même : seul l'élément pleine largeur lui-même est exempté
      if (r.left <= 1 && r.right >= vw - 1) continue;
      const lib = (c.nodeType === 3 ? c.textContent : txt(c)).trim().replace(/\s+/g, ' ').slice(0, 30);
      const k = lib + Math.round(Math.min(g, d)); if (vusM.has(k)) continue; vusM.add(k);
      out.marge.push(`« ${lib} » à ${Math.round(Math.min(g, d))} px du bord ${g < d ? 'gauche' : 'droit'}`); } }
  // 4 filets partout
  for (const p of document.querySelectorAll('body *')) { const k = [...p.children].filter(vis); if (k.length < 3) continue;
    const filet = e => { const s = getComputedStyle(e);
      const b = side => parseFloat(s[`border${side}Width`]) >= 1 && s[`border${side}Style`] !== 'none' && !/rgba\([^)]*,\s*0\)/.test(s[`border${side}Color`]);
      return b('Top') || b('Bottom'); };
    if (k.every(filet)) out.filets.push(`${nom(p)} : ${k.length} enfants (${nom(k[0])}) tous à filet`); }
  // 5 valeurs de kit
  const kit = new Set();
  for (const e of document.querySelectorAll('body, body *')) { if (!vis(e)) continue; const s = getComputedStyle(e);
    for (const v of [s.color, s.backgroundColor, s.borderTopColor]) if (KIT.includes(v)) kit.add(v);
    if (OMBRES.includes(s.boxShadow)) kit.add('ombre ' + s.boxShadow.slice(0, 30)); }
  out.kit = [...kit];
  // 7 barre ≠ sa valeur (banc 7 lot 1, 25/12) : longueur déclarée en % (style en ligne, direct ou par variable CSS) contre longueur rendue
  out.barre = []; out.coupe = [];
  const regles = [];  // {sel, ax, nom} : règles qui posent height/width par une variable CSS (pseudo-éléments exclus)
  const lire = rules => { for (const r of rules) { if (r.cssRules) lire(r.cssRules); if (!r.style || !r.selectorText || r.selectorText.includes('::')) continue;
    for (const [pr, ax] of [['height','height'],['width','width'],['block-size','height'],['inline-size','width']]) {
      const v = r.style.getPropertyValue(pr); const m = v && v.match(/^\s*var\(\s*(--[\w-]+)\s*\)\s*$/); if (m) regles.push({sel: r.selectorText, ax, nom: m[1]}); } } };
  for (const sh of document.styleSheets) { try { lire(sh.cssRules); } catch (e) {} }
  const cands = new Map();  // élément → {ax, pc}
  for (const e of document.querySelectorAll('[style]')) { const st = e.style;
    for (const a of ['height','width']) { const v = st.getPropertyValue(a).trim(); if (/^[\d.]+%$/.test(v)) cands.set(e, {ax: a, pc: parseFloat(v)}); } }
  for (const rg of regles) { let els; try { els = document.querySelectorAll(rg.sel); } catch (x) { continue; }
    for (const e of els) { if (cands.has(e)) continue; const v = getComputedStyle(e).getPropertyValue(rg.nom).trim();
      if (/^[\d.]+%$/.test(v)) cands.set(e, {ax: rg.ax, pc: parseFloat(v)}); } }
  const groupes = new Map();
  for (const [e, c] of cands) { if (!vis(e)) continue; const ax = c.ax, pc = c.pc;
    const cs = getComputedStyle(e), abs = cs.position === 'absolute' || cs.position === 'fixed';
    const ref = abs ? e.offsetParent : e.parentElement; if (!ref) continue; const rs = getComputedStyle(ref);
    const base = ax === 'height' ? (abs ? ref.clientHeight : ref.clientHeight - parseFloat(rs.paddingTop) - parseFloat(rs.paddingBottom))
                                 : (abs ? ref.clientWidth : ref.clientWidth - parseFloat(rs.paddingLeft) - parseFloat(rs.paddingRight));
    if (base < 20) continue;
    const r = e.getBoundingClientRect(), rendu = ax === 'height' ? r.height : r.width, attendu = base * pc / 100;
    const cle = (e.className || e.tagName) + '|' + ax; if (!groupes.has(cle)) groupes.set(cle, []);
    groupes.get(cle).push({pc, rendu, attendu, lib: txt(ref)}); }
  for (const [cle, g] of groupes) { if (g.length < 3) continue;  // une série (≥ 3 barres de même classe), pas un élément isolé
    const faux = g.filter(x => Math.abs(x.rendu - x.attendu) > 3 && Math.abs(x.rendu - x.attendu) > 0.1 * x.attendu);
    if (faux.length) out.barre.push(`${cle.split('|')[0].toString().split(' ')[0] || 'barre'} (${cle.split('|')[1]}) : ` +
      faux.slice(0, 3).map(x => `${x.pc} % déclaré, ${Math.round(x.rendu)} px rendus pour ${Math.round(x.attendu)} px attendus`).join(' ; ')); }
  // 8 nombre ou unité coupés en fin de ligne (« 18 / h », « < 5 / % », « 3 / 410 »)
  const RX = /\d(?:[\d\u00a0\u202f ,.]*\d)?\s*(?:%|‰|FCFA|XAF|€|\$|km|kg|min|h\b|\/\s*[a-zà-ÿ%]+)/gi;
  const tw2 = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); const vusC = new Set();
  while (tw2.nextNode()) { const t = tw2.currentNode, e = t.parentElement; if (!e || !vis(e) || !t.textContent.trim()) continue;
    if (e.closest('svg,[aria-hidden=true]')) continue;
    for (const m of t.textContent.matchAll(RX)) { const rg = document.createRange(); rg.setStart(t, m.index); rg.setEnd(t, m.index + m[0].length);
      const tops = [...rg.getClientRects()].filter(q => q.width > 0).map(q => q.top);
      if (tops.length < 2) continue; const lh = parseFloat(getComputedStyle(e).fontSize) * 0.6;
      if (Math.max(...tops) - Math.min(...tops) > lh && !vusC.has(m[0])) { vusC.add(m[0]); out.coupe.push(`« ${m[0].replace(/\s+/g, ' ')} »`); } } }
  // 6 métadonnées (lues une fois, à 390 px ; filtrées en Python selon --mode)
  if (L <= 400) { const q = s => document.querySelector(s), c = s => ((q(s) || {}).content || '').trim();
    out.meta = [];
    if (!(document.title || '').trim()) out.meta.push('<title> vide ou absent');
    if (!c('meta[name="description" i]')) out.meta.push('meta description absente');
    if (!c('meta[property="og:image" i]') && !c('meta[name="og:image" i]')) out.meta.push('og:image absente');
    if (![...document.querySelectorAll('link[rel]')].some(l => /(^|\s)icon(\s|$)/i.test(l.rel) && l.getAttribute('href'))) out.meta.push('favicon absent'); }
  return out; }"""


JS2 = r"""() => {
  // 9 ordre des barres (26/12, D64) et 10 total ≠ somme (26/12) — anti-exemples tableaux de bord de Junior (25/12), en essai
  const out = {ordre: [], total: []};
  const vis = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && parseFloat(s.opacity) > 0.05; };
  const NUM = /-?\d{1,3}(?:[ \u00a0\u202f]\d{3})+(?:,\d+)?|-?\d+(?:[.,]\d+)?/g;
  const nb = t => { const m = (t || '').match(NUM); return m ? m.map(x => parseFloat(x.replace(/[ \u00a0\u202f]/g, '').replace(',', '.'))) : []; };
  // 9 : série de ≥ 3 barres (même classe, sans texte, fond plein ; ou rect SVG d'un même parent) ; libellé = 1er nombre de l'ancêtre propre
  const series = new Map();
  for (const e of document.querySelectorAll('body *')) { if (!vis(e)) continue;
    let cle;
    if (e.tagName.toLowerCase() === 'rect') { const p = e.parentNode; cle = 'svg:' + (e.getAttribute('class') || '') + ':' + [...document.querySelectorAll('svg *')].indexOf(p); }
    else { if (e.closest('svg') || (e.textContent || '').trim() || e.children.length || !e.className || typeof e.className !== 'string') continue;
      const bg = getComputedStyle(e).backgroundColor, bi = getComputedStyle(e).backgroundImage;
      if ((bg === 'rgba(0, 0, 0, 0)' || bg === 'transparent') && bi === 'none') continue; cle = 'html:' + e.className; }
    if (!series.has(cle)) series.set(cle, []); series.get(cle).push(e); }
  for (const [cle, g] of series) { if (g.length < 3) continue;
    const rs = g.map(e => e.getBoundingClientRect()), H = rs.map(r => r.height), W = rs.map(r => r.width);
    const ec = a => Math.max(...a) - Math.min(...a); const ax = ec(H) >= ec(W) ? 'height' : 'width';
    const L = ax === 'height' ? H : W; if (ec(L) < 4) continue;
    const vals = g.map(e => { let a = e.parentElement;  // l'ancêtre le plus proche qui a un nombre et ne contient qu'une barre de la série
      for (let i = 0; i < 4 && a; i++, a = a.parentElement) { if (g.filter(x => a.contains(x)).length > 1) return null; const v = nb(a.textContent); if (v.length) return v[0]; }
      return null; });
    if (vals.filter(v => v !== null).length < 3) continue;
    const faux = [];
    for (let i = 0; i < g.length; i++) for (let j = 0; j < g.length; j++) {
      if (vals[i] === null || vals[j] === null || !(vals[i] < vals[j])) continue;
      if (L[i] > L[j] + 2) faux.push(`${vals[i]} → ${Math.round(L[i])} px, ${vals[j]} → ${Math.round(L[j])} px`); }
    if (faux.length) out.ordre.push(`${cle.split(':')[1].split(' ')[0] || 'barre'} (${ax}) : ` + faux.slice(0, 2).join(' ; ')); }
  // 10 : ligne « Total » (tr, li, div, dt/dd…) dont le nombre ≠ somme des lignes sœurs qui la précèdent
  for (const e of document.querySelectorAll('tr, li, div, p, dl > div')) { if (!vis(e)) continue;
    const t = (e.innerText || '').trim(); if (!/^\s*(sous-)?total(?![a-zà-ÿ])/i.test(t) || t.length > 120) continue;
    if (/\b(dont|hors|arrondi|estim|moyenne)\b|\*/i.test(t)) continue;
    const vt = nb(t); if (!vt.length) continue; const tot = vt[vt.length - 1];
    const sœurs = []; let s = e.previousElementSibling;
    while (s && s.tagName === e.tagName) { if (/^\s*(sous-)?total(?![a-zà-ÿ])/i.test(s.innerText || '')) break; const v = nb(s.innerText); if (v.length) sœurs.push(v[v.length - 1]); s = s.previousElementSibling; }
    if (sœurs.length < 2) continue; const somme = sœurs.reduce((a, b) => a + b, 0);
    if (Math.abs(somme - tot) > Math.max(1, 0.005 * Math.abs(tot))) out.total.push(`« ${t.replace(/\s+/g, ' ').slice(0, 50)} » : total ${tot}, somme des ${sœurs.length} lignes ${Math.round(somme * 100) / 100}`); }
  return out; }"""


def mesurer(page):
    from playwright.sync_api import sync_playwright
    res = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        try:
            for L, H in ((390, 844), (1440, 900)):
                pg = b.new_page(viewport={"width": L, "height": H}, device_scale_factor=1)
                pg.goto(Path(page).resolve().as_uri(), wait_until="load"); pg.wait_for_timeout(600)
                res[L] = pg.evaluate(JS, [L, sorted(KIT), list(OMBRES_KIT)]); res[L].update(pg.evaluate(JS2))
                pg.close()
        finally:
            b.close()
    return res


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("page"); ap.add_argument("--json", action="store_true")
    ap.add_argument("--mode", choices=["app", "site"], default="app", help="site : ajoute le contrôle 6 (métadonnées d'un site livré)")
    ap.add_argument("--essai", action="store_true", help="ajoute les contrôles en essai (1, 2, 4, 5) : recette D62 étape 4 sans défaut réel prouvé sur les planches")
    a = ap.parse_args()
    try:
        m = mesurer(a.page)
    except Exception as exc:
        print(f"DÉTECTEUR {Path(a.page).name} : mesure impossible ({type(exc).__name__}). NON VÉRIFIÉ."); return 2
    LIB = {"faux": ("Faux gras ou italique (police sans cette graisse ou ce style)", "charge la graisse ou l'italique, ou n'en mets pas"),
           "image": ("Image sous-définie (< 2× la taille affichée)", "fournis une source ≥ 2× (srcset) ou affiche-la plus petite"),
           "marge": ("Marge latérale < 16 px à 390 px", "padding latéral ≥ 16 px sur le conteneur"),
           "filets": ("Filets partout (chaque bloc frère a son trait)", "l'espace sépare déjà : garde un seul filet, ou aucun"),
           "kit": ("Valeurs de kit par défaut (≥ 3)", "remplace par les valeurs de la direction choisie"),
           "barre": ("Barre de graphique ≠ sa valeur déclarée (longueur rendue ≠ %)", "la longueur rendue doit suivre la valeur : flex-shrink: 0, ou hauteur posée sur un conteneur sans libellé"),
           "coupe": ("Nombre ou unité coupés en fin de ligne", "espace insécable entre le nombre et son unité (U+00A0), ou nowrap"),
           "ordre": ("Barres dans le désordre (plus longue pour une valeur plus petite)", "la longueur doit suivre la valeur affichée : vérifie l'échelle et la donnée de chaque barre"),
           "total": ("Total ≠ somme des lignes affichées", "corrige le total, ou dis pourquoi il diffère (lignes masquées, arrondi)"),
           "meta": ("Métadonnées d'un site livré manquantes", "ajoute title, meta description, og:image et favicon")}
    alertes = {}
    for L, d in m.items():
        for k, v in d.items():
            if not v: continue
            if k == "kit" and len(v) < 3: continue
            if k in ESSAI and not a.essai: continue
            if k == "meta" and a.mode != "site": continue
            alertes.setdefault(k, []).extend(f"{L} px : {x}" for x in v)
    if a.json:
        print(json.dumps(alertes, ensure_ascii=False, indent=1)); return 0
    print(f"DÉTECTEUR {Path(a.page).name} · mode {a.mode} · 390, 1440 px · alertes seulement (D62)")
    if not alertes:
        print("ALERTES : aucune"); return 0
    print(f"ALERTES ({len(alertes)}) → corriger ou justifier en une ligne, jamais refus")
    for k in ("faux", "image", "marge", "filets", "kit", "barre", "ordre", "coupe", "total", "meta"):
        if k in alertes:
            v = list(dict.fromkeys(alertes[k]))
            print(f"- {LIB[k][0]} : {len(v)} : " + " ; ".join(v[:4]) + f" → {LIB[k][1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
