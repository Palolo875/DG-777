# Défauts du harnais vus pendant le test 1 (Kola), à corriger après le test

1. `portee.py` refuse toute réparation de contraste faite par les jetons `:root` : une variable globale change hors de la zone du défaut, donc BLOQUANT, donc `trancher-duel --nature reparation` garde l'ancienne. Kola, tour 1 : le défaut 2 de l'œil (texte gris, cartes pâles à 390 px) ne pouvait pas être réparé selon la règle. Le constructeur l'a repassé en amélioration en phase 4 (lot 3, gagné dans les deux ordres).
2. `finition.json` garde des chemins absolus (`/tmp/run/...`). `finition.py trancher` casse quand l'orchestrateur tranche sur une autre machine que celle du constructeur. Contourné par un lien `/tmp/run` vers le dossier du run.
3. Séquence de l'orchestrateur en phase 3 : `poser-duel N --nature reparation` puis `trancher-duel N --nature reparation --cite ... --zone ...` AVANT `verifier-phase.sh 3`. Sinon `clore_tour` retire la version sans verdict. La consigne de l'orchestrateur ne le dit pas assez clairement (erreur faite une fois, rattrapée en repartant de l'archive du constructeur).
4. `duel.py poser --brief` attend le texte du brief, pas un chemin : un chemin passe tel quel dans la consigne des juges. Vu au verdict, rattrapé avant tout lancement.
5. Coût : le seul rendu toute-IA du bras B pèse 15 min sur 46 (D96). Avec lui, Kola dépasse la garde (3,14× pour 3×).
