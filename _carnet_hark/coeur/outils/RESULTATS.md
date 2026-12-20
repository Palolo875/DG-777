# porte.py — premier test (20/12/2026 ~16h55)
Outil : coeur/outils/porte.py, appelle check_render.py de V1.8 (R2026-11-25k) sans le modifier. Chromium headless 161.
| Page | Mode | Bloquants | Alertes | Sortie |
|---|---|---|---|---|
| fixtures/piege-mini-run-01.html (reconstitution, HTML source introuvable sur toutes les branches) | site 390+1440 | 1 contrôle, 3 éléments : sous-ligne (texte nowrap), bouton secondaire, bandeau du spécimen | 0 | 1 ; tour 3 → NON RÉSOLU |
| fixtures/piege-mini-run-01-corrige.html | site | 0 | 0 | 0 |
| Run 26 (V1.8) ecran-accueil.html | app 390 | 0 | 6 tailles, 6 couleurs de texte, 2 accents sans rôle (#b4492a, #2e5877) | 0, œil déclenché |
| Micro-test sans DG ecran-accueil.html | app 390 | contraste (7 textes sous AA, ex. #d9623b sur #f5efe6 = 3,19:1) | 15 tailles, 13 couleurs, 5 accents sans rôle | 1 |
## Constats
- check_render V1.8 n'isole qu'UN débordement à la fois (le 2e apparaît « élément non isolé ») : 3 débordements = 3 tours = NON RÉSOLU à tort. La porte liste tous les éléments fautifs (hors contenu coupé ou qui défile, hors texte masqué).
- 2 faux positifs corrigés en route : texte masqué pour lecteur d'écran (Run 26, .vh) ; carrousel horizontal (sans DG, .cat).
- Accents sans rôle : exige la convention data-role="personne|statut|donnee" dans le HTML ; Run 26 n'en a pas (convention nouvelle) → ses 2 encres Léa/Malik sortent en alerte. À ajouter au cœur (étape 4), à trancher.
- Non outillé : rayons emboîtés, médiane des références (D16), marqueurs dans les références (D35).
