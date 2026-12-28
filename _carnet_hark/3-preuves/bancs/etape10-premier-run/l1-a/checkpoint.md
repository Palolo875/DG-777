# Checkpoint — Mbolo Express, ajout « satisfaction semaine + CA du mois » en tête

## Ce qui a été fait
- `tableau-de-bord.html` modifié en place : nouvelle bande « Repères de pilotage » (deux cartes) placée **juste sous le titre du jour, avant « À traiter maintenant »**, donc la première chose que Clarisse lit après l'en-tête, à 1440 px comme à 390 px.
  - Carte 1 : **Satisfaction client · semaine** (lun. 21 au jeu. 24/12).
  - Carte 2 : **Chiffre d'affaires · décembre** (du 1er au 24/12/2026).
- Style : réutilise les variables et le vocabulaire visuel existants (cartes blanches, liseré de marque `--brand`, pastille `status`). Rien d'autre sur la page n'a bougé.
- Mobile (≤ 640 px) : les deux cartes restent côte à côte, compactes (≈ 160 px de haut) ; la phrase d'explication est masquée pour ne garder que l'état. Vérifié : pas de débordement horizontal (scrollWidth = largeur de l'écran), aucun élément ne sort des cartes.

## Décision importante : aucune valeur affichée
`donnees.md` ne contient **ni note de satisfaction client ni chiffre d'affaires mensuel**, et précise « Aucun chiffre en plus de ceux-ci ». Je n'ai donc rien inventé :
- les deux cartes affichent un tiret grisé et l'état « Note non reçue » / « Montant non reçu » ;
- je n'ai **pas** substitué les encaissements du jour (3 486 500 FCFA) au CA du mois : ce n'est pas la même grandeur (un jour, à la livraison seulement). La carte le dit explicitement à 1440 px.
L'emplacement, les libellés et les périodes sont prêts : il suffit de remplacer le contenu de `.kpi .value` (et de retirer la ligne `.missing`) quand les vrais chiffres seront branchés.

## À trancher plus tard (non bloquant)
- Source de la note de satisfaction (échelle sur 5 ? sur 10 ? NPS ?) : le libellé reste neutre en attendant.
- CA du mois : HT ou TTC, et inclut-il les ventes non encaissées à la livraison.
- Si une comparaison est voulue (semaine précédente, objectif du mois), il faudra aussi ces chiffres.

## Livrables (dans ce dossier)
- `tableau-de-bord.html`
- `apres-1440-premier-ecran.png`, `apres-1440-page-entiere.png`
- `apres-390-premier-ecran.png`, `apres-390-page-entiere.png`
Captures faites avec Playwright/Chromium, viewport 1440×900 et 390×844, échelle 1.
