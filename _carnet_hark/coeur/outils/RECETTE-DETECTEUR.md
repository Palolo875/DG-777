# Recette du détecteur v0 (D62 étape 4, 2026-12-24 00h55 WAT, Hark)
Critère du plan D62 : chaque contrôle a 1 fixture qui alerte et 1 qui passe ; il signale au moins un défaut réel des planches sans alerter sur la majorité des pages propres ; sinon il est retiré.

Fixtures (coeur/outils/fixtures/det-*.html) : les 5 contrôles alertent sur leur fixture et se taisent sur la fixture propre (10/10).

Planches (22 pages HTML de banc/, pièges de l'étape 5 exclus) :
| Contrôle | Pages qui alertent | Défaut réel prouvé ? | Décision |
|---|---|---|---|
| 3 Marge latérale < 16 px (390 px) | A6, P6 (« Contact » à 6 px, défaut confirmé à l'étape 6) ; A5 (« En cours : » à 15 px) | oui (A6) | **par défaut** |
| 1 Faux gras / italique | aucune (après correction de 2 faux positifs : police variable Figtree, face unique 800 de B6) | non (aucune occurrence) | essai (--essai) |
| 2 Image sous-définie | aucune (planches sans image matricielle) | non | essai |
| 4 Filets partout | N, Z, nouveau B, A6, P6, B6 | non : signale aussi A6, gagnante | essai |
| 5 Valeurs de kit (≥ 3) | M, témoin A frais, P, Q, bras porte (même page) : vert, ambre, ardoise Tailwind | à juger par Junior (fait exact, pas un défaut jugé) | essai |

Corrections faites pendant la recette : marge mesurée sur le texte seul (la boîte d'un onglet peut toucher le bord), barre d'onglets fixée en bas exclue ; faux gras jugé par les chasses au canvas, sauf face déclarée ≥ 600.
Pas fait dans cette étape (plan, complément 2) : contrôle « foyer unique » sur vignette floutée, espace de « 1 500 » perdu au rendu, trait parasite (œil), métadonnées d'un site livré.

## Clôture (2026-12-24 02h20 WAT, demandée par Junior)
**6 Métadonnées (--mode site, actif)** : fixtures det-meta-manque (4 manques) / det-meta-complet (rien) ; jamais en --mode app. Sur les 3 vitrines (A6, B6, P6) : og:image et favicon absents partout (title et description présents). Fait exact d'un site livré, pas un jugement → actif en --mode site.

**Espace de « 1 500 » perdu au rendu : écarté (regard, pas machine).** Mesure à l'encre (capture ×2, colonnes) sur A6, B6, M, N : le séparateur d'A6 « 1 500 » fait 4 px d'encre (0,28 em) à 14 px, exactement comme « 20 000 » de la même ligne (4 px, 0,29 em) et comme M (0,22-0,29 em) ; la porte le voit déjà à 0,21 em (seuil 0,12). L'impression de « 1500 » sur la capture vient du « 1 » d'Instrument Sans, un simple fût aussi large que l'espace. Aucune mesure ne sépare ce cas de « 20 000 » sans règle taillée pour lui : pas de contrôle, pas de fixture. Geste possible, à juger par Junior : chiffres tabulaires ou espace fine plus large sur les montants courts.

**Foyer unique sur vignette floutée : écarté.** Premier écran réduit à 48 px de large, flou gaussien, régions ≥ seuil × contraste max, dominance = 1re région / 2e. Seuils 0,35, 0,5, 0,65 : à 390 px B6 paraît toujours plus « unique » qu'A6 (dominance 2,5-2,6 contre 1,2-1,8), à 1440 px c'est l'inverse (A6 43-242 contre B6 1,5-19). Le contrôle ne sépare pas A6 (gagnante) de B6, et 18 pages sur 22 donnent une seule région (en-tête sombre) : il ne mesure pas le foyer. Retiré, rien ajouté au code.

## Contrôles 7 « barre ≠ sa valeur » et 8 « nombre ou unité coupés » (2026-12-25 00h50 WAT, Junior : « Vas y », après le lot 1 du banc 7) — EN ESSAI (--essai)
Origine : les juges ont classé B7 dernier pour des barres aplaties (flex-shrink) et « 18 h » coupé, que la porte (0 bloquant) et le détecteur ne voyaient pas.
- 7 barre : longueur déclarée en % (style en ligne, ou variable CSS lue par une règle height/width : var(--x) qui vise l'élément, pseudo-éléments exclus) contre longueur rendue (parent, ou bloc contenant si absolu) ; série d'au moins 3 éléments de même classe ; alerte si l'écart dépasse 3 px et 10 %.
- 8 coupe : un nombre suivi de son unité (%, h, min, km, kg, FCFA, XAF, €, $, « / unité ») réparti sur deux lignes (getClientRects).
Fixtures (fixtures/det-barre-faux|propre, det-coupe-faux|propre) : 4/4.
Lot 1 : A7 rien ; F7 barre (vol 87,4 / 93,7 / 100 % → 118 px tous) ; B7 barre (97,55 % → 108 px pour 126) + coupe (« 18 h », « 10 h », « 5 % ») ; P7 rien. Accord avec le verdict des juges sur les deux défauts.
28 pages des bancs : barre n'alerte nulle part ailleurs (0 faux positif). Coupe alerte sur remesure-B étape 2 (« 13 750 FCFA » à 1440 px) et sur deux pages de recette faites main de l'étape 6 (« 6 500 FCFA »…) : retours à la ligne réels, non jugés comme défauts à l'époque.
Faux positif corrigé pendant la recette : variable héritée par un enfant (F7 .line --p, barre réelle = .line i) ; on lit désormais la règle qui pose la longueur.
Limites : barres SVG et barres sans % déclaré non contrôlées (A7, SVG, n'est pas vérifié par ce contrôle) ; seuil 10 % laisse passer un aplatissement plus faible.
Décision à prendre par Junior : rester en essai, ou passer par défaut (alerte) ; jamais bloquant sans nouveau banc.

## Contrôles 9 « ordre des barres » et 10 « total ≠ somme » (2026-12-26 02h05 WAT, Junior : « Vas y ») — EN ESSAI (--essai)
Origine : anti-exemples des 4 tableaux de bord de Junior (25/12) : « barre à 0 % plus haute qu'à 6 % », « total différent de la somme sans explication ». Les deux autres (unité d'axe contraire, hausse contredite) restent au regard.
- 9 ordre : série de ≥ 3 barres (même classe, sans texte, fond plein ; ou rect SVG d'un même parent) ; valeur = 1er nombre de l'ancêtre propre (≤ 4 niveaux, une seule barre de la série) ; alerte si une valeur plus petite a une barre plus longue de > 2 px. Couvre aussi les barres SVG et sans % déclaré, hors de portée du 7.
- 10 total : ligne (tr, li, div, p) qui commence par « Total » ou « Sous-total », sans « dont / hors / arrondi / estim / moyenne / * » ; total = dernier nombre ; somme des lignes sœurs de même balise qui la précèdent (≥ 2) ; alerte si l'écart > max(1, 0,5 %).
Fixtures : det-ordre-faux / det-ordre-propre, det-total-faux / det-total-propre : 4/4 ; fixtures 7 et 8 inchangées (4/4).
Corpus : 40 pages de banc/ (planches exclues). 9 et 10 : 0 alerte (0 faux positif, 0 défaut réel trouvé ; 10 exercé sur des listes à ligne Total, ex. étape 3 Z). → restent en essai, faute de défaut réel dans le corpus.
Lot 2 (pages jamais vues par 7-8) : A7, B7, F7, P7 : ni barre ni coupe. Page B7d : résultat scellé hors dépôt jusqu'aux verdicts de la planche lot 2d.
Bilan 7 : 2 défauts réels (F7, B7 lot 1, confirmés par les juges), 0 faux positif sur 40 pages. Bilan 8 : B7 lot 1 (confirmé), plus 3 pages à retours réels non jugés défauts à l'époque (remesure-B étape 2, recette étape 6 ×2). Proposition de Hark : 7 et 8 par défaut (alerte, jamais bloquant). Junior tranche.

**Décision D65 (26/12 02h15) :** 7 et 8 par défaut ; 9 et 10 en essai.
