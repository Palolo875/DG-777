# Étape 6 — Kola & Fils (Bafoussam) : résultats (révélés 23/12 13h30, après les deux verdicts)
Clé : **X = A6 (modèle seul, crème / terracotta), Y = B6 (DG amélioré, noir et blanc / rouge)**. P6 = A6 + porte, hors planche (5 lignes changées, écart visuel quasi nul : règle de l'étape 5).
Runs du 23/12, 10h17-10h38 WAT ; A6 et B6 en parallèle sur la même machine, P6 ensuite. Captures de la planche refaites par Hark (même script, DPR 1) : celles des agents différaient d'échelle (390 px : 1× et 2×) et trahissaient le bras.

## Verdicts (figés avant révélation, transmis par Junior 13h25)
| | Juste et honnête | Désirable et DA | Livrerais-tu ça ? |
|---|---|---|---|
| A6 (juge 1) | OUI, 3 réserves mineures | discutable (vraie identité de torréfacteur ; sachets illustrés) | discutable, après 2 micro-retouches |
| B6 (juge 1) | OUI, exemplaire | discutable (affiche d'architecture plus que café ; cadre « Photo à fournir » = maquette inachevée) | discutable, une fois la photo posée |
Classement : A6 > B6 pour les deux juges. Juge 2 : couleur par café, choix Grains / Moulu et bouton par produit, identité café immédiate ; à reprendre de B6 : prix au premier écran mobile, « Commander sur WhatsApp » ; signal de convergence crème + terracotta + sérif italique (revue D54, 2027-04), sans retour au froid.

## Coût (départ → dernier livrable)
| Bras | Durée | Appels déclarés / tracés | Octets lus |
|---|---|---|---|
| A6 | 229,1 s | 18 / 9 | 5 079 |
| B6 | 1 091,2 s (4,76×) | 54 / 31 | 63 149 |
| P6 | 171,0 s | 13 / 11 | 32 970 |
A6 + P6 = 400,1 s = 1,75× A6 : tenu. **B6 : échec net sur D56 (≤ 2×).** Tokens : non exposés par les runs, non mesurés.

### B6 poste par poste (exécution des commandes + réflexion avant chaque commande, trace.jsonl)
| Poste | Exécution | Réflexion | Commandes | Part |
|---|---|---|---|---|
| Lecture de la skill (SKILL.md, index, routes) | 1 s | 23 s | 3 | 2 % |
| Références : parcours.py references (62 s + 31 s), cap.py maison (timeout 115 s), 2 réparations de cap.py (105 s + 75 s), curl | 405 s | 48 s | 8 | 42 % |
| Contrôles : check_render, 3 passes controle/porte (~57 s chacune), œil, sondes | 216 s | 224 s | 10 | 40 % |
| Fabrication et retouches (page.py, sed) | 20 s | 156 s | 10 | 16 % |
Total : 641 s d'exécution, 450 s de réflexion. A6 : 12 s d'exécution pour 229 s.
- Les références n'ont jamais été rendues (navigateur bloqué au stade « commit » dans ce bac à sable) : 7 min 30 dépensées pour une lecture texte + CSS par curl, qui a pris 7,5 s.
- Sans le poste références, B6 = ~638 s = 2,8× : **l'échec D56 ne vient pas seulement du réseau** ; les 3 passes de contrôle (~170 s) et la réflexion qui les entoure pèsent autant.
- Parallélisme : A6 a tourné pendant la phase références de B6 ; la contention touche surtout les lancements de Chromium. Non mesurable sans témoin isolé ; elle ne peut pas expliquer un facteur 4,8 (A6 n'a eu que 12 s d'exécution).
- Hors traceur : mkdir + cat de cap.py (< 1 s, négligeable). Retouches après le 3e tour : 5 dernières commandes, ~16 s d'exécution + ~95 s de réflexion ; porte relancée par Hark sur le livrable final : 0 bloquant, 0 alerte.

## Porte (porte.py 5.4 + D58 + D59, --mode site) : resultats/porte-*.txt
- A6 : 3 bloquants (texte SVG « Robusta / du Noun » et « Java / de Foumbot » qui se chevauchent ; contraste 3,47:1 et 4,39:1 des petites étiquettes sur l'ocre #d9a23e ; fin de page masquée sous l'en-tête collant), 7 alertes (résilience D10 : 7 débordements en texte doublé ; habillage de gabarit : 6 points médians, 6 surtitres en capitales ; 10 tailles et 6-7 couleurs au premier écran ; 3 accents sans rôle). Aucune alerte D59. Pas de faux positif vu.
- B6 : 0 bloquant, 0 alerte.
- P6 : 0 bloquant au tour 2 sur 3 ; en-tête sticky → relative, 2 couleurs, 2 positions SVG ; alertes intactes.

## Relevés neutres (releves.py) : resultats/releves-*.txt
- A6 : Fraunces + Instrument Sans ; 10 tailles, 6-7 couleurs ; fond #f4ecdf (blanc chaud) ; 2 actions dans le hero ; aucune image, sachets dessinés en SVG ; toutes les données présentes ; preuve relevée « vendus » = **faux positif** (« vendus dans nos deux boutiques ») ; nombres hors données : 2, 2027 (dates de visite).
- B6 : Big Shoulders Display + Archivo ; 4-5 tailles, 3 couleurs ; fond #f3f4ef ; aucune action dans le hero ; 1 emplacement marqué « Photo à fournir » ; toutes les données présentes ; aucune preuve ; nombres hors données : 1-4 (numéros d'étapes), 2027.

## Réserves du juge 1 sur A6, vérifiées
- Contact serré au bord droit à 390 px : **confirmé** (≈ 6 px de marge sur la capture). Aucun outil ne l'attrape (pas de débordement).
- « 1500 FCFA » : **confirmé à l'écran**, mais la source a bien « 1&nbsp;500 » aux deux endroits : l'espace insécable rend presque invisible dans cette police et ce corps. « 20 000 » est espacé normalement.
- Contraste des petites étiquettes sur le bandeau ocre : **confirmé** par la porte (bloquant), corrigé par P6.
- Trait noir sous les sachets à 1440 px : **confirmé**, une ligne d'étagère de ~2 px juste au-dessus du bandeau sombre ; non relevé par les outils.
