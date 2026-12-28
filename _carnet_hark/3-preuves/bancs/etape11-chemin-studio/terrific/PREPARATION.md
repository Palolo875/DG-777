# Essai 1 : Terrific Coffee (choisi par Junior le 28/12/2026 11h27), préparation à sec
Entreprise : Terrific Coffee, torréfacteur et coffee shops, Douala (terrificcoffee.net). Usage d'étude, jamais mis en ligne.

## Hors dépôt (le dépôt est public)
Les photos de l'entreprise et la copie de sa page actuelle restent hors dépôt : /workspace/work/e11/terrific/{matiere/, brut/}. Matière : 10 photos réelles + logo, relevées sur terrificcoffee.net (accueil, journal, cafés) : récolte et cueillette à Melong, cerises, grains torréfiés, dégustation, barista, sachets, capsules. Adresses : /recolte.webp, /plantation.webp, /barista.webp, /degustation.webp, /maison/sachets-terrific.webp, /maison/etuis-capsules.webp, /maison/recolte-cameroun.webp, /journal/{recolte-cafe-melong,torrefaction-cafe-cameroun,formation-barista-cameroun}/photo.webp, /logo.png.

## Données
donnees.md : faits des pages accueil, cafes/, journal/maison-terrific/, journal/recolte-cafe-melong/ (identité, histoire, reconnaissance, prix, points de vente, horaires, professionnels, avis résumés par l'entreprise, contact, liste de la matière).

## Références (4, choisies pour le sujet)
setter-marque.jpg (une idée tirée du sujet), arab-daily-affiche.jpg (retenue, photo forte), nexora-landing.jpg (un seul geste fort), peloton-inscription.jpg (photo plein cadre).

## Boussole (hors dossier de l'agent, capturée au jugement)
Vrais sites de torréfacteurs en production : La Cabra (lacabra.com), Onyx Coffee Lab (onyxcoffeelab.com), Sey Coffee (seycoffee.com). Ils bloquent les robots (403) : capture par navigateur au moment du jugement.

## Contrôle de l'instrument (28/12, avant tout run)
- verite.py sur la page actuelle de Terrific contre donnees.md : 0 bloquant, 8 NON VÉRIFIÉ (bruit connu : groupes de mots à majuscule pris pour des noms propres).
- Copie avec un faux prix (3 900 FCFA) et une fausse date (« Depuis 2012 ») : le prix bloque ; **la date passait en NON VÉRIFIÉ** (« dérivé possible : 2017 − 5 »). Corrigé : une année (1900-2100) n'est jamais dérivée ni prise dans un intervalle. Après correction : 2 bloquants ; page réelle toujours 0 bloquant ; recette test_verite.py toujours RÉUSSIE.

## Commande prévue (après feu vert, quota remis à zéro)
bash ../preparer.sh /workspace/work/e11/terrific /workspace/work/e11/b B setter-marque.jpg arab-daily-affiche.jpg nexora-landing.jpg peloton-inscription.jpg
