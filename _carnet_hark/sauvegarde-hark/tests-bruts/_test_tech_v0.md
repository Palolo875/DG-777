# Test agent neuf — fiche techniques.md v0 (lus : fiche + SKILL.md seulement)

1. methode — grain + texte évidé. Je cherche avant de coder : savoir du système, puis MDN daté (grain SVG `feTurbulence` en calque, évidé `background-clip:text`), essai isolé capturé à 390/1440. Repli : texte plein lisible hors `@supports`. Pas de lib.
→ À REPRENDRE (léger). « `python3 scripts/read_route.py --trouver "terme"`, paquet V1.8 » : `--trouver` absent du cœur (qui dit `read_route.py CODE`), « paquet V1.8 » non défini. Le cœur route « texte sur image→SAVOIR/CRAFT/CFT-03 », la fiche non. Correction : renvoyer à CFT-03 et donner une seule syntaxe ; « largeurs utiles » → « 390 et 1440 px (cœur §5) ».

2. mouvement — accueil budget. Carte : opacity+translateY 200 ms ; barre : `transform: scaleX` 250 ms ease-out ; cascade 40 ms. Réduit : valeurs finales directes.
→ À REPRENDRE (léger). « 3 à 5 éléments au plus » face à 8 catégories : rien ne dit quoi faire des 3 restantes. Et « aucun sur un outil » + « une action répétée sans cesse ne s'anime pas » : l'accueil d'une app de budget est un outil ouvert chaque jour, faut-il tout couper ? Correction : « au-delà de 5, le reste arrive en un bloc avec le 5e ; un écran ouvert à chaque session s'anime au premier affichage seulement ».

3. transition — Mois/Semaine : état juste d'abord, puis FLIP des lignes conservées. Glisser : position écrite au `pointermove` par image, seuil, retour depuis la position courante.
→ À REPRENDRE (léger). « Changement de vue : `document.startViewTransition()` [...] focus posé sur le nouveau `<h1>` » : un segment Mois/Semaine est-il une « vue » ? Déplacer le focus vers le h1 casserait le contrôle. Le glisser-supprimer n'a ni alternative sans geste ni annulation. Correction : « vue = navigation ; un filtre garde le focus sur le contrôle » ; « tout geste a un bouton équivalent ; une suppression offre Annuler ».

4. perf-a11y — phrase en `sr-only`, lettres `aria-hidden`, pause via IntersectionObserver + `document.hidden`, DPR ≤ 2, WebGL nu (sans moteur 3D) ou canvas 2D.
→ À REPRENDRE (léger). « Un effet continu se met en pause hors écran [...] et quand l'onglet est caché » : rien sur la boucle visible ni sur reduced-motion pour la boucle. Correction : « un mouvement en boucle > 5 s offre un bouton Pause ; sous reduced-motion, titre fixe et fond figé ».

5. optique — onglets en verre + repli opaque ; ombres à 2 couches ; liens en `--accent-text` assombri. #e8a33d sur blanc = 2,16:1 (mesuré) → texte #9a5f0a (5,23:1), #e8a33d gardé en fond, `data-accent-role="marque"`.
→ À REPRENDRE (léger). « jamais derrière un texte de lecture dense » : sens de « derrière » ambigu (le libellé sur le verre, ou la liste qui défile dessous ?). Liste de transactions = dense ? Correction : « jamais sur un fond qui fait défiler du texte dense sous des libellés ; sinon flou fort + voile ≥ 4,5:1 ».

6. mobile-natif — Flutter : Material 3, retour Android, `textScaler` respecté, `Semantics`, `MediaQuery.disableAnimations`, cibles 48 dp. Capture d'émulateur, sinon NON VÉRIFIÉ.
→ À REPRENDRE (léger). Le cœur : « Rends dans un navigateur et capture : 390 px » et `porte.py --mode app|site` ; mouvement et transition sont écrits en CSS (« N'anime que `transform` et `opacity` »). Aucune équivalence pour le natif. Correction : une ligne « en natif, la règle s'applique aux primitives de la plateforme ; preuve = émulateur ; porte.py non applicable, à dire ».

7. hors-web — affiche A3 : mode DIRECTION (cœur), planche de 4 esquisses, PDF A3 vectoriel.
→ À REPRENDRE (bloquant). « épreuve print » est demandé, mais aucun repère de fabrication (fond perdu, CMJN, 300 dpi, PDF/X, texte minimal à distance). La route « non-web→SAVOIR/TECH/Traduire » n'est pas résumée ici. Le §5 du cœur (390/1440, porte.py) ne s'applique pas. Correction : 3 lignes print (fond perdu 3 mm, profil CMJN de l'imprimeur, images ≥ 300 dpi à la taille) + « porte.py non applicable : NON VÉRIFIÉ jusqu'à l'épreuve ».

## Jargon non défini (mot pour mot)
« paquet V1.8 » · « levier » · « garde la direction lisible » · « effets expressifs » · « texte cinétique » · « FLIP » (seulement esquissé) · « filet de 1 px » · « accent de fond » · « extraits retenus par Junior » · « Etalons Design.md » · « preuve propre au médium » · « rétrograde pas silencieusement la décision » · « CAPACITY » · « viewport dynamique », « zones sûres » · « SAVOIR/TECH ».

Verdict : sur le web, la fiche se suit seule. Six points sont légers (seuils sans conduite au-delà, termes ambigus). Le seul bloquant est le print : la fiche demande une preuve mais ne donne aucun repère de fabrication.
