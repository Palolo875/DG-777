# Checkpoint — écran d'accueil, suivi de dépenses pour un jeune couple

Livrables : `ecran-accueil.html` (autonome, police IBM Plex Sans intégrée, OFL-1.1), `capture-390-premier-ecran.png` (390 × 844, @2x), `capture-390-page-entiere.png` (390 px, page entière, barre d'action posée en bas).

## Hypothèse porteuse et classement
- Classement : outil × créer → **STANDARD**. Support : web mobile (maquette d'app native). Pas un flux sensible : « Régler » n'exécute aucun paiement ici.
- **Hypothèse porteuse** : en ouvrant l'app, le couple veut savoir deux choses en 3 secondes : *combien il nous reste à dépenser ensemble ce mois-ci* et *qui doit combien à qui*. Le reste (enveloppes, dernières dépenses) se lit ensuite.
- Hypothèses secondaires : 25-30 ans, vivent ensemble, comptes perso + budget commun partagé 50/50 ; usage quotidien, d'une main, après un achat → « Ajouter une dépense » toujours à portée du pouce.
- Idée (fiche i3-studio, *idee*) : sur cet écran, **le 50/50 du couple devient une barre d'équilibre à deux couleurs avec le trait du milieu** : la part payée par chacun, et l'écart lisible jusqu'au trait. Test du concurrent : un outil de groupe (3 personnes et plus) ne peut pas tenir ce trait unique ; l'idée appartient au couple. Limite : c'est un détail, pas une rupture de genre (voulu en STANDARD).

## Écarts vérifiés / NON VÉRIFIÉS
- Tests littéraux du brief : écran d'accueil ✔ ; application mobile (390 px) ✔ ; suivi de dépenses ✔ ; jeune couple : deux personnes nommées, chacune avec sa couleur ✔.
- Faits locaux (bloquants), vérifiés par script (`work/build.py`, montants en Decimal) : 13 dépenses = 1 503,40 € ; 1 800 € − 1 503,40 € = 296,60 € restants ; somme des 5 enveloppes (920 + 360 + 220 + 150 + 150) = 1 800 € ; somme des restes par enveloppe = 296,60 € ; Nora 453,95 € + Samuel 1 049,45 € = 1 503,40 € ; part de chacun 751,70 € ; Nora doit 751,70 − 453,95 = 297,75 €. Jours de la semaine calculés depuis les dates (21 déc. 2026 = lundi ; mon premier jet avait des jours faux, rattrapés par l'assertion).
- Faits externes : aucun (pas de lieu, pas de banque, pas de prix réel).
- **NON VÉRIFIÉ** : rendu natif (iOS/Android), taille de texte système, zones sûres réelles ; seul un Chromium à 390 px a été observé.
- Contenus d'exemple marqués en pied d'écran : prénoms (Nora, Samuel), montants, budget ; boutons et liens déclarés sans destination.

## Ce qui est vérifié / ce qui ne l'est pas
- Porte (`porte.py --mode app`) : 0 bloquant, 0 alerte au tour 3. Tour 1 : 1 alerte (5 points médians de gabarit) → retirés (« Courses, payé par Nora »). Tour 2 : libellé « aujourd'hui » qui se tassait sur la légende → remonté au-dessus de la barre.
- `refs.py` a relevé ensuite le marqueur **rouille_terracotta** (couleur de statut #A3460A), absent de la référence mesurée → statut passé en ocre foncé #8A5A00 ; remesure : « aucun marqueur ». Ce changement a demandé un 4ᵉ passage de `porte.py` (affiché « tour 4/3 ») : 0 bloquant, 0 alerte. Je le signale : c'est un passage de contrôle hors des 3 tours, pas un bloquant résolu au-delà de la limite.
- Rôles d'accent déclarés : #C2255C → personne (Nora), #1D5FD1 → personne (Samuel), #8A5A00 → statut (« Presque atteint »). La couleur ne porte jamais seule un état : le statut est écrit.
- Typo comparée sur le vrai titre et les vrais montants (`work/typo.png`) : Instrument Sans serre l'espace insécable au point de lire « 1049,45 » ; **IBM Plex Sans** garde « 1 049,45 € » lisible, chiffres tabulaires. Séparateur de milliers : U+00A0 partout. `parcours.py typo --corriger` passé.
- Contraste mesuré par la porte : sans bloquant. Cibles tactiles ≥ 44 px (boutons, onglets).
- Seuils de la porte : défaut 5 tailles / 4 couleurs de texte ; `medianes.py` non lancé (références = images de store, pas de pages mesurables), donc seuils non calés sur les références.

## Références (seule source de style)
Captures d'écran officielles des fiches App Store (la capture automatique `parcours.py references` a échoué en timeout ; images téléchargées depuis le CDN Apple de chaque fiche, regardées, non intégrées) :
1. Honeydue — https://apps.apple.com/us/app/honeydue-couples-finance/id1157633945 — je prends : les deux visages du couple côte à côte et le filtre Individuel / Tous / Commun ; le « $132 left » par catégorie. Je m'interdis : le rouge de marque et le donut décoratif.
2. tricount (FR) — https://apps.apple.com/fr/app/tricount-compte-entre-amis/id349866256 — je prends : « Payé par Julie » sous chaque dépense, le format « 42,50 € ». Je m'interdis : photo d'ambiance et pastilles flottantes de marketing.
3. Splitwise — https://apps.apple.com/us/app/splitwise/id458023433 — je prends : la phrase-solde (« Overall, you owe… ») écrite en clair, la date en bloc à gauche des lignes. Je m'interdis : vert/orange « you owe / you lent » sur chaque ligne.
- Référence mesurée par `refs.py` (marqueurs) : https://www.tricount.com/use-cases/couples (landing ; mesure de fond et de typo seulement).

## Décider — modale, trame, directions
- **Modale** (ce que toute IA ferait) : grande carte de solde en dégradé violet/indigo, donut des catégories, 3 tuiles de stats, transactions avec émojis, Inter ; et l'habitude relevée : fond crème, terracotta, serif, Léa & Malik. Refusée en entier (le terracotta a même failli revenir par la couleur de statut, voir plus haut).
- **Trame modale** : solde → stats → donut → transactions → onglets. Gardée en partie (convention du genre), rompue sur le foyer : « reste à dépenser ensemble » mesuré contre le jour du mois, puis « qui doit quoi » en 2ᵉ position, avant toute liste.
- **A — rendue (convention du genre)** : neutres froids #F4F5F7 / blanc / encre #14171A, deux couleurs de personne, un ocre de statut ; IBM Plex Sans ; objet central : le reste à dépenser avec la barre du mois et le repère « aujourd'hui, jour 21 sur 31 », puis la barre d'équilibre 50/50 ; charpente : pile verticale + action fixe « Ajouter une dépense » + 4 onglets ; refuse donut, dégradé, émojis, crème.
- **B — « Le fil du mois » (autre charpente)** : le mois en frise de 31 jours (loyer, paies, gros achats placés sur leur jour), le reste à dépenser suit le curseur du jour ; papier gris-bleu, Plex Mono pour les chiffres ; refuse les cartes empilées.
- **C — « La conversation » (autre charpente)** : l'accueil comme fil à deux voix, chaque dépense à gauche (Nora) ou à droite (Samuel), réactions et « on règle ? » en bas ; refuse le tableau de bord. Inspirée du fil de Honeydue.
- Contre-versions : aucune rendue (0 alerte restante). Choisir B ou C au checkpoint = retouche.

## Œil séparé
Non déclenché (0-1 alerte ; STANDARD, pas de flux sensible). Pas de `oeil.md`.

## Coût
Non mesuré sans témoin. Ordre de grandeur de ce run : ~30 appels d'outils, ~25 minutes.

## À fournir pour aller plus loin
Vrais prénoms et budget du couple, règle de partage réelle (50/50 ou au prorata des revenus), catégories qu'ils utilisent, et destination réelle de « Régler » (virement, espèces, simple marquage).
