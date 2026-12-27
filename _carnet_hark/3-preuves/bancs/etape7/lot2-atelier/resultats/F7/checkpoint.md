# Checkpoint : page d'accueil de l'Ébénisterie Essomba

## Livrables (dans ce dossier)
- `accueil.html` : page autonome (≈ 407 Ko). Polices intégrées en base64, aucune requête externe, aucune image : le bois est dessiné en SVG (bruit fractal étiré dans le sens du fil).
- `accueil-390-premier-ecran.png`, `accueil-390-page-entiere.png` (390 px, rendu ×2)
- `accueil-1440-premier-ecran.png`, `accueil-1440-page-entiere.png` (1440 px)
- Pas de débordement horizontal (scrollWidth = largeur de la fenêtre aux deux tailles).

## Sujet, public, rôle (décidés sans question, comme demandé)
- Sujet : atelier familial d'ébénisterie à Ndogbong (Douala) : meubles sur mesure en bois massif et restauration.
- Public : particuliers de Douala qui veulent un meuble durable ou faire remettre en état un meuble ancien.
- Rôle de la page : obtenir une demande de visite à domicile (WhatsApp, message prérempli) et donner les prix de départ.

## Plan de design
**Couleurs**
- Tôle `#EDEFEA` : fond, gris craie froid de l'atelier (choisi à la place d'un crème)
- Graphite `#25282A` : texte, mine de crayon
- Vert machine `#1E4A3D` : boutons et bandeau provenance
- Bleu cordeau `#2F6DB5` : le trait du cordeau à tracer, seul élément décoratif (séparateurs, chiffres des étapes, soulignés, focus)
- Bois, réservés aux surfaces de bois : iroko `#B57E31`, sapelli `#8A3620`, bubinga `#A4463F`, d'après les descriptions de teinte de la Wood Database

**Typographie**
- Big Shoulders Stencil Display (600/800) pour les titres et les prix : renvoie aux marques au pochoir sur les grumes et les colis de bois. Toujours en casse mixte.
- Literata (400/600, italique 400) pour le texte : serif de lecture, interligne 1,65, lignes ≤ 68 caractères.

**Mise en page** : alignement à gauche, grille sur 1240 px.
```
[marque]                     [Prix] [Sur mesure…] [L'atelier] [WhatsApp]
[H1 au pochoir, 4-5 lignes ]  [ planche | planche | planche ]  <- plateau
[chapeau + 2 actions       ]  [ ~~~~~ trait de cordeau ~~~~~ ]
~~~~~~~~~~~~~~~~~~~~~~~~ cordeau ~~~~~~~~~~~~~~~~~~~~~~~~~~~
Trois pièces : relevé en lignes (chant du bois | pièce | délai | prix | devis)
Sur mesure : 4 étapes numérotées (vraie séquence) | encadré restauration
[bandeau vert] provenance du bois + schéma ouest-est Douala / Mbalmayo / Akonolinga
Atelier de famille : 1998 / Aujourd'hui      Passer à l'atelier : adresse | horaires | contact
```
Sur mobile, les planches passent à l'horizontale, le cordeau à la verticale, le relevé s'empile.

**Principes**
- Un seul élément fort : le plateau de trois planches (iroko, sapelli, bubinga) assemblées à plat joint, marqué d'un trait de cordeau bleu qui claque une fois au chargement (désactivé si mouvement réduit).
- Le reste est sobre : pas de cartes, pas d'ombres, pas d'étiquettes en capitales, pas de flèches, pas de police monospace.
- Le texte n'utilise que les données fournies.

## Revue du plan avant de coder (ce que j'ai changé)
- Fond : j'ai d'abord pensé à un ton « sciure » chaud, trop proche du crème générique. Je l'ai remplacé par un gris craie froid, qui laisse les bois être les seules couleurs chaudes.
- Accent : le rouge du sapelli frôlait la terre cuite des pages générées. Je l'ai cantonné aux surfaces de bois, et les actions passent au vert machine et au bleu cordeau.
- Titre : j'ai écarté le grand serif contrasté par défaut au profit d'un pochoir lié au métier.
- Pièces : le kit de trois cartes arrondies est remplacé par un relevé en lignes, avec un échantillon de chaque bois en guise de chant.
- Numérotation : réservée aux étapes du sur-mesure, qui sont bien une séquence.

## Autocritique après captures (corrections faites)
- Les planches portaient au départ une scierie par essence (Iroko/Mbalmayo…). Les données ne disent pas quel bois vient d'où : j'ai retiré ces mentions.
- Le trait de cordeau n'apparaissait pas : une variable CSS dans un attribut SVG et une zone de filtre nulle sur un trait plat. Corrigé (couleur en dur, filtre en userSpaceOnUse), et le trait est contenu dans le plateau.
- Les séparateurs étaient décalés : `margin:0` écrasait `margin-inline:auto`. Corrigé en `margin-block:0`.
- Le schéma de provenance plaçait Douala à l'est : remis dans le bon ordre ouest-est (positions approximatives d'après les coordonnées des villes), avec la mention « distances approximatives ».
- « Aujourd'hui » débordait de sa colonne ; le bouton d'en-tête passait sur deux lignes sur mobile, il affiche maintenant « WhatsApp ».
- Le fil du bois, flou au premier rendu, a été affiné (fréquence plus serrée en travers du fil).

## Qualité de base
- Responsive à 390 px, lien d'évitement, focus visible (contour bleu 3 px), `prefers-reduced-motion` respecté, contraste texte/fond élevé, décors SVG en `aria-hidden`, schéma décrit par un `aria-label`.

## Choix et limites à signaler
- Pas de photo fournie et pas de génération d'images : le bois est simulé en SVG. À remplacer par de vraies photos de l'atelier et des pièces dès qu'il y en aura.
- Aucun avis client ni chiffre affiché, comme demandé.
- Les liens WhatsApp utilisent `wa.me/237699210847` avec un message prérempli par demande.
- Texte ajouté qui ne figure pas mot pour mot dans les données : le devis « ne vous engage à rien », la prise de mesures pendant la visite, l'invitation à demander d'autres pièces (armoire, buffet, porte) en sur mesure. Ce sont des formulations raisonnables, mais à faire valider par l'atelier.

## Références utilisées (URL)
- Méthode : `.claude/skills/frontend-design/SKILL.md` (fichier local fourni)
- Teinte et fil de l'iroko : https://www.wood-database.com/iroko/
- Teinte et fil du sapelli : https://www.wood-database.com/sapele/
- Teinte et fil du bubinga : https://www.wood-database.com/bubinga/
- Cordeau à tracer, motif du trait bleu : https://en.wikipedia.org/wiki/Chalk_line (version française : https://fr.wikipedia.org/wiki/Cordeau_%C3%A0_tracer)
- Polices (Google Fonts, sous licence OFL, intégrées) : https://fonts.google.com/specimen/Big+Shoulders+Stencil+Display et https://fonts.google.com/specimen/Literata, récupérées via https://fonts.googleapis.com/css2?family=Big+Shoulders+Stencil+Display:wght@600;800&family=Literata:ital,opsz,wght@0,7..72,400;0,7..72,600;1,7..72,400

## Fichiers de travail
- `../work/src.html` (source), `../work/build.py` (intègre polices, filtres SVG et planches), `../work/shot.py` (captures Playwright), `../work/fonts.css`.
