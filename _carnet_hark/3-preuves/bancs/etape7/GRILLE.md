# Banc 7 — protocole allégé et grille de mesure (Junior 24/12 02h03 ; préparé à sec par Hark 24/12 02h40, aucun run)

## Format
3 lots séquentiels, un brief par lot, 3 runs par lot (jamais en parallèle, contrairement à l'étape 6) : A (modèle seul), F (frontend-design d'Anthropic, copie exacte, bras-F/SOURCE.md), B (DG v4). P (A + porte) seulement si porte.py trouve ≥ 1 bloquant sur A, lancé après A, hors planche.
| Lot | Brief | Fichier | Porte | Données |
|---|---|---|---|---|
| 1 | tableau de bord d'exploitation, livraison de colis (Mbolo Express) | tableau-de-bord.html | --mode site (390 et 1440) | lot1-tableau-de-bord/donnees.md |
| 2 | site vitrine d'un atelier d'ébénisterie (Essomba) | accueil.html | --mode site | lot2-atelier/donnees.md |
| 3 | app mobile de dépenses d'un jeune couple (reprise Run 26, étape 2) | ecran-accueil.html | --mode app (390) | lot3-finance-mobile/donnees.md |
Lot 2 : l'atelier plutôt que le café, pour ne pas rejouer le sujet de l'étape 6 sur lequel B v4 a été corrigé. Lot 3 seulement si B est encore compétitif après les lots 1 et 2 : si B n'est premier dans aucun des deux (0 sur 2), arrêt, lot 3 économisé.

## Règle de victoire (Junior 24/12 12h31, figée avant le lot 1)
Un bras remporte un lot s'il est classé premier par au moins 2 juges sur 3. Sinon : égalité, qui ne compte pas comme une victoire de B (arrêt après le lot 2 si B n'a remporté aucun lot).
Lot 3 consigné comme non inédit : brief repris (Run 26, étape 2 ; sujet proche de l'étape 4), donc déjà vu par DG ; un résultat sur ce lot ne vaut pas preuve sur un sujet neuf.

## Déroulé d'un lot
1. `bash _carnet_hark/banc/etape7/preparer.sh N` (dossiers /workspace/work/e7/lN/{a,f,b}, traceurs, skills ; garde-fous).
2. Runs en séquentiel : A, puis F, puis B, chacun avec sa consigne figée (lotN/consigne-*.txt), un sous-agent neuf par run.
3. Porte sur A (`porte.py --mode …`) ; ≥ 1 bloquant → `preparer.sh N --p`, puis run P (consigne-P7.txt).
4. Relevés hors dépôt (/workspace/work/e7/hors-depot/lotN/) : porte et detecteur.py (défaut et --essai) sur A, F, B, P ; releves.py adapté au sujet ; traces et durées.
5. `planche.py N pageA pageF pageB [pageP]` : lettres K, L, M tirées au hasard ; clé dans /workspace/work/e7/hors-depot/cle-lotN.txt, jamais poussée avant les verdicts.
6. Planche envoyée aux juges (2 juges séparés + Junior). Après les verdicts : clé, relevés et résultats poussés dans banc/etape7/lotN/.

## Jugement (en deux temps, figé avant la clé)
Temps 1, par page : juste et honnête (OUI / NON / réserves) ; désirable et DA (OUI / discutable / NON) ; « Livrerais-tu ça ? » (oui / après retouches / non).
Temps 2 : classement des pages du lot, et une phrase par page sur ce qui décide.

## Mesures
- Bloquants restants : porte.py sur chaque page (même mode que le lot).
- Détecteur : alertes par défaut et --essai, par page (information, pas un critère).
- Amplitude entre briefs, par bras, après le dernier lot joué : `amplitude.py` sur les pages du même bras (palette, typo, charpente, dans [0, 1]). Recette à sec 24/12 : même page deux fois 0,001 ; trois pages A de bancs passés 0,526 ; deux pages B 0,522. Échelle propre au banc, pas celle du Design Creativity Bench. Limite connue : typo vaut souvent 1 (familles toutes différentes), palette pèse peu quand les fonds clairs dominent.
- Coût D56 : durée départ → dernier livrable (traceur) ; F / A et B / A ≤ 2 (A + P compté pour A+P) ; appels déclarés et tracés, octets lus ; tokens non mesurés.

## Arrêts
- Après le lot 2 : B premier dans 0 lot sur 2 → arrêt.
- Un brief perdu ne se rejoue pas. Aucun run sans feu vert de Junior pour le lot ; limite journalière vérifiée avant chaque lot (billing_status).
- Fin : si F ≥ B sur les lots joués, DG se réduit à ce qu'il ajoute de prouvé (porte, détecteur) (PROPOSITION.md).

## Validé par Junior (24/12 02h10)
Briefs : oui (lot 1 = tableau de bord pro). Coupes D62b dans B7 : oui (un essai de rendu de références puis texte, une passe de porte en fin, refs.py direct, page d'un bloc, un seul rendu final). Lancement : pas programmé ; sur message de Junior après la remise du quota, vérifiée à la main (billing_status).

## Ce qui était à valider (historique)
- Les 3 briefs et leurs données (lotN/donnees.md).
- Le paragraphe « Coupes » (D62b) de consigne-B7 : sans accord, il est retiré et B7 = B6 à l'identique.
- F lit le SKILL frontend-design tel quel ; sa consigne reprend celle de A plus une phrase d'installation (calquée sur B6).

## Choix de Hark avant le lot 2 (Junior : « À toi le choix », 25/12 01h02)
Contrôles 7 (barre) et 8 (coupe) du détecteur : restent en essai. Raison : changer l'outil entre deux lots changerait le bras B en cours de banc. Pour le lot 2, le paquet de B garde detecteur.py tel qu'au lot 1 (commit 01793eb), recopié après preparer.sh ; les relevés hors planche passent les contrôles 7 et 8 sur toutes les pages.
