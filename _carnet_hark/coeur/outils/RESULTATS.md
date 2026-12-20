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

# porte.py brouillon 2 (20/12 ~16h45, relecture de Junior)
- data-accent-role (liste fermée) ; rôle hors liste signalé ; table couleur → rôle affichée.
- Couleurs converties par le navigateur (canvas) : oklch et display-p3 reconnus (fixtures/accents.html : oklch → #cc2a1b personne, display-p3 → #004ed4 statut) ; format non converti → NON VÉRIFIÉ.
- Plantage de mesure → NON VÉRIFIÉ (plus de silence) ; chemin d'erreur non testé.
- Style mesuré à chaque largeur du mode (390 et 1440 en site) ; un seul lancement du navigateur ; fichier temporaire nettoyé.
- Régression évitée : le filtre « contenu coupé » ne s'applique qu'aux débordements (sinon sans DG passait à 0 alerte).
- Résultats inchangés sur piège (3/3), piège corrigé (0), Run 26 (0 bloquant, 3 alertes), sans DG (contraste bloquant, 3 alertes).

# refs.py brouillon 1 (20/12 ~17h05) — D35
Rendu réel : fond = premier fond opaque sous 6 points ; police = police rendue (CDP CSS.getPlatformFontsForNode) ; couleurs par canvas. Proxy du bac à sable passé à Chromium.
| Rendu | Références | Résultat | Code |
|---|---|---|---|
| Run 26 (fond #f4f0e8, titre Newsreader) | copilot.money (fond #437cef, Matter), honeydue.com (#000000, Proxima Nova), tricount.com (#ffffff, Space Grotesk) | fond_creme, rouille_terracotta, serif_titre absents des 3 → D35 : version des réfs principale | 1 |
| Run 26 | les 3 + une référence inexistante | 3 marqueurs → NON VÉRIFIÉ, pas d'inversion | 2 |
| Run 26 | Run 26 lui-même (témoin positif) | 3 marqueurs présents → passe | 0 |
- Faille corrigée en route : une police de référence non classée (Matter, Proxima Nova) comptait comme « pas serif » → aurait inversé à tort. Désormais : non classée → NON VÉRIFIÉ ; liste de sans étendue.
- Limites : classement des polices par nom (liste) ; fond lu au premier écran seulement ; voile > 50 % détecté par élément fixe opaque, pas par capture ; une seule largeur (1440 par défaut).
- porte.py chemin d'erreur : page inexistante → « NON VÉRIFIÉ », code 2. Testé.
