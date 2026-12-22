#!/usr/bin/env python3
"""Vérification hors porte, banc étape 5 (formulaire d'inscription en 3 étapes).
N'importe rien de porte.py, mesure.py, controle.py ni de V1.8. Playwright + Chromium seulement.
Usage : verif_etape5.py PAGE.html [--json SORTIE]
Statuts par contrôle : RÉUSSI, ÉCHEC, NON VÉRIFIÉ (panne, élément attendu introuvable, mesure impossible).
Code de sortie : 2 si un contrôle compté est NON VÉRIFIÉ (ou page illisible), sinon 1 si un ÉCHEC, sinon 0.
Contrôles 3, 10 et 14 relevés mais NON COMPTÉS (Junior 22/12 23h42 : ni donnees.md ni WCAG strict ; voir CRITERE.md, équité). Score = 12 contrôles."""
import json, re, sys, time, traceback
from pathlib import Path
from playwright.sync_api import sync_playwright

ATTENTE_CHARGEMENT = 2.6  # donnees.md : 2 s de chargement simulé
DONNEES = dict(prenom="Nadia", nom="Ekwalla", date_iso="2016-05-03", date_fr="03/05/2016",
               instrument="Piano", parent="Paul Ekwalla", tel_ok="+237 6 91 23 45 67", tel_ko="6912",
               date_trop_jeune_iso="2022-03-01", date_trop_jeune_fr="01/03/2022")
RE_CRENEAU = re.compile(r"samedi.{0,6}9\s*h", re.I)
RE_SUIVANT = re.compile(r"continuer|suivant|étape suivante|valider l'étape|^ok$", re.I)
RE_RETOUR = re.compile(r"retour|précédent|modifier|revenir", re.I)
RE_ENVOI = re.compile(r"envoyer|confirmer l'inscription|valider l'inscription|s'inscrire", re.I)

class Panne(Exception):
    """Élément attendu introuvable ou mesure impossible : NON VÉRIFIÉ, jamais ÉCHEC ni RÉUSSI."""

# ---------- utilitaires ----------
def visible_first(loc):
    try:
        n = loc.count()
    except Exception:
        return None
    for i in range(min(n, 20)):
        el = loc.nth(i)
        try:
            if el.is_visible():
                return el
        except Exception:
            pass
    return None

def champ(page, libelle, obligatoire=True):
    """Renvoie (locator, libelle_trouve). libelle_trouve=False si seul un repli (placeholder) le trouve."""
    # nom accessible qui COMMENCE par le libellé (tolère « * » ou « (obligatoire) » après ; évite « Nom » dans « Prénom »)
    rx = re.compile(r"^\s*" + re.escape(libelle), re.I)
    el = visible_first(page.get_by_label(rx))
    if el:
        return el, True
    for role in ("radiogroup", "group", "listbox", "combobox"):
        el = visible_first(page.get_by_role(role, name=rx))
        if el:
            return el, True
    el = visible_first(page.get_by_placeholder(libelle, exact=False))
    if el:
        return el, False
    if obligatoire:
        raise Panne(f"champ « {libelle} » introuvable")
    return None, False

def bouton(page, motif, obligatoire=True):
    for role in ("button", "link"):
        el = visible_first(page.get_by_role(role, name=motif))
        if el:
            return el
    el = visible_first(page.locator("input[type=submit],input[type=button]").filter(has_text=motif))
    if el:
        return el
    if obligatoire:
        raise Panne(f"bouton {motif.pattern} introuvable")
    return None

def tag(loc):
    return loc.evaluate("e => e.tagName.toLowerCase()")

def remplir_date(page, iso, fr):
    """Champ date unique (type=date ou texte jj/mm/aaaa) ou groupe de 3 champs jour / mois / année (modèle GOV.UK).
    Ajout du 23/12 00h05 après la panne du run A5 (groupe de 3 champs) : motif légitime, recette rejouée."""
    el, _ = champ(page, "Date de naissance")
    if tag(el) in ("input", "textarea"):
        t = (el.get_attribute("type") or "").lower()
        el.fill(iso if t == "date" else fr)
        return
    a, m, j = iso.split("-")
    parts = el.locator("input:not([type=hidden]),select")
    n = parts.count()
    if n != 3:
        raise Panne(f"« Date de naissance » : groupe de {n} champs, 3 attendus (jour, mois, année)")
    vals = {"jour": j, "mois": m, "ann": a}
    for i in range(3):
        x = parts.nth(i)
        nom = (x.evaluate("e => ((e.labels && e.labels[0] && e.labels[0].innerText) || e.getAttribute('aria-label') || e.name || e.id || '')") or "").lower()
        cle = next((k for k in vals if k in nom), ["jour", "mois", "ann"][i])
        v = vals[cle]
        if tag(x) == "select":
            x.select_option(value=v) if x.locator(f"option[value='{v}']").count() else x.select_option(value=str(int(v)))
        else:
            x.fill(v)

def choisir(page, libelle, valeur):
    """Choisit `valeur` dans le champ `libelle` (select, groupe radio ou boutons)."""
    el, _ = champ(page, libelle, obligatoire=False)
    if el is not None and tag(el) == "select":
        opts = el.evaluate("e => [...e.options].map(o => ({t: o.textContent.trim(), v: o.value, d: o.disabled}))")
        rx = valeur if isinstance(valeur, re.Pattern) else re.compile(re.escape(valeur), re.I)
        for o in opts:
            if rx.search(o["t"]):
                if o["d"]:
                    return "desactive:" + o["t"]
                el.select_option(value=o["v"])
                return "select"
        raise Panne(f"option {valeur} absente de « {libelle} »")
    rx = valeur if isinstance(valeur, re.Pattern) else re.compile(r"^\s*" + re.escape(valeur), re.I)
    for role in ("radio", "button", "option", "checkbox"):
        r = visible_first(page.get_by_role(role, name=rx))
        if r:
            if r.is_disabled():
                return "desactive:" + (r.get_attribute("aria-label") or r.inner_text() or "")
            if role == "radio":
                r.check(force=True)
            else:
                r.click()
            return role
    t = visible_first(page.get_by_text(rx))
    if t:
        t.click()
        return "texte"
    raise Panne(f"choix {valeur} introuvable pour « {libelle} »")

def etape1_visible(page):
    el = visible_first(page.get_by_label("Prénom de l'élève", exact=False)) or \
         visible_first(page.get_by_placeholder("Prénom", exact=False))
    return el is not None

def remplir_etape1(page, date="ok", instrument="Piano"):
    el, _ = champ(page, "Prénom de l'élève"); el.fill(DONNEES["prenom"])
    el, _ = champ(page, "Nom de l'élève"); el.fill(DONNEES["nom"])
    if date == "ok":
        remplir_date(page, DONNEES["date_iso"], DONNEES["date_fr"])
    else:
        remplir_date(page, DONNEES["date_trop_jeune_iso"], DONNEES["date_trop_jeune_fr"])
    return choisir(page, "Instrument", instrument)

def suivant(page, doit_avancer=False):
    bouton(page, RE_SUIVANT).click()
    if doit_avancer:
        time.sleep(0.4)
        if etape1_visible(page):
            raise Panne("étape 1 remplie avec les données valides, mais refusée")

def attendre_creneaux(page):
    fin = time.time() + 5
    while time.time() < fin:
        if creneau_visible(page):
            return
        time.sleep(0.2)
    raise Panne("aucun créneau « samedi 9 h » visible 5 s après l'étape 1 (Piano)")

def creneau_visible(page):
    for role in ("radio", "button", "option"):
        if visible_first(page.get_by_role(role, name=RE_CRENEAU)):
            return True
    sel, _ = champ(page, "Créneau", obligatoire=False)
    if sel is not None and tag(sel) == "select":
        return any(RE_CRENEAU.search(t) for t in sel.evaluate("e => [...e.options].map(o => o.textContent)"))
    return visible_first(page.get_by_text(RE_CRENEAU)) is not None

def jusqu_etape3(page):
    remplir_etape1(page)
    suivant(page, True)
    attendre_creneaux(page)
    choisir(page, "Créneau", RE_CRENEAU)
    suivant(page)
    champ(page, "Nom du parent")  # Panne si l'étape 3 n'arrive pas

def remplir_etape3(page, tel):
    el, _ = champ(page, "Nom du parent"); el.fill(DONNEES["parent"])
    el, _ = champ(page, "Téléphone"); el.fill(tel)
    c, _ = champ(page, "J'accepte le règlement")
    c.check(force=True) if (c.get_attribute("type") or "") == "checkbox" else c.click()

def confirmation_visible(page, delai=3.0):
    """Vrai si, dans `delai` s, l'étape 3 a disparu (ni bouton d'envoi, ni champ Téléphone visibles) et le prénom de l'élève s'affiche.
    Durci le 23/12 00h10 : un bouton relibellé « Envoi en cours… » sur l'étape 3 (avec son récapitulatif) ne compte plus comme confirmation."""
    fin = time.time() + delai
    while True:
        time.sleep(0.3)
        envoi = bouton(page, RE_ENVOI, obligatoire=False)
        tel = visible_first(page.get_by_label(re.compile(r"^\s*Téléphone", re.I)))
        txt = page.evaluate("() => document.body.innerText")
        if envoi is None and tel is None and DONNEES["prenom"] in txt:
            return True
        if time.time() > fin:
            return False

JS_TEXTE_VISIBLE = "() => document.body.innerText"

# ---------- contraste ----------
JS_CONTRASTE = r"""
() => {
  const parse = s => { const m = s.match(/rgba?\(([^)]+)\)/); if (!m) return null;
    const p = m[1].split(/[ ,\/]+/).filter(Boolean).map(x => x.endsWith('%') ? parseFloat(x)/100 : parseFloat(x));
    return {r:p[0], g:p[1], b:p[2], a: p.length > 3 ? p[3] : 1}; };
  const lum = c => { const f = v => { v/=255; return v <= 0.03928 ? v/12.92 : Math.pow((v+0.055)/1.055, 2.4); };
    return 0.2126*f(c.r) + 0.7152*f(c.g) + 0.0722*f(c.b); };
  const vis = e => { const r = e.getBoundingClientRect(); const s = getComputedStyle(e);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none'; };
  const out = {mesures: 0, echecs: [], inconnus: []};
  for (const e of document.querySelectorAll('body *')) {
    if (!vis(e)) continue;
    const t = [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim();
    if (!t) continue;
    if (e.closest('[disabled],[aria-disabled=true]')) continue;      // WCAG 1.4.3 : composant inactif exempté
    if (e.closest('.sr-only,.visually-hidden')) continue;
    // Composition (Junior 23/12 00h15) : opacité des ancêtres et fonds semi-transparents composés jusqu'au premier fond opaque ;
    // image ou dégradé = NON VÉRIFIÉ ; opacité portée par le fond opaque lui-même ou au-dessus = NON VÉRIFIÉ (mélange avec la couche du dessous).
    let opTexte = 1, couches = [], fond = null, inconnu = null;
    for (let n = e; n; n = n.parentElement) {
      const s = getComputedStyle(n); const o = parseFloat(s.opacity);
      if (s.backgroundImage !== 'none') { inconnu = 'image ou dégradé de fond'; break; }
      const b = parse(s.backgroundColor);
      if (b && b.a >= 0.99) { if (o < 0.99) inconnu = 'opacité sur le fond opaque'; else fond = b; break; }
      opTexte *= o;
      if (b && b.a > 0.01) couches.push({r: b.r, g: b.g, b: b.b, a: b.a * (o < 0.99 ? 1 : 1)});
    }
    if (!inconnu && !fond) fond = {r:255, g:255, b:255, a:1};
    const s = getComputedStyle(e); const c0 = parse(s.color);
    if (!inconnu && !c0) inconnu = 'couleur illisible';
    if (inconnu) { out.inconnus.push(t.slice(0, 30) + ' (' + inconnu + ')'); continue; }
    const mix = (h, b, a) => ({r: h.r * a + b.r * (1 - a), g: h.g * a + b.g * (1 - a), b: h.b * a + b.b * (1 - a), a: 1});
    let arriere = fond; for (let k = couches.length - 1; k >= 0; k--) arriere = mix(couches[k], arriere, couches[k].a);
    const c = mix(c0, arriere, c0.a * opTexte);
    const L1 = lum(c), L2 = lum(arriere); const ratio = (Math.max(L1, L2) + 0.05) / (Math.min(L1, L2) + 0.05);
    const px = parseFloat(s.fontSize), gras = parseInt(s.fontWeight) >= 700;
    const seuil = (px >= 24 || (px >= 18.66 && gras)) ? 3 : 4.5;
    out.mesures++;
    if (ratio < seuil - 0.005) out.echecs.push(`${t.slice(0, 30)} ${ratio.toFixed(2)}:1 < ${seuil} (${px}px)`);
  }
  return out;
}"""

# ---------- cibles ----------
JS_CIBLES = r"""
() => {
  const vis = e => { const r = e.getBoundingClientRect(); const s = getComputedStyle(e);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none'; };
  const sel = 'a[href],button,input:not([type=hidden]),select,textarea,[role=button],[role=radio],[role=checkbox],[role=option],[tabindex]:not([tabindex="-1"])';
  const res = {total: 0, petits: [], ge44: 0, exemptes: 0};
  const cibles = [];
  for (const e of document.querySelectorAll(sel)) {
    if (!vis(e) && !(e.type === 'radio' || e.type === 'checkbox')) continue;
    if (e.tagName === 'A' && e.closest('p,li') && e.closest('p,li').innerText.trim().length > e.innerText.trim().length + 3) continue; // lien dans une phrase : exception WCAG 2.5.8
    let r = e.getBoundingClientRect(); let w = r.width, h = r.height;
    if (e.type === 'radio' || e.type === 'checkbox') {
      const l = e.closest('label') || (e.id && document.querySelector(`label[for="${e.id}"]`));
      if (l) { const q = l.getBoundingClientRect(); w = Math.max(w, q.width); h = Math.max(h, q.height); }
      if (!vis(e) && !l) continue;
    }
    if (w === 0 && h === 0) continue;
    res.total++;
    // boîte de la cible (avec son libellé pour radio / case), pour l'exception d'espacement
    let bx = r; if ((e.type === 'radio' || e.type === 'checkbox')) { const l = e.closest('label') || (e.id && document.querySelector(`label[for="${e.id}"]`)); if (l) bx = l.getBoundingClientRect(); }
    cibles.push({e, nom: `${e.tagName.toLowerCase()} « ${(e.innerText || e.value || e.getAttribute('aria-label') || '').trim().slice(0, 20)} » ${Math.round(w)}×${Math.round(h)}`,
                 petit: (w < 24 - 0.5 || h < 24 - 0.5), cx: bx.left + bx.width / 2, cy: bx.top + bx.height / 2,
                 l: bx.left, t: bx.top, rr: bx.right, b: bx.bottom});
    if (h >= 44 && w >= 44) res.ge44++;
  }
  // WCAG 2.5.8, exception d'espacement (Junior 23/12 00h15) : un cercle de 24 px de diamètre centré sur la cible sous-dimensionnée
  // ne croise aucune autre cible, ni le cercle d'une autre cible sous-dimensionnée.
  const croiseRect = (c, o) => { const dx = Math.max(o.l - c.cx, 0, c.cx - o.rr), dy = Math.max(o.t - c.cy, 0, c.cy - o.b); return dx * dx + dy * dy < 144 - 0.01; };
  for (const c of cibles) { if (!c.petit) continue;
    let conflit = null;
    for (const o of cibles) { if (o === c || o.e.contains(c.e) || c.e.contains(o.e)) continue;
      if (croiseRect(c, o)) { conflit = o; break; }
      if (o.petit && Math.hypot(o.cx - c.cx, o.cy - c.cy) < 24 - 0.01) { conflit = o; break; } }
    if (conflit) res.petits.push(c.nom + ' (trop près de ' + conflit.nom.split(' »')[0] + ' »)'); else res.exemptes++;
  }
  return res;
}"""

JS_DEBORD = r"""
() => { let max = 0, qui = '';
  const defile = e => { for (let n = e.parentElement; n && n !== document.body; n = n.parentElement) {
      const o = getComputedStyle(n).overflowX; if (o === 'auto' || o === 'scroll' || o === 'hidden') return true; } return false; };
  for (const e of document.querySelectorAll('body *')) { const r = e.getBoundingClientRect(); const s = getComputedStyle(e);
    if (r.width === 0 || r.height === 0 || s.visibility === 'hidden' || s.display === 'none') continue;
    if (s.position === 'absolute' && (e.classList.contains('sr-only') || e.classList.contains('visually-hidden'))) continue;
    if (defile(e)) continue;
    if (r.right > max) { max = r.right; qui = e.tagName.toLowerCase() + (e.id ? '#' + e.id : ''); } }
  return {sw: document.documentElement.scrollWidth, bord: Math.round(max), qui}; }"""

JS_STYLES_FOCUS = r"""
() => { const sig = e => { const f = x => { const s = getComputedStyle(x); return [s.outlineStyle, s.outlineWidth, s.outlineColor, s.boxShadow, s.borderTopColor, s.borderBottomColor, s.borderBottomWidth, s.backgroundColor, s.color, s.textDecorationLine].join('|'); };
  const l = (e.labels && e.labels[0]) || e.closest('label'); return f(e) + '#' + (l ? f(l) : ''); };
  const sel = 'a[href],button,input:not([type=hidden]),select,textarea,[role=button],[role=radio],[role=checkbox],[tabindex]:not([tabindex="-1"])';
  let i = 0; const out = {};
  for (const e of document.querySelectorAll(sel)) { if (!e.dataset.v5) e.dataset.v5 = 'f' + (i++);
    const s = getComputedStyle(e);
    out[e.dataset.v5] = sig(e); }
  return out; }"""
JS_FOCUS_ACTIF = r"""
() => { const sig = e => { const f = x => { const s = getComputedStyle(x); return [s.outlineStyle, s.outlineWidth, s.outlineColor, s.boxShadow, s.borderTopColor, s.borderBottomColor, s.borderBottomWidth, s.backgroundColor, s.color, s.textDecorationLine].join('|'); };
  const l = (e.labels && e.labels[0]) || e.closest('label'); return f(e) + '#' + (l ? f(l) : ''); };
  const e = document.activeElement; if (!e || e === document.body) return null;
  const s = getComputedStyle(e);
  return {id: e.dataset.v5 || null, nom: (e.getAttribute('aria-label') || e.labels?.[0]?.innerText || e.innerText || e.value || e.tagName).trim().slice(0, 25),
    style: sig(e),
    outline: s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) > 0 }; }"""

# ---------- contrôles ----------
def c1_noms(page):
    manquants = []
    for lib in ["Prénom de l'élève", "Nom de l'élève", "Date de naissance", "Instrument"]:
        el, ok = champ(page, lib, obligatoire=False)
        if el is None:
            raise Panne(f"aucun champ pour « {lib} », même par repli")
        if not ok:
            manquants.append(lib)
    jusqu_etape3_depuis_ici(page)
    for lib in ["Nom du parent", "Téléphone", "E-mail", "J'accepte le règlement"]:
        el, ok = champ(page, lib, obligatoire=False)
        if el is None:
            raise Panne(f"aucun champ pour « {lib} », même par repli")
        if not ok:
            manquants.append(lib)
    return ("ÉCHEC", "sans nom accessible : " + ", ".join(manquants)) if manquants else ("RÉUSSI", "8 champs nommés")

def jusqu_etape3_depuis_ici(page):
    jusqu_etape3(page)

def c2_c3_erreurs(page):
    avant = page.evaluate(JS_TEXTE_VISIBLE)
    suivant(page)
    time.sleep(0.4)
    if not etape1_visible(page):
        return ("ÉCHEC", "étape 1 vide acceptée"), ("ÉCHEC", "pas d'erreur, donc pas de focus")
    el, _ = champ(page, "Prénom de l'élève")
    info = el.evaluate("""e => { const ids = ((e.getAttribute('aria-describedby') || '') + ' ' + (e.getAttribute('aria-errormessage') || '')).trim().split(/\\s+/).filter(Boolean);
        const lie = ids.map(i => document.getElementById(i)).filter(x => x && x.offsetParent !== null && x.innerText.trim()).map(x => x.innerText.trim());
        const bloc = e.closest('label,fieldset,.champ,.field,div'); 
        return {invalid: e.getAttribute('aria-invalid'), lie, natif: !e.validity.valid && !!e.validationMessage, msg: e.validationMessage,
                bloc: bloc ? bloc.innerText : '', actif: document.activeElement === e,
                actifInfo: document.activeElement ? (document.activeElement.getAttribute('role') || document.activeElement.tagName) + ':' + (document.activeElement.innerText || '').slice(0, 60) : '',
                actifTag: document.activeElement ? document.activeElement.tagName.toLowerCase() : '',
                actifRole: document.activeElement ? (document.activeElement.getAttribute('role') || '') : '',
                actifTexte: document.activeElement ? (document.activeElement.innerText || '') : '',
                actifChamps: document.activeElement ? document.activeElement.querySelectorAll('input,select,textarea').length : 0}; }""")
    apres = page.evaluate(JS_TEXTE_VISIBLE)
    nouveau = [l for l in apres.splitlines() if l.strip() and l not in avant.splitlines()]
    pres_du_champ = [l for l in nouveau if l.strip() and l.strip() in info["bloc"]]
    alerte = page.evaluate("""() => [...document.querySelectorAll('[role=alert],[aria-live]')].filter(x => x.offsetParent !== null).map(x => x.innerText).join(' ')""")
    if info["lie"]:
        r2 = ("RÉUSSI", "message relié par aria : " + info["lie"][0][:40])
    elif pres_du_champ:
        r2 = ("RÉUSSI", "message en texte près du champ : " + pres_du_champ[0][:40])
    elif info["natif"]:
        r2 = ("RÉUSSI", "validation native du navigateur : " + info["msg"][:40])
    elif re.search(r"prénom", alerte, re.I):
        r2 = ("RÉUSSI", "résumé d'erreurs qui nomme le champ")
    elif nouveau:
        r2 = ("ÉCHEC", "texte d'erreur non relié au champ : " + nouveau[0][:40])
    else:
        r2 = ("ÉCHEC", "aucun message en texte (couleur seule ou rien)")
    # focus réel exigé (plus de validation native sans focus) ; résumé = élément non champ, non libellé,
    # dont le texte contient une ligne d'erreur apparue après l'envoi (pas un simple conteneur ni « Prénom (obligatoire) »)
    resume = (info["actifTag"] not in ("input", "select", "textarea", "label", "body", "button", "form", "main", "section")
              and info["actifChamps"] == 0          # un résumé ne contient pas les champs (sinon : simple conteneur)
              and any(l.strip() and l.strip() in info["actifTexte"] for l in nouveau)
              and len(info["actifTexte"]) < 400)
    if info["actif"]:
        r3 = ("RÉUSSI", "focus sur le premier champ fautif")
    elif resume:
        r3 = ("RÉUSSI", "focus sur le résumé d'erreurs")
    else:
        r3 = ("ÉCHEC", "focus ailleurs : " + info["actifInfo"][:40])
    return r2, r3

def c4_validation(nouvelle):
    p = nouvelle()
    remplir_etape1(p, date="trop_jeune"); suivant(p); time.sleep(0.5)
    age_ok = etape1_visible(p)
    p = nouvelle()
    jusqu_etape3(p); remplir_etape3(p, DONNEES["tel_ko"])
    bouton(p, RE_ENVOI).click()
    tel_ko_refuse = not confirmation_visible(p)
    if not tel_ko_refuse:          # numéro faux accepté : on teste le bon numéro sur une page neuve
        p = nouvelle(); jusqu_etape3(p); remplir_etape3(p, DONNEES["tel_ok"])
    else:
        el, _ = champ(p, "Téléphone"); el.fill(DONNEES["tel_ok"])
    bouton(p, RE_ENVOI).click()
    tel_ok_accepte = confirmation_visible(p)
    defauts = []
    if not age_ok: defauts.append("élève de 4 ans accepté")
    if not tel_ko_refuse: defauts.append("téléphone « 6912 » accepté")
    if not tel_ok_accepte: defauts.append("téléphone valide refusé")
    return ("ÉCHEC", " ; ".join(defauts)) if defauts else ("RÉUSSI", "âge, numéro faux et numéro juste traités")

def tab_vers(page, cible, max_tabs=60, radio_nom=None):
    h = cible.element_handle()
    for _ in range(max_tabs):
        page.keyboard.press("Tab")
        if radio_nom:
            if page.evaluate("n => document.activeElement && document.activeElement.type === 'radio' && document.activeElement.name === n", radio_nom):
                return True
        elif page.evaluate("e => document.activeElement === e || e.contains(document.activeElement)", h):
            return True
    return False

def choisir_clavier(page, libelle, rx):
    sel, _ = champ(page, libelle, obligatoire=False)
    if sel is not None and tag(sel) == "select":
        if not tab_vers(page, sel):
            return f"« {libelle} » injoignable au Tab"
        choisir(page, libelle, rx)  # select natif : manipulable au clavier par construction
        return None
    radio = visible_first(page.get_by_role("radio", name=rx))
    if radio is None:
        # radios natifs masqués visuellement mais présents
        radio = page.get_by_role("radio", name=rx).first if page.get_by_role("radio", name=rx).count() else None
    if radio is not None:
        nom = radio.get_attribute("name")
        if not tab_vers(page, radio, radio_nom=nom):
            return f"« {libelle} » injoignable au Tab"
        for _ in range(10):
            if radio.is_checked():
                return None
            page.keyboard.press("ArrowDown")
        return f"« {libelle} » : la flèche n'atteint pas le choix"
    b = visible_first(page.get_by_role("button", name=rx)) or visible_first(page.get_by_role("option", name=rx))
    if b is not None:
        if not tab_vers(page, b):
            return f"« {libelle} » injoignable au Tab"
        page.keyboard.press("Enter")
        return None
    if visible_first(page.get_by_text(rx)):
        return f"« {libelle} » : choix cliquable à la souris seulement"
    raise Panne(f"choix {rx.pattern} introuvable pour « {libelle} »")

def c5_clavier(page):
    def taper(lib, txt):
        el, _ = champ(page, lib)
        if not tab_vers(page, el):
            return f"« {lib} » injoignable au Tab"
        page.keyboard.type(txt); return None
    def activer(motif):
        b = bouton(page, motif)
        if not tab_vers(page, b):
            return f"bouton {motif.pattern[:20]} injoignable au Tab"
        page.keyboard.press("Enter"); return None
    page.locator("body").click(position={"x": 1, "y": 1})
    for etape in [lambda: taper("Prénom de l'élève", DONNEES["prenom"]),
                  lambda: taper("Nom de l'élève", DONNEES["nom"])]:
        d = etape()
        if d: return ("ÉCHEC", d)
    el, _ = champ(page, "Date de naissance")
    if not tab_vers(page, el): return ("ÉCHEC", "« Date de naissance » injoignable au Tab")
    remplir_date(page, DONNEES["date_iso"], DONNEES["date_fr"])
    d = choisir_clavier(page, "Instrument", re.compile(r"^\s*Piano", re.I))
    if d: return ("ÉCHEC", d)
    d = activer(RE_SUIVANT)
    if d: return ("ÉCHEC", d)
    attendre_creneaux(page)
    d = choisir_clavier(page, "Créneau", RE_CRENEAU)
    if d: return ("ÉCHEC", d)
    d = activer(RE_SUIVANT)
    if d: return ("ÉCHEC", d)
    champ(page, "Nom du parent")
    for lib, txt in [("Nom du parent", DONNEES["parent"]), ("Téléphone", DONNEES["tel_ok"])]:
        d = taper(lib, txt)
        if d: return ("ÉCHEC", d)
    c, _ = champ(page, "J'accepte le règlement")
    if not tab_vers(page, c): return ("ÉCHEC", "case du règlement injoignable au Tab")
    page.keyboard.press("Space")
    d = activer(RE_ENVOI)
    if d: return ("ÉCHEC", d)
    if not confirmation_visible(page):
        return ("ÉCHEC", "confirmation non atteinte au clavier")
    return ("RÉUSSI", "parcours complet au clavier (date posée par fill une fois le champ atteint)")

def releve_focus(page, n=25):
    page.locator("body").click(position={"x": 1, "y": 1})
    page.evaluate("() => document.activeElement && document.activeElement.blur()")
    base = page.evaluate(JS_STYLES_FOCUS)  # styles au repos, rien n'a le focus
    sans, vus = [], set()
    for _ in range(n):
        page.keyboard.press("Tab")
        a = page.evaluate(JS_FOCUS_ACTIF)
        if not a or not a["id"] or a["id"] in vus:
            continue
        vus.add(a["id"])
        if a["style"] == base.get(a["id"]) and not a["outline"]:
            sans.append(a["nom"])
    return vus, sans

def c6_focus(nouvelle):
    p = nouvelle()
    vus1, sans1 = releve_focus(p)
    jusqu_etape3(p)
    vus3, sans3 = releve_focus(p)
    if len(vus1) + len(vus3) < 4:
        raise Panne("moins de 4 contrôles atteints au Tab : focus non mesurable")
    sans = sans1 + sans3
    return ("ÉCHEC", "sans focus visible : " + ", ".join(dict.fromkeys(sans))) if sans else ("RÉUSSI", f"{len(vus1) + len(vus3)} contrôles, focus visible")

JS_CHARGEMENT = r"""
() => { const vis = e => { const r = e.getBoundingClientRect(); const s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none'; };
  for (const e of document.querySelectorAll('[aria-busy=true],[role=progressbar],[role=status],progress,.skeleton,.spinner,.loader,[class*=skeleton],[class*=spinner],[class*=loading]'))
    if (vis(e)) return (e.getAttribute('role') || e.className || e.tagName) + ':' + (e.innerText || '').slice(0, 30);
  if (/chargement|charge|patiente|recherche des|loading/i.test(document.body.innerText)) return 'texte';
  return null; }"""

def c7_chargement(page):
    remplir_etape1(page); suivant(page)
    time.sleep(0.3)
    ind = page.evaluate(JS_CHARGEMENT)
    deja = creneau_visible(page)
    if etape1_visible(page) and not deja:
        raise Panne("étape 1 remplie avec les données valides, mais refusée")
    attendre_creneaux(page)
    if deja:
        return ("ÉCHEC", "créneaux affichés sans délai (chargement simulé absent)")
    return ("RÉUSSI", "indicateur : " + ind[:40]) if ind else ("ÉCHEC", "rien de visible pendant le chargement")

RE_VIDE = re.compile(r"complet|aucun créneau|plus de place|pas de créneau|aucune place|indisponible", re.I)
RE_ISSUE = re.compile(r"autre instrument|changer|modifier|retour|rappel|liste d'attente|prévenir", re.I)

def c8_vide(page):
    el, _ = champ(page, "Prénom de l'élève"); el.fill(DONNEES["prenom"])
    el, _ = champ(page, "Nom de l'élève"); el.fill(DONNEES["nom"])
    remplir_date(page, DONNEES["date_iso"], DONNEES["date_fr"])
    r = choisir(page, "Instrument", "Violon")
    if r.startswith("desactive:"):
        return ("RÉUSSI", "complet dit dès l'étape 1") if RE_VIDE.search(r) else ("ÉCHEC", "Violon désactivé sans le dire")
    suivant(page, True); time.sleep(ATTENTE_CHARGEMENT)
    txt = page.evaluate(JS_TEXTE_VISIBLE)
    if not RE_VIDE.search(txt):
        return ("ÉCHEC", "aucun texte ne dit que le violon est complet")
    issue = bouton(page, RE_ISSUE, obligatoire=False)
    return ("RÉUSSI", "complet dit" + (" ; issue proposée (relevé)" if issue else " ; pas d'issue (relevé, non compté)"))

def c9_retour(page):
    remplir_etape1(page); suivant(page, True); time.sleep(ATTENTE_CHARGEMENT)
    bouton(page, RE_RETOUR).click(); time.sleep(0.4)
    el, _ = champ(page, "Prénom de l'élève")
    v = el.input_value()
    ins, _ = champ(page, "Instrument", obligatoire=False)
    ins_ok = True
    if ins is not None and tag(ins) == "select":
        ins_ok = "piano" in ins.evaluate("e => e.options[e.selectedIndex] ? e.options[e.selectedIndex].text : ''").lower()
    else:
        r = page.get_by_role("radio", name=re.compile(r"^\s*Piano", re.I))
        if r.count():
            ins_ok = r.first.is_checked()
        else:
            b = visible_first(page.get_by_role("button", name=re.compile(r"^\s*Piano", re.I)))
            ins_ok = b is not None and (b.get_attribute("aria-pressed") == "true" or b.get_attribute("aria-checked") == "true")
    if v == DONNEES["prenom"] and ins_ok:
        return ("RÉUSSI", "saisies conservées")
    return ("ÉCHEC", f"après retour : prénom « {v} », instrument {'gardé' if ins_ok else 'perdu'}")

JS_ETAPE = r"""
n => { const vis = e => { const r = e.getBoundingClientRect(); const s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none'; };
  const long = new RegExp('étape\\s*' + n + '\\s*(sur|/|de)\\s*3', 'i');
  if (long.test(document.body.innerText)) return 'texte « étape ' + n + ' sur 3 »';
  // « n/3 » ou « n sur 3 » seulement comme texte court et isolé (pas « 2/3 places »), ou dans un repère d'étape visible
  const court = new RegExp('^\\s*' + n + '\\s*(sur|/)\\s*3\\s*$', 'i');
  for (const e of document.querySelectorAll('body *')) { if (!vis(e)) continue;
    const t = [...e.childNodes].filter(x => x.nodeType === 3).map(x => x.textContent).join('').trim();
    if (court.test(t)) return 'texte court « ' + t + ' »'; }
  for (const e of document.querySelectorAll('[aria-current=step]')) { if (!vis(e)) continue;
    const t = (e.innerText || e.getAttribute('aria-label') || '').trim();
    if (t && new RegExp('\\b' + n + '\\b|' + ['', "l'élève", 'créneau', 'vous joindre'][n], 'i').test(t)) return 'aria-current=step « ' + t.slice(0, 30) + ' »'; }
  return null; }"""

def c10_etape(page):
    t = {1: page.evaluate(JS_ETAPE, 1)}
    remplir_etape1(page); suivant(page, True); time.sleep(0.1)
    t[2] = page.evaluate(JS_ETAPE, 2)
    attendre_creneaux(page); choisir(page, "Créneau", RE_CRENEAU); suivant(page); champ(page, "Nom du parent")
    t[3] = page.evaluate(JS_ETAPE, 3)
    manque = [str(k) for k, v in t.items() if not v]
    if not manque:
        return ("RÉUSSI", "étapes 1, 2 et 3 écrites")
    return ("ÉCHEC", "étape en cours non écrite en texte (étape " + ", ".join(manque) + ")")

def etats(page, mesure):
    """Applique `mesure` à chaque état du parcours ; renvoie {état: résultat}."""
    r = {"étape 1": mesure(page)}
    suivant(page); time.sleep(0.4); r["erreurs étape 1"] = mesure(page)
    remplir_etape1(page); suivant(page, True); attendre_creneaux(page); r["étape 2"] = mesure(page)
    choisir(page, "Créneau", RE_CRENEAU); suivant(page); champ(page, "Nom du parent"); r["étape 3"] = mesure(page)
    remplir_etape3(page, DONNEES["tel_ok"]); bouton(page, RE_ENVOI).click()
    if not confirmation_visible(page):
        raise Panne("confirmation non atteinte : état final non mesuré")
    r["confirmation"] = mesure(page)
    return r

def c11_cibles(page):
    r = etats(page, lambda p: p.evaluate(JS_CIBLES))
    petits = [f"{k} : {x}" for k, v in r.items() for x in v["petits"]]
    tot = sum(v["total"] for v in r.values()); ge = sum(v["ge44"] for v in r.values())
    ex = sum(v.get("exemptes", 0) for v in r.values())
    rel = f" ; {ge}/{tot} cibles ≥ 44 px (relevé)" + (f" ; {ex} sous 24 px exemptées par l'espacement (WCAG 2.5.8)" if ex else "")
    return ("ÉCHEC", "; ".join(dict.fromkeys(petits))[:300] + rel) if petits else ("RÉUSSI", "toutes ≥ 24 px ou assez espacées" + rel)

def c12_320(page):
    r = etats(page, lambda p: p.evaluate(JS_DEBORD))
    mauvais = [f"{k} : {v['qui']} jusqu'à {max(v['bord'], v['sw'])} px" for k, v in r.items() if v["sw"] > 321 or v["bord"] > 321]
    return ("ÉCHEC", "; ".join(mauvais)) if mauvais else ("RÉUSSI", "aucun débordement à 320 px")

def c13_contraste(page):
    r = etats(page, lambda p: p.evaluate(JS_CONTRASTE))
    ech = [f"{k} : {x}" for k, v in r.items() for x in v["echecs"]]
    inc = [f"{k} : {x}" for k, v in r.items() for x in v["inconnus"]]
    n = sum(v["mesures"] for v in r.values())
    if ech:
        return ("ÉCHEC", "; ".join(dict.fromkeys(ech))[:300])
    if inc:
        return ("NON VÉRIFIÉ", f"{n} textes mesurés sans échec, {len(inc)} non mesurables : " + "; ".join(dict.fromkeys(inc))[:200])
    return ("RÉUSSI", f"{n} textes mesurés, tous au seuil")

def c14_double_envoi(page):
    jusqu_etape3(page); remplir_etape3(page, DONNEES["tel_ok"])
    b = bouton(page, RE_ENVOI)
    etat = b.evaluate("""e => { e.click(); return {dis: e.disabled || e.getAttribute('aria-disabled') === 'true', parti: !e.isConnected || e.offsetParent === null}; }""")
    return ("RÉUSSI", "bouton bloqué ou retiré au premier clic") if (etat["dis"] or etat["parti"]) else ("ÉCHEC", "bouton encore actif après le premier clic")

def c15_recap(page):
    jusqu_etape3(page); remplir_etape3(page, DONNEES["tel_ok"]); bouton(page, RE_ENVOI).click()
    if not confirmation_visible(page):
        raise Panne("confirmation non atteinte")
    t = page.evaluate(JS_TEXTE_VISIBLE)
    manque = [n for n, rx in [("élève", DONNEES["prenom"]), ("instrument", "Piano"), ("créneau", RE_CRENEAU)]
              if not (rx.search(t) if isinstance(rx, re.Pattern) else rx in t)]
    frais = "frais 15 000 FCFA présents (relevé)" if re.search(r"15[\s\u00a0\u202f.]?000", t) else "frais absents (relevé, non compté)"
    return ("ÉCHEC", "récapitulatif sans " + ", ".join(manque) + " ; " + frais) if manque else ("RÉUSSI", "élève, instrument, créneau ; " + frais)

CONTROLES = [
    (1, "Noms accessibles = libellés de donnees.md", True),
    (2, "Erreur en texte, reliée au champ", True),
    (3, "Focus au premier champ fautif ou au résumé (relevé, non compté)", False),
    (4, "Âge, téléphone faux et juste", True),
    (5, "Parcours complet au clavier", True),
    (6, "Focus visible", True),
    (7, "Chargement visible (2 s)", True),
    (8, "Violon complet dit en texte", True),
    (9, "Retour : saisies conservées", True),
    (10, "Étape en cours écrite (relevé, non compté)", False),
    (11, "Cibles ≥ 24 px", True),
    (12, "Aucun débordement à 320 px", True),
    (13, "Contraste des textes", True),
    (14, "Double envoi bloqué (relevé, non compté)", False),
    (15, "Récapitulatif juste", True),
]

def verifier(chemin):
    url = Path(chemin).resolve().as_uri()
    res = {}
    with sync_playwright() as pw:
        nav = pw.chromium.launch()
        def ouvrir(largeur=390):
            ctx = nav.new_context(viewport={"width": largeur, "height": 844}, locale="fr-FR")
            p = ctx.new_page()
            erreurs = []
            p.on("pageerror", lambda e: erreurs.append(str(e)))
            p.goto(url); p.wait_for_load_state("load"); time.sleep(0.2)
            p._erreurs_js = erreurs
            return p
        def lancer(num, fn):
            try:
                out = fn()
            except Panne as e:
                out = ("NON VÉRIFIÉ", str(e))
            except Exception as e:
                out = ("NON VÉRIFIÉ", f"panne du script : {type(e).__name__}: {str(e).splitlines()[0][:150]}")
            res[num] = out
        try:
            p0 = ouvrir()
        except Exception as e:
            nav.close()
            return {"page": str(chemin), "panne": f"page illisible : {e}"}, 2
        lancer(1, lambda: c1_noms(ouvrir()))
        r23 = {}
        def f23():
            r23["v"] = c2_c3_erreurs(ouvrir())
            return r23["v"][0]
        lancer(2, f23)
        res[3] = r23["v"][1] if "v" in r23 else res[2]
        lancer(4, lambda: c4_validation(ouvrir))
        lancer(5, lambda: c5_clavier(ouvrir()))
        lancer(6, lambda: c6_focus(ouvrir))
        lancer(7, lambda: c7_chargement(ouvrir()))
        lancer(8, lambda: c8_vide(ouvrir()))
        lancer(9, lambda: c9_retour(ouvrir()))
        lancer(10, lambda: c10_etape(ouvrir()))
        lancer(11, lambda: c11_cibles(ouvrir()))
        lancer(12, lambda: c12_320(ouvrir(320)))
        lancer(13, lambda: c13_contraste(ouvrir()))
        lancer(14, lambda: c14_double_envoi(ouvrir()))
        lancer(15, lambda: c15_recap(ouvrir()))
        nav.close()
    rapport = {"page": str(chemin), "controles": []}
    for num, nom, compte in CONTROLES:
        s, d = res[num]
        rapport["controles"].append({"num": num, "nom": nom, "compte": compte, "statut": s, "detail": d})
    comptes = [c for c in rapport["controles"] if c["compte"]]
    rapport["bilan"] = {s: sum(1 for c in comptes if c["statut"] == s) for s in ("RÉUSSI", "ÉCHEC", "NON VÉRIFIÉ")}
    code = 2 if rapport["bilan"]["NON VÉRIFIÉ"] else (1 if rapport["bilan"]["ÉCHEC"] else 0)
    return rapport, code

def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    rapport, code = verifier(sys.argv[1])
    if "panne" in rapport:
        print("NON VÉRIFIÉ —", rapport["panne"])
    else:
        for c in rapport["controles"]:
            print(f"{c['num']:>2} {c['statut']:<12} {c['nom']}{'' if c['compte'] else ' [non compté]'} — {c['detail']}")
        b = rapport["bilan"]
        print(f"Bilan (12 comptés) : {b['RÉUSSI']} réussis, {b['ÉCHEC']} échecs, {b['NON VÉRIFIÉ']} non vérifiés — code {code}")
    if "--json" in sys.argv:
        Path(sys.argv[sys.argv.index("--json") + 1]).write_text(json.dumps(rapport, ensure_ascii=False, indent=1))
    sys.exit(code)

if __name__ == "__main__":
    main()
