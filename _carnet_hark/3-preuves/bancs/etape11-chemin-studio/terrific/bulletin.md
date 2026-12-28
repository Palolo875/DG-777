# Bulletin — Terrific Coffee, page d'accueil (28/12/2026)

Livrable : livrable/index.html (polices livrable/fonts/, images livrable/img/). Captures finales : rendus/finale-1440.png, rendus/finale-390.png.

## PROUVÉ (par la machine, Chromium, 390 et 1440 px)
- porte.py --mode site : 0 bloquant (tour 2/3 après une remise à zéro du compteur notée au journal) ; 1 alerte gardée volontairement (2 sur-titres en capitales : devise de marque et « Le tour du Mboa, à Sable »).
- detecteur.py : aucune alerte.
- verite.py --source donnees.md : 0 bloquant, 0 non vérifié, 50 passés, 1 mineur (« Étape 3 », chiffre d'ordre sans unité, voulu).
- États testés par script : mouvement réduit (animations coupées), menu mobile (ouverture, Échap), état vide Yaoundé, sans JavaScript (menu visible, heure « calcul en cours »), erreur et chargement (code inchangé depuis la phase 2, captures rendus/etat-*.png).

## NON VÉRIFIÉ
- Œil neuf : aucune relecture indépendante.
- Passe de finition bornée par un tiers : non faite ; la finition (fil du champ à la tasse fermé par le sceau) n'est jugée que par moi.
- Goût et direction : à la personne.
- Appareils réels, réseaux lents, autres navigateurs que Chromium (notamment object-view-box sur la vignette du sachet ; repli : sachet légèrement décentré).
- Liens WhatsApp (wa.me) et itinéraires Google Maps : non testés en vrai.

## ÉCHEC
- Aucun bloquant de machine en échec. Défaut visuel mineur connu : liseré du sachet voisin au bord droit de la vignette « Le paquet » au bureau.

## Suppositions
- La barista de barista.webp n'est pas nommée (rien ne dit que c'est Cynthia Ndedi Lobe) ; l'étape « comptoir » utilise la photo de dégustation.
- Photo du sachet utilisée pour « Le paquet » et photo de torréfaction (main sur grains) : illustrent l'étape, pas un lieu précis.
- Bastos : « Bientôt » jusqu'au 6 janvier 2027, puis « Horaires à venir » (aucun horaire fourni).
- Avis Google non affichés (résumés par l'entreprise, non citables). Aucune image générée.
- Fond des packshots aplati à #fdf7f0 (retouche de fond seulement, produit intact).

## Coût (déclaré, compteur.py sans trace)
- Phase 4 : ≈ 35 appels d'outils, ≈ 25 min. Cumul déclaré phases 1-4 : ≈ 93 appels, ≈ 85 min.
