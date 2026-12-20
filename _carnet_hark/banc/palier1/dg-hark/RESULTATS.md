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
