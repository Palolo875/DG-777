# Journal des changements

Les changements visibles de Design Governance, par version publique. Le détail de ce que contient la version en cours est dans [la fiche de version](maintenance/versions.md) ; ce qui est vérifié, et ce qui ne l’est pas, aussi.

## V1.8.0 — 26 novembre 2026

Révision interne `R2026-11-25k`. Cette version complète la couche de construction : le mouvement d'une interface, le détail des données, la lumière. Aucune mesure sur des rendus ne l'accompagne encore.

### Ajouté

- **Recette `mouvement-interface`** : durées et courbes par rôle, survol et appui sans déplacer la cible, échelonnement borné, transition de vue avec repli, mouvement réduit respecté.
- **Recette `donnees-detail`** : chiffre principal et son écart, une valeur distinguée avec sa bulle et son annotation, parts au reste hachuré qui recoupent le total, courbe miniature.
- **Recette `lumiere-verre`** : une seule zone de lumière, verre dépoli avec repli presque opaque, halo derrière la seule action principale, image qui s'efface vers le texte.

### Changé

- La recette `matiere` donne l'ordre d'un fond de matière : formes, flou, texture, puis fondu vers la zone de lecture.
- `SAVOIR/STATE` (« Mouvement »), la recette `graphique` et « Construire une atmosphère » renvoient aux nouvelles recettes.

## V1.7.0 — 26 novembre 2026

Révision interne `R2026-11-25j`. Cette version ajoute la couche de construction qui manquait : composer, détailler les composants, retenir. Aucune mesure sur des rendus ne l'accompagne encore.

### Ajouté

- **Six recettes de grille** (modulaire, colonnes, radiale, hiérarchique, ligne de base, axiale) : squelette de code, proportions, adaptation mobile, usage en page, application et affiche, pièges. Chaque fiche de `BIBLIOTHEQUE/GRID` nomme sa recette ; le tirage annonce celle de la grille tirée.
- **Quatre techniques pour sortir de la boîte** : superposition, découpe et masque, fond perdu, grille rompue.
- **Recette `details-composants`** : ombres en deux couches, bords semi-transparents et teintés, états plus contrastés que le repos sans déplacer la cible, contour d'image de 1 px, marge d'icône, cibles de 44 px, coins en superellipse.
- **Retenue mesurable** : signal des couleurs de texte (dès 5) ; ligne « Retenue du système » dans la finition ; `verifier --refs` compare aussi tailles, couleurs de texte, échelle et mots au premier écran, et nomme l'écart du double.

### Changé

- Le signal des tailles de texte part à 6 (au lieu de 10) ; une échelle restreinte, en quelques paliers, est décrite dans `SAVOIR/TYPE`.

## V1.6.1 — 26 novembre 2026

Révision interne `R2026-11-25i`. Correctif : le niveau professionnel vaut pour tous les rendus, pas seulement pour les sites.

### Changé

- **Un vrai produit d'abord** vise le rendu dans son médium (page, application, composant, affiche, identité, invitation…) ; une métaphore qui déguise tout l'objet est un gadget, sauf si le brief l'appelle.
- Le « test du vrai site » devient le **test du produit fini** : passe-t-il pour un produit fini de son genre, livré par un bon studio ?

## V1.6.0 — 26 novembre 2026

Révision interne `R2026-11-25h`. Cette version remet le niveau professionnel avant l'idée : la page doit passer pour celle qu'un bon studio livrerait, pas pour une démonstration de concept. Aucune mesure sur des rendus ne l'accompagne encore.

### Ajouté

- **Un vrai produit d'abord** (noyau) : le genre se reconnaît et ses conventions sont tenues parfaitement ; l'idée vit dans la marque, le contenu et le détail ; une métaphore jouée par toute la page est un gadget, sauf si le brief l'appelle.
- **La modale esquissée en vrai produit**, comme la ferait un bon studio. La planche juge laquelle passe pour un produit fini et laquelle se distingue sans cesser de l'être.
- **Le test du vrai site**, dans la fiche de `verifier` et à l'atelier.
- **Recette `emplacement-photo`** : sans photo réelle, la page se conçoit pour ses photos, avec des emplacements conçus plutôt qu'un objet codé.
- **Marques de démonstration** : `verifier` relève les libellés décoratifs en chasse fixe et les blocs inclinés ; une ligne de finition les traite.

### Changé

- Le geste qui porte l'idée est un détail, un composant, une donnée ou un cadrage, pas un déguisement de la page ; les pistes du tirage se traduisent en marque, en contenu ou en détail.
- Les contenus d'exemple se disent une fois, en pied de page ; le texte est simple d'abord.

## V1.5.0 — 26 novembre 2026

Révision interne `R2026-11-25g`. Cette version fait servir le savoir de composition, de style et de finition que les runs ne lisaient jamais. Aucune mesure sur des rendus ne l'accompagne encore.

### Ajouté

- **Deux lectures d'étape en mode DIRECTION**, servies comme le tronc (`read_route.py --etape NOM --fichier …`). L'étape ESQUISSES se lit une fois les directions écrites : tension, supports, grilles, scènes, signature, profils de style, registre. L'étape CONSTRUCTION se lit avant le premier build : gestes de finition, couleur, composition et densité, objet, sections.
- **Le tirage tire aussi une grille et un profil de style** pour l'esquisse qui en part.
- **La trace nomme la structure et le profil** de la direction gardée ; `parcours.py trace` signale leur absence en DIRECTION.

### Changé

- La règle de vitesse : le reste de la ligne d'un mode se lit sur signal, sauf ses étapes, qui se lisent toujours.

## V1.4.0 — 25 novembre 2026

Révision interne `R2026-11-25f`. Cette version met les esquisses à armes égales : la direction gardée doit gagner contre des alternatives aussi abouties qu'elle. Aucune mesure sur des rendus ne l'accompagne encore.

### Ajouté

- **Une source par piste.** Après les directions, chaque direction gardée cherche ses propres références à partir de son fait, et non de la catégorie, dont une hors du domaine.
- **Des esquisses à armes égales.** Avant la planche, chaque esquisse, la modale comprise, reçoit sa source, son geste poussé, sa voix et sa matière. `planche.py` signale une page nettement plus plate que les autres : une question, pas un verdict.

### Changé

- Les références vues avant le premier build calibrent le niveau ; elles ne donnent plus l'idée.
- Le rang du fait dit d'où vient l'idée ; comme la probabilité, il ne mesure pas sa rareté.

## V1.3.0 — 25 novembre 2026

Révision interne `R2026-11-25e`. Cette version vise des idées plus propres au sujet et une exécution moins tâtonnante. Aucune mesure sur des rendus ne l'accompagne encore.

### Ajouté

- **Cinq recettes de procédé**, tirées de ce que les rendus ont dû coder de mémoire : matière, police variable animée, réponse par courriel, ajout à l'agenda, objet mis en scène (`parcours.py recette`). Chacune règle un comportement ou un procédé, jamais une apparence.
- **La matière observée.** Avant de coder une matière, l'agent en regarde deux photos réelles ; à l'atelier, il les compare au rendu, à la même échelle : paraît-elle observée ou dessinée ?
- **L'idée tirée d'un fait de deuxième rang.** L'inventaire du sujet se classe du plus évident au moins évident ; les esquisses viennent d'un fait de deuxième rang ou au-delà, sauf si le premier gagne sur la planche. La trace dit de quel rang vient l'idée gardée ; `parcours.py trace` le relève.
- **La modale défendue.** Avant d'être écartée, la modale est défendue en une ligne (ce qu'elle ferait de mieux pour ce sujet) et esquissée sous cet angle.

### Changé

- Les probabilités des directions restent un ordre de grandeur pour diversifier ; ce qui se vérifie, c'est le rang du fait.

## V1.2.0 — 25 novembre 2026

Révision interne `R2026-11-25c`. Cette version vise des rendus plus affirmés : l'agent est aidé à **voir** son travail et à **oser** l'idée, sans rien retirer du plancher. Aucune mesure sur des rendus ne l'accompagne encore.

### Ajouté

- **Voir.** Chaque version se compare à l'esquisse retenue, sur une même planche (`parcours.py captures --version vN --contre ESQUISSE.html`) : l'idée doit s'y lire aussi vite. La lecture sans le texte se fait aussi au premier écran sur téléphone. Au test de retrait, l'élément qui porte l'idée ne part pas.
- **Oser.** L'atelier fait toujours deux variantes, l'une qui retire, l'autre qui intensifie l'élément porteur, comparées à la version sur une planche. La direction déclare l'expression attendue : sobre, affirmée ou expressive. Au noyau : « Le plancher protège ; il ne suffit pas. Le geste qui porte l'idée se pousse jusqu'au bout. »
- **Quatre signaux de finition** : texte collé au bord de la fenêtre ; élément graphique ou bord de champ sous 3:1 ; texte illisible pendant le mouvement d'entrée ; commande personnalisée sans effet au clavier.
- **Une préparation deux fois plus rapide** pour qui maintient le système (environ 8 minutes au lieu de 15), et un mode rapide d'environ 90 secondes pendant le travail (`validate_all.py --rapide`).

### Changé

- Le noyau peut atteindre 33 000 octets (31 500 auparavant) pour accueillir ces règles.

## V1.1.1 — 25 novembre 2026

Révision interne `R2026-11-15y`. Correctif issu d’une première évaluation sur deux rendus jugés à l’aveugle.

### Corrigé

- **L’atelier sur capture vaut dans tous les modes** dès que la décision visuelle est ouverte : lecture sans le texte, test de retrait, défaut dominant corrigé, puis passe de finition. Depuis la V1.1.0, il n’était dit que pour le mode direction ; un rendu en mode standard s’en est passé et en est sorti trop dense.

### Mesuré

- Sur deux objets refaits avec la V1.1.0 et comparés à la révision précédente : environ 29 % de tours et 32 % de lecture en moins. Qualité : une paire gagnée, une perdue ; rien n’est conclu sur ce point.

## V1.1.0 — 22 novembre 2026

Révision interne `R2026-11-15x`. Aucune mesure comparative de qualité n’accompagne cette version : l’évaluation sur des rendus reste à faire.

### Ajouté

- **Un noyau-index.** La skill porte les règles de chaque demande, une ligne pour chaque obligation, et l’index de toutes les sections (85) : tel signal, telle section à lire. Le détail des procédures reste servi par sa section, lue au moment utile.
- **Un passage « Sans outils ».** Sans exécution de code, l’agent lit les fichiers directement ; ce qui demande une capture ou un script est déclaré non vérifié, jamais réussi. Le guide de niveau 1 le dit aussi aux personnes.
- **Des outils plus sobres** : une image par version pendant la boucle (`parcours.py captures --version`), une vérification qui ne répète que ce qui a changé, un démarrage en une commande (`parcours.py chantier`), un sommaire en tête du tronc d’un mode.
- **Une référence générée** depuis les sources : toutes les commandes et leurs options, toutes les sections et leur sujet ([`guides/reference.md`](guides/reference.md)).
- **Une quatrième carte**, « Comment l’agent lit » ([`supports/lecture.md`](supports/lecture.md)).
- **Les fichiers du projet** : licences, ce journal, citation, guide de contribution, présentation en anglais.

### Changé

- Le noyau passe de 45 876 à 31 057 octets ; un run en mode direction lit d’office environ 16 % de texte en moins.
- Les pages d’entrée parlent en mots, sans codes internes, et toute page est à trois clics au plus du README.

### Contrôles ajoutés

- Chaque obligation reste visible au noyau, en bloc ou en ligne qui nomme sa section ; l’index cite chaque section ; aucune consigne du noyau ne suppose un second agent.
- La référence générée reste identique à ses sources ; aucune ligne des cartes ne déborde de son encadré.
- Aucun nom tiré des essais du système (brief, lieu, titre) n’entre dans le paquet.

## V1.0.0

Première version publiée. Son contenu est décrit dans [la fiche de version](maintenance/versions.md) ; les révisions internes qui l’ont suivie sont reprises dans la V1.1.0.
