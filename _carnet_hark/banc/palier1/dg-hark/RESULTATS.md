# Palier 1, étape 1 — test de fumée exécuté dans Hark (20/12/2026, 19h09-19h12 WAT)
Demande de Junior : « Peux-tu le faire ici ? ». Même prompt que protocole.md, chemins sous /workspace/work/p1. Agent neuf = sous-agent Hark (pas Claude Code).

## Écarts aux conditions (à lire avant tout jugement)
- Harnais différent de Run 26 (Claude Code) : pas de trace .jsonl ; coût DÉCLARÉ par l'agent (12 appels) + horodatages (~3 min). Un appel Hark peut enchaîner plusieurs commandes : non comparable aux 197 tours de Run 26. compteur.py non applicable → NON VÉRIFIÉ.
- Contexte fuité : l'agent a vu la région du compte (Cameroun) → FCFA, prénoms Nadège et Yannick. Il a donc évité Léa & Malik aussi par contexte, pas seulement par le cœur.
- Aveugle imparfait : Junior connaît Run 26 ; FCFA identifie le nouveau rendu.

## Déroulé du cœur
- Classement STANDARD, hypothèse porteuse écrite, tests littéraux tirés du brief, 4 asserts passés par porte.py.
- Routes lues (journal.jsonl, 9 lectures) : parcours references, BIBLIOTHEQUE/SELECT/Signaux, DIRECTION/FIRST-OBJECT, SAVOIR/TECH/Adapter, SAVOIR/CRAFT/CFT-05, parcours verifier, SAVOIR/TYPE-VOIX, SAVOIR/STATE/Jugement ; 1 check_render (via porte.py).
- D36 : 3 directions écrites (A « Le mois à deux » rendue = convention du genre, B « Le fil », C « Reste du jour »), charpentes différentes, modale nommée (carte dégradée, donut) et évitée. OK.
- D35 : refs.py lancé par l'agent ; aucun marqueur sur le rendu (fond #f2f6f9, Manrope) → pas d'inversion. Remesuré : 0 marqueur, code 0. L'agent écrit que tricount porte fond_creme : FAUX à la mesure (#fafaf8 hors seuil crème) ; sans effet ici.
- D34 : 0 bloquant, 0 alerte → « Œil séparé : non déclenché (0-1 alerte) » écrit. OK.
- Livraison : ordre de l'étape 6 respecté ; coût écrit (« dans le budget » affirmé sans témoin : à corriger dans le cœur → « non mesuré sans témoin »).
## Mesures après run (observation)
- porte.py --mode app : 0 bloquant, 0 alerte, rôles personne #3067b8 / #eba941, statut #b02b27. Code 0.
- refs.py (busy.dev Splitwise, honeydue.com, tricount.com couples) à 390 : aucun marqueur. Code 0.
- medianes.py --origine-refs agent à 390 : seuils 5 tailles / 3 couleurs (axes non comparables, médiane 1) ; rendu 5 / 4 → 1 alerte (4 couleurs > 3). Code 1. L'agent n'avait pas medianes.py : la contre-version réduite n'a pas été proposée.
## Jugement
planche-xyz-aveugle.png : 3 captures 390×844 @2x refaites à l'identique (même outil, même fenêtre). Clé gardée hors dépôt jusqu'au verdict de Junior.

## Verdict en aveugle (20/12 19h25, transmis par Junior ; D25 : 3 défauts localisés par écran avant verdict)
Z > X >> Y. Clé levée après le verdict : X = Run 26 (V1.8), Y = micro-test sans DG, Z = DG amélioré (ce run).
- Z #1 : juste, lisible, sans tic d'IA, 2 encres sémantiques. Défauts : sage, peu de signature ; « 9375 FCFA » sans espace des milliers ; « Loyer atteint » de la même encre que les autres barres ; « 19 000 FCFA restants » frôle le bouton +.
- X #2 : idée la plus singulière (phrase-titre + barre 58 / 42), mais marqueurs de vague 2026 (crème, serif, terracotta), bas tassé par le CTA plein.
- Y #3 : le plus « généré » (carte sombre à halo, barre 7 couleurs sans légende, rayons emboîtés, emojis, « 1930.07 € »).
Vérifications de Hark sur les défauts cités :
- « 9375 » : CONFIRMÉ, et la cause est mécanique : toLocaleString("fr-FR") ne groupe pas les nombres à 4 chiffres (règle CLDR, minimumGroupingDigits = 2). Candidat pour un contrôle automatique (D20) : espace des milliers homogène dans une même page.
- Écart d'arrondi de X (341,09 contre 340,84) : RÉFUTÉ. Données de Run 26 : Léa 1 328,49 €, Malik 373,93 €, total 1 702,42 € ; 1 328,49 − 58 % × 1 702,42 = 341,09 €. L'écart venait des montants arrondis affichés (1 328 €, 374 €), ce qui reste un défaut de lisibilité (le calcul n'est pas refaisable à l'écran sans « Voir le calcul »).
- Rayons emboîtés de Y : cohérent avec porte.py (4 défauts distincts).
Limites : 1 juge (relecture IA transmise), D28 demande ≥ 2 juges dont Junior sur le désirable ; aveugle imparfait (FCFA, Léa & Malik connus).

## Correction (20/12 ~22h30 WAT)
- « 9375 » : la cause donnée à 19h25 est FAUSSE. Dans Chromium 161 (et Node, ICU 78 / CLDR 48), toLocaleString("fr-FR") groupe bien 9375 → « 9 375 » ; useGrouping: "always" ne change rien. Le texte de la page contient « 9\u202f375 ». Cause réelle : l'espace fine insécable U+202F de Manrope est rendue à ~0,09 em (1,8 px à 20 px ; 2 px à 14 px), contre 0,2 em pour U+00A0. Le séparateur existe mais ne se voit pas. Contrôle ajouté dans porte.py (brouillon 5) : alerte « séparateur quasi invisible » < 0,12 em ; Z en sort avec 1 alerte (2 montants).
