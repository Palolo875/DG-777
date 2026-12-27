# Checkpoint — page d'accueil, Ébénisterie Essomba (mode DIRECTION)

Livrable : `accueil.html` (autonome, polices intégrées). Captures : `capture-390-premier-ecran.png`, `capture-390-page-entiere.png`, `capture-1440-premier-ecran.png`, `capture-1440-page-entiere.png`. Planche des 4 esquisses rendues : `esquisses-planche.png`. Traces : `traces.md`.
Aucun bloquant restant (porte, tour 2/3 : 0 bloquant).

## Hypothèse porteuse et classement
- Classement : convaincre × créer, vitrine → **DIRECTION**. Support : web, 390 et 1440 px.
- **Porteuse (H1)** : un particulier de Douala qui veut un meuble durable compare d'abord le prix, le délai et le sérieux, puis écrit sur WhatsApp. D'où l'objet de preuve au premier écran : le **carnet des trois pièces courantes** (essence, prix de départ, délai, livraison à Douala comprise), à côté de l'action « Écrire sur WhatsApp ».
- H2 : il arrive sur téléphone (action visible au premier écran à 390 px, testée `--in-frame`). H3 : une partie vient pour une restauration (section dédiée, diagnostic gratuit).
- Arbitrage external-start : TRUTH (aucun avis, chiffre de vente, logo ni témoignage ; données d'exemple dites en pied de page) → DIRECTION (modale refusée, voir plus bas) → FIRST-OBJECT (promesse → carnet de prix → WhatsApp) → FINISH (défaut dominant corrigé à chaque tour).
- Séquence : premier écran (comprendre, croire, agir) → Sur mesure (choisir : visite, devis, acompte de 40 %, exemple chiffré) → Restauration (choisir) → Trois bois massifs, scieries agréées (croire) → De Paul à Brigitte (croire) → Venir ou écrire (agir), puis mentions.

## Écarts vérifiés / NON VÉRIFIÉS
- Tests littéraux (`--assert`, tous vrais) : 380 000 / 290 000 / 95 000 FCFA ; 4 à 5 / 3 à 4 / 2 semaines ; 40 % ; 1998. Fait local recalculé et vérifié : acompte de 40 % sur 380 000 FCFA = **152 000 FCFA** (affiché comme exemple).
- Format des montants : un seul, espace insécable comme séparateur de milliers.
- **NON VÉRIFIÉ, signalé sans correction** : adresse (rue des Écoles, Ndogbong), téléphone +237 6 99 21 08 47, courriel, horaires, scieries agréées de Mbalmayo et Akonolinga : données d'exemple fournies, reprises telles quelles, sans source externe.
- Liens : les boutons WhatsApp mènent au bloc « Venir » de la page, pas à wa.me ; aucun `tel:` ni `mailto:` actif sur des coordonnées d'exemple. La page le dit (« lien WhatsApp direct activé à la mise en ligne »).
- Images : aucune photo fournie. Les trois pièces sont des **dessins indicatifs** en code (forme et teinte de l'essence), marqués comme tels. L'atelier et la restauration ont des emplacements photo légendés « Photo à fournir » avec leur consigne de prise de vue. Aucune image trouvée ou générée.

## Ce qui est vérifié et ce qui ne l'est pas
- Vérifié (check_render / porte, Chromium, 390 et 1440 px) : aucun débordement ni défilement horizontal, aucun chevauchement (celui de la v1 entre le titre et le carnet est corrigé), contraste du texte ≥ 4,5:1 (v1 : blanc sur iroko 4,31:1, iroko foncé à #a05c28), cibles tactiles, focus visible, ordre clavier, stabilité au chargement, polices chargées (pas de repli), objet de preuve au premier écran, action dans le cadre aux deux largeurs.
- Alerte restante (pas un refus) : 6 tailles de texte au premier écran à 1440 px, pour un plafond de 5 tiré des références (v1 : 7 aux deux largeurs ; 390 px repassé sous le plafond).
- NON VÉRIFIÉ : la **porte** a fini en « PANNE » dans `controle.py` (sa sortie commence par une ligne TEMPS avant l'en-tête PORTE). Son contenu lu : 0 bloquant, 1 alerte. **D35 / marqueurs** : accent_terre présent dans les 3 références lues, donc il passe. serif_titre n'est pas mesurable (Big Shoulders non classée par l'outil). États vide, chargement, erreur et hors ligne non simulés (page statique, aucun formulaire). Usage réel non observé.
- Matière : aucune matière codée (pas de faux grain de bois). Les teintes des essences sont des aplats de donnée, calées sur une photo réelle d'iroko (Wikimedia Commons, « Iroko Holz.JPG », Philipp Zinger, CC BY-SA 4.0), regardée et non intégrée.
- Couleurs d'accent : seulement `data-accent-role="donnee"` (iroko, sapelli, bubinga). Pas de teinte de marque : la marque est portée par l'encre et la voix typographique.

## Œil séparé
- **Déclenché** (DIRECTION), deux tours, avec les images de `oeil.py` seules et le brief.
- Limite : aucun agent neuf ne pouvait être lancé ici. La critique a été écrite par le même agent, tenu aux images. **Indépendance NON VÉRIFIÉE.**
- Tour 1 : CORRIGER. (1) À 1440 px, le cadre photo 4:5 de « De Paul à Brigitte » écrasait le texte ; il passe en 5:4. (2) Un vide sous le chapeau « Sur mesure » ; l'exemple d'acompte passe à gauche, près de la promesse. (3) Un faux bouton non cliquable dans le bloc final ; il devient du texte simple.
- Tour 2 : LIVRER. Reste corrigé : « 6 places » et « 2 places » sont insécables. Restent acceptés : texte bas dans les bandes de bois, cadres photo hauts sur mobile tant que les photos manquent.

## Contre-versions et autres directions (esquisses rendues, `esquisses-planche.png`)
- Principale : **B, « Le carnet de prix »**. Grille gauche/droite, Big Shoulders Display pour les titres et Archivo pour le texte, fond gris de chaux #ecebe7 et encre, les trois bois seulement comme données.
- Contre-version 1 : **C, « Le nom en trois bois »**. ESSOMBA en très grand, lettres en bandes iroko, sapelli et bubinga. Plus mémorable, mais les prix tombent sous le nom et le test du décor reste à tenir.
- Contre-version 2 (intensification) : non construite. La capture ne montre pas l'idée timide : le carnet domine et se lit en une seconde.
- Autre direction : **D, « De père en fille »**. Fond sombre, serif de texte (Literata), frise 1998 → aujourd'hui. Elle raconte avant de faire agir, et les prix passent au 2e écran. Débordement à 390 px dans l'esquisse.
- Modale refusée : **A**. Photo d'artisan sous voile brun, serif avec mot en italique doré, fond crème, chiffres « 25+ ans », trois cartes. C'est l'habitude relevée, et elle invente des chiffres de preuve.
- Variante de retrait : non construite. Aucun accessoire ni marqueur décoratif n'a été posé : les numéros 1 à 4 suivent une vraie séquence, et les dessins portent les pièces.

## Typo (comparée sur le vrai titre, 390 et 1440 px)
Big Shoulders Display 800 retenue, contre Archivo 800 et Fraunces 600. L'étroite tient « Ébénisterie Essomba » en deux lignes à 64 px sur téléphone et rappelle les marques au pochoir sur les planches. Fraunces était la serif de la modale, Archivo 800 la grotesque large réflexe. Corps : Archivo, chiffres tabulaires pour les prix. Deux voix au plus. Licence OFL-1.1 (Fontsource).

## Références (lues, captures à 1440 et 390 px)
- https://designmeublecm.com/ (ébénisterie, Yaoundé). Pris : le prix et l'action en tête, le ton direct. Interdit : la photo d'artisan sous voile brun et le double bouton.
- https://www.ateliermiwi.com/ (ébénisterie, Abidjan). Pris : WhatsApp comme canal principal en Afrique de l'Ouest et centrale. Interdit : serif italique dorée, capitales espacées, faux chiffres de réputation.
- https://matthewburt.com/ (ébéniste, Wiltshire). Pris : la retenue, un seul objet par écran, le texte souverain. Interdit : l'image plein cadre comme seule preuve.
- Hors domaine : https://www.wood-database.com/iroko/ (fiche technique d'essence). Pris : la convention de la fiche, une ligne par propriété avec valeur et unité, transposée en carnet de prix. Interdit : la densité de base de données.
- Matière regardée : https://commons.wikimedia.org/wiki/File:Iroko_Holz.JPG (CC BY-SA 4.0, non intégrée).
- Note : `parcours.py references` n'a pas pu joindre ces sites (le navigateur ne passe pas par le proxy de l'environnement). Les captures ont été prises par les sites officiels via ce proxy (`chantier/travail/capref.py`). Aucun cache ni miroir.

## Coût
Non mesuré sans témoin : `compteur.py` ne reconnaît pas le format de trace (« NON VÉRIFIÉ »). Repères bruts : environ 60 appels d'outils, 2 tours de contrôle sur 3, 2 tours d'œil, environ 35 minutes.

## À fournir par l'atelier
Photos des trois pièces, de l'atelier avec Brigitte et les artisans, et d'une restauration (avant/après). Confirmation des prix, délais, adresse, horaires, téléphone et courriel. Lien WhatsApp à activer. Image de partage (og:image), absente.
