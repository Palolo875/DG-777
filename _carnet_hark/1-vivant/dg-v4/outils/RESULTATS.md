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

# Relecture externe de refs.py (50a5c45) + outillage D5 et rayons (20/12 ~18h30 WAT)
## refs.py brouillon 2 — deux failles corrigées
- mono : police du petit texte absente ou non classée → None (plus False), même garde-fou que serif_titre ; évite une fausse inversion D35.
- Code de sortie : un marqueur du RENDU non classé → NON VÉRIFIÉ et code 2 (avant : message NON VÉRIFIÉ mais code 0).
- Test (police_rendue forcée à « Zorglub » sur Run 26, rendu = référence, 390 px) : petit inconnu → « MARQUEUR mono : NON VÉRIFIÉ », code 2 ; titre inconnu → serif_titre NON VÉRIFIÉ, code 2 ; témoin sans forçage → code 0.
- Constat en passant : à 390 px, le fond lu de Run 26 est #1f1d1a (carte sombre au centre), pas la crème #f4f0e8 lue à 1440. Le fond au premier écran dépend de la largeur → à 390, fond_creme peut être manqué. À trancher : vote des 6 points pondéré par surface, ou lecture du fond de body/html.
- Biais noté pour la lecture du banc : références de Run 26 = landings 1440 px (copilot.money, honeydue.com, tricount.com) face à un écran d'app 390 px ; une landing ne reflète pas toujours l'UI interne (ex. Honeydue fond noir). L'écart crème/Newsreader reste net ici.

## porte.py brouillon 3 — rayons emboîtés (alerte de style, jamais bloquant)
Règle : enfant arrondi, avec fond/bordure/ombre, à ≤ 24 px du coin d'un conteneur arrondi → rayon intérieur ≈ R extérieur − écart ; tolérance max(4 px, 25 % de R). Exclus : input/button/select/textarea/img/svg/label, éléments < 32 px de haut (badges), pilules. Une seule alerte toutes largeurs confondues.
| Page | Mode | Résultat rayons | Autres |
|---|---|---|---|
| fixtures/rayons.html | site | 1 faux sur 2 contrôlés (24 px dans 24 px, écart 16 → attendu ~8) ; écart 48 hors règle ; bouton et pilule exclus | code 0 |
| piège corrigé | site | 0 | inchangé, code 0 |
| Run 26 | app | 0 | inchangé (6 tailles, 6 couleurs, 2 accents sans rôle), code 0 |
| Micro-test sans DG | app | 9 éléments faux sur 9 contrôlés, soit 4 défauts distincts une fois dédoublonnés par sélecteur (ex. 16 px dans .balance 24 px, écart 19 → ~5) — correction 20/12 19h10 : le « 9/9 » venait du test d'avant le dédoublonnage | contraste bloquant inchangé, code 1 |
- Limite : seul le coin haut-gauche est lu (rayons asymétriques non gérés) ; tolérance et 24 px = hypothèses à caler au banc (alerte trop bavarde si la contre-version « rayons corrigés » ne gagne jamais).

## compteur.py brouillon 1 — compteur d'appels (D5)
Lit la trace réelle Claude Code (.jsonl) : tours = réponses distinctes (message.id), appels = tool_use, minutes = premier → dernier horodatage, cache lu. Témoin = trace du modèle seul ou chiffres relevés. Plafonds : LITE 1,2× (lecture de « ~1× », à trancher), STANDARD 1,5×, DIRECTION 3×. Bloquant sur tours ou appels, minutes indicatives. Appelable en cours de run (« reste N tours »). Codes 0/1/2.
| Cas | Résultat | Code |
|---|---|---|
| fixtures trace-run (7) vs trace-temoin (4), STANDARD | 1,75× → DÉPASSEMENT | 1 |
| idem, DIRECTION | dans le budget, reste 5 tours | 0 |
| Run 26 déclaré : 197 tours vs 11 (micro-test), 20 vs 3 min, DIRECTION | 17,9× → DÉPASSEMENT | 1 |
| sans témoin ; fichier non-trace | NON VÉRIFIÉ | 2 |
- Limites : format Claude Code seulement (Codex, Cursor, chat → chiffres déclarés, marqués « déclaré ») ; le témoin du micro-test a ~11 appels relevés à la main, pas de trace.

## refs.py brouillon 3 — fond de page (tranché par Junior 20/12 18h31)
Règle : fond = conteneur opaque le plus profond couvrant ≥ 80 % du viewport (html, body, .app…) ; contrôle par grille dense 12 × 20 de la part d'écran où ce fond est visible : < 15 % → vote de la grille dense (sections opaques empilées) ; 15-40 % et la grille dit autre chose pour la crème → fond_creme NON VÉRIFIÉ (pas d'inversion). La grille de 6 points est affichée quand elle voit autre chose.
| Page | 390 px | 1440 px |
|---|---|---|
| Run 26 | #f4f0e8 (.app ≥ 80 %), grille #1f1d1a affichée → fond_creme présent (avant : #1f1d1a, crème ratée) | #e7e0d2 (body, bureau autour de la maquette), crème aussi |
| fixtures/fond-carte.html (body crème, carte sombre 70vh) | crème visible 20 %, grille sombre → fond_creme NON VÉRIFIÉ, code 2 | idem |
| fixtures/fond-sections.html (sections sombres empilées sur body crème) | grille, recouvert à 100 % → #101418 | idem |
| copilot.money / honeydue.com / tricount.com | #ffffff / #ffffff (visible 38 %) / #ffffff (grille) | #ffffff / #000000 / #ffffff |
- Verdict D35 de Run 26 contre ses 3 références inchangé aux deux largeurs : fond_creme, rouille_terracotta, serif_titre absents → inversion, code 1.
- Seuils 80 % / 15 % / 40 % = hypothèses, à caler sur les références du banc.

## medianes.py brouillon 1 — médiane des références (D16, feu vert de Junior 20/12 18h37)
Enveloppe sans modifier DG : V1.8 parcours.mesures_page (mesure de verifier --refs : tailles, couleurs de texte, page entière) + JS de Reverse_2 decompose.py (axes d'alignement). Page et références mesurées par le même instrument, même largeur. --origine-refs agent → seuil plafonné à 5 tailles / 4 couleurs ; humain → médiane telle quelle. Référence illisible → nommée NON VÉRIFIÉE, médiane PARTIELLE annoncée, code 2 ; aucune lisible → repli 5 / 4, axes non fixés, code 2. Toujours alerte (contre-version réduite), jamais bloquant. porte.py accepte --seuils T,C (défaut 5,4 sans références).
| Cas | Seuils | Résultat | Code |
|---|---|---|---|
| Run 26 (1440) vs copilot / honeydue / tricount, agent | médiane 12 tailles / 5 couleurs → plafonnée 5 / 4 ; axes 17 | 6 tailles, 5 couleurs → 2 alertes | 1 |
| idem, humain | 12 / 5 / 17 | aucune alerte | 0 |
| Run 26 vs tricount + honeydue + URL morte, humain | partielle 2/3 : 8 / 4,5 / 10 | 1 alerte (5 couleurs) + NON VÉRIFIÉ | 2 |
| Run 26 vs 2 références illisibles, agent | repli 5 / 4, axes non fixés | 2 alertes + NON VÉRIFIÉ | 2 |
| Sans DG (390) vs Run 26, humain | 6 / 5 / 5 | 11 tailles, 13 couleurs, 13 axes → 3 alertes | 1 |
- Le plafond agent change le verdict sur Run 26 (2 alertes contre 0) : une référence chargée (copilot.money, 18 tailles, 31 couleurs) aurait couvert le bruit du rendu.
- Limites : (1) axes d'alignement comptés sur la page entière : une longue landing (copilot 53 axes) face à un écran d'app court n'est pas comparable → même biais landing vs app que refs.py, à lire au banc ; (2) deux instruments pour les tailles/couleurs : porte.py compte 6 couleurs sur Run 26 à 390, mesures_page 5 à 1440 ; sans DG 15 tailles (porte) contre 11 (mesures_page, entiers arrondis) → à unifier avant le banc, sinon un seuil médiane est comparé à une autre mesure ; (3) decompose.py n'est pas dans le zip V1.8 : chemin --decompose (branche claude/chat-session-bfv0no, claude/suivi/Reverse_2/decompose.py), sinon axes NON VÉRIFIÉS.

## mesure.py — instrument unique au premier écran (tranché par Junior 20/12 18h43)
porte.py (brouillon 4) et medianes.py (brouillon 2) comptent avec la même fonction mesure.premier_ecran : éléments dont la boîte coupe 0..100vh, page non défilée ; tailles arrondies au px entier ; couleurs de texte converties en #rrggbb par canvas (format non converti → NON VÉRIFIÉ) ; axes = bords gauches groupés à 8 px portant ≥ 3 textes (règle de decompose.py) ; texte masqué pour lecteur d'écran exclu. Fenêtre 844 px (390) / 900 px (1440). DG non modifié ; medianes.py n'appelle plus parcours.mesures_page ni decompose.py.
Traçabilité — écart avec la mesure V1.8 (parcours.mesures_page, page entière, utilisée par verifier --refs) :
| Page | Largeur | V1.8 page entière (tailles / couleurs / axes decompose) | mesure.py premier écran |
|---|---|---|---|
| Run 26 | 1440 | 6 / 5 / 5 | 6 / 6 / 6 |
| copilot.money | 1440 | 18 / 31 / 53 | 7 / 4 / 0 |
| honeydue.com | 1440 | 4 / 4 / 3 | 3 / 1 / 1 |
| tricount.com | 1440 | 12 / 5 / 17 | 6 / 4 / 1 |
| Sans DG | 390 | 11 / 13 / 13 (porte.py ancien : 15 tailles / 13 couleurs, valeurs CSS non arrondies) | 9 / 9 / 5 |
| Run 26 | 390 | — (porte.py ancien : 6 / 6) | 6 / 6 / 6 |
Résultats avec l'instrument unique :
| Cas | Seuils | Résultat | Code |
|---|---|---|---|
| Run 26 (390) vs copilot / honeydue / tricount, agent | médiane 5 / 4 ; axes non fixés (médiane 1) | 6 tailles, 6 couleurs → 2 alertes ; axes NON VÉRIFIÉS | 1 |
| Run 26 (1440), humain | 6 / 4 ; axes 1 avant garde-fou | 2 alertes | 1 |
| Sans DG (390) vs Run 26, humain | 6 / 6 / 6 → --seuils 6,6,6 | 9 tailles, 9 couleurs → 2 alertes ; porte.py --seuils 6,6,6 donne les mêmes chiffres | 1 |
| Run 26 vs Run 26 + URL morte | partielle 1/2 | aucune alerte + NON VÉRIFIÉ | 2 |
| Run 26 vs référence illisible | repli 5 / 4 | 2 alertes + NON VÉRIFIÉ | 2 |
- Garde-fou ajouté : médiane d'axes < 2 (landings centrées au premier écran : copilot 0, honeydue 1, tricount 1) → axes non comparables, NON VÉRIFIÉ, pas d'alerte. Le biais landing vs app reste sur les axes ; il disparaît avec des références d'app (captures d'écran d'app, pas de landing).
- Run 26 : porte.py et medianes.py donnent maintenant les mêmes chiffres (6 / 6 à 390). Régression : piège mini-run-01 toujours 3 débordements, rayons.html toujours 1 faux.
- Le premier écran baisse fortement les comptes des landings (copilot 18 → 7 tailles) : la médiane devient plus sévère, d'où des alertes même en références humaines sur Run 26. À lire au banc.

# porte.py brouillon 5 (20/12 ~22h30) — milliers (D20/D32)
Montants suivis ou précédés d'une devise (FCFA, XAF, XOF, €, $, £, CHF, MAD…) ; années et mesures ignorées.
| Page | Bloquants | Alertes | Code |
|---|---|---|---|
| fixtures/milliers.html (« 9375 » parmi « 120 000 ») | Milliers hétérogènes | 0 | 1 |
| fixtures/milliers-corrige.html (U+00A0 partout) | 0 | 0 | 0 |
| Z, palier 1 (dg-hark/ecran-accueil.html) | 0 | séparateur quasi invisible, 2 montants, pire 0,09 em (U+202F, Manrope) | 0 |
| piège corrigé, rayons.html | inchangés | inchangées | inchangés |
- Hétérogène (groupé et non groupé mêlés, ou deux familles de séparateurs) = fait local déterministe → bloquant. Largeur rendue < 0,12 em → alerte (seuil heuristique).
- Diagnostic corrigé : fr-FR groupe bien 4 chiffres dans Chromium 161 ; le « 9375 » de Z vient de la police, pas de toLocaleString.

# porte.py brouillon 5.1 (20/12 ~22h35) — fusion avec la version de Junior (décision « Oui », 22h29)
Gardé : brouillon 5 (bloquant si hétérogène, alerte si séparateur < 0,12 em). Repris de la version de Junior : unités km, kg, m², %, pts, pers (+ CAD) ; exclusions N°, id, # et années 1900-2099 hors devise.
| Page | Résultat |
|---|---|
| fixtures/milliers-unites.html (téléphone, N° 1234567, id 8800, « 2026 pts », 12 500 km, 1250 kg) | bloquant sur 1250 kg vs 12 500 km seulement |
| téléphone + commande + 9375 FCFA seul | rien |
| milliers.html / corrigé / Z / rayons.html | inchangés (bloquant / rien / 1 alerte / 1 alerte) |
Écarté de la version de Junior : condition toujours vraie (`length >= 4`) qui comptait tout nombre groupé, téléphone compris ; nombres de 6 chiffres sans unité comptés.

# porte.py brouillon 5.2 (20/12 ~23h) — signaux V1.8 branchés (D37)
porte.py appelle `parcours.py finition` (V1.8, lecture seule) et n'en garde que deux gestes. « Habillage de gabarit » donne une alerte. « Typographie fine » sort en « À CORRIGER (outil, étape 4, non compté) ». Il dépend de numpy et pillow (preparer.sh les installe). Échec → NON VÉRIFIÉ.
| Page | Effet |
|---|---|
| fixtures/gabarit.html (3 sur-titres capitales, 01/02/03, 3 flèches, « ... ») | alerte gabarit ; typo à corriger |
| Z, palier 1 | 2 alertes (milliers fins + 7 points médians) → œil séparé déclenché en STANDARD (avant : 0 alerte au test de fumée) ; typo à corriger (2 ponctuations hautes) |
| piège corrigé | typo à corriger (1) ; 0 alerte |
