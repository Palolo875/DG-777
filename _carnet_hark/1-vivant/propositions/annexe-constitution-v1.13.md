# Annexe : raison de chaque changement (constitution v1.13, 31/12/2026, D105-D115)
Suite de annexe-constitution-v1.6.md, qui reste la table des lignes de v1.6. Ici : seulement ce que v1.13 change. Tout reste à prouver au banc.

| Changement | Raison | Preuve | Décision |
|---|---|---|---|
| Studio 4 : sans personne, le juge choisit toujours ; seul le libellé dépend de son statut | « Choisir n'est pas certifier ». Règle 6, Studio 4, protocole et consigne se contredisaient. Si un juge non éprouvé ne choisit rien, le mode sans personne retombe toujours sur A, contre l'autonomie et la créativité promises | Non prouvé ; épreuve du juge non jouée ; au run 1, Hark a écrit le choix à la place de Junior | D105 |
| Studio 6 : changement de goût gardé s'il gagne dans les deux ordres, quel que soit le statut du juge ; réparation d'un défaut nommé inchangée | Même règle qu'au choix, appliquée aux tours de critique | Non prouvé | D105 |
| Juge d'une autre famille de modèles que le constructeur ; sinon même modèle en contexte neuf, palier plus bas, dit dans la note | Un juge de la même famille partage les goûts du constructeur ; le palier dit la force réelle du juge | Non prouvé ; v1.4 disait déjà « contexte neuf = juge faible » | D105 |
| Règle 6 : goût NON VÉRIFIÉ sans personne seulement si le juge n'est pas éprouvé | Aligne la règle 6 sur Studio 4 | Non prouvé | D106 |
| Simple : un œil neuf lit les trois phrases d'idée à l'aveugle, texte seulement ; aucune distinctive → Studio, nouveau coût annoncé. « On peut monter de niveau, jamais descendre » | Monter quand l'idée manque, sans jamais baisser l'ambition en silence (complète D77) | Non prouvé | D107 |
| Règle 2 « Une idée principale, l'audace à un seul endroit » : texte inchangé, marquée ici comme hypothèse | À tester avec et sans avant de la garder ou de la retirer ; pas de marqueur dans le texte lu, l'agent le lirait comme une consigne | Non prouvé | D108 |
| Plafonds « constitution ≤ 3,2 Ko, consigne Studio ≤ 1,8 Ko » remplacés (plan-v3-2) | Une limite fixe pousse à couper une ligne utile ou à reformuler pour la taille. Nouvelle règle : une ligne reste si elle corrige un échec observé ou sert la promesse ; elle sort seulement si elle est redondante ou inutile dans un test avec/sans ; la taille n'est qu'une alerte vers ~5 000 jetons, qui déclenche une relecture | Coupes de v1.6 et v1.7 faites pour le budget (voir D110) | D109 |
| Ligne rendue : « Cocher ces règles ne suffit pas : regarde la page et demande-toi si elle sert la personne. » (coupée en v1.6) | Coupée pour tenir le budget, pas parce qu'inutile : elle demande de juger la page, pas la liste | Non prouvé | D110 |
| Ligne rendue en Simple : « décide quoi montrer et d'où ça vient » (coupée en v1.7, jugée couverte par les provenances) | Les provenances disent d'où vient un fait, pas quoi montrer ; la ligne porte le choix du contenu | Non prouvé | D110 |
| Ligne rendue en règle 1 : « Un fait supposé peut guider le design, jamais s'afficher comme vrai. » (disparue en v1.6 avec les provenances) | Les provenances disent ce qui s'affiche ; cette phrase dit qu'un fait supposé sert quand même au design | Non prouvé | D110 |
| Simple demandé explicitement par la personne : si aucune phrase d'idée n'est distinctive, la montée en Studio lui est proposée avec son coût, elle décide. Sans personne : rester en Simple, dit dans la note | « Celui que la personne demande prime » (D77) : une montée automatique contredirait sa demande. Sans personne, personne ne peut accepter le coût de Studio | Non prouvé | D112 |
| Précision D112 : « sans personne, reste en Simple » joue seulement si Simple était demandé explicitement dans le brief ; si l'agent a choisi Simple, D107 joue (montée automatique avec coût annoncé) | Lève l'ambiguïté entre la demande explicite et l'escalade autonome | Non prouvé | D113 |
| Quatre paliers de juge : personne présente / juge autre famille / même modèle en contexte neuf (palier plus bas, dit dans la note) / sans juge (machine seule, A au choix, ancienne version en critique, note « design non jugé ») | Rend explicite le repli quand aucun juge n'est disponible ou que le juge est recalé | Non prouvé | D114 |
| Juge recalé à l'épreuve (juge-statut.json = recale) : ne choisit jamais ; passer à une autre famille si disponible, sinon palier sans juge. Non éprouvé choisit encore (étiquette NON VÉRIFIÉ) ; éprouvé certifie par le juge | Un juge prouvé mauvais ne doit pas trancher ; un juge pas encore éprouvé reste testable | Non prouvé | D115 |

## Budget de coût (hors texte lu, D111)
- Simple ≤ 2× le coût du modèle seul ; Studio ≤ 3× ; plus seulement à la demande ; coût annoncé d'avance.
- Arrêt : si un tour de critique ne bat pas la version précédente à l'aveugle, on s'arrête et on livre la meilleure.

## Lecture à sec 1 (D123, 31/12/2026)
Constitution et consigne Studio alignées sur le code, après la première lecture à sec (« À REPRENDRE »). Détail des phrases : D123.
- Ce qui manque s'écrit dans notes-agent.md, ## Manque ; note.py le reprend dans bulletin.md, que l'agent n'écrit pas.
- Pendant les essais, aucun générateur d'image (D69). Hors essais, l'image d'atmosphère suit la règle 1 (D72).
- La version « toute IA » est déposée dans toute-ia/ avant la phase 1 (D96) : l'agent l'ouvre, il ne la rend pas.

Mots de contrôle :
- zone : la partie de la page (#id ou .classe) où se trouve le défaut ; portee.py vérifie que rien ne change hors d'elle.
- bloquant : constat BLOQUANT du tribunal (controle.py), qui rend le rendu non sain.
- page plate : esquisse nettement moins poussée que les autres ; une question, pas un verdict.
- armes égales : chaque écran reçoit le même contenu et le même soin.
- palier : force du juge, écrite dans juge.txt (personne, autre-famille, meme-modele, sans-juge).
- œil neuf : agent qui n'a pas construit la page et ne voit que ses images.
- CHOIX ATTENDU : ligne écrite dans journal.md à la fin de la phase 1.
