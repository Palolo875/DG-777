# Checkpoint — Accueil, Ébénisterie Essomba

À noter d'abord (pas un bloquant) : `refs.py` relève le marqueur **accent_terre** (pastilles iroko, sapelli et bubinga), qui n'apparaît dans aucune des 3 références → la règle D35 demande que la version alignée sur les références devienne la principale. **Pas appliqué** : la consigne n'autorisait qu'un seul rendu. La contre-version 1 ci-dessous est cette version alignée.

## Hypothèse porteuse et classement
- Classement : convaincre × créer, site vitrine → **DIRECTION**, web.
- **Hypothèse porteuse** : la page s'adresse à des particuliers de Douala qui veulent un meuble précis et le consultent d'abord sur téléphone. Ils doivent trouver vite le prix de départ, le délai et le moyen d'écrire (WhatsApp).
- Hypothèses secondaires : ils reviennent sur la page pour un meuble ancien à faire restaurer ; la venue en salle d'exposition sert à voir les bois.
- Séquence : comprendre (titre + WhatsApp) → choisir (registre de 3 pièces : essence, délai, prix) → croire (provenance du bois) → moment fort, agir (sur mesure, 5 étapes, acompte 40 %) → restauration → fin (adresse, horaires, contact) → mentions.

## Écarts vérifiés / NON VÉRIFIÉS
- Les données de `donnees.md` sont reprises telles quelles : prix avec espace insécable (U+00A0), délais, 40 %, horaires, contacts, scieries. 8 assertions littérales passent (`controle.py --assert`).
- **NON VÉRIFIÉ** (faits externes, aucune source) : adresse « rue des Écoles, Ndogbong », téléphone, domaine `.cm`, les deux scieries « agréées ». Tout est affiché comme exemple en pied de page. Contacts sans `tel:` ni `mailto:` (règle démo).
- Je n'ai rien inventé : ni avis, ni chiffre, ni logo, ni délai pour le sur-mesure (« délai donné sur le devis »). Seul ajout : « le solde à la livraison », déduit de l'acompte de 40 %. **À confirmer**.
- Photos : 5 emplacements marqués « Photo à fournir ». Chacun a un ratio, une consigne de prise de vue et la silhouette de l'objet. Aucune image trouvée ni générée.

## Vérifié / non vérifié
- Vérifié (check_render, porte tour 1/3) : **0 bloquant**. Pas de débordement à 390 ni à 1440 px. Contraste AA sur les 79 textes mesurés. Cibles, clavier, stabilité et assertions conformes.
- Alertes (5), à traiter par contre-version :
  - résilience à 390 px avec le texte doublé : 8 débordements (h3, essence) ;
  - 19 libellés en chasse fixe jugés décoratifs ;
  - 4 tailles de texte au premier écran pour un plafond de 3 ;
  - #1f4d36 lu comme sans rôle, alors qu'il est déclaré « marque » sur les boutons.
- Constats sur capture (`traces.md`), non corrigés faute de second rendu :
  - le titre casse en 5 lignes à 1440 px (13ch trop serré) ;
  - un trait isolé flotte au-dessus de la table dans le cadre de l'ouverture.
- Non vérifié :
  - la porte se déclare « en panne » (en-tête attendu absent) alors que sa sortie liste 0 bloquant ;
  - axes d'alignement non comparables ;
  - planche des 4 esquisses non rendue (coupe : un seul rendu), les esquisses ci-dessous sont seulement écrites ;
  - matière bois non codée, donc la section matière ne s'applique pas.

## Œil séparé
**Non déclenché**, alors qu'il est systématique en DIRECTION : `oeil.py` refait un rendu, ce que la coupe interdisait. C'est un écart à la skill, signalé ici.

## Esquisses, contre-versions
- Modale (ce que ferait toute IA, et mon habitude) : grande photo de bois sombre, titre serif sur fond crème, terracotta, 3 cartes de services, témoignages. **Écartée.**
- **Principale, « fiche d'atelier »** : fond pierre froid, grotesque grasse et mono, une seule teinte marque (vert forêt). Les pièces sont présentées en registre façon fiche d'essence (wood-database), pas en 3 cartes. Le sur-mesure est le moment fort.
- Contre-version 1 (D35, alignée sur les références) : sans pastilles de couleur, l'essence en texte seul. Elle corrige aussi la casse du titre (max-width ≈ 17ch) et l'échelle à 3 tailles au premier écran.
- Contre-version 2 : « salle d'exposition », grandes photos en tête comme chez Sebastian Cox, très peu de texte. Elle n'a de sens qu'une fois les photos fournies.
- Autre esquisse écrite : « bon de commande », la page suit une commande à travers ses états (visite → devis → acompte → atelier → livraison). Son fil est intégré au moment fort de la principale.

## Références lues (seule source de style)
- https://www.sebastiancox.co.uk (texte lu, capture en échec) — je lui prends l'entrée par l'action (Buy / Commission) et la sobriété. Je m'interdis son serif léger et son fond plein.
- https://www.benchmarkfurniture.com (texte lu, capture en échec) — je lui prends l'atelier et la transmission comme preuve, avec le bespoke comme parcours. Je m'interdis la liste de collections et de projets.
- https://www.wood-database.com/iroko/ (hors domaine, texte lu, capture en échec) — je lui prends la fiche technique « libellé : valeur » pour l'essence. Je m'interdis la densité et le jargon.

## Coût
Non mesuré sans témoin.

## À fournir par l'atelier
Photos (table iroko, lit, banc, restauration, salle d'exposition). Confirmation de l'adresse, du téléphone, du courriel, des prix, des délais et des modalités d'acompte et de solde.
