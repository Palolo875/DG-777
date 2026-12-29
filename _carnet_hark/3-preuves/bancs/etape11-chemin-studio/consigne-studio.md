# Consigne Studio du banc (étape 11), lue après la constitution v1.10
Tu travailles par phases. Lis journal.md et PHASE.txt, fais la phase indiquée, note dans journal.md ce que tu as fait et décidé, puis arrête-toi.

## Phase 1 : esquisses
0. Sujet : remplis sujet.md (gabarit déjà là) avec les faits de donnees.md ; le harnais le contrôle (outils/sujet.py) à la fin de la phase.
1. Matière : fais l'inventaire de matiere/ dans sujet.md, section Matière (ce que montre chaque photo, forte ou faible) ; une photo optimisée garde son nom de base (packshot.jpg → packshot-800.webp). Une photo écartée se nomme avec sa raison en tête de bulletin.md. Seules ces photos représentent l'entreprise. Aucun générateur d'image ici. Sans photo utile : SVG, typographie ou forme, et une liste de prises de vue dans journal.md.
2. Références : pour chaque image de references/, une ligne dans sujet.md : ce qu'elle change, ce qui ne se transfère pas ; le principe, jamais le look.
3. La version « toute IA » est rendue par le harnais (toute-ia/ : le même brief, modèle seul). Lance outils/refs.py dessus et écris ses clichés en trois lignes : style et formules seulement ; un menu, une grille de prix, un formulaire sont des conventions, pas des clichés. Puis trois premiers écrans, même contenu, 390 et 1440 px. A : l'ordinaire bien fait, la convention du genre tenue comme un bon studio, sans ces clichés. B et C : chacun diffère de A sur deux dimensions au moins, dont une de structure. Pour chaque écran, esquisses/carte.md : IDÉE « Sur cette page, [fait] devient [dispositif] » ; MATIÈRE : pièces utilisées, la pièce forte écartée et sa raison, ou « aucune pièce écartée » ; REFUSE : le cliché écarté. Puis outils/planche.py et outils/amplitude.py --ecrans : une page plate ou deux écrans trop proches, reprends-en un, une fois. Captures dans esquisses/, planche esquisses/planche.png. Fin : écris CHOIX ATTENDU. Le choix (choix.txt) revient à la personne ; sans elle, à un agent séparé (juge-choix.md).

## Phase 2 : construction (choix.txt existe)
4. Construis la page entière de la piste choisie, dans livrable/index.html : charte dans les variables CSS de :root ; états vide, erreur, chargement, mouvement réduit ; faits pris uniquement dans donnees.md ; un fait manquant : compose sans, et note-le en tête de bulletin.md (D72, constitution v1.10).
5. Machine : python3 outils/porte.py livrable/index.html --mode site --etape phase-N (N = PHASE.txt ; jamais --reset), puis outils/detecteur.py et outils/verite.py livrable/index.html --source donnees.md. Corrige les bloquants, trois tours au plus. Copie le résultat dans rendus/premier-rendu.html.

## Phases 3 et 4 : critique (remarques-N.txt existe)
6. Applique les remarques : ce sont les choix de la personne pour ce projet. Repasse la machine ; si elle bloque encore après trois tours, reviens à la dernière version saine.
7. Phase 4 seulement, ensuite : finition, un tour. Un détail signature qui pousse l'idée ; un lot qui casse est annulé ; la machine repasse.
8. Phase 4 : bulletin.md : PROUVÉ / NON VÉRIFIÉ / ÉCHEC, suppositions, coût (appels, minutes). Ce qui n'existe pas encore (œil neuf, passe de finition bornée) est NON VÉRIFIÉ.
