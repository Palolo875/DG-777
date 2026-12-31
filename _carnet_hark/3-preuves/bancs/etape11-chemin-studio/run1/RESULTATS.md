# Run 1 complet (étape 11) — 31/12/2026 00h18-00h40 WAT, bras B seul, D88
Délégué par Junior (« à toi le choix… pas trop coûteux », 31/12 00h18). Projet réel : Terrific (données relevées le 28/12, 8 photos de l'entreprise ; tout hors dépôt : /workspace/work/e11/terrific, dossier du run /workspace/work/e11/run1-B).
Économies assumées : un seul bras (pas de témoin A, pas de verdict D69), pas de rendu « toute IA », pas d'œil neuf, pas de références, choix de piste et remarques écrits par Hark à la place de Junior (une série de 2 remarques).
Coût : 4 agents de phase, ≈ 54 appels, ≈ 30 min (déclarés par les agents, non mesurés) ; quota avant : 42 % du jour.

## Résultat
Piste X (tableau des comptoirs « Où boire … maintenant ? », état ouvert/fermé à l'heure de Douala, photo de la barista). Tribunal final : 0 bloquant, 6 alertes ; finition : lot 1 réparation gardée (débordement du tableau à 390 en texte doublé), lot 2 amélioration mise en proposition (juge non éprouvé). Note générée par note.py. Goût : NON VÉRIFIÉ.

## Où le fil casse (par gravité)
1. **verite.py trop strict sur la forme** : refuse « 10 janvier 2025 » contre « 10.01.2025 » ; colle des cellules voisines en un faux nombre (« 2024/25 » + « 108 901 » → 25 108 901 ; « 2 500 5 000 10 000 ») ; exige l'unité dans chaque case → l'agent répète « FCFA » et le tableau déborde à 390. Le contrôle dicte une mise en page.
2. **Contenu qui dépend de l'heure** : l'heure affichée nourrit « dérivé possible » (4+25, 6+30…), dont la clé change à chaque passage (incitable en finition) ; l'état ouvert/fermé varie selon l'heure du contrôle.
3. **Plafond de 3 tours** : un fait inventé repéré après le 3e tour est corrigé sans machine (2 retouches non vérifiées en phase 3).
4. **Statut introduit/préexistant faux** : controle.py compare au dernier tribunal de n'importe quelle étape ; un débordement neuf est marqué « préexistant ».
5. **sujet.py lit bulletin.md pour les photos écartées** alors que, depuis D87, bulletin.md est généré à la fin et l'agent écrit notes-agent.md → alertes « écartée sans raison » impossibles à lever (reprises dans la note finale alors que les raisons y sont). À brancher sur notes-agent.md.
6. **note.py retire trop** : une ligne de l'agent qui dit « Goût : NON VÉRIFIÉ » est retirée (motif VÉRIFIÉ). Ne retirer que PROUVÉ, ÉCHEC, « aucun bloquant ».
7. **sujet.py faux bloquants** : « 1 kg » (brief : 1 000 g) et « 1er » (brief : première édition) ; corrigés à la main par le harnais pour continuer.
8. **savoir.py** : « servie » compté à chaque tour (une même alerte : 30 « servies ») ; efficacité presque jamais mesurable (vérité et sujet sans sélecteur) ; 21 lignes « sans route » au journal du harnais (vérité : dérivé possible, intervalle). Le bilan ne dit encore rien d'utile.
9. **Consigne** : phase 1 demande la photo écartée « en tête de bulletin.md », phase 4 dit que le harnais l'écrit (contradiction D87) ; « même contenu » pour les trois écrans ambigu ; alertes matière et fidélité sans réponse possible avant la note de phase 4.
10. **Harnais** : rendus/premier-rendu.html copié sans img/ (images cassées) ; cout.txt jamais écrit (coût NON VÉRIFIÉ dans la note) ; finition.py ≈ 1 min par appel.
11. **Règle 7 sans effet** avant l'épreuve de l'œil : l'amélioration « qui pousse l'idée » finit toujours en proposition.
12. **Machine aveugle** : horaires affichés deux fois au bureau, vus seulement sur capture par l'agent.

## Ce qui a tenu
Garde-fou de phase 1 ; amplitude (0,519) ; tribunal unique et retour au sain ; finition (réparation vérifiée, amélioration non livrée) ; note générée avec version et preuve ; aucune image générée, aucun fait inventé resté à l'écran.

## À corriger d'abord (proposé, rien fait)
1, 5, 6 et 10 (petits, sûrs) ; puis 2 et 4 ; 3 et 8 à discuter avec Junior.

## Fichiers du run
Dans ce dossier (sans donnée de l'entreprise) : savoir-bilan.json, harnais-journal.md (constats sans route), finition.json (lots et issues).
Hors dépôt (données et photos réelles d'un tiers) : /workspace/work/e11/run1-B (journal de l'agent, sujet.md, tribunaux, page, bulletin), page autonome et captures envoyées à Junior le 31/12 00h47.
Correctifs faits après le run (D89) : 5 (sujet.py lit notes-agent.md), 6 (note.py garde « NON VÉRIFIÉ »), 7 (le harnais garde rendus/premier-rendu/ avec ses images et écrit cout.txt).
