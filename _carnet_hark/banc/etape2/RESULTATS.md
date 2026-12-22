# Banc étape 2 — 1 brief, 2 bras, aveugle (2026-12-22, 03h35-03h41 WAT)
Feu vert de Junior (03h33), mode économe. Brief Run 26 (« écran d'accueil d'une application mobile de suivi de dépenses pour un jeune couple »), STANDARD, + données d'exemple identiques (donnees.md : Douala, FCFA, Aïcha et Serge). Bras : modèle seul / DG amélioré (1806e58). V1.8 non lancé. Clé A/B scellée hors dépôt jusqu'au verdict de Junior.
Harnais : sous-agents Hark, même modèle. Trace = traceur t.sh (appels shell horodatés), même instrument des deux côtés ; pas une trace de tours Claude Code : compteur.py ne la lit pas.

## Métriques (après run, orchestrateur)
| | A | B |
|---|---|---|
| Appels d'outils déclarés | 7 | 32 |
| Appels shell tracés | 4 | 25 |
| Durée tracée | 1,2 min | 5,7 min |
| porte.py 5.4 (390, --reset) | 1 bloquant (contraste 4,34:1 et 4,32:1 < 4,5:1), 6 alertes | 0 bloquant, 1 alerte (bouton flottant masque « 25 % » et « 32 500 ») |
| Résilience D10 | 2 débordements (400 et 503 > 390) | 0 |
| Tailles / couleurs de texte (1er écran) | 11 / 5 | sous plafond |
| Accents sans rôle | 5 | 0 (rôles personne, donnee) |
| refs.py (YNAB aide + Wave) | police_defaut, habillage_gabarit | aucun marqueur |
| Références lues | 0 | 3 |
| Contre-version livrée | non | 1 |
| NON SIMULÉ (états) | vide, chargement, erreur, hors ligne | idem |

## Coût (D5, provisoire)
Ratio B/A ≈ 4,6× en appels, ≈ 4,8× en durée : très au-dessus du plafond STANDARD 1,5×. Un seul brief, traceur maison : tendance, pas mesure.

## Faux positifs et frictions relevés
- habillage_gabarit sur A : « Douala · Décembre 2026 · au 22/12 » = A · B · C légitime (lieu, mois, date) → FAUX POSITIF probable de porte.py/refs.py.
- refs.py : accent_terre relevé sur wave.com (référence) : non vérifié.
- Un des bras : read_route.py appelé 5 fois sur FICHE#section → code 1, puis lecture directe des fiches (friction d'index : l'outil ne lit pas les fiches) ; oeil.py a échoué (regard.py) → œil séparé fait par l'agent lui-même, non indépendant ; (détail par bras après le verdict).
Dossiers par bras (livrables, checkpoints, traces) poussés après le verdict : ils révèlent le bras.
- aveugle/A.html, aveugle/B.html : pages autonomes (aucune ressource externe). Seule retouche : attributs data-accent-role retirés de la copie anonyme (aucun effet visuel, aucun sélecteur CSS ne les vise).

## Verdict de Junior (2026-12-22 04h00, aveugle strict) et levée de l'aveugle
B > A, avec un défaut net sur B. B gagne sur le métier (frise du mois et rythme 71 % / 69 %, calculs exacts), l'honnêteté (calculs marqués, « Données d'exemple » affiché, 98 333 exact) et la tenue (pas d'emojis, pastilles A / S / A+S cohérentes). Défaut de B : le bouton flottant masque « 78 000 » (Courses) au premier écran ; A l'intègre à la barre d'onglets. A : lisible et chaleureux mais « gabarit fintech générique » (crème, carte vert foncé, ambre, emojis), sans rythme du mois, « 307 500 » sans FCFA.
**Clé : A = modèle seul (témoin) ; B = DG amélioré (1806e58).**
Lecture : la qualité va dans le sens attendu ; le coût (≈ 4,6× en appels, ≈ 4,8× en durée) ne tient pas le plafond STANDARD 1,5× (D5) → question ouverte pour Junior. Le défaut gagnant de A (bouton intégré) était relevé par porte.py chez B (alerte « texte caché sous un bouton flottant ») mais traité seulement en contre-version : une alerte de masquage au premier écran devrait peut-être bloquer.
Frictions du bras B : read_route.py appelé 5 fois sur FICHE#section → code 1 avant lecture directe des fiches ; oeil.py a échoué (regard.py) → œil séparé fait par l'agent, non indépendant.
Faux positif habillage_gabarit (A) confirmé par Junior → refs.py corrigé (option 1 : A · B · C ignoré si un segment porte un chiffre, une date ou un mois), fixtures refs-meta (0) et refs-slogan (1) ; A.html ne déclenche plus. porte.py relaie encore l'alerte de parcours.py finition (V1.8, non modifié).
