# Checkpoint : écran d'accueil « À deux » (suivi de dépenses pour jeune couple)

## Livré (dans ce dossier)
- `ecran-accueil.html` : page autonome, sans ressource externe (CSS en ligne, icônes SVG en ligne, polices système). En français, montants en FCFA avec espace fine insécable.
- `capture-390-premier-ecran.png` : 390 × 844 px (@2x), ce qu'on voit à l'ouverture.
- `capture-390-page-entiere.png` : 390 px de large, page entière (1 676 px de haut), barre d'onglets en bas.
- Captures faites avec Playwright + Chromium headless (`../capture.py`). Pas de défilement horizontal (scrollWidth = 390).

## Décisions (prises sans demander)
1. **Une seule question en tête : « où en est-on ce mois-ci ? »** Le chiffre le plus gros (46 px) est le reste à dépenser, **137 500 FCFA**, avec dessous ce qui lui donne du sens : sur 450 000, 10 jours restants, ≈ 13 750 FCFA/jour.
2. **Rythme plutôt que seuil** : la jauge montre 69 % dépensé et un repère « aujourd'hui » à 71 % du mois écoulé ; d'où la pastille « On tient le rythme ».
3. **Le mois est le titre** (« Décembre » + chevron) au lieu d'un menu déroulant caché ; les avatars A et S rappellent que l'appli est à deux.
4. **Une barre empilée plutôt qu'un camembert** : mise à l'échelle des 450 000 du budget (la partie claire, c'est ce qui reste), puis six lignes de postes avec le montant et la part des dépenses.
5. **Qui a payé** : chaque dépense récente a une étiquette colorée (Aïcha orange, Serge vert d'eau, Commun violet), avec les mêmes couleurs que les avatars et la barre des revenus.
6. **Objectif d'épargne en carte** (le seul élément encadré) : 41 %, il manque 590 000 FCFA, soit ≈ 98 300 FCFA/mois de janvier à juin 2027.
7. **Revenus à deux** en bas : 340 000 / 280 000 (55 % / 45 %) et 170 000 FCFA restés hors du budget commun.
8. **Ajout de dépense** = bouton central libellé « Dépense » dans la barre d'onglets, qui ne masque aucun contenu. Onglets : Accueil, Budget, Dépense, Épargne, Couple.
9. Accessibilité : `lang="fr"`, cibles ≥ 44 px, `aria-label` sur toutes les jauges et barres, chiffres tabulaires, gris secondaire #6B625B sur #FBF7F2 (contraste ≈ 5,6:1).

## Calculs (tous issus de donnees.md, rien d'inventé)
- Reste : 450 000 − 312 500 = 137 500. La somme des postes (150 000 + 78 000 + 32 500 + 24 000 + 18 000 + 10 000) fait bien 312 500.
- Jours restants du 22 au 31 décembre inclus : 10, donc 137 500 / 10 = 13 750 par jour.
- Mois écoulé : 22/31 = 71 % ; dépensé 312 500/450 000 = 69,4 %.
- Parts des postes dans le dépensé, arrondies : 48 / 25 / 10 / 8 / 6 / 3 %.
- Épargne : 410 000/1 000 000 = 41 % ; reste 590 000 sur 6 mois (janv. à juin), soit 98 333, arrondi à ≈ 98 300.
- Hors budget : 620 000 − 450 000 = 170 000. Jours de la semaine : le 22/12/2026 est un mardi.

## Limites et hypothèses
- Aucun plafond par poste dans les données, donc pas d'alertes par catégorie.
- On ne sait pas qui a payé le loyer ni les autres postes : je n'affiche donc pas de solde « qui doit quoi à qui ».
- L'épargne mensuelle suppose des versements de janvier à juin. Un éventuel versement en décembre n'est pas compté.
- Maquette statique : les liens et boutons ne mènent nulle part.

## Références utilisées
- https://brainy.ink/paper/expense-tracker-app-design : un seul chiffre en tête avec son contexte, barre empilée au lieu du camembert, le mois comme titre, 4 transactions, aucun bouton flottant sur le contenu.
- https://jointwise.io/help/home : l'accueil d'un couple répond d'abord à « are we OK this month? », puis au reste à dépenser par jour, à l'épargne et aux dernières opérations.
- https://www.saileshpujara.com/work/duo : tableau de bord pour couple qui distingue moi / partenaire / ensemble, avec un aperçu des objectifs (vu en extrait de recherche).
- https://medium.com/@chuyinwong39/ui-ux-case-study-honeydue-app-redesign-22fecdd518eb : simplicité, pensé pour deux, bouton « nouvelle dépense » à rendre bien visible (vu en extrait de recherche).
