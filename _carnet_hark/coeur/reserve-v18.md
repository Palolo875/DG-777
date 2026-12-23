# RÉSERVE V1.8 — pépites et recettes retenues (D58, 23/12/2026)

En réserve (cap du 22/12) : ni le cœur ni l'index n'y renvoient ; à prouver par un gain mesuré avant d'entrer dans une fiche. Texte V1.8 R2026-11-25k mot pour mot ; seules les lignes « Retenu (D58) » sont du carnet. Tri : carte/audit-sources-2026-12-23.md.

## pepites

- pipeline l. 61 : Si plusieurs solutions restent plausibles, nomme ce qui distingue le choix retenu. Si la solution est la plus simple à implémenter, défends-la par le JTBD, le risque, les droits, la performance, la maintenance ou une contrainte réelle.
- pipeline l. 91 : La comparaison vérifie notamment silhouette, opération dominante, matière/asset, typographie, objet de preuve, états et retenue. « Plus beau », « plus premium » ou « ressemble à la référence » ne sont pas des observations suffisantes.
- verification l. 72 : - **Desktop et mobile :** ratio, crop, focal point, zone sûre, suppression ou alternative.
- chemins l. 133 : | Composition nouvelle : ordre intention → tension → foyer → masse → rythme → matière et type → contenu réel → états → résolution → retenue ; forme située ; contrôles d’alignement | `SAVOIR/FRAME`, `SAVOIR/CRAFT`, avant de construire |
- repondre l. 27 : La suite : une ou deux actions proposées, et ce qu’il faut de la personne pour les engager ; puis une ou deux questions de critique précises sur le rendu (un point faible nommé, une alternative écartée, par exemple un registre de la planche), dont la réponse engage une itération ciblée (`ACTION/RUN-ITER`).
- evolution l. 142 : | `parcours.py polices` : source Fontshare et `--catalogue` | Familles de Fontshare, gratuites pour un usage commercial, avec leur licence et ses limites (FFL : ni sous-ensemble, ni conversion, ni redistribution) ; élargit le vivier hors des polices les plus vues. Ne choisit pas la police. | Retirer la source, l’option `--catalogue`, leurs mentions et leurs cas de test. |

Retenu (D58) : verification l. 62 (déjà couvert par typo et etats-formulaire) et 3-maitriser l. 78 (doublon de la grille unique à 5 axes) sont rayés.

## recettes-comportement

### graphique

**Problème.** Un graphique lisible au bureau devient illisible ou chevauché à 390 px : le texte d’un SVG mis à l’échelle rapetisse avec lui, et les étiquettes se recouvrent.

**Quand.** Une série de valeurs à comparer (barres, volume par semaine, évolution). **Pas quand** la donnée tient en une phrase ou en un seul chiffre.

**Procédé.** Les marques se dessinent à l’échelle, le texte reste en HTML à sa taille. Les étiquettes s’éclaircissent sous une largeur donnée ; la valeur mise en avant et les extrêmes restent écrits.

```html
<figure class="graph" aria-label="Kilomètres par semaine">
  <ol class="barres">
    <li style="--v:.70"><span class="val">21</span><span class="lab">S1</span></li>
    <li style="--v:.77"><span class="val">23</span><span class="lab">S2</span></li>
    <li style="--v:.83"><span class="val">25</span><span class="lab">S3</span></li>
    <li style="--v:1" class="cle"><span class="val">30</span><span class="lab">S4</span></li>
    <li style="--v:.53"><span class="val">16</span><span class="lab">S5</span></li>
  </ol>
</figure>
<style>
.graph { container-type: inline-size; margin: 0 }
.barres { list-style: none; margin: 0; padding: 0; display: grid; grid-auto-flow: column; grid-auto-columns: 1fr;
  gap: clamp(2px, 1.5cqi, 12px); align-items: end; height: 220px; border-bottom: 1px solid currentColor }
.barres li { display: flex; flex-direction: column; justify-content: flex-end; height: 100%; position: relative }
.barres li::before { content: ""; order: 2; height: calc(var(--v) * 80%); background: var(--marque, #888) }
.barres .cle::before { background: var(--accent, #111) }
.val { order: 1; font-variant-numeric: tabular-nums; font-size: .8rem; text-align: center }
.lab { position: absolute; top: 100%; left: 0; right: 0; text-align: center; font-size: .75rem; padding-top: 4px }
@container (max-width: 420px) {
  .barres li:not(.cle):not(:first-child):not(:last-child) .val { visibility: hidden }
  .barres li:nth-child(even):not(.cle) .lab { visibility: hidden }
}
</style>
```

**La direction décide.** Couleurs des marques et de la valeur clé, hauteur, épaisseur des barres, police des chiffres, axe ou non.

**Vérifier sur capture.** À 390 px : aucune étiquette recouverte, la valeur clé et les extrêmes lisibles à au moins 12 px, chiffres alignés. Pour aller plus loin (écart, annotation, parts, courbe) : recette `donnees-detail`.

### grand-chiffre

**Problème.** Un grand chiffre qui change (saisie, recalcul, compteur) saute en largeur, déborde de son cadre ou écrase le champ voisin, et son contraste se perd quand il sort de son fond.

**Quand.** Un montant, un temps, un score mis en scène en grand. **Pas quand** le chiffre est secondaire.

**Procédé.** Figures tabulaires, largeur réservée en `ch` selon le nombre de caractères, taille bornée par la largeur du conteneur, recalcul sans animation sous mouvement réduit.

```html
<div class="montant">
  <label for="m">Vous envoyez</label>
  <input id="m" inputmode="decimal" value="200" autocomplete="off">
  <output for="m" id="r" aria-live="polite">131 191</output>
</div>
<style>
.montant { container-type: inline-size; display: grid; gap: .25rem; overflow: hidden }
.montant input, .montant output { font: inherit; font-variant-numeric: tabular-nums; white-space: nowrap;
  font-size: min(8rem, 18cqi); line-height: .95; border: 0; background: none; color: inherit; padding: 0 }
.montant input { width: calc(var(--n, 3) * 1ch + .1ch); min-width: 2ch; border-bottom: 2px solid currentColor }
</style>
<script>
const m = document.getElementById('m'), r = document.getElementById('r');
const fmt = new Intl.NumberFormat('fr-FR', {maximumFractionDigits: 0});
function maj() {
  m.style.setProperty('--n', Math.max(2, m.value.length));
  const v = parseFloat(m.value.replace(',', '.')) || 0;
  r.textContent = fmt.format(v * 2);  // le calcul vient du produit
}
m.addEventListener('input', maj); maj();
</script>
```

**La direction décide.** Police et graisse du chiffre, unité et sa place, couleur et fond, le calcul lui-même.

**Vérifier sur capture.** Avec 1, 4 et 7 chiffres saisis : rien ne déborde du cadre, le voisin ne bouge pas, le contraste du chiffre se mesure sur son propre fond (`check_render`).

### focus

**Problème.** Le contour de focus disparaît sur un fond de sa couleur, ou se mesure sous 3:1 quand la page mêle fonds clairs et sombres.

**Quand.** Toute page, dès que les fonds varient. **Pas quand** un design system impose déjà son focus.

**Procédé.** Un double contour : un trait clair contre l’élément, un trait sombre au-delà. L’un des deux contraste toujours avec le fond.

```html
<a href="#" class="exemple">Lien</a> <button>Bouton</button>
<style>
:focus-visible { outline: 3px solid var(--focus-sombre, #111); outline-offset: 2px;
  box-shadow: 0 0 0 2px var(--focus-clair, #fff) }
</style>
```

**La direction décide.** Les deux couleurs, l’épaisseur et le décalage.

**Vérifier.** Contraste du focus relevé par `check_render` sur chaque fond ; parcours au clavier complet (`parcours.py verifier`, ordre de tabulation).

### controles

**Problème.** Groupes segmentés, onglets, champs et boutons recodés à la main perdent le clavier, le nom accessible ou l’état : boutons radio hors de Tab, onglet sans flèches, erreur non annoncée, bouton qui change de nom pendant le chargement.

**Quand.** Tout contrôle ordinaire. **Pas quand** un design system ou une bibliothèque du projet fournit déjà le composant.

**Procédé.** L’élément natif d’abord, avec son comportement ; la direction habille, sans changer le comportement.

```html
<fieldset class="seg"><legend>Distance</legend>
  <label><input type="radio" name="d" value="5" checked><span>5 km</span></label>
  <label><input type="radio" name="d" value="10"><span>10 km</span></label>
</fieldset>
<div class="champ">
  <label for="e">Adresse e-mail</label>
  <input id="e" type="email" required aria-describedby="e-err">
  <p id="e-err" class="err" hidden>Écrivez une adresse complète, comme nom@exemple.fr.</p>
</div>
<button class="envoi" type="button"><span>Envoyer</span><i class="roue" aria-hidden="true"></i></button>
<div role="tablist" aria-label="Vues">
  <button role="tab" id="t1" aria-selected="true" aria-controls="p1">Semaine</button>
  <button role="tab" id="t2" aria-selected="false" aria-controls="p2" tabindex="-1">Mois</button>
</div>
<div role="tabpanel" id="p1" aria-labelledby="t1">…</div><div role="tabpanel" id="p2" aria-labelledby="t2" hidden>…</div>
<style>
.seg { border: 0; padding: 0; display: inline-flex }
.seg input { position: absolute; opacity: 0; width: 1px; height: 1px }
.seg input:checked + span { font-weight: 700; text-decoration: underline }
.seg input:focus-visible + span { outline: 3px solid #111; outline-offset: 2px }
.roue { display: none } .envoi[aria-busy="true"] .roue { display: inline-block }
</style>
<script>
const e = document.getElementById('e'), err = document.getElementById('e-err');
e.addEventListener('blur', () => { const ko = !e.checkValidity(); e.setAttribute('aria-invalid', ko); err.hidden = !ko; });
const b = document.querySelector('.envoi');
b.addEventListener('click', () => { b.setAttribute('aria-busy', 'true'); b.setAttribute('aria-disabled', 'true'); });
const tabs = [...document.querySelectorAll('[role=tab]')];
tabs.forEach((t, i) => t.addEventListener('keydown', ev => {
  const d = {ArrowRight: 1, ArrowLeft: -1}[ev.key]; if (!d) return;
  const n = tabs[(i + d + tabs.length) % tabs.length]; n.click(); n.focus(); }));
tabs.forEach(t => t.addEventListener('click', () => tabs.forEach(x => {
  const on = x === t; x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1;
  document.getElementById(x.getAttribute('aria-controls')).hidden = !on; })));
</script>
```

**La direction décide.** L’habillage de chaque contrôle : voix typographique, bord, couleur par rôle, alignement sur la grille (`BIBLIOTHEQUE/COMPONENTS`, « Parties ordinaires »). Un menu de sélection reste un `<select>` natif, habillé.

**Vérifier.** Ordre de tabulation et noms accessibles (`parcours.py verifier`) ; flèches dans le groupe et dans les onglets ; l’erreur annoncée et liée au champ ; le bouton garde son libellé pendant le chargement.

### reponse-courriel

**Problème.** Un formulaire de réponse sans serveur perd la réponse : `<form action="mailto:">` mal pris en charge, accents et retours à la ligne mal encodés, aucune issue quand aucune messagerie ne s’ouvre, et un « Merci, c’est envoyé » qui ment.

**Quand.** Une invitation, une inscription, une demande sans serveur derrière. **Pas quand** un service de formulaire existe : il l’emporte.

**Procédé.** Un vrai formulaire, validé avant l’envoi, l’erreur annoncée et liée au champ. À l’envoi, le message se compose (`encodeURIComponent`, retours `\r\n`) et la messagerie s’ouvre ; la page dit ce qui reste à faire, montre l’adresse en clair et le message prêt à copier, au cas où rien ne s’ouvre.

```html
<form class="reponse" id="rep" novalidate>
  <label for="rn">Votre nom</label>
  <input id="rn" name="nom" required autocomplete="name" aria-describedby="rn-err">
  <p id="rn-err" class="err" hidden>Écrivez votre nom.</p>
  <fieldset><legend>Vous venez ?</legend>
    <label><input type="radio" name="vient" value="oui" checked> Oui</label>
    <label><input type="radio" name="vient" value="non"> Non</label>
  </fieldset>
  <label for="rp">Combien serez-vous ?</label>
  <input id="rp" name="nombre" type="number" min="1" max="6" value="1" inputmode="numeric">
  <button type="submit">Préparer ma réponse</button>
  <div id="rep-ok" role="status" hidden>
    <p>Votre messagerie s’ouvre avec la réponse prête : il reste à l’envoyer. Rien ne s’ouvre ? Écrivez à
      <a id="rep-lien" href="mailto:reponse@exemple.fr">reponse@exemple.fr</a> ce message :</p>
    <textarea id="rep-texte" readonly rows="4" aria-label="Votre message"></textarea>
  </div>
</form>
<script>
{
  const f = document.getElementById('rep'), ADRESSE = 'reponse@exemple.fr';
  f.addEventListener('submit', ev => {
    ev.preventDefault();
    const nom = f.nom.value.trim(), err = document.getElementById('rn-err');
    f.nom.setAttribute('aria-invalid', String(!nom)); err.hidden = !!nom;
    if (!nom) { f.nom.focus(); return; }
    const corps = [`Nom : ${nom}`, `Je viens : ${f.vient.value}`, `Nombre : ${f.nombre.value}`].join('\r\n');
    const url = `mailto:${ADRESSE}?subject=${encodeURIComponent('Réponse : ' + nom)}&body=${encodeURIComponent(corps)}`;
    document.getElementById('rep-lien').href = url;
    document.getElementById('rep-texte').value = corps;
    document.getElementById('rep-ok').hidden = false;
    location.href = url;
  });
}
</script>
```

**La direction décide.** Les questions posées, leur ton, l’habillage des champs (recette `controles`), la place du formulaire dans la page.

**Vérifier.** Envoi sans nom : l’erreur s’affiche et le focus revient au champ. Avec un nom accentué : le lien composé le garde, la confirmation dit ce qui reste à faire, jamais « envoyé ».

### agenda

**Problème.** Un fichier d’agenda écrit à la main est refusé ou décalé : retours à la ligne sans `\r`, heure sans fuseau (l’invité d’un autre fuseau voit la mauvaise heure), virgules et points-virgules non échappés, `UID` ou `DTSTAMP` absents, lignes de plus de 75 octets non pliées.

**Quand.** Un événement daté que la personne doit retrouver : vernissage, rendez-vous, lancement. **Pas quand** la date n’est pas encore fixée.

**Procédé.** L’heure écrite avec son décalage (`+01:00`), convertie en UTC ; le texte échappé ; chaque ligne pliée à 75 octets ; le fichier produit dans la page et téléchargé par un lien nommé.

```html
<a class="agenda" id="ics" href="#" download="evenement.ics">Ajouter à mon agenda</a>
<script>
{
  const EV = { titre: 'Vernissage, atelier du Pont', lieu: '12 rue des Potiers, Nantes',
    debut: '2026-12-04T18:30:00+01:00', fin: '2026-12-04T21:00:00+01:00',
    texte: 'Pièces nouvelles; entrée libre, sur réponse.', uid: 'evenement-2026-12-04@exemple.fr' };
  const utc = d => new Date(d).toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, '');
  const esc = s => s.replace(/\\/g, '\\\\').replace(/([,;])/g, '\\$1').replace(/\n/g, '\\n');
  const octets = s => new TextEncoder().encode(s).length;
  function plier(l) {
    const out = []; let cur = '';
    for (const c of l) { if (octets(cur + c) > (out.length ? 74 : 75)) { out.push(cur); cur = ''; } cur += c; }
    out.push(cur); return out.join('\r\n ');
  }
  function ics(e) {
    return ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//exemple//agenda//FR', 'CALSCALE:GREGORIAN', 'BEGIN:VEVENT',
      'UID:' + e.uid, 'DTSTAMP:' + utc(Date.now()), 'DTSTART:' + utc(e.debut), 'DTEND:' + utc(e.fin),
      'SUMMARY:' + esc(e.titre), 'LOCATION:' + esc(e.lieu), 'DESCRIPTION:' + esc(e.texte),
      'END:VEVENT', 'END:VCALENDAR'].map(plier).join('\r\n') + '\r\n';
  }
  document.getElementById('ics').href = URL.createObjectURL(new Blob([ics(EV)], { type: 'text/calendar;charset=utf-8' }));
}
</script>
```

**La direction décide.** Le libellé, la place et l’habillage du lien ; le nom du fichier.

**Vérifier.** Le fichier téléchargé : `DTSTART` en UTC, aucune ligne de plus de 75 octets, retours `\r\n`, virgules et points-virgules échappés ; ouvert dans un agenda, l’heure est la bonne.

### police-variable

**Problème.** Une graisse animée ou pilotée par un curseur ne bouge pas (fichier non variable, plage absente de `@font-face`), fait sauter la mise en page en s’élargissant, déborde à 390 px dans sa graisse la plus forte, tourne sans fin sous mouvement réduit, ou se règle avec un curseur sans nom ni valeur lisible.

**Quand.** Un spécimen, un titre ou un objet de preuve dont la graisse est l’idée. **Pas quand** la police n’est pas variable : on montre alors les graisses existantes côte à côte.

**Procédé.** La plage déclarée dans `@font-face` ; la graisse pilotée par une variable ; la taille calée une fois sur la graisse la plus forte, pour que rien ne déborde ni ne bouge quand elle change ; un curseur natif, nommé, qui annonce la graisse en mots ; le balayage seulement sans préférence de mouvement réduit, et arrêté dès que la personne prend la main.

```html
<div class="specimen">
  <p class="echantillon balaye" id="ech">Échantillon</p>
  <label for="gr">Graisse</label>
  <input id="gr" type="range" min="200" max="900" step="1" value="400">
  <output for="gr" id="grv">400</output>
</div>
<style>
@font-face { font-family: "Variable"; src: url("police-variable.woff2") format("woff2"); font-weight: 100 900; font-display: swap }
.specimen { container-type: inline-size }
.echantillon { font-family: "Variable", Georgia, serif; font-weight: var(--wght, 400); font-size: min(9rem, 15cqi);
  line-height: 1.1; margin: 0; white-space: nowrap; overflow: hidden }
@media (prefers-reduced-motion: no-preference) {
  .echantillon.balaye { animation: balaye 5s ease-in-out infinite alternate }
}
@keyframes balaye { from { font-weight: 200 } to { font-weight: 900 } }
</style>
<script>
{
  const g = document.getElementById('gr'), e = document.getElementById('ech'), v = document.getElementById('grv');
  const noms = [[300, 'légère'], [500, 'normale'], [650, 'demi-grasse'], [800, 'grasse'], [1000, 'noire']];
  function caler() {
    const balaye = e.classList.contains('balaye'); e.classList.remove('balaye'); e.style.fontSize = '';
    e.style.setProperty('--wght', 900); let t = parseFloat(getComputedStyle(e).fontSize);
    while (e.scrollWidth > e.clientWidth && t > 12) { t -= 2; e.style.fontSize = t + 'px'; }
    e.style.setProperty('--wght', g.value); if (balaye) e.classList.add('balaye');
  }
  function maj() {
    e.classList.remove('balaye'); e.style.setProperty('--wght', g.value); v.textContent = g.value;
    g.setAttribute('aria-valuetext', g.value + ', ' + noms.find(([s]) => g.value < s)[1]);
  }
  g.addEventListener('input', maj); addEventListener('resize', caler);
  document.fonts.ready.then(caler); caler();
  g.setAttribute('aria-valuetext', g.value + ', normale');
}
</script>
```

**La direction décide.** La police, le mot ou la phrase, la plage et la courbe du balayage, la place et l’habillage du curseur.

**Vérifier.** À 390 px dans la graisse la plus forte, rien ne déborde ; au clavier, les flèches changent la graisse et sa valeur annoncée ; sous mouvement réduit, rien ne bouge (`parcours.py mouvement`).

### moment-orchestre

**Problème.** Les entrées animées se posent sur chaque bloc (fondu-glissé partout), retardent l’action ou ignorent le mouvement réduit ; sans script, le contenu peut rester caché.

**Quand.** Une page faite pour se montrer, avec un objet de preuve qui gagne à apparaître. **Pas quand** la page est un outil ou une lecture.

**Procédé.** Un seul moment, sur l’objet de preuve et au plus deux éléments liés, défini seulement sous `prefers-reduced-motion: no-preference` : sans préférence ou sans animation, tout est visible et à sa place.

```html
<div class="scene"><h1>Titre</h1><div class="preuve">Objet de preuve</div><a class="action" href="#">Agir</a></div>
<style>
@media (prefers-reduced-motion: no-preference) {
  .preuve { animation: pose .7s cubic-bezier(.2, .7, .2, 1) .15s both }
  .preuve > * { animation: monte .5s ease-out .5s both }
}
@keyframes pose { from { opacity: 0; transform: translateY(18px) rotate(-1.5deg) } }
@keyframes monte { from { opacity: 0; transform: translateY(8px) } }
</style>
```

**La direction décide.** Ce qui bouge, la trajectoire, la durée (au plus une seconde au total), la courbe.

**Vérifier sur la planche de mouvement** (`parcours.py mouvement`) : une seule entrée, l’action visible dès la première image, rien sous mouvement réduit.

### mouvement-interface

**Problème.** Le mouvement d'une interface est absent, ou improvisé : des durées au hasard, un bouton qui rétrécit à l'appui et fait bouger sa cible, une liste qui apparaît élément par élément pendant des secondes, aucune transition entre deux états, rien pour qui demande moins de mouvement.

**Quand.** Une application, un composant, une page qui réagit : survol, appui, apparition d'une liste, ouverture d'un panneau. **Pas quand** le mouvement n'apporterait rien : une page de lecture n'a pas besoin d'entrées.

**Procédé.** Des durées par rôle (retour d'appui 120 ms, apparition 220 ms, déplacement 320 ms, sortie 160 ms) et deux courbes (entrée qui décélère, sortie qui accélère) ; le survol et l'appui changent l'ombre ou la couleur, pas la taille ni la place de la cible ; une liste s'échelonne, mais le délai est borné (cinq éléments au plus, 40 ms chacun) ; un changement d'état passe par une transition de vue quand elle est prise en charge, et s'applique directement sinon ; sous mouvement réduit, rien ne s'anime.

```html
<ul class="liste-entree">
  <li style="--i: 0">Premier</li><li style="--i: 1">Deuxième</li><li style="--i: 2">Troisième</li>
  <li style="--i: 3">Quatrième</li><li style="--i: 4">Cinquième</li><li style="--i: 5">Sixième</li>
</ul>
<button class="bouton-anime" type="button" aria-expanded="false" aria-controls="panneau-anime">Afficher le détail</button>
<div class="panneau-anime" id="panneau-anime" hidden>Le détail apparaît par une transition de vue, ou directement.</div>
<style>
:root { --duree-retour: 120ms; --duree-apparition: 220ms; --duree-deplacement: 320ms; --duree-sortie: 160ms;
  --courbe-entree: cubic-bezier(.2, .8, .2, 1); --courbe-sortie: cubic-bezier(.4, 0, 1, 1) }
.liste-entree { list-style: none; padding: 0 }
.bouton-anime { padding: 10px 16px; border-radius: 10px; border: 0; background: #222; color: #fff; font: inherit;
  transition: background-color var(--duree-retour) ease, box-shadow var(--duree-retour) ease }
.bouton-anime:hover { box-shadow: 0 2px 8px rgb(0 0 0 / .22) }
.bouton-anime:active { background: #000; box-shadow: inset 0 1px 2px rgb(0 0 0 / .4) }
@media (prefers-reduced-motion: no-preference) {
  .liste-entree li { animation: monte var(--duree-apparition) var(--courbe-entree) both;
    animation-delay: calc(min(var(--i), 5) * 40ms) }
}
@keyframes monte { from { opacity: 0; transform: translateY(8px) } }
</style>
<script>
{
  const b = document.querySelector('.bouton-anime'), p = document.getElementById('panneau-anime');
  b.addEventListener('click', () => {
    const basculer = () => { p.hidden = !p.hidden; b.setAttribute('aria-expanded', String(!p.hidden)); };
    if (document.startViewTransition && matchMedia('(prefers-reduced-motion: no-preference)').matches) document.startViewTransition(basculer);
    else basculer();
  });
}
</script>
```

**En application, en affiche.** En application : tout retour d'interaction. En affiche animée ou en écran de présentation, les mêmes durées et courbes servent l'entrée ; une affiche imprimée n'a pas de mouvement.

**La direction décide.** Ce qui bouge, les courbes et les durées précises dans ces ordres de grandeur, la trajectoire ; la recette règle le comportement.

**Vérifier.** L'appui ne déplace pas la cible ; l'échelonnement reste sous 250 ms de délai ; le panneau s'ouvre avec ou sans transition de vue ; sous mouvement réduit, aucune animation (`parcours.py mouvement`).

Retenu (D58) : la partie comportement seulement : durées, cible stable à l'appui, mouvement réduit ; le reste recoupe techniques#mouvement.

### objet-en-scene

**Problème.** Un objet posé sur la page (photo de produit, pièce, spécimen) paraît collé : une seule ombre grise et floue qui le fait flotter, un recadrage qui coupe au hasard à 390 px, une image sans dimensions qui pousse le texte au chargement.

**Quand.** Un objet réel qui porte la preuve ou l’idée. **Pas quand** l’image est un fond d’atmosphère (`SAVOIR/SOURCE`, « Construire une atmosphère »).

**Procédé.** Un cadre au rapport fixé, qui réserve sa place ; l’image recadrée sur son point d’intérêt, choisi pour chaque largeur ; deux ombres, une courte et sombre au contact, une longue et douce au-delà, teintées de la couleur du fond, jamais noires. Un objet détouré prend les mêmes deux ombres en `filter: drop-shadow`, qui suit sa forme.

```html
<figure class="scene-objet">
  <div class="cadre"><img src="objet.jpg" width="1200" height="1500" alt="Décrire l’objet, sa matière et son angle de vue"></div>
  <figcaption>Légende de l’objet</figcaption>
</figure>
<style>
.scene-objet { margin: 0; container-type: inline-size }
.cadre { aspect-ratio: var(--rapport, 4 / 5); overflow: hidden; background: var(--fond, #e8e4dd);
  box-shadow: 0 1px 2px rgb(var(--ombre, 45 35 25) / .28), 0 22px 44px -14px rgb(var(--ombre, 45 35 25) / .32) }
.cadre img { display: block; width: 100%; height: 100%; object-fit: cover; object-position: var(--point, 50% 40%) }
@container (max-width: 420px) {
  .cadre { aspect-ratio: var(--rapport-mobile, 1) }
  .cadre img { object-position: var(--point-mobile, var(--point, 50% 40%)) }
}
</style>
```

**La direction décide.** Le rapport du cadre, le point d’intérêt, la couleur du fond et des ombres, la lumière ; l’objet lui-même.

**Vérifier.** À 1440 et 390 px, l’objet garde son point d’intérêt dans le cadre ; rien ne bouge au chargement ; l’ombre se lit comme un contact, pas comme un flottement, sur capture agrandie.

Retenu (D58) : la partie comportement seulement : dimensions d'image et recadrage à 390 px ; l'ombre reste à la direction.

### fond-perdu

**Problème.** Tout tient dans une colonne centrée ; rien ne touche le bord, et la page manque d'ampleur.

**Quand.** Une image, une bande de couleur ou un objet qui doit occuper l'espace. **Pas quand** le texte courant deviendrait trop large.

**Procédé.** L'élément sort de la colonne jusqu'au bord de la fenêtre, sans barre de défilement horizontale ; le texte, lui, reste dans sa mesure.

```html
<div class="colonne">
  <p>Texte dans sa colonne.</p>
  <div class="perdu" role="img" aria-label="Image à fond perdu"></div>
  <p>Le texte reprend dans sa colonne.</p>
</div>
<style>
.colonne { max-width: 680px; margin: 0 auto; padding: 0 24px }
.perdu { width: 100vw; margin-left: calc(50% - 50vw); height: 320px; background: var(--image, #9ab) }
html, body { overflow-x: clip }
</style>
```

**En application, en affiche.** En application : une bannière, une image d'en-tête. En affiche : une image qui touche le bord du papier.

**La direction décide.** Ce qui part à fond perdu, et à quel moment de la séquence.

**Vérifier.** À 1440 et 390 px, l'élément touche les deux bords et la page ne défile pas en largeur.

Retenu (D58) : la partie comportement seulement : aucune barre de défilement horizontale ; texte dans sa mesure.

### donnees-detail

**Problème.** Un graphique juste mais muet : toutes les barres pareilles, aucun chiffre mis en avant, pas d'écart, pas de raison donnée au pic ; ou des totaux qui ne se recoupent pas.

**Quand.** Un tableau de bord, une carte d'indicateur, un rapport : des chiffres qui doivent dire quelque chose. **Pas quand** une seule valeur suffit (recette `grand-chiffre`).

**Procédé.** Le chiffre principal en grand, avec son écart en puce (sens et couleur selon la mesure) ; une seule valeur distinguée parmi des valeurs calmes, avec sa bulle et une annotation qui dit pourquoi ; les parts d'un total en barres dont le reste est hachuré ; une courbe miniature pour la tendance ; les parts recoupent le total.

```html
<figure class="donnees">
  <figcaption><span class="total" data-total="9840">9 840 €</span> <span class="ecart hausse">+21 %</span> par rapport à la période précédente</figcaption>
  <ol class="barres-detail">
    <li style="--v: .38">S1</li><li style="--v: .44">S2</li><li style="--v: .41">S3</li>
    <li style="--v: .52">S4</li><li class="mise" style="--v: 1">S5<span class="bulle">Semaine de la fête : 2 765 €</span></li>
    <li style="--v: .61">S6</li>
  </ol>
  <ul class="parts">
    <li data-v="4620"><span>Paniers abandonnés</span><b>4 620 €</b><i style="--p: .47"></i></li>
    <li data-v="3180"><span>Bienvenue</span><b>3 180 €</b><i style="--p: .32"></i></li>
    <li data-v="2040"><span>Autres</span><b>2 040 €</b><i style="--p: .21"></i></li>
  </ul>
  <svg class="courbe" viewBox="0 0 120 32" aria-hidden="true"><polyline fill="none" stroke="currentColor" stroke-width="2" points="0,26 20,22 40,24 60,16 80,18 100,8 120,10"/></svg>
</figure>
<style>
.donnees { margin: 0; max-width: 520px; font-variant-numeric: tabular-nums }
.donnees .total { font-size: 2rem; font-weight: 700 }
.donnees .ecart { font-size: .8rem; padding: 2px 6px; border-radius: 999px }
.donnees .ecart.hausse { background: #e3f4e8; color: #136b31 }
.barres-detail { list-style: none; display: grid; grid-auto-flow: column; gap: 8px; align-items: end; height: 140px; padding: 0; margin: 24px 0 }
.barres-detail li { position: relative; display: flex; flex-direction: column; justify-content: flex-end; height: 100%; font-size: .75rem; color: #666 }
.barres-detail li::before { content: ""; height: calc(var(--v) * 85%); background: #cfd6e0; border-radius: 4px 4px 0 0 }
.barres-detail .mise::before { background: repeating-linear-gradient(135deg, #e0532f 0 6px, #c43f1d 6px 9px) }
.barres-detail .bulle { position: absolute; bottom: 100%; left: 50%; translate: -50% -4px; white-space: nowrap; background: #111; color: #fff;
  font-size: .7rem; padding: 3px 6px; border-radius: 6px }
.parts { list-style: none; padding: 0; display: grid; gap: 10px }
.parts li { display: grid; grid-template-columns: 1fr auto; gap: 4px }
.parts i { grid-column: 1 / -1; height: 10px; border-radius: 5px;
  background: linear-gradient(90deg, #e0532f calc(var(--p) * 100%), transparent 0), repeating-linear-gradient(135deg, #eee 0 4px, #f7f7f7 4px 8px) }
.courbe { width: 120px; height: 32px; color: #e0532f }
</style>
```

**En application, en affiche.** En application : cartes d'indicateur, tableaux de bord. En affiche ou en rapport imprimé : les mêmes détails, sans bulle interactive.

**La direction décide.** Les couleurs par rôle (selon le sens de la mesure), la valeur distinguée et la raison de l'annotation, les libellés.

**Vérifier.** Les parts recoupent le total ; une seule valeur est distinguée, avec sa bulle ; le reste des parts est hachuré ; la courbe a assez de points pour dire une tendance.

Retenu (D58) : la partie comportement seulement : totaux qui se recoupent et raison donnée au pic ; pas la mise en scène du grand chiffre.

## recettes-moyens

Retenu (D58) : moyens d'exécution une fois la direction choisie ; jamais proposés d'office.

### superposition

**Problème.** Tout est rangé côte à côte ; aucune profondeur, aucun lien visible entre une image et son texte.

**Quand.** Une image et son titre, une carte et sa donnée, un objet et son annotation. **Pas quand** le chevauchement gênerait la lecture ou l'action.

**Procédé.** Les deux éléments dans les mêmes cellules d'une grille, l'un décalé d'une ou deux colonnes ; l'ordre de profondeur est réglé (`z-index`) et le texte garde son contraste sur le fond réel.

```html
<div class="couches">
  <div class="fond-image" role="img" aria-label="Image principale"></div>
  <div class="carte-texte"><h3>Titre posé sur l'image</h3><p>Le texte reste lisible.</p></div>
</div>
<style>
.couches { display: grid; grid-template-columns: repeat(12, 1fr); align-items: end; max-width: 1100px; margin: 0 auto }
.couches .fond-image { grid-column: 1 / span 8; grid-row: 1; aspect-ratio: 4 / 3; background: var(--image, #9aa) }
.couches .carte-texte { grid-column: 7 / span 5; grid-row: 1; z-index: 1; background: var(--surface, #fff); padding: 24px; margin-bottom: -32px }
@media (max-width: 600px) { .couches .fond-image { grid-column: 1 / -1 } .couches .carte-texte { grid-column: 2 / -1 } }
</style>
```

**En application, en affiche.** En application : une carte posée sur une image. En affiche : un titre qui mord sur l'image.

**La direction décide.** Ce qui passe devant, le décalage, la part de recouvrement.

**Vérifier.** Les deux éléments se recouvrent ; le texte est devant ; à 390 px, rien ne déborde.

### decoupe-masque

**Problème.** Toutes les images sont des rectangles ; la forme ne dit rien du sujet.

**Quand.** Une forme qui appartient au sujet (une arche, une fenêtre, une étiquette, un pli). **Pas quand** la découpe n'aurait pas de raison : elle devient un effet.

**Procédé.** `clip-path` ou `mask-image` sur l'image, avec un repli rectangulaire quand la propriété manque ; le texte ne se découpe pas.

```html
<div class="decoupe" role="img" aria-label="Image découpée en arche"></div>
<style>
.decoupe { width: min(420px, 100%); aspect-ratio: 3 / 4; background: var(--image, #8a9) }
@supports (clip-path: inset(0 round 1px)) {
  .decoupe { clip-path: inset(0 round 50% 50% 0 0 / 30% 30% 0 0) }
}
</style>
```

**En application, en affiche.** En application : un avatar, une vignette de marque. En affiche : une image découpée par la forme du sujet.

**La direction décide.** La forme et sa raison dans le sujet.

**Vérifier.** La découpe s'applique quand elle est prise en charge, et le rectangle reste propre sinon.

### grille-rompue

**Problème.** Tout est parfaitement aligné, et rien ne se distingue ; ou au contraire tout bouge, et plus rien ne tient.

**Quand.** Un seul élément doit désigner l'idée. **Pas quand** plusieurs éléments rompraient en même temps : la rupture devient du désordre.

**Procédé.** Tous les éléments sur la grille, sauf un, qui la dépasse (marge négative, colonne hors de la zone de texte) ; la rupture est unique et voulue.

```html
<div class="rompue">
  <h2>Titre aligné</h2><p>Paragraphe aligné sur la grille.</p>
  <figure class="hors" role="img" aria-label="L'élément qui rompt la grille"></figure>
  <p>Paragraphe aligné, après la rupture.</p>
</div>
<style>
.rompue { max-width: 720px; margin: 0 auto; padding: 0 24px }
.rompue .hors { margin: 32px -120px 32px 40%; height: 220px; background: var(--accent, #c63) }
@media (max-width: 900px) { .rompue .hors { margin: 24px -24px 24px 30% } }
html, body { overflow-x: clip }
</style>
```

**En application, en affiche.** En application : une carte mise en avant qui dépasse sa liste. En affiche : un élément qui sort de la marge.

**La direction décide.** L'élément qui rompt, et la seule raison de le faire.

**Vérifier.** Un seul élément sort de la zone de texte, les autres restent alignés, et la page ne défile pas en largeur.

## rayees

Retenu (D58) : details-composants (ombre de carte = marqueur kit_cartes) et lumiere-verre (lumière, verre, halo = marqueurs) rayées ; de lumiere-verre, seul le repli lisible reste :

- lumiere-verre : **Vérifier.** Le texte sur le verre garde 4,5:1 avec et sans flou ; une seule action a un halo ; l'image s'efface vers le texte ; rien ne déborde à 390 px.
