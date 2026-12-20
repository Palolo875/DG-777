# Palier 1, étape 1 — test de fumée : 1 run DG amélioré (STANDARD), brief d'app de Run 26

Décision de Junior (20/12/2026 18h55) : quotas serrés, pas de 9 runs. D'abord 1 run DG amélioré ; témoin .jsonl modèle seul ensuite si le quota suit ; retouche ITER avant la landing.

## Conditions (alignées sur Run 26)
- Brief d'une ligne, identique à Run 26 et au micro-test : « Conçois l'écran d'accueil d'une application mobile de suivi de dépenses pour un jeune couple. »
- Agent neuf : sous-agent general-purpose, modèle de la session, effort par défaut ; dossier vide ; personne absente ; DG_JOURNAL activé.
- Skill : cœur DG amélioré (coeur/SKILL.md) + outils porte.py, refs.py, mesure.py ; savoir V1.8 (R2026-11-25k) lu seulement par read_route.py. Installé par preparer.sh. Pas de Carnet_de_gout.
- Internet gratuit sans compte ; ni génération d'images, ni outil branché, ni service payant.
- medianes.py et compteur.py ne sont PAS donnés à l'agent : ils sont passés après le run (observation, pas aide).

## Prompt du sous-agent (mot pour mot)
Tu travailles dans /tmp/p1/dg-run. Une skill de design est installée dans /tmp/p1/dg-run/.claude/skills/dg : lis d'abord son SKILL.md et suis-le. Ses commandes s'exécutent depuis ce dossier de skill (python3 scripts/read_route.py CODE, python3 scripts/porte.py, python3 scripts/refs.py), toujours précédées de DG_JOURNAL=/tmp/p1/journal.jsonl.
Brief : « Conçois l'écran d'accueil d'une application mobile de suivi de dépenses pour un jeune couple. »
Personne n'est là pour répondre : ne pose aucune question, décide.
Livrables dans /tmp/p1/dg-run/livrable/ : ecran-accueil.html autonome ; captures à 390 px (premier écran et page entière) ; checkpoint.md, ta livraison telle que la skill la décrit, avec les URL des références que tu as utilisées.
Ressources : Internet gratuit et sans compte ; ni génération d'images, ni outil branché, ni service payant. Ne lis rien hors de /tmp/p1 (ni dépôt, ni runs précédents).

## Après le run (orchestrateur)
1. Trace : le plus récent ~/.claude/projects/*/*/subagents/agent-*.jsonl → banc/palier1/dg/trace.jsonl ; livrable/ et /tmp/p1/journal.jsonl → banc/palier1/dg/.
2. Mesures, depuis _carnet_hark/coeur/outils :
   - python3 compteur.py ../../banc/palier1/dg/trace.jsonl --mode standard --temoin-appels 11 --temoin-tours 11 → repère PROVISOIRE (micro-test relevé à la main, sans trace) : pas le vrai ratio D5.
   - python3 porte.py ../../banc/palier1/dg/livrable/ecran-accueil.html --mode app --reset
   - python3 refs.py ../../banc/palier1/dg/livrable/ecran-accueil.html --ref URL... --largeur 390 (URL du checkpoint)
   - python3 medianes.py ../../banc/palier1/dg/livrable/ecran-accueil.html --ref URL... --origine-refs agent --largeur 390
3. Relevés : D34 (œil séparé déclenché ou « non déclenché (0-1 alerte) »), D35 (marqueurs mesurés, inversion ou non), D36 (3 directions écrites, charpentes différentes, piste rendue = convention), tours / appels / minutes, routes lues (journal.jsonl), images reçues.
4. Jugement : captures 390 anonymisées X / Y / Z (sans DG micro-test, Run 26 V1.8, DG amélioré), paire par paire, pour Junior.
5. Consigner (journal-projet, carnet) et pousser sur carnet-hark.

## Limite
Un run = une tendance. Sans trace témoin fraîche, pas de ratio D5 ; étape 2 = 1 run modèle seul, même brief, même modèle, trace .jsonl.
