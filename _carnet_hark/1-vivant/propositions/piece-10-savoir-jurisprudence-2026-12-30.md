PIÈCE 10 · SAVOIR SERVI + JURISPRUDENCE — version 1, en revue, rien versé (30/12/2026, base 7b07432)

Rôle. Savoir servi : quand un constat apparaît, donner à l'agent le geste qui le corrige, au moment où il en a besoin, au lieu de 104 Ko de fiches lues d'avance. Jurisprudence : entre les tâches, transformer les vrais ratés (corrections de Junior, défauts vus par l'œil et manqués par la machine) en contrôles ou en exemples, avec une règle d'entrée et une règle de sortie.

Existant : 12 fiches (104 Ko), 66 lignes « Signal. », index.txt (9 lignes, routage 6/6), renvois imprimés par porte.py (typo#titre, etats-formulaire#…), gestes du détecteur sans fiche, journal_mobilisation.py (V1.8, non branché), précédent D65 (défaut réel attrapé + 0 faux positif sur 40 pages), corrections-junior.md, EVALUATION_CASE (V1.8).

Trous : aucune ligne de tribunal.json ne renvoie à un geste ; codes SAVOIR/… de check_render sans fiche ; rien ne compte ce qui est servi, suivi ou efficace (« inutile en 20 runs » incomptable) ; pas de corpus propre validé ; règles d'admission et d'expiration écrites nulle part ; « la jurisprudence se tient entre les tâches » : aucun outil ne la tient.

Proposition :
A. declencheurs.tsv : outil|règle → fiche#ancre → geste en une ligne (≤ 200 o). controle.py ajoute route et geste à chaque constat ; tribunal.md affiche « → typo#titre : geste ». Constat sans route : ALERTE « sans route ». Le geste nomme la relation à corriger, jamais un effet ni une valeur (sauf seuils d'accessibilité).
B. Journal de service (0 jeton) : chaque route servie (controle), suivie (citée par un lot de finition) ou efficace (constat disparu au tour suivant). Bilan par route.
C. jurisprudence.md : un cas = date, version (empreinte), ce qui était faux, qui l'a vu, catégorie (juste / métier / contexte / goût), destin (contrôle, exemple, rien), statut (essai, alerte, retiré).
D. Admission : juste → contrôle en essai dès un cas reproductible sur fixture ; passe ALERTE s'il attrape le cas caché avec 0 faux positif sur le corpus propre (D65) ; BLOQUANT seulement par décision de Junior. Métier, contexte : 3 cas, 2 briefs, 2 personnes → exemple servi. Goût : jamais promu, reste propre à la personne (I9). 5 en essai au plus.
E. Sortie : un contrôle en essai qui alerte sur une page propre retourne en essai ; une route servie 10 fois et efficace moins d'une fois sur trois est réécrite, puis retirée si elle échoue encore. Jamais servie ne veut pas dire inutile (écart 2).
F. jurisprudence.py (0 jeton) : ajouter (cas + empreinte), essayer (rappel sur le cas, faux positifs sur le corpus), bilan (depuis le journal).
G. Corpus propre : fixtures *-propre / *-bon + pages que Junior a jugées sans défaut ; les 40 pages des bancs restent à trier.

Constitution : rien ajouté au texte lu ; le geste arrive par la sortie de la machine.

Fin : contrôle automatique : chaque règle émise par les recettes a une route, chaque ancre existe ; journal rempli à sec ; D65 rejoué par le chemin d'admission ; le cas Terrific « à fournir » inscrit comme premier précédent.

Alternatives : a) index dans le cœur (prouvé 6/6, mais l'agent doit penser à le lire) ; b) hooks PostToolUse (Claude Code seulement) ; c) read_route --trouver en recours pour un symptôme sans route.

--- Version 2 (Junior 30/12 23h35) ---
B. Efficace = constat disparu ET élément toujours là : même sélecteur, visible, même balise, surface ≥ moitié d'avant. Constat sans sélecteur : efficacité « non mesurée », jamais comptée. Suivie = la zone de l'élément a changé entre deux tours (tribunal ou finition), ou le lot le cite.
D. Corpus propre ≥ 20 pages pour passer en ALERTE (0 faux positif sur 20 : taux réel jusqu'à ~14 % ; sur 40 : ~7 %). Proposer un BLOQUANT à Junior seulement à 40 pages.
A. Constat sans route : écrit au journal du harnais, pas au tribunal de l'agent.
A. « Jamais une valeur », sauf normes en liste fermée : contraste 4,5:1 et 3:1, cible 24 px, texte ≥ 12 px, reflow 320 px.
Mesure (étape 11) : tirage au hasard par règle (outil|règle) et par run, pas par constat (la même règle à 390 et 1440 se contaminerait) ; geste servi pour une règle sur deux ; comparer la part d'efficaces dans chaque bras. Indice, pas preuve, tant que les constats sont peu nombreux. Le tirage est journalisé.
