# Checkpoint — Écran d'accueil « À deux » (suivi de dépenses, jeune couple)

## Livrables
- ecran-accueil.html : autonome (CSS inline, icônes SVG inline + emoji, polices système, aucune ressource externe).
- accueil-390-premier-ecran.png : viewport 390×844, échelle 2.
- accueil-390-page-entiere.png : page entière à 390 px (barre de navigation fixe repassée en position absolue pour la capture seulement, afin qu'elle ne recouvre pas le milieu de la page).

## Choix
- La question principale du couple : « combien peut-on encore dépenser ce mois-ci ? ». Le reste à dépenser commun (137 500 FCFA) est donc le chiffre héros, avec une barre de consommation du budget (312 500 / 450 000, soit 69 %) et un rythme par jour (≈ 13 750 FCFA/jour sur les 10 jours qui restent, 22/12 inclus).
- Le « nous » est visible partout : double avatar, revenus répartis Aïcha/Serge (couleurs propres à chacun), étiquette de payeur (Aïcha, Serge, Commun) sur chaque dépense, objectif d'épargne commun.
- Ordre de lecture : budget → revenus → épargne → postes → dernières dépenses. Le bouton central « Ajouter » de la barre du bas sert à l'action la plus fréquente.
- Palette vert profond et ocre sur fond crème, nombres en chiffres tabulaires avec espace des milliers (format fr), FCFA sans décimales.

## Données
Toutes viennent de donnees.md (Douala, FCFA, Aïcha et Serge, montants, dates). Valeurs calculées à partir de ces données, sans en ajouter : reste 137 500 ; 69 % ; 13 750/jour (137 500 ÷ 10) ; après dépenses 307 500 (620 000 − 312 500) ; épargne 41 %, reste 590 000, ≈ 98 300/mois sur janvier à juin 2027 (6 mois) ; parts par poste sur 312 500. Le poste « Électricité » sur la facture ENEO et « Transport » sur le taxi sont des catégories que j'ai déduites du libellé.

## Vérifié
- La somme des postes fait bien 312 500 = dépensé.
- Pas de débordement horizontal à 390 px (scrollWidth = 390).
- Les deux captures ont été relues à l'œil. Un retour à la ligne disgracieux dans le bandeau de rythme a été corrigé, puis les captures ont été refaites.

## Non vérifié
- Le rendu n'a été vu que dans Chromium (Playwright), pas sur Safari iOS ni sur un vrai appareil. L'aspect des emoji varie selon l'OS.
- Pas d'audit d'accessibilité outillé (contrastes estimés, pas mesurés). Pas de mode sombre.
- Les liens et boutons sont factices (href="#"), il n'y a pas d'interactions.

## Références
Aucune référence externe consultée.
