# Inventaire pièces 5 (Direction) et 6 (Construction), 29/12/2026
Base : architecture v3.2 (D71) + constitution v1.4 (consigne Studio 3-5). Dépôt lu sans modification (branche carnet-hark). Abréviations : C = _carnet_hark/, V = /tmp/v18/.

## A. Éléments trouvés

### Pièce 5, Direction
1. Déclaration « toute IA » estimée par l'agent : « un agent ne voit pas sa propre modale » (V/design/direction/diriger.md:216). Preuve : rangs et % faux, « même idée 3-4 fois » (C/1-vivant/carnet.md:129, D37). → ADAPTER : rendre la version toute IA par un vrai appel au modèle seul (« modale empirique », carnet.md:129), puis la relever avec refs.py ; les trois lignes écrites viennent après.
2. Liste datée des marqueurs (fond_creme, accent_terre, serif_titre, mono, surtitre…) avec échéance 2027-04 : « un marqueur nomme la modale ; il n'interdit rien » (C/1-vivant/dg-v4/convergence.md:3). Mesurée par refs.py (C/…/outils/refs.py:1-17, recette RÉUSSIE). → PRENDRE comme liste de clichés déclarée d'avance.
3. Habillage de gabarit et marques de démonstration, sous forme symptôme → geste (V/design/savoir/composition.md:68-69). Non prouvé. → PRENDRE dans la consigne de l'agent séparé.
4. « Un vrai produit d'abord » : le genre se reconnaît, l'idée vit dans la marque, le contenu et le détail (V/design/direction/standard.md:25). → PRENDRE comme définition de « l'ordinaire bien fait ».
5. Armes égales et modale défendue : « une modale bâclée est une victoire facile » (diriger.md:224 ; C/…/fiches/direction.md:24-29). Non prouvé. → PRENDRE.
6. planche.py, signal de page plate : « nettement plus plate… une question, pas un verdict » (V/scripts/planche.py:15, 27). Seuil [À ADAPTER], non prouvé. → PRENDRE et le copier dans dg-v4/outils (seule une copie existe, dans 3-preuves/bancs/etape7/planche.py).
7. Les deux questions de la planche : « laquelle passe pour un produit fini de son genre, laquelle se distingue sans cesser de l'être » (diriger.md:224). → PRENDRE comme consigne du choix.
8. Phrase d'idée et test du concurrent : « Sur cette page, [élément] devient [dispositif] » (C/…/fiches/i3-studio.md:7-8). Banc palier1 dg-i3 : Z+I3 > Z. → PRENDRE, une phrase par écran.
9. Divergence sur au moins 2 des 7 dimensions, dont une de structure (C/1-vivant/propositions/architecture-ideale-2026-12-27-soir.md:70 ; D46). → PRENDRE.
10. Garde-fou anti-cosmétique : « esquisses comparées en niveaux de gris… si elles se ressemblent, en refaire une » ; l'œil neuf nomme l'idée de chaque esquisse (idéale:65, 71). Non prouvé. → PRENDRE.
11. amplitude.py : distance palette, typo et charpente entre pages (C/3-preuves/bancs/etape7/amplitude.py:3-7). Outil de banc. → ADAPTER : appliqué aux 3 écrans, il signale une distance trop faible avant le choix.
12. Déclaration en 9 lignes, « vue ou non vue », avec la relecture « contre la page que tu produirais pour n'importe quel brief semblable » (diriger.md:240-258). Coupée en 5 lignes par D36 (C/4-archives/carte/coupes-direction.md:26). → ADAPTER : 6 lignes, voir C.
13. Prompt voisin : « même brief changé d'un mot… même charpente → révise » (C/…/fiches/charpente.md:29). Hypothèse du bras B, perdant au banc 7. → ADAPTER : il devient un contrôle de l'agent séparé, pas une règle de l'agent.
14. parcours.py critique / oeil.py : images seules, consigne de DA senior, « trois changements… vérifiables » (V/scripts/parcours.py:1906-1911 ; C/…/outils/oeil.py:1-12). → ADAPTER pour le choix entre 3 écrans.
15. Preuve Terrific : 3 axes, dont l'ordinaire (205 s, environ 13 appels) ; Junior ne garde « aucune piste telle quelle », le produit est absent alors que les packshots étaient fournis, et Fraunces est choisi avec une « raison post hoc » (C/3-preuves/bancs/etape11-chemin-studio/terrific/RESULTATS.md:9, 24-25 ; choix.txt:1-11). Fraunces fait partie des polices de gabarit de la vague 4 (V/design/savoir/gout-et-tendances.md:56). → Preuve que trois lignes écrites n'empêchent pas le cliché.
16. B7d, 4 esquisses en DIRECTION complète : 3,93× le coût, planche non jugée ; œil séparé tenu par le même agent, « indépendance NON VÉRIFIÉE » (C/3-preuves/bancs/etape7/lot2-atelier/resultats-B7d/checkpoint.md). → LAISSER le format à 4 esquisses (cher, non prouvé).
17. parcours.py tirage (diriger.md:217). → LAISSER : profil tiré au hasard (inventaire-reste § 2).

### Pièce 6, Construction
18. Contrat de style : « 4 à 6 couleurs nommées par rôle, une police et sa raison… compare le rendu au contrat » (charpente.md:28). WebWeaver annonce 45 → 90 %, source non ouverte (C/2-sources/lectures-2026-12-27/sources.md:148, 287). Hypothèse du bras B, perdant au banc 7. → ADAPTER : le contrat vit dans :root (v3.1 figée:11) et se vérifie par outil.
19. « Vérifier la dérive est mécanique et peu coûteux : sa place est dans la boucle » (sources.md:295). → PRENDRE.
20. plan-d62:54 : « ajouté au détecteur (couleurs et polices rendues absentes du plan) ». Rien de tel dans detecteur.py. → trou à combler.
21. mesure.py : couleurs de texte converties par le navigateur ; porte.py : plafond de 4 couleurs, une famille de teinte OKLCH pour la marque, data-accent-role (C/…/outils/mesure.py:1-10 ; porte.py:8-14). → PRENDRE comme base de contrat.py (conversion canvas réutilisée).
22. États : « passe en revue huit états et garde ceux qui comptent ici » (C/…/fiches/etats-formulaire.md:6) ; « ne pas fabriquer tous les états possibles » (V/design/savoir/composition.md:65). → PRENDRE.
23. porte.py imprime « NON SIMULÉ : état vide, chargement, erreur, hors ligne » (porte.py:655), alors que la décision du 19/12 dit « porte vérifie les états critiques » (carnet.md:139). → trou.
24. Terrific : états testés par script (mouvement réduit, menu Échap, vide, sans JS, erreur, chargement ; bulletin.md:9). Prouvé une fois. → PRENDRE comme liste minimale.
25. Mouvement réduit : check_render compte une animation infinie comme RETURN, et une finie comme réserve (V/design/produit/plancher.md:61, 101, 108), via la porte. → PRENDRE (déjà en machine).
26. Recette moment-orchestre : « défini seulement sous prefers-reduced-motion: no-preference : sans préférence, tout est visible et à sa place » (V/references/recettes.md:87-92). → PRENDRE comme gabarit par défaut.
27. Variables de durée et de courbe dans :root (C/1-vivant/dg-v4/reserve-v18.md:339). → PRENDRE dans le contrat.
28. techniques.md:13, 19 : « l'état, la conséquence et l'accès restent ; seule la transition se réduit » ; une capture fixe ne prouve pas la fluidité. → PRENDRE.
29. Tokens W3C DTCG (V/design/savoir/systeme-de-design.md:15). → LAISSER : pas de fichier en plus (v3.1:11).

## B. Trous
- Aucun texte ne distingue « toute IA » (le cliché) de « l'ordinaire bien fait » (la convention du genre au niveau d'un studio). Risque : rendre le cliché comme ordinaire (Terrific, choix « aucune »).
- Pas de copie de planche.py dans les outils ; pas de consigne de choix pour 3 écrans ; pas de règle si l'agent séparé est indisponible (0/18 en V1.8, carnet.md:131 ; B7d).
- La matière nommée par écran n'est contrôlée par rien (défaut 3 de Terrific).
- Le contrat de style est absent de la constitution v1.4 et n'a aucun contrôle.
- Aucun moyen convenu d'afficher un état pour le capturer.
- Le budget de l'étape 3 n'est pas mesuré au harnais en autonome.

## C. Propositions
### C5, consigne Studio, étape 3 (à coller)
3a. Rends d'abord la version toute IA : le même brief donné au modèle seul, sans cette consigne, un premier écran à 390 et 1440. Lance `refs.py` dessus ; écris en trois lignes ses clichés (relevés et vus). Elle n'est pas une piste.
3b. Rends trois premiers écrans, même contenu, à armes égales. A, l'ordinaire bien fait : la convention du genre tenue comme un bon studio, sans les clichés de 3a. B et C : chacun diffère de A sur au moins deux dimensions, dont une de structure. Chaque écran porte une carte de 5 lignes, en mots vérifiables sur capture :
IDÉE — « Sur cette page, [fait du sujet] devient [dispositif] » (le test du concurrent passe).
AXE — les dimensions qui changent par rapport à A.
MATIÈRE — les pièces utilisées ; une pièce forte non utilisée, et pourquoi.
REFUSE — le cliché de 3a qu'il écarte.
MOBILE — ce que devient l'idée à 390.
3c. `planche.py` + `amplitude.py` : une page plate, ou deux écrans trop proches (y compris en gris), se reprend une fois.
4. Le choix est fait par un agent séparé : il reçoit la planche dans un ordre tiré au hasard (X/Y/Z), les références et le brief, mais pas les cartes. Il nomme l'idée de chaque écran (deux idées identiques → un écran à refaire), puis répond : lequel passe pour un produit fini de son genre ? lequel se distingue sans cesser de l'être ? A gagne si aucun ne le bat. Sans agent séparé : contexte neuf, juge faible déclaré.
Budget : environ 4 rendus d'un écran + 1 appel de juge, à mesurer au harnais (référence Terrific : 205 s, environ 13 appels sans 3a ni juge).

### C6, construction (à coller dans l'étape 5)
5. Écris d'abord le contrat dans `:root` : couleurs par rôle (4 à 6), familles avec leur raison en commentaire, échelle de tailles, espaces, rayons, durées. Hors de :root, aucune valeur littérale de couleur, de police ou de durée. Construis les états applicables (chargement, vide, erreur, contenu long, sans JS ; liste de etats-formulaire#etats), chacun atteignable par `?etat=NOM`. Le mouvement n'existe que sous `@media (prefers-reduced-motion: no-preference)`. Une ligne MOUVEMENT : un moment orchestré, ou « aucun » avec sa raison.

Outil `contrat.py PAGE` (alerte, jamais bloquant) :
(1) statique : littéraux de couleur, police ou durée hors :root ;
(2) rendu, à 390 et 1440 et pour chaque `?etat=` : chaque couleur calculée (texte, fond, bordure, fill/stroke) appartient à l'ensemble des valeurs de :root résolues par canvas (ΔE OK < 2, alpha ignoré) ; les familles rendues sont incluses dans les familles déclarées (CDP, comme refs.py) ;
(3) captures des états, et prefers-reduced-motion: reduce sans animation > 10 ms.
Il mesure la cohérence, pas le fini ; essai avec et sans, à 0 bloquant (v3.1:29).

## D. Conflits
1. Nombre et forme des esquisses : v1.4 Studio 3 demande 3 écrans à 390 et 1440 dont l'ordinaire ; V1.8 (diriger.md:209, 224) et D36 demandent la modale + 3 esquisses, à 390 seulement pour un produit d'abord mobile.
2. « Toute IA » et ordinaire : carnet.md:40 sépare la modale IA de la convention du genre ; V1.8 les confond dans MODAL.
3. Qui choisit : V1.8 « ce choix est celui de l'agent » (diriger.md:224) ; D35 inverse automatiquement vers les références ; v1.4 Studio 4 confie le choix à un agent séparé. D35 doit devenir une donnée pour le juge.
4. Contrat de style : présent dans v3.1:11, absent de v1.4 ; hypothèse du bras B perdant au banc 7, que D62 voulait retirer ; plan-d62:54 le dit versé au détecteur, ce qui est faux.
5. « Tous les états » (v1.4 Studio 5) contredit « ne pas fabriquer tous les états » (composition.md:65) : écrire « tous les états applicables ».
6. Décision « porte vérifie les états » (carnet.md:139) contre porte.py:655 « NON SIMULÉ ».
7. Emplacement vide et visible (consigne-pistes.md:10 ; idéale:73) contre v1.4 règle 1, « compose sans ».
8. Déclaration en 9 lignes (V1.8) contre 5 lignes (D36) : la carte de C5 tranche à 5 lignes pour l'écran, et :root porte le reste.
9. Le mouvement réduit n'est pas dans le texte lu de v1.4 : il n'est couvert que par la machine.
