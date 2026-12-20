# Écart 2 — poids mort (I6, I7), 2026-12-20 ~12h05
Mesure : journaux Runs 21-26 (V1.4-V1.8), read_route --sommaire V1.8.
- 85 routes, 512 k car. ; lues au moins une fois : 28 routes (238 k) ; jamais lues : 57 routes (274 k).
- Plus grosses jamais lues : SOURCE 22,7 k ; CHARGE 18,1 ; RUN_CARD 17,3 ; SELECT 13,3 ; FRAME 12,9 ; TECH 12,8 ; PIPELINE-DIRECTION 12,7 ; DOUBLE-LOOP 9,0 ; GATE-B 9,0 ; HANDOFF 7,9 ; INTEGRITY 7,8 ; CONTEXT 7,5.
- Lues 6/6 (tronc) : START/TREE, RUN-DIRECTION, CREATIVE-BOOT, VISUAL_TARGET, FIRST-OBJECT, DIVERGENCE, TYPE, TYPE-VOIX, FIRST-RENDER, GATE-A, UI-UX-REALITY, SEQUENCE.
- Outils 6/6 : check_render, regard, planche, read_route ; parcours : references, chantier, verifier, trace, polices, leviers (6/6), typo, captures (5/6), recette, icones (2/6), tirage seul (1/6). critique 0, identite 0, mouvement 0, finition seule 0.
- Effet observé (carnet 02h11) : vérité, modale nommée/battue, typo sur vrai titre, gestes STATE, verifier, refs. Sans effet : classement, formats de trace, l'essentiel de §10.
- Cas clé : SOURCE (sources d'images) jamais lue alors que Runs 23 et 25 ont échoué à trouver des photos → « non lu » ≠ « inutile ».
Proposition : 3 paniers. (A) Chemin du run = ce qui a servi avec effet. (B) Poussé au moment par un outil = savoir non lu mais nécessaire dans une situation (SOURCE quand photo échoue, CONTEXT/états, STATE). (C) Atelier = gouvernance, RUN_CARD, PIPELINE, HANDOFF, GATE-B, STATUS, DOUBLE-LOOP, CHARGE, formats de trace longs : déplacé hors du run (réversible), retiré définitivement seulement si le banc ne le réclame jamais.

## Recherche (12h10)
- Claude Code hooks (code.claude.com/docs/en/hooks, consulté 20/12/2026) : `additionalContext` injecté comme rappel système « à côté du résultat d'outil » pour PreToolUse, PostToolUse, PostToolUseFailure, PostToolBatch ; Stop : en fin de tour, la conversation continue. Hooks définissables DANS le fichier de skill (« Hooks in skills and agents ») et actifs dans les sous-agents.
  → panier 2 mécanisable : ex. PostToolUseFailure sur une recherche d'image → servir la ligne SOURCE ; même mécanisme que la porte de fin (Stop).
- Agent Skills best practices (recherche-2026.md) : chaque renvoi nomme son déclencheur (« lis X si Y ») ; les pièges restent dans le cœur → repli sans hooks.
- Limite : Codex/autres agents non vérifiés ; repli = déclencheurs écrits dans le cœur + outils parcours qui poussent déjà le geste.
