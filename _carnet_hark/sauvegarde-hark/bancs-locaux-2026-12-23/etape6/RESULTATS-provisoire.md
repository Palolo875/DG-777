# Étape 6 — résultats provisoires (HORS DÉPÔT jusqu'aux verdicts aveugles)
Runs 23/12 10h17-10h38 WAT, A6 et B6 en parallèle (même bac à sable : contention partagée, biais commun), P6 ensuite.
## Coût (départ → dernier livrable ; tracés ; octets lus via traceur)
- A6 : 229,1 s ; 18 appels déclarés, 9 tracés ; 5 079 o.
- B6 : 1 091,2 s (4,76× A6) ; 54 appels déclarés, 31 tracés ; 63 149 o ; journal skill 26 lignes. Aveu de l'agent : mkdir/cat de cap.py hors traceur ; retouches après le 3e tour non recontrôlées. → ÉCHEC SUR LE COÛT (D56), quel que soit le verdict.
- P6 : 171,0 s ; 13 appels déclarés, 11 tracés ; 32 970 o. A6 + P6 = 400,1 s = 1,75× A6 ; P6 ≤ A6 : coût tenu.
## Porte (porte.py 5.4 + D58/D59, --mode site, relancée par Hark)
- A6 : 3 bloquants (chevauchement SVG « Robusta / du Noun », contraste 3,47:1 et 4,39:1 sur #d9a23e, fin de page sous l'en-tête collant), 7 alertes.
- B6 : 0 bloquant, 0 alerte (contre l'aveu de retouches non recontrôlées : vérifié par Hark sur le livrable final).
- P6 : 0 bloquant au tour 2 ; 5 changements (en-tête sticky → relative, 2 couleurs, 2 positions SVG) ; alertes intactes. Écart visuel avec A6 quasi nul → P6 hors planche (règle étape 5).
## Relevés neutres (releves.py)
- A6 : Fraunces + Instrument Sans ; 10 tailles et 6-7 couleurs au premier écran ; fond #f4ecdf (quasi blanc chaud) ; hero non centré, 2 actions ; aucune image, aucun emplacement marqué (sachets dessinés en SVG) ; preuve relevée « vendus » = faux positif (« vendus dans nos deux boutiques ») ; nombres hors données 2, 2027.
- B6 : Big Shoulders Display + Archivo ; 4-5 tailles, 3 couleurs ; fond #f3f4ef ; hero sans action au premier écran ; aucune image, 1 emplacement marqué ; aucune preuve ; nombres hors données 1-4, 2027.
- Les deux : toutes les données présentes, aucun emoji.
## Planche
Recapturée par Hark, même script, DPR 1 (les captures des agents différaient en échelle) : planche/X-*, planche/Y-*. Clé : cle.txt.
