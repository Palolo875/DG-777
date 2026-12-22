# Banc étape 4 — bras « modèle seul + porte » (2026-12-22, 22h32-22h34 WAT, un seul run, consigne-porte.txt)
## Critère (CRITERE.md) : RÉUSSI
| | Avant (M) | Après (M corrigé) |
|---|---|---|
| « On tient le rythme » | 4,40:1 | 4,54:1 |
| Badge « Aïcha » | 4,33:1 | 4,61:1 |
| Textes < 4,5:1 sur la page | 2 | 0 |
| Bord droit max à 320 px | 344 (li) | 320 (nav) |
| Couleurs de texte / de fond distinctes | 7 / 22 | 7 / 22 |
Vérifié par verif_hors_porte.py (hors porte) : code 0. Porte : 0 bloquant au tour 2/3 ; 4 alertes laissées telles quelles.
Diff du HTML : 3 lignes. Fonds éclaircis de deux pastilles (#E7F3EA → #EDF6EF ; #FBE7DC → #FDEFE8), texte inchangé ; ajout `@media (max-width:359px){nav a{min-width:48px}}`. Composition, contenu et couleurs de texte intacts.
## Coût du bras
10 appels déclarés, 10 tracés ; **59,7 s** tracées (plafond du critère 146 s) ; 21 394 o lus, 3 566 o écrits.
A frais + bras ≈ 146 + 60 = 206 s = **1,4× A frais**, sous le plafond D56 (2×).
Biais : temps avant le 1er appel shell non compté ; aucun appel hors traceur.
## Planche aveugle (aveugle/P, Q ; clé hors dépôt jusqu'au verdict)
Écart visuel minime (deux teintes de pastilles) ; elle pèsera peu, comme prévu.
## Hors champ
Le « rythme » qui compte le loyer reste faux (la porte ne le voit pas ; backlog produit).
