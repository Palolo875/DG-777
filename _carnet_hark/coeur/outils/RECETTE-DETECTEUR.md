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
