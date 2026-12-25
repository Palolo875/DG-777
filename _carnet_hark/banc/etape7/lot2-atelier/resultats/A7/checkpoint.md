# Checkpoint : page d'accueil, Ébénisterie Essomba

## Livré (dans ce dossier)
- `accueil.html` : page autonome, un seul fichier (CSS en ligne, textures de bois en SVG procédural, aucune ressource externe, aucune police distante, aucun JavaScript).
- `accueil-390-premier-ecran.png`, `accueil-390-page-entiere.png` : mobile, 390 × 844.
- `accueil-1440-premier-ecran.png`, `accueil-1440-page-entiere.png` : bureau, 1440 × 900.
- Pas de défilement horizontal : la largeur de défilement est égale à la largeur de la fenêtre aux deux tailles (mesuré avec Playwright/Chromium).

## Parti pris
- Objectif de la page : obtenir un contact WhatsApp (devis, visite à domicile, diagnostic). Le bouton WhatsApp reste dans l'en-tête collant ; chaque section se termine par une action (liens `wa.me` avec message prérempli, `tel:`, `mailto:`).
- Ordre des sections : héros → pièces et prix de départ → sur mesure (4 étapes) → restauration → l'atelier et les bois → visite et coordonnées → pied de page.
- Pas de photo fournie : je n'ai rien inventé. Les visuels sont des échantillons des trois essences (iroko, sapelli, bubinga) dessinés en SVG (feTurbulence), plus des silhouettes simples des trois pièces et un schéma avant/après pour la restauration. Ce sont des emplacements à remplacer par de vraies photos de l'atelier dès qu'il y en aura.
- Ton : sobre et artisanal, couleurs du bois sur fond papier, titres en serif, texte en sans-serif système.
- Aucun avis client, aucun chiffre de vente, aucune note (consigne des données).

## Fidélité aux données
Tous les faits viennent de `donnees.md` : 1998, Paul puis Brigitte Essomba et 4 artisans, Ndogbong, les trois essences, les scieries de Mbalmayo et Akonolinga, les trois prix de départ avec leurs délais (livraison à Douala comprise), devis gratuit après visite à domicile, acompte de 40 %, diagnostic de restauration gratuit du lundi au vendredi, horaires du lundi au samedi de 8 h à 17 h 30, e-mail, téléphone et WhatsApp.
Ce que j'ai ajouté en rédigeant : des exemples de meubles sur mesure (armoire, buffet, bibliothèque) et de réparations (pied cassé, tiroir qui force, plateau rayé), qui illustrent seulement. J'ai retiré les formulations qui pouvaient dépasser les données (« faits à la main », « 5 artisans », « devis détaillé », « réponse sur WhatsApp »).

## Limites
- Les polices sont celles du système : le rendu change un peu selon l'appareil.
- Liens de navigation par ancres seulement ; les autres pages du site n'existent pas.
- Pas de carte (il faudrait un service externe) : adresse en texte.

## Références consultées
- https://winby.co.uk/ (page ouverte) : atelier familial présenté par ses artisans, avec les mentions « bois certifié » et « fait sur mesure » ; c'est de là que viennent le bloc « L'atelier » et la provenance du bois.
- https://websiteunpacked.com/cabinet-maker-website-design : extrait de recherche lu, page non ouverte. Montre l'intérêt de séparer clairement les raisons de commander (sur mesure / restauration).
- https://cactal.ai/templates/carpentry : extrait de recherche lu, page non ouverte. Fond crème, titre serif, un seul appel à l'action pour lancer une commande.
- https://vortio.com/case-studies/pura-vida-wood-co-case-study : extrait de recherche lu, page non ouverte. Serif éditoriale, catalogue par pièce, bandeau d'étapes plutôt qu'une brochure, bloc fondateur.
