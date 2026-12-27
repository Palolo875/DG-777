# Contexte pour le tri V1.8 (à lire avant de trier)
Projet : améliorer Design Governance (DG) V1.8 (skill de design pour agents IA, en français) en « DG amélioré ».
V1.8 extraite ici : /workspace/work/v18/ (SKILL.md 33 Ko, design/, agent/, references/, gouvernance/, scripts/).
DG amélioré (déjà écrit, ne pas modifier) : /workspace/work/DG-777/_carnet_hark/coeur/SKILL.md (~6 Ko, 6 étapes : lire le brief, regarder avant de dessiner, décider, construire, regarder le rendu, livrer ; + index de routes vers le savoir V1.8 via read_route.py CODE).
Outils déjà écrits dans _carnet_hark/coeur/outils/ : porte.py (appelle check_render.py V1.8 ; bloquants = débordements, contraste, tests littéraux ; alertes premier écran : >5 tailles, >4 couleurs, rayons emboîtés faux, accents sans rôle data-accent-role), refs.py (marqueurs de vague crème/serif/terracotta mesurés sur références réelles), mesure.py (instrument premier écran), medianes.py (seuils = médiane des références), compteur.py (coût en tours vs modèle seul, plafonds LITE 1,2× / STANDARD 1,5× / DIRECTION 3×).
Décisions : /workspace/work/DG-777/_carnet_hark/carte/decisions.md (D0 à D36).
Banc : en aveugle, DG amélioré (Z) a gagné devant V1.8 Run 26 (X) et modèle seul (Y), mais Z est jugé « propre, sage, sans signature mémorable » ; X a une vraie idée (phrase-titre + barre de partage 58/42) mais cumule les marqueurs crème/serif/terracotta. Objectif suivant « I3 » : faire passer Z du « propre » au « niveau studio » sans exploser le coût (STANDARD ≤ 1,5× modèle seul).
Cases de tri (une par fichier, ou par section quand un fichier est mixte) :
- GARDER/BRANCHER : reste tel quel, atteint par une route de l'index du cœur, lu à la demande.
- EXTRAIRE POUR I3 : passage précis (titre de section + lignes) qui peut faire monter le rendu au niveau studio.
- DÉJÀ REMPLACÉ : un outil ou une règle du cœur le couvre déjà (dire lequel).
- ARCHIVER/COUPER : gouvernance, prose redondante, maintenance, rien pour le rendu.
Exigences : vérifier dans le texte, citer le chemin et le titre de section (et lignes approximatives) ; dire la taille en Ko ; ne jamais affirmer sans avoir lu. Ne jamais ouvrir un fichier nommé Carnet_de_gout.md. Écrire en français simple.
