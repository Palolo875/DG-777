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
