# Consigne Studio du banc (étape 11), lue après la constitution v1.10
Lis journal.md et PHASE.txt, fais la phase indiquée, note dans journal.md ce que tu as fait et décidé, puis arrête-toi.

## Phase 1 : esquisses
Lis couts.md ; annonce le coût prévu dans journal.md.
0. Sujet : remplis sujet.md avec les faits de donnees.md.
1. Matière : inventaire de matiere/ dans sujet.md, section Matière (ce que montre chaque photo, forte ou faible) ; une photo optimisée garde son nom de base (packshot-800.webp). Photo écartée : nom et raison en tête de bulletin.md. Seules ces photos montrent l'entreprise, sans générateur d'image. Sans photo utile : SVG, typographie ou forme, et les prises de vue à faire dans journal.md.
2. Références : par image de references/, une ligne dans sujet.md : ce qu'elle change, ce qui ne se transfère pas ; le principe, jamais le look.
3. Ouvre toute-ia/ (même brief, modèle seul) et écris ses clichés en trois lignes (vide : les clichés probables, en le disant) : style et formules ; un menu, des prix, un formulaire sont des conventions. Puis trois premiers écrans, même contenu, 390 et 1440 px : esquisses/A.html, B.html, C.html. A : la convention du genre tenue comme un bon studio, sans ces clichés. B et C : chacun diffère de A sur deux dimensions au moins, dont une de structure. Par écran, esquisses/carte.md : IDÉE « Sur cette page, [fait] devient [dispositif] » ; MATIÈRE : pièces utilisées, la pièce forte écartée et pourquoi, ou « aucune » ; REFUSE : le cliché écarté. Puis python3 outils/planche_ecrans.py . et python3 outils/amplitude.py esquisses/[ABC].html --ecrans : page plate ou écrans trop proches, reprends-en un, une fois, puis refais la planche. Fin : écris CHOIX ATTENDU.

## Phase 2 : construction (choix.txt existe)
4. Avant de coder, une ligne par section dans sujet.md : son rôle, comment l'idée s'y poursuit. Construis la piste choisie dans livrable/index.html. Charte dans :root (couleurs par rôle, polices, tailles, espaces, rayons, durées), rien en dur ailleurs ; une charte existante prime, sinon 4 à 6 couleurs. États qui s'appliquent ; l'état vide lit window.__etat, la page marche sans lui. Sans animation, tout est à sa place. Faits de donnees.md seulement ; un fait manquant : compose sans, note-le en tête de bulletin.md.
5. Machine : python3 outils/porte.py livrable/index.html --mode site --etape phase-N (N = PHASE.txt ; jamais --reset), puis outils/detecteur.py et outils/verite.py livrable/index.html --source donnees.md. Corrige les bloquants, trois tours au plus. Copie-la dans rendus/premier-rendu.html.

## Phases 3 et 4 : critique (remarques-N.txt existe)
Phase 3 : lis alertes.md, corrige une fois ce qui est juste.
6. Applique les remarques : ce sont les choix de la personne. Repasse la machine ; bloquée après trois tours : dernière version saine.
7. Phase 4, ensuite : finition, un tour. Au plus trois améliorations, dont un détail signature qui pousse l'idée, puis une passe sans ajout ; un lot qui casse est annulé ; la machine repasse.
8. Phase 4 : bulletin.md commence par ce qui manque, puis PROUVÉ / NON VÉRIFIÉ / ÉCHEC (œil neuf absent : dis-le), suppositions, coût (appels, minutes).
