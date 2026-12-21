# Test agent neuf — techniques.md v1, chaque section lue seule (cœur SKILL.md pour les renvois)
1. methode — carte de quartier, site de restaurant : Je cherche la méthode (`read_route.py --trouver "carte"`, puis doc officielle datée), j'essaie isolément et je capture à 390 et 1440 px.
- Base sans dépendance : adresse en texte + lien vers une carte externe + image statique ; carte interactive en couche ajoutée.
- La bibliothèque n'est pas installée d'office : je la propose ; tuiles réseau → je dis « sans réseau » si l'essai échoue.
À REPRENDRE (léger) : « Une nouvelle dépendance dans le livrable demande l'accord de la personne » contredit le cœur « Ne pose aucune question avant de construire » / « n'attends pas de réponse ». Et « bibliothèque lourde pour un effet simple » : une carte est-elle un « effet » ? Correction : « Sans accord, livre la version sans dépendance et propose la dépendance comme contre-version au checkpoint. »
2. mouvement — salon de coiffure (vitrine), titres qui glissent : Titres en `transform`+`opacity`, ≤ 400 ms, décélération à l'arrivée, déclenchés à l'entrée de chaque section ; bandeau photo fixe.
- Cascade éventuelle : 30-60 ms, 3 à 5 éléments ; `prefers-reduced-motion` : titres affichés d'emblée.
- Je garde ce glissement comme l'un des deux effets expressifs, rien d'autre d'animé.
À REPRENDRE (léger) : « Deux effets expressifs au plus par page » — j'ai deviné qu'un même motif répété sur 6 sections compte pour un. Correction : « Un effet = un motif, quel que soit le nombre d'occurrences ; le contenu reste visible si le script ne tourne pas. »
3. transition — panneau « Filtres » depuis le bas, refermé pendant l'ouverture : État ouvert/fermé correct sans animation d'abord ; `transform: translateY` ensuite ; bouton Fermer en plus du geste.
- Tap rapide : l'animation de fermeture part de la position courante, l'ancien rappel d'ouverture ne rouvre rien.
- J'éprouve : nominal, répétition rapide, inversion, annulation, mouvement réduit (vidéo, pas capture fixe).
À REPRENDRE (léger) : focus deviné. « un filtre ou une bascule garde le focus sur son contrôle » ne dit pas où va le focus d'un panneau. Correction : « Panneau : focus dans le panneau à l'ouverture, retour sur le bouton déclencheur à la fermeture, Échap ferme. »
4. perf-a11y — compteur « 12 480 clients » qui s'incrémente en continu : Section seule : `sr-only` « 12 480 clients », chiffres animés `aria-hidden`, pause hors écran et onglet caché, bouton Pause (boucle > 5 s).
- Sous mouvement réduit, valeur finale fixe ; séparateur U+00A0 (cœur §4).
- Mais le chiffre qui monte sans donnée derrière simule une activité en direct.
À REPRENDRE (bloquant) : la section rend propre ce que le cœur interdit — « Aucun faux signe de preuve. » ; rien dans la section ne le rappelle. Correction : « Un compteur qui s'incrémente sans source de données réelle est un faux signe de preuve : valeur fixe datée, ou flux réel cité. »
5. optique — en-tête collant semi-transparent sur un article, icônes de partage : « jamais au-dessus d'un contenu dense qui défile sous des libellés (liste, texte) » → pas de `backdrop-filter` : en-tête opaque + filet 1 px.
- Icônes : trait unique, `viewBox`, `currentColor`.
- Boutons de partage icône seule : j'ajoute un `aria-label` (deviné).
À REPRENDRE (léger) : « `aria-hidden="true"` quand elles doublent un libellé » ne couvre pas l'icône seule. Correction : « Icône seule : nom accessible sur le bouton, SVG `aria-hidden`. »
6. mobile-natif — app SwiftUI de rendez-vous : Primitives natives : NavigationStack/retour, Dynamic Type, libellés d'accessibilité, Réduire les animations ; cibles ~44 pt.
- Preuve : capture du simulateur ; checkpoint : « porte.py ne s'applique pas ».
- Je n'ai pas de simulateur ici : je devine que le rendu est NON VÉRIFIÉ.
À REPRENDRE (léger) : « la preuve est une capture d'émulateur ou d'appareil » sans cas « aucun émulateur », et le cœur §5 dit « Rends dans un navigateur ». Correction : « Sans émulateur : code livré, rendu NON VÉRIFIÉ, prochaine preuve nommée ; l'étape navigateur du cœur ne s'applique pas. »
7. hors-web — 10 diapositives pour un investisseur : Médium : diapo 16:9 ; je construis en HTML/PDF ou fichier .pptx selon l'outil disponible ; repli : PDF.
- Preuve : capture de chaque diapo à la taille réelle ; projection NON VÉRIFIÉE, prochaine preuve = essai projeté.
- Le mode (cœur §1, « convaincre » × créer) n'est ni vitrine ni texte : je choisis DIRECTION, deviné.
À REPRENDRE (léger) : le print a ses idiomes, la présentation aucun ; « capture d'appareil, émulateur, épreuve print, vidéo d'interaction » ne cite pas la diapo. Correction : « Présentation : format fixé (16:9), capture de chaque diapo à 1920×1080, export PDF + source, `porte.py` ne s'applique pas. »
Jargon restant : « FLIP » ; « savoir V1.8 installé avec le cœur » ; « `check_render.py` » (le cœur dit `porte.py`) ; « route `SAVOIR/CRAFT/CFT-03` » ; « levier récent » ; « `--accent-text` » ; « viewport dynamique, zones sûres » ; « (D51, proposé) » ; « extraits retenus par Junior ».
Verdict : utilisable seule pour 6 cas sur 7 avec retouches légères ; un bloquant (4 : la fiche perfectionne un faux signe de preuve sans renvoyer au cœur).
