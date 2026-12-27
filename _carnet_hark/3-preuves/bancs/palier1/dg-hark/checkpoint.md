# Checkpoint : écran d'accueil, suivi de dépenses pour un jeune couple

Livrables : `ecran-accueil.html` (autonome, police Manrope OFL intégrée), `accueil-390-premier-ecran.png`, `accueil-390-page-entiere.png` (390 px, @2x).

## Hypothèse porteuse et classement
- Classe : outil × créer → **STANDARD**. Support : web mobile, tenant lieu d'écran d'app native.
- **Hypothèse porteuse** : le couple ouvre l'app quelques fois par semaine pour savoir *combien il reste ce mois-ci, à deux* et *qui doit combien à l'autre*. L'accueil répond à ces deux questions avant tout le reste.
- Autres hypothèses : public de 25 à 30 ans, un seul budget commun partagé à 50/50 ; usage d'une main, souvent juste après un achat (l'ajout reste à portée de pouce, au centre de la barre).
- Contexte choisi : francophone, FCFA (le compte de la personne est réglé sur le Cameroun). Prénoms Nadège et Yannick, pour éviter l'habitude Léa & Malik.

## Écarts vérifiés / NON VÉRIFIÉS
- Tests littéraux du brief : « écran d'accueil » (oui, un seul écran, onglet Accueil actif), « mobile » (390 px, aucun débordement), « suivi de dépenses » (reste, catégories, dernières dépenses), « jeune couple » (deux personnes partout : barre, solde, payeur de chaque dépense).
- Faits locaux, tous tirés d'un même jeu de données JS et prouvés par `porte.py --assert` (4 assertions vraies) : catégories 120 000 + 78 500 + 31 000 + 42 000 + 16 000 = **287 500** = payé par Nadège 162 000 + Yannick 125 500. Budget 400 000 − 287 500 = **112 500**. Du 20 au 31 déc., aujourd'hui compris = 12 jours, donc 112 500 / 12 = **9 375 / jour**. Partage 50/50 : 143 750 chacun, d'où **Yannick doit 18 250 à Nadège**. La largeur des barres est calculée depuis ces valeurs.
- Date : le 20/12/2026 est un dimanche, donc « Hier » = samedi 19 et « Ven. 18 déc. » sont cohérents.
- Faits externes : aucun.

## Ce qui est vérifié / ce qui ne l'est pas
- Vérifié : `porte.py --mode app` au tour 1/3 donne **0 bloquant, 0 alerte**. Les rôles d'accent sont déclarés : bleu #3067b8 et ambre #eba941 pour les **personnes**, rouge #b02b27 pour le **statut** (dépassement « Sorties », doublé du texte « ⚠ 2 000 FCFA au-dessus »). `refs.py` sur les 3 références ne relève aucun marqueur de vague sur le rendu.
- Pour les marqueurs, seule Tricount porte `fond_creme`, et le rendu n'en a pas. Le fond est un blanc froid #f2f6f9 ; il n'y a ni terracotta ni serif.
- Les boutons ont un vrai comportement local, avec leur limite affichée : « Équilibrer » marque le solde réglé (« aucun virement n'est fait ») et se défait, et le « + » ouvre une feuille « la saisie n'est pas branchée ». « Budget », « Tout voir » et les onglets sont inertes (maquette).
- NON VÉRIFIÉ : rendu natif iOS/Android, taille de texte système, lecteur d'écran réel, mode sombre (non conçu). Prochaine preuve : prototype sur un vrai téléphone.

## Œil séparé
Non déclenché (0-1 alerte).

## Directions et contre-versions
- **Principale, A « Le mois à deux »** : elle suit la charpente du genre (en-tête, synthèse, liste, barre d'onglets avec ajout central, comme Splitwise). L'objet central est une seule barre de budget, partagée par payeur, suivie du solde entre les deux. Palette : neutres froids et une couleur par personne. Elle refuse le donut et la carte en dégradé.
- B « Le fil » (non construite) : l'accueil devient un fil de dépenses commentées, avec réactions, à la Honeydue. Elle refuse les graphiques ; le reste du mois devient secondaire.
- C « Reste du jour » (non construite) : un seul grand chiffre par jour et une semaine en calendrier. Elle refuse la liste par catégories.
- Modale nommée (évitée) : carte de solde en dégradé violet/teal, donut des catégories, liste des transactions.
- Contre-versions : aucune, faute d'alerte.
- Typo : Manrope (grotesque ouverte, chiffres tabulaires, accents complets) retenue face à system-ui, comparée sur le titre « 112 500 FCFA ». C'est le choix modal assumé : il tient le mieux les montants serrés.

## Références (seule source de style)
- Splitwise, écrans relevés : https://busy.dev/apps-library/splitwise. Je lui prends la convention de l'accueil (ligne de solde, liste, ajout permanent, 4 onglets). Je m'interdis le vert menthe et le « you owe » anxiogène, remplacé par une phrase neutre et une action.
- Honeydue : https://www.honeydue.com/ (et sa fiche https://apps.apple.com/us/app/honeydue-couples-finance/id1157633945). Je lui prends le « nous » : plafonds par catégorie, partage entre partenaires. Je m'interdis le fond noir marketing et les emojis.
- Tricount, page couples : http://www.tricount.com/use-cases/couples. Je lui prends le partage convenu (50/50 affiché) et le remboursement compté comme un transfert. Je m'interdis son fond crème.

## Coût
12 appels d'outils, dans le budget STANDARD (≤ 1,5×).
