# Consigne Studio du banc (étape 11), lue après la constitution v1.13
Lis journal.md et PHASE.txt, fais la phase indiquée, note dans journal.md ce que tu as fait et décidé, puis arrête-toi.

## Phase 1 : esquisses
Lis couts.md ; annonce le coût prévu dans journal.md.
0. Sujet : lis brief.md ; remplis sujet.md avec les faits de donnees.md.
1. Matière : inventaire de matiere/ dans sujet.md, section Matière (ce que montre chaque photo, forte ou faible) ; une photo optimisée garde son nom de base (packshot-800.webp). Photo écartée : nom et raison dans notes-agent.md, ## Manque. Seules ces photos montrent l'entreprise, sans générateur d'image. Sans photo utile : SVG, typographie ou forme, et les prises de vue à faire dans journal.md.
2. Références : par image de references/, une ligne dans sujet.md : ce qu'elle change, ce qui ne se transfère pas ; le principe, jamais le look.
3. Ouvre toute-ia/ (même brief, modèle seul) et écris ses clichés en trois lignes (vide : les clichés probables, en le disant) : style et formules ; un menu, des prix, un formulaire sont des conventions. Puis trois premiers écrans, même contenu, 390 et 1440 px : esquisses/A.html, B.html, C.html. A : la convention du genre tenue comme un bon studio, sans ces clichés. B et C : chacun diffère de A sur deux dimensions au moins, dont une de structure. Par écran, esquisses/carte.md : IDÉE « Sur cette page, [fait] devient [dispositif] » ; MATIÈRE : pièces utilisées, la pièce forte écartée et pourquoi, ou « aucune » ; REFUSE : le cliché écarté. Puis python3 outils/planche_ecrans.py . et python3 outils/amplitude.py esquisses/[ABC].html --ecrans : page plate ou écrans trop proches, reprends-en un, une fois, puis refais la planche. Fin : écris CHOIX ATTENDU.

## Phase 2 : construction (choix.txt existe)
Choix (constitution v1.13, Studio 4) : la personne choisit ; sinon le juge choisit toujours, deux agents neufs distincts qui ne voient que les images, chaque paire dans les deux ordres ; un avis qui change avec l’ordre garde A. Seule l’étiquette dépend de son statut : juge éprouvé, goût vérifié par le juge ; sinon « goût choisi par un juge non éprouvé, NON VÉRIFIÉ ».
4. Avant de coder, une ligne par section dans sujet.md : son rôle, comment l'idée s'y poursuit. Construis la piste choisie dans livrable/index.html. Charte dans :root (couleurs par rôle, polices, tailles, espaces, rayons, durées), rien en dur ailleurs ; une charte existante prime, sinon 4 à 6 couleurs. États qui s'appliquent ; l'état vide lit window.__etat, la page marche sans lui. Sans animation, tout est à sa place. Faits de donnees.md seulement ; un fait manquant : compose sans, note-le en tête de bulletin.md.
5. Machine : python3 outils/controle.py . --etape construction (une étape par phase : construction, remarques-1, remarques-2). Lis tribunal.md ; corrige les bloquants, trois tours au plus ; au 3e tour, la machine remet le dernier rendu sain. Une correction après le 3e tour : un seul passage de vérification, sinon elle est retirée.

## Phases 3 et 4 : critique (remarques-N.txt existe)
Phase 3 : lis alertes.md, corrige une fois ce qui est juste.
6. Remarques de la personne : applique-les, ce sont ses choix. Sans personne, les remarques viennent de l’œil neuf : une réparation d’un défaut nommé se garde si rien ne change hors de sa zone et qu’aucun bloquant n’apparaît ; un changement de goût est gardé seulement s’il gagne dans les deux ordres, quel que soit le statut du juge ; seule l’étiquette en dépend (Studio 4). Repasse la machine (étape remarques-N).
7. Phase 4 : finition.py . debut ; trois lots au plus, chacun suivi de finition.py . lot --type reparation --cite CLÉ (constat du tribunal) ou --type amelioration (l'une pousse l'idée). « Rien à ajouter » est valable.
8. Phase 4 : notes-agent.md : ## Manque, ## Hypothèses, ## Proposition. Le harnais écrit bulletin.md (note.py) ; n'y écris aucune preuve.
