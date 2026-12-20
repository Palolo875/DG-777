"""Instrument partagé de retenue (D16, D33) : porte.py et medianes.py comptent avec CETTE fonction. 2026-12-20.

Premier écran seulement (éléments dont la boîte coupe la fenêtre 0..100vh, page non défilée) :
  - tailles  : taille de police calculée, arrondie au px entier (15,9 et 16 px = 16) ;
  - couleurs : couleur du texte convertie par le navigateur (canvas) en #rrggbb, alpha ignoré au-delà de 0 ;
               format non converti → compté à part (NON VÉRIFIÉ chez l'appelant) ;
  - axes     : bords gauches des textes groupés à 8 px, axe compté s'il porte ≥ 3 textes (règle de Reverse_2 decompose.py).
Un texte compte s'il a un nœud texte propre non vide, est visible (taille > 2 px, visibility, display, opacité > 0.05)
et n'est pas masqué pour lecteur d'écran (clip 1 px).
"""

JS = """() => {
  const vh = innerHeight;
  const cv = document.createElement('canvas'); cv.width = cv.height = 1;
  const cx = cv.getContext('2d', {willReadFrequently: true});
  const enHex = c => { cx.clearRect(0, 0, 1, 1); cx.fillStyle = '#010203'; cx.fillStyle = c;
    if (cx.fillStyle === '#010203' && !/^#010203$/i.test(c)) return null;
    cx.fillRect(0, 0, 1, 1); const d = cx.getImageData(0, 0, 1, 1).data;
    return d[3] === 0 ? 'transparent' : '#' + [d[0], d[1], d[2]].map(x => x.toString(16).padStart(2, '0')).join(''); };
  const tailles = new Set(), couleurs = new Set(), inconnues = new Set(), cols = {};
  for (const e of document.body.querySelectorAll('*')) {
    if (![...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim().length > 0)) continue;
    const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    if (r.width <= 2 || r.height <= 2 || s.visibility === 'hidden' || s.display === 'none' || +s.opacity <= 0.05) continue;
    if (r.bottom <= 0 || r.top >= vh) continue;
    if (s.clip !== 'auto' && /rect\\(0(px)?,? 0(px)?,? 0(px)?,? 0(px)?\\)/.test(s.clip)) continue;
    tailles.add(Math.round(parseFloat(s.fontSize)));
    const h = enHex(s.color);
    if (h === null) inconnues.add(s.color); else if (h !== 'transparent') couleurs.add(h);
    if (r.left >= 0) { const k = Math.round(r.left / 8) * 8; cols[k] = (cols[k] || 0) + 1; }
  }
  return {tailles: tailles.size, couleurs: couleurs.size, axes: Object.values(cols).filter(v => v >= 3).length,
          liste_tailles: [...tailles].sort((a, b) => a - b), inconnues: [...inconnues]};
}"""


def hauteur(largeur):
    """Fenêtre commune : 844 px en mobile (390), 900 px au-delà."""
    return 844 if largeur < 600 else 900


def premier_ecran(pg):
    """Mesure la page déjà chargée, sans défiler. Remonte en haut au cas où."""
    pg.evaluate("() => scrollTo(0, 0)")
    return pg.evaluate(JS)
