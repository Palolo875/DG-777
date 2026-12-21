# Relecture du sens des 129 phrases hors D44 (22/12, carte/phrases-dxx.md)
Méthode : chaque phrase relue contre sa décision, les autres fiches, le cœur et les outils (porte.py 5.4, check_render V1.8). 124 sans doute. Vérifié au passage : « textes qui se recouvrent = bloquants » (etats-formulaire#troncature, D33) est bien un RETURN de check_render, donc un bloquant de la porte.

## Doutes et dérives (5) — corrections appliquées le 22/12 00h25 (oui de Junior ; n° 5 écrit en clair)
1. typo#lecture-echelle (D49) : « contraste 4,5:1 comme tout texte de moins de 18 px ». Ailleurs (atelier-finition#passe, media-image#texte-sur-image) le grand texte commence à 24 px (WCAG : 24 px, ou 18,66 px en gras). → « de moins de 24 px (18,66 px en gras) ».
2. typo#lecture-echelle (D33) : « Ces repères… ne sont pas des bloquants ». Le contraste 4,5:1 des micro-libellés, lui, est bloquant à la porte (check_render). → « …pas des bloquants, sauf le contraste, que la porte bloque ».
3. donnees-micro#accent (D48) : « deux valeurs de cette teinte admises ». D48 et porte.py admettent toutes les valeurs claires et foncées d'une même teinte (±15° OKLCH). → « ses valeurs claires et foncées admises ».
4. media-image#generation (D45) : « personne absente… prends la route précédente (photo libre de droits) ». Pour le vrai du client, la route précédente est l'emplacement marqué, jamais une photo trouvée (routes). → « la route précédente (photo libre de droits pour le monde du sujet ; emplacement pour le vrai du client) ».
5. direction#armes-egales (D44 ; D7) : « Le choix est celui de l'agent ». D35 impose la version alignée sur les références quand un marqueur en est absent, et D11 fait l'emporter les références sans réponse. → « Le choix est celui de l'agent, dans les limites de D35 et D11 ».

## Faux signaux écartés
- brief#external-start, brief#premier-objet, brief#fort-enjeu : « (D22, D44) » et « (D22) » isolés dans phrases-dxx.md viennent d'une parenthèse coupée par le script (« vitrine, affiche, identité… ») ; le texte de la fiche est entier.
- i3-studio#critiquer : « (D40) Puis regarde à taille réelle » : même coupure après un point d'interrogation.
