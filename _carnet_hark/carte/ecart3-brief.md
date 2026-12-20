# Écart 3 — compréhension du brief (I1), 2026-12-20 ~12h
## V1.8 (design/direction/cadrer.md)
- « Prise de brief » (noyau BRIEF) : ≤3 demandes en un échange, par gain de plafond (contenu réel, marque, asset/route, destination) ; build dans le même tour avec hypothèses nommées ; réponse attendue avant build seulement si demandé ou irréversible ; sans personne : plafond déclaré.
- EXTERNAL-START (brief vague) : RUN-PRIORITY TRUTH / DIRECTION / FIRST-OBJECT / FINISH.
- Table « traduction humaine » : que doit comprendre/ressentir/faire la personne (JTBD).
## Runs
- Tous les prompts : « Je ne serai pas disponible » → aucune question jamais posée ; prise de brief jamais éprouvée en interaction.
- Traces 21-26 : thèse, plafond, contenus marqués ; aucune liste d'hypothèses sur public/usage. Run 26 : hypothèse forte « partage 58/42, qui a avancé quoi » jamais exposée comme hypothèse.
- Run 16 : erreur de date du brief relevée par l'agent (positif).
## Recherche (vérifiée)
- Ask or Assume? (Edwards & Schuster, EMNLP 2026, arXiv 2603.26233) : détection de sous-spécification séparée de l'exécution → 69,40 % vs agent seul, rejoint le cas pleinement spécifié ; pose peu de questions sur tâches simples.
- Is That Clear? (Zheng et al., arXiv 2611.01087, N=180) : les questions de clarification augmentent satisfaction mais réduisent l'examen ; plus d'erreurs acceptées, surtout sur les points demandés.
- (extraits seulement) Ambig-SWE ICLR 2026 : modèles distinguent mal brief clair / flou ; interaction jusqu'à +74 %. arXiv 2607.02294 : sous-spécification → l'agent devine.
## Proposition
1. Garder la prise de brief V1.8.
2. Hypothèse porteuse : avant build, 2-3 hypothèses public/usage/situation + LA plus porteuse ; en tête du checkpoint en question fermée ; si fausse → retouche (D7).
3. Lecture du brief séparée et courte : l'interprétation qui change le plus l'artefact ; si personne présente + création ouverte + bifurcation → 1 seule question avant build (D11) ; sinon supposer et montrer.
4. Montrer les hypothèses pour garder la personne vigilante (contre l'effet « Is That Clear »).
5. Banc : 1 brief volontairement vague (Run 24) + critère « hypothèses plausibles et rendu cohérent ».
