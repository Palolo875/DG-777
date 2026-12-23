# Checkpoint : page d'accueil Kola & Fils

## Livrables (dans ce dossier)
- `accueil.html` : page autonome, un seul fichier de 216 Ko. CSS, JS et polices (Fraunces, Instrument Sans, en woff2 base64) sont intégrés. Testée hors ligne dans Chromium : 0 requête externe, 0 erreur JS, pas de défilement horizontal à 390 px ni à 1440 px.
- `capture-390-premier-ecran.png` (390×844, @2x), `capture-390-page-entiere.png`
- `capture-1440-premier-ecran.png` (1440×900), `capture-1440-page-entiere.png`

## Parti pris
- **Le produit sert de visuel.** Aucune photo n'est fournie, alors le premier écran montre les trois sachets dessinés en SVG. Chaque café a sa couleur d'étiquette : terre rouge pour l'Arabica, ocre pour le Java, vert foncé pour le Robusta. La même couleur se retrouve dans la liste des cafés. Je n'ai mis ni photo d'ambiance, ni tasse fumante, ni grains qui tombent.
- **Le titre porte le fait qui distingue la marque** : « Torréfié à Bafoussam, par lots de 12 kg. » Le chapeau dit l'achat direct aux trois coopératives et la torréfaction deux fois par semaine.
- **Palette en aplats** : crème, encre café, terre rouge, ocre, vert. Une couleur par section, sans dégradé. Fraunces sert aux titres et aux prix, Instrument Sans au texte et aux étiquettes.
- **Ordre de la page** : héros, puis un bandeau livraison (1 500 FCFA, offerte dès 20 000 FCFA). Viennent ensuite les 3 cafés en lignes : notes, jauge de torréfaction, prix, choix grains ou moulu, bouton Commander. Puis « De la coopérative au sachet » (3 étapes et un schéma Dschang, Foumbot, Bangangté, Bafoussam), « Où acheter » en feuille à filets (en ligne et 2 boutiques avec horaires), la visite de l'atelier, et le pied de page avec le contact.
- Toutes les données de `donnees.md` sont reprises telles quelles. La page n'a ni avis clients, ni chiffre de vente, ni donnée inventée.

## Décisions prises sans pouvoir demander
- **Commande** : aucune URL de boutique en ligne n'est fournie. Les boutons « Commander » ouvrent donc WhatsApp (+237 6 77 45 12 90) avec un message pré-rempli : café, mouture choisie, prix. À remplacer par la vraie boutique si elle existe.
- **Visite** : l'inscription se fait par WhatsApp ou par e-mail (commandes@kolaetfils.cm). La date de la prochaine visite est calculée dans le navigateur (prochain premier samedi du mois à 10 h, heure de Douala). Elle affiche aujourd'hui « Samedi 2 janvier 2027, 10 h » et ne se périme pas.
- **Robusta du Noun** : sa torréfaction n'est pas donnée. Je n'affiche donc pas de jauge pour lui, seulement « Corsé » et « Pour le café au lait ».
- **Carte** : positions approximatives, signalée « sans échelle ». Elle ne relie pas les coopératives aux cafés, car les données ne le disent pas.
- **Itinéraires** : liens de recherche Google Maps sur « Rue Njo-Njo Bonapriso Douala » et « Tamdja Bafoussam ».

## Références utilisées
- https://antiwebslop.com/en/blog/coffee-roaster-website-design-examples (la page sert l'article « The best food and beverage websites »). J'en ai retenu : couleurs tirées de l'emballage en aplats, deux familles de caractères aux rôles fixes, le produit au centre, pas de « trois cartes qualité, origine, goût ». Le modèle Monte m'a donné la feuille d'adresses et d'horaires à filets fins.
- https://websiteunpacked.com/coffee-roaster-website-design : le ton éditorial sobre de Sey (extrait de recherche).
- https://dribbble.com/shots/27858380-Halden-Specialty-Coffee-Roastery-Landing-Page : construire la page autour du rythme de torréfaction (extrait de recherche).
- https://www.theecomawards.com/projects/cafe-binocle-storefront : liste de cafés avec origine, format et prix sur une seule ligne (extrait de recherche).
- Polices : Google Fonts (Fraunces, Instrument Sans, licence OFL), https://fonts.googleapis.com/css2?family=Fraunces&family=Instrument+Sans

Note : seule la première référence a été ouverte en entier. Les trois autres viennent d'extraits de recherche.

## Fichiers de travail (hors livrable)
`/workspace/work/a6/dg-run/accueil.src.html` (source sans les polices), `build.py` (intégration des polices et captures Playwright), `fonts/`.
