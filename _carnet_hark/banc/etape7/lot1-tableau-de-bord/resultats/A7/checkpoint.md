# Checkpoint — écran principal, tableau de bord d'exploitation Mbolo Express

## Livré (dans ce dossier)
- `tableau-de-bord.html` : fichier unique et autonome (CSS intégré, graphiques en SVG intégré, polices système, aucune ressource externe ni script).
- `capture-1440-premier-ecran.png` (1440×900) et `capture-1440-page-entiere.png` (1440×1433).
- `capture-390-premier-ecran.png` et `capture-390-page-entiere.png` (390 px de large, rendu en densité ×2, page de 3050 px CSS de haut).
- Pas de débordement horizontal aux deux largeurs (scrollWidth = largeur de la fenêtre). J'ai vérifié chaque capture à l'œil.

## Ce que j'ai décidé, et pourquoi
Pour qui : Clarisse Ndongo, responsable d'exploitation, jeudi 24/12/2026 à 10 h 40. L'écran sert au pilotage pendant la journée (tableau de bord opérationnel). Ce n'est pas un écran d'analyse.

L'écran suit trois niveaux, du plus urgent au simple contexte :
1. **À traiter maintenant**. Trois alertes classées par gravité. Chacune nomme le problème avec son heure de début et propose une action :
   - Critique : quai d'Akwa saturé depuis 10 h 10, 71 colis en attente. C'est la plus grosse file.
   - À suivre : moto en panne à Bonabéri depuis 9 h 55, avec 54 colis au dépôt.
   - Prévision : pluie de 14 h à 17 h. L'alerte rappelle les 247 colis en cours et les 125 au dépôt, pour pousser les départs avant 14 h.
2. **Aujourd'hui depuis 6 h**. Six cartes, chacune avec sa valeur et son point de comparaison :
   - Flux : 1 284 colis, répartis en 912 livrés, 247 en cours et 125 au dépôt, sur une barre empilée.
   - Retard : 4,5 % sur un graphique à puce, avec l'objectif de 5 % marqué. On voit d'un coup d'œil qu'on est sous l'objectif, avec peu de marge : hier, 5,6 %.
   - Échecs : 18, détaillés par cause.
   - Livreurs : les 38 représentés un par un (34, 3, 1). La moto en panne est cerclée.
   - Entrepôts : Akwa et Bonabéri côte à côte.
   - Encaissements : 3 486 500 FCFA encaissés. Les 612 000 FCFA à rapprocher sont mis en avant.
3. **Pour comprendre** :
   - Quartiers les plus lents, en barres triées, avec une ligne de référence pour la moyenne de la ville (42 min). Un lien est fait avec la pluie.
   - Semaine : livrés par jour, avec le jeudi hachuré et marqué « en cours ». Le taux de retard est dans un graphique séparé : deux échelles différentes ne vont pas sur un même graphique. La bande au-dessus de 5 % et le point de mercredi sont signalés.

Règles appliquées :
- Les exceptions passent avant les totaux, et chaque valeur a sa cible à côté.
- L'heure des données est affichée en haut à droite et en pied de page.
- Les quantités sont codées par la longueur ou la position : barres, puce, courbe. Il n'y a ni camembert, ni jauge, ni 3D.
- La couleur n'est jamais le seul indice : chaque statut a aussi une icône (▲ ● ✓) et un texte.
- Mise en page : grille sur 12 colonnes à 1440 px, une seule colonne à 390 px avec les alertes en premier. Sur mobile, les onglets et deux filtres sont masqués.

## Choix faits sans pouvoir demander
- **Aucun chiffre ajouté.** Les seuls nombres affichés sont ceux de `donnees.md`. Je n'ai calculé ni pourcentage ni durée : j'écris « depuis 10 h 10 » plutôt que « depuis 30 min ». Les proportions apparaissent seulement dans les longueurs des barres. Une exception d'échelle : le graphique à puce va de 0 à 8 %, et 8 % sert uniquement de borne d'axe.
- Les données ne nomment aucun responsable pour les alertes. Je n'en ai donc pas inventé : chaque alerte porte une action plutôt qu'un nom.
- Les boutons, les onglets et les filtres (Toute la ville / Akwa / Bonabéri) sont des maquettes sans comportement. Le brief demandait la conception de l'écran, pas l'application.
- Je n'ai mis aucune image : aucune photo n'était fournie et la génération d'images n'était pas permise. Le logo « MX » est typographique.
- Le pied de page indique « données d'exemple ».

## Limites
- Les captures ont été faites avec le Chromium de Playwright. Je n'ai pas testé d'autres navigateurs.
- Le contraste des couleurs principales a été choisi foncé sur clair, mais je ne l'ai pas mesuré avec un outil.

## Références utilisées
- Nielsen Norman Group, « Dashboards: Making Charts and Graphs Easier to Understand » : différence entre tableaux de bord opérationnels et analytiques ; perception préattentive (longueur et position plutôt que surface et angle) ; éviter camemberts, jauges et 3D ; la couleur seulement en indice secondaire. https://www.nngroup.com/articles/dashboards-preattentive/
- PoliteTech, « Dashboard Design for Operations Teams: What to Show, What to Alert On and What to Hide » : exceptions avant totaux, cibles à côté des valeurs, fraîcheur des données, une action par alerte, 5 à 9 éléments principaux, statut jamais porté par la couleur seule. https://politetechsoftware.com/insights/operations-dashboard-design-show-alert-hide
- Références citées par la source précédente, sur lesquelles je m'appuie pour l'accessibilité. Je ne les ai pas ouvertes moi-même :
  - WCAG 2.2, critère 1.4.1 : https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html
  - WCAG 2.2, critère 1.4.11 : https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html
- Repérées dans les résultats de recherche (extraits seulement, je ne les ai pas ouvertes) :
  - https://www.interfacelab.design/en/knowledge/dashboard-kpi-alert-triage
  - https://perceptualedge.com/articles/Whitepapers/Dashboard_Design.pdf

## Fichiers de travail hors livrable
- `/workspace/work/e7/l1/a/dg-run/shot.py` : script Playwright qui produit les captures.
