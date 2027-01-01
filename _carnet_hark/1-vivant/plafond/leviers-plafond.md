# Leviers du plafond DG : liste et classement

Lecture du 1er janvier 2027 (heure de Douala). Rien n'a été écrit dans git, aucun run n'a été lancé, aucun agent cloud n'a été appelé.

**Règle suivie.** Étape 1 : uniquement l'existant, c'est-à-dire `carte-plafond.md`, `recherche-plafond.md`, `grille-plafond.md`, `chantier-plafond.md` (P1 à P4) et les fichiers qu'ils citent. Étape 2 : une recherche web seulement pour un levier nécessaire selon la grille et absent de tout l'existant.

**Chemins.** Ceux du dépôt partent de `_carnet_hark/` (copie de lecture `/workspace/lecture-plafond`, commit `b768527`). Ceux de la V1.8 partent du zip dézippé `/tmp/v18`. « Kola/B » désigne `3-preuves/bancs/test1-studio-autonome/run-1/kola/B/`.

**Statuts.** **actif** : lu ou servi dans le chemin Studio joué au test 1. **fiche à la demande** : dans `fiches/`, lu seulement si le tribunal le cite ou si l'agent le cherche. **réserve** : gardé, mais rien ne le fait lire. **V1.8** : seulement dans le zip ou dans `2-sources/v18-plafond/`. **absent** : aucun fichier ne le couvre.

**Mots.** *Crée* : le levier produit quelque chose de nouveau (une idée, un geste, une matière). *Protège* : il retire un frein ou empêche qu'on perde ce qui a été créé. *Trie* : il élimine ou choisit.

---

## 0. Ce que la lecture ajoute à la carte

Trois faits tirés des fichiers du test 1, utiles pour classer les leviers :

1. **Sur Kola, l'œil du choix a vu que l'ordinaire était interchangeable, et l'a quand même choisi.** Dans `Kola/B/oeil/choix/libre/libre.json`, l'œil écrit pour l'écran X (l'ordinaire A) « interchangeable : oui », et pour Y et Z « en partie ». Il choisit pourtant X, parce que « les trois cafés occupent une rangée de cartes où notes, torréfaction, 250 g et prix se lisent d'un coup », alors que sur Y « les coopératives sont trois aplats vides ». Le juge a donc bien vu le manque d'idée. Ce qui a décidé, c'est la règle de choix et le fait que les esquisses audacieuses étaient moins abouties. Cela renforce C3, et cela montre que « armes égales » (direction.md l.24-29) n'a pas été tenu.
2. **Les trois idées de Kola sont toutes des dispositions du premier écran.** `Kola/B/esquisses/carte.md` : A « devient une vitrine », B « deviennent trois colonnes », C « deviennent les deux moitiés ». Aucune ne porte sur l'usage (la commande), sur la voix ou sur une matière. La phrase « [fait] devient [dispositif] » a été remplie, mais le dispositif est resté une mise en page.
3. **La demande de matière de l'œil était précise et elle a été perdue.** `Kola/B/remarques-1.txt` point 1 : « Une photographie ou un dessin du café (grains, sachet ou torréfaction) qui occupe la masse principale ». Elle a été classée « changement de goût… Gardé pour le tour 2 » (`journal.md` l.31), et il n'y a pas eu de tour 2. Les lots de finition ont ensuite agrandi les noms et les prix (l.41-45).

---

## 1. Les leviers, par moment du chemin

Quatorze leviers. Pour chacun : ce qu'il fait, les critères de la grille visés (1 idée tirée du sujet, 2 idée lisible et forte, 3 un geste fort, 4 idée déclinée, 5 matière, 6 système serré, 7 voix propre, 8 présence et désir), où il existe, son statut, la preuve existante, le coût probable, le risque, et le test le moins cher sans run complet.

### Avant : brief et fouille du sujet

#### L1. Fouille du sujet : l'inventaire des faits propres
- **Ce qu'il fait.** Il liste ce qui appartient à cette maison et à aucun voisin : nom, lieu, nombres, contraintes, rituels, objets imprimés de son monde. Il sert de matière première aux idées.
- **Critères.** 1, et 7 par ricochet.
- **Où.** `1-vivant/dg-v4/fiches/i3-studio.md` l.6 (8 à 12 éléments) ; source V1.8 `/tmp/v18/design/savoir/qualite-creative.md` l.104 ; consigne Studio `Kola/B/consigne-studio.md` l.10 ; `fiches/identite.md` l.10-14 (signe : « son deuxième attribut… le plus saillant est déjà pris par tous »).
- **Statut.** Actif. Sur Kola, `sujet.md` l.3-13 reprend les 11 faits fournis.
- **Preuve.** Piste I du 25/11 (`2-sources/claude-suivi/Pistes_25_novembre.md`) : inventaire avant les pistes, « convergence 3 sur 3 ». `trouvailles.md` l.129 : « sujet.py vérifie la forme, pas la fouille ». Non mesuré comme levier isolé.
- **Coût.** Faible (texte).
- **Risque.** Un inventaire qui recopie le brief sans chercher ce qui est propre : les faits sont là, mais les idées s'accrochent aux plus évidents (sur Kola, les coopératives et les boutiques, pas les lots de 12 kg ni la torréfaction deux fois par semaine).
- **Test le moins cher.** Sur papier : à partir du brief Kola (108 octets), écrire l'inventaire et marquer, pour chaque fait, s'il servirait à une idée ou seulement à une information. Comparer aux 11 faits de `Kola/B/sujet.md`. Aucun agent n'est nécessaire si c'est fait à la main ; sinon, un seul appel.
- **Ajout (01/01/2027 10:06), sources de Junior.** Le nom et la culture du lieu : une relation connue, dite comme telle, sans rien inventer sur la maison (sur Kola, la noix de kola s'offre pour accueillir, et la maison ouvre son atelier une fois par mois). Le fait singulier absent : quand le brief n'a aucun fait que le voisin n'a pas, DG le dit ; avec un humain, il pose une seule question sur le geste ou l'histoire de la maison ; sans humain, il note « plafond limité par le brief », et la finition ne compense pas.

### Idée : produire, éliminer, juger, choisir

#### L2. Produire beaucoup d'idées écrites, et écarter les premières
- **Ce qu'il fait.** Il écrit une trentaine d'idées courtes, chacune sous la forme « ici, tel fait devient tel dispositif », avant tout visuel. Les premières, les plus probables, sont notées comme telles.
- **Critères.** 1, 2, 4 ; il ouvre aussi 3, 5 et 7.
- **Où.** Décidé en P3 (« ~30 idées tirées de faits du brief »). Dans l'existant, la production s'arrête à deux ou trois phrases : consigne Studio l.10 (« deux phrases… pour B et C »), constitution l.16 (Simple : « trois concepts dont l'ordinaire »), V1.8 diriger.md l.215 (« cinq directions »). La consigne « écarter les premières » existe sous une autre forme : `fiches/direction.md` l.7 (« Ta première idée astucieuse est la modale au second degré »).
- **Statut.** Absent comme production large. La forme de la phrase et la méfiance envers la première idée sont actives.
- **Preuve.** Aucune chez nous. Recherche déjà faite (`recherche-plafond.md` §3.2) : Wharton (27/01/2024), demander 100 idées puis les rendre « bold and different » rapproche la diversité de celle des humains ; les idées les plus fréquentes arrivent tôt. Columbia (04/11/2026) : fixation sur les premières idées. Réserve : ces travaux mesurent la diversité, pas la force, et portent sur des idées de produits ou de textes, pas sur des pages.
- **Coût.** Faible (texte seulement, un ou deux appels).
- **Risque.** Quantité sans force ; idées gadgets ; coût si on en fait une étape lourde.
- **Test le moins cher.** Sur papier, sur le brief Kola : produire 30 idées écrites, puis compter combien passent le test de l'idée de P4 (phrase « fait → dispositif », dispositif qui n'est pas une simple disposition, pas applicable au voisin, lieux possibles au-delà du premier écran). Comparer aux 3 idées de `Kola/B/esquisses/carte.md`. On regarde aussi si les idées qui passent arrivent après les dix premières.

#### L3. Diversité provoquée : tirage au sort de pistes, idée par rapprochement
- **Ce qu'il fait.** Le tirage impose deux pistes du sujet et une dimension de registre, « un hasard que le modèle ne peut pas faire converger » (`parcours.py` l.2273). Le rapprochement fait naître une forme de deux registres qui ne vont pas ensemble, à condition qu'elle dise quelque chose du produit (qualite-creative l.100).
- **Critères.** 1, 2.
- **Où.** Tirage : `/tmp/v18/design/direction/diriger.md` l.217 ; `/tmp/v18/scripts/parcours.py` l.2272-2291. Rapprochement : `/tmp/v18/design/savoir/qualite-creative.md` l.100 (la carte note 0 résultat pour « rapprochement » dans dg-v4).
- **Statut.** Tirage : V1.8, laissé (`trouvailles.md` l.55, « LAISSÉ », coût 3,93×). Rapprochement : V1.8, absent de v4.
- **Preuve.** `2-sources/claude-suivi/Reverse_1_runs_23_24.md` l.11-12 : « Le tirage est le levier le plus fort de l'idée », sur 3 runs, « probable » ; il peut être absorbé par la modale. Recherche §2.3 : chez Google Labs (02/12/2026), un tirage de thèmes donne environ trois fois plus de variété, sans gain net de préférence (35,3 % → 38,8 %). Rapprochement : aucune mesure en design web (recherche §3.2).
- **Coût.** Faible.
- **Risque.** Variété sans désir ; idée tirée au sort sans lien au sujet (le test du lien, diriger.md l.218, est prévu pour ça) ; gadget pour le rapprochement (« clin d'œil gratuit », l.100).
- **Test le moins cher.** Sur papier, dans le même exercice que L2 : ajouter aux 30 idées quelques idées issues d'un tirage de pistes et d'un rapprochement, puis voir si elles apportent des idées qui passent le test de P4 et qu'on ne trouvait pas dans les 30. Si non, ces deux moyens n'ajoutent rien à la production large.
- **Ajout (01/01/2027 10:06), transposition.** Le rapprochement ne doit pas se réduire à une juxtaposition de deux faits du brief : une idée peut transposer une relation prise à un autre domaine (métier, objet, rituel, nature, outil, culture du lieu) sur un fait vérifié du brief, comme Setter (le chien d'arrêt devenu l'outil d'astreinte). Forme : « comme [relation d'ailleurs], ici [fait du brief] devient [dispositif] ». À éprouver : voir bloc-idee-kola.md, section « Transposition ».
- **Résultat (01/01/2027 10:14, P8).** Sur Kola, aucune idée transposée ne passe devant l'idée lot et sachet : la transposition n'est pas démontrée comme source d'idées livrées (n = 1, brief fictif, 4 survivantes tirées d'un seul fait). Elle s'ajoute à la juxtaposition sans la remplacer, et sert surtout à faire apparaître des idées conditionnelles, donc des questions au client. Une même relation culturelle ne revient pas dans toutes les idées (risque de folklore).

#### L4. Éliminer par des tests vérifiables
- **Ce qu'il fait.** Il retire les idées qui ne citent pas un fait du brief, qui tiendraient chez un voisin, qui ne peuvent vivre qu'à un seul endroit, qui ne se font pas en code, ou qui ne sont qu'un slogan ou une disposition.
- **Critères.** 1, 4, et la faisabilité.
- **Où.** Test du concurrent : `fiches/i3-studio.md` l.8 ; règle 2, constitution l.24 (« Si l'idée vaut aussi pour un concurrent, essaie encore une fois ») ; « Propre et moderne n'est pas une idée », i3-studio l.8. Tests P3 : fait du brief, pas chez un voisin, tient en au moins 3 endroits, faisable en code. Test de l'idée P4 : se voit sans explication, tient au-delà du premier écran, un slogan ne suffit pas. Idée dans l'usage admise (P4).
- **Statut.** Test du concurrent : actif, mais appliqué à deux phrases seulement (sur Kola, `sujet.md` l.38 conclut que le concurrent n'aurait pas ces coopératives, sans regarder si le dispositif, « trois colonnes », est propre). Les autres tests : décidés, pas encore écrits comme étape.
- **Preuve.** Non mesuré. `sujet.py` : « Ne prouve rien du design » (docstring).
- **Coût.** Faible.
- **Risque.** Un test de forme qui laisse passer une idée banale (comme sujet.py) ; éliminer une idée d'usage parce qu'elle n'a pas de métaphore.
- **Test le moins cher.** Sur papier : appliquer les tests, un par un, aux 3 idées de Kola et à quelques idées écrites pour l'occasion, dont une idée d'usage (par exemple une commande qui devient un bon de lot). Vérifier que les 3 idées de Kola tombent, et que l'idée d'usage ne tombe pas. C'est aussi un test de la grille elle-même.
- **Note (01/01/2027 10:06).** « Déclinable sur toute la page » devient un test éliminatoire, avant l'utilité.
- **Note (01/01/2027 10:14, P8).** Une idée qui demande un fait absent du brief n'est plus éliminée en silence : elle sort en idée conditionnelle, avec une question fermée au client.

#### L5. Juger et choisir l'idée sur texte, avant de construire
- **Ce qu'il fait.** Parmi les idées qui restent, il fait choisir, sur le texte seul, sans rendu : par la personne si elle est là, sinon par plusieurs juges indépendants, dans les deux ordres. Il garde les deux idées suivantes et déclare « choisie sans humain, non vérifiée ».
- **Critères.** 1, 2, 4 (sur texte, la grille ne permet de juger que 1, 4, et en partie 3, 5, 7).
- **Où.** Mode Simple, constitution l.16 : « Un œil neuf lit à l'aveugle les trois phrases d'idée, texte seulement ». P3 pour le reste.
- **Statut.** Actif en Simple seulement (D107). Absent en Studio, où le choix se fait sur des premiers écrans rendus (constitution l.40). C'est le manque M1.
- **Preuve.** Non mesuré. Recherche §3.3 : un juge de nouveauté change de verdict sur plus de la moitié des paires quand on lui glisse un indice ; d'où des questions d'observation (quel fait, quel voisin, quels endroits) plutôt que « laquelle est la plus originale ? » (grille §3.4).
- **Coût.** Faible à moyen (quelques appels de juges, aucun rendu).
- **Risque.** Biais de juge ; juges qui préfèrent l'idée la plus sage ; accord entre juges machines qui ne dit rien de l'accord avec Junior.
- **Test le moins cher.** Sur papier : prendre 6 à 8 idées écrites sur Kola, dont les 3 de `carte.md`, et les faire lire par Junior, qui les classe. Plus tard seulement, si Junior le veut, comparer ce classement à celui de juges machines. Ce test dit si le jugement sur texte retrouve le goût de Junior, avant tout rendu.

### Direction : geste, système, matière codée, voix

#### L6. Divergence rendue : trois premiers écrans à armes égales
- **Ce qu'il fait.** Il rend trois premiers écrans, l'ordinaire bien fait et deux autres différents sur au moins deux dimensions dont la structure, chacun aussi soigné que les autres.
- **Critères.** 2, 3.
- **Où.** Constitution l.39 ; consigne Studio l.13 ; `fiches/direction.md` l.14-22 (diverger) et l.24-29 (armes égales : « Une esquisse qui perd faute d'avoir été poussée n'a pas été éprouvée »).
- **Statut.** Actif.
- **Preuve.** Kola : les écrans B et C ont été jugés plus distinctifs mais moins finis (`esquisses/choix-juge.json`), et l'œil a décrit Y avec « trois aplats vides ». Banc 7 et test 1 : DG perd (carte §1.6).
- **Coût.** Fort (trois rendus ; la version toute IA seule pèse 15 min sur 46, `defauts-harnais.md` l.7).
- **Risque.** Coût ; divergence de forme sans idée (les trois idées de Kola sont des dispositions) ; esquisses inégales.
- **Test le moins cher.** Sur papier : relire les réponses des juges du choix (`duels-choix/*/agent-*/reponse.json`) et relever ce qu'ils reprochent à B et C : un manque d'idée, ou un manque de soin ? Si c'est le soin, le problème est l'égalité des armes et la règle de choix (L12), pas la divergence.

#### L7. Un geste fort, poussé, le reste calme
- **Ce qu'il fait.** Il pousse jusqu'au bout l'élément qui porte l'idée, et retire ce qui lui dispute l'attention. Il traduit un caractère en leviers concrets (masse décentrée, rupture de grille, écart d'échelle).
- **Critères.** 3, 8.
- **Où.** `fiches/i3-studio.md` l.12-17 (pousser : « la retenue n'est pas le vide ») et l.19-35 (caractère) ; règle 7, constitution l.29 (« l'une pousse l'élément qui porte l'idée ») ; `fiches/atelier-finition.md` l.19 (variante qui intensifie, seulement si l'idée est timide).
- **Statut.** Pousser et caractère : fiche à la demande, sur signal. Règle 7 : active.
- **Preuve.** Palier 1, Z+I3 > Z, aveugle imparfait, un juge, « aucun des deux au niveau studio » (`3-preuves/bancs/palier1/dg-i3/RESULTATS.md` l.31-34). Étape 11 run 1 : « Règle 7 sans effet ». Kola : le lot 2, qui devait pousser « l'idée de vitrine », a été refusé ; le lot 3 a agrandi noms et prix (`journal.md` l.41-48).
- **Coût.** Moyen.
- **Risque.** Pousser une idée faible ne la rend pas forte ; effet gratuit.
- **Test le moins cher.** Sur papier, sur les trois pages Kola existantes : nommer pour chacune l'élément qui porte l'idée, ou « aucun », et ce qui lui dispute l'attention. Si aucune n'a de geste, le levier ne peut rien tant qu'il n'y a pas d'idée.

#### L8. Matière codée au service de l'idée
- **Ce qu'il fait.** Sans photo, il fabrique en code une matière qui montre le sujet et sert l'idée : dessin, motif, trame, découpe, superposition, matière observée.
- **Critères.** 5, et 8.
- **Où.** Constitution l.37 (« Sans photo : dessin en code, typographie ou forme ») ; consigne Studio l.11 (« Sans image utile : SVG, typographie ou forme ») ; `fiches/media-image.md` l.28-32 (matière) ; recettes de moyens `1-vivant/dg-v4/reserve-v18.md` l.486 (superposition), l.513 (découpe-masque), l.537 (grille-rompue), « jamais proposés d'office » (l.484) ; recette `matiere` `2-sources/v18-plafond/recettes.md` l.175 ; essai « matière codée contre l'aplat » `/tmp/v18/design/direction/diriger.md` l.44.
- **Statut.** Principe actif ; recettes en réserve (pépites n°24 réservée, n°25 partielle) ; essai contre l'aplat : V1.8 seulement (carte C8).
- **Preuve.** Non mesuré. Kola DG : « Matière : aucune » (`sujet.md` l.29), et aucun dessin n'est arrivé. Le modèle seul a gagné avec des sachets dessinés en code, que Junior a jugés capables de « passer pour le vrai emballage ». Terrific : « l'inventaire de matière ne force pas l'usage ».
- **Coût.** Moyen.
- **Risque.** Décor sans lien à l'idée ; dessin qui se fait passer pour le produit (honnêteté, plancher) ; matière qui ne tient pas à 390 px (bande de 112 px de la V1.8).
- **Test le moins cher.** Sur papier : pour une idée retenue sur Kola, écrire quelle matière codée la rendrait visible, et vérifier qu'elle montre le sujet. Ensuite seulement, une petite maquette isolée de cette matière, à 390 et 1440 px, sans construire la page. Junior a mis les photos de côté : ce levier ne porte que sur la matière codée.

#### L9. Voix propre et système serré
- **Ce qu'il fait.** Il choisit les mots, les polices, les couleurs et les tailles pour qu'ils portent l'idée, chacun avec un rôle, et qu'une autre maison ne puisse pas les signer.
- **Critères.** 6, 7.
- **Où.** `fiches/typo.md` l.4-8 (voix : comparer 2 ou 3 polices sur le vrai titre) et l.10-14 (titre : « une chose vraie que seul ce sujet peut dire ») ; consigne Studio l.17 (« Charte dans :root (couleurs par rôle…) ») ; `fiches/charpente.md` l.25-31 (contrat de style).
- **Statut.** Charte : active. Typo : fiche à la demande.
- **Preuve.** Non mesuré. Kola V1.8 : titre « Vous commandez en FCFA », « ne donne envie à personne ». Kola DG : titres abîmés au rendu, non détectés (défaut n°6 du harnais).
- **Coût.** Faible.
- **Risque.** Voix forcée ; sobriété prise pour un système (seuils réfutés, carte C6).
- **Test le moins cher.** Sur papier : relever les titres et les phrases marquantes des trois pages Kola, et appliquer le test « une autre entreprise pourrait-elle imprimer cette phrase ? ». Puis écrire trois titres possibles tirés de l'idée retenue.

#### L10. Idée déclinée dans toute la page, pas répétée
- **Ce qu'il fait.** Il fait vivre l'idée au-delà du premier écran, en la transformant d'une section à l'autre au lieu de la répéter.
- **Critères.** 4.
- **Où.** Consigne Studio l.17 (« une ligne par section : son rôle, et comment l'idée s'y poursuit ») ; `fiches/sequence-sections.md` l.4-15 (arc, série, moment fort, fil : « un objet du produit revient et change d'état ») ; `fiches/atelier-finition.md` l.34-39 (parties ordinaires qui empruntent une propriété de la direction).
- **Statut.** Consigne : active. Séquence : fiche à la demande.
- **Preuve.** Kola DG : les lignes de sections ont été écrites (`sujet.md` l.41-47), avec « l'idée de vitrine ». Junior sur la V1.8 : « les trois cafés sont listés deux fois ».
- **Coût.** Faible.
- **Risque.** Répétition prise pour une déclinaison ; suivre fidèlement une idée faible.
- **Test le moins cher.** Sur papier, sur les trois pages Kola : pour chaque section, dire si l'idée y revient, et si c'est une déclinaison ou une répétition. Puis, pour une idée retenue, écrire où elle vivrait et comment elle changerait à chaque endroit.

### Construction et itération visuelle

#### L11. Retravailler l'idée sur le rendu
- **Ce qu'il fait.** Après un premier rendu, il regarde si l'idée se voit, et il la reprend elle-même si ce n'est pas le cas, au lieu de seulement corriger des défauts.
- **Critères.** 2, 3, 4.
- **Où.** `fiches/direction.md` l.37-50 (reouvrir : « Direction faible, interchangeable ou contradictoire », une réouverture par run) ; `fiches/atelier-finition.md` l.10-14 (lecture sans texte : « c'est l'idée qui se reprend, pas le nom ») ; direction.md l.31-35 (vue ou non vue).
- **Statut.** Fiches à la demande. En Studio, la critique ne connaît que « réparation » ou « changement de goût » (constitution l.42). C'est le manque M4.
- **Preuve.** Non mesuré. Kola : `atelier-finition#lecture` a été servie deux fois, « efficace » (`rendus/savoir-journal.jsonl`, d'après la carte), sans reprise de l'idée. Recherche §2.7 : Anthropic (24/03/2026) décrit une boucle où le générateur peut changer de direction après évaluation, sans chiffres.
- **Coût.** Moyen à fort (un rendu de plus).
- **Risque.** Coût ; rouvrir pour revenir à l'ordinaire ; boucle sans fin.
- **Test le moins cher.** Sur papier : sur les captures des trois pages Kola, appliquer la lecture sans texte et noter l'idée lue en une seconde. Comparer à ce que l'œil a écrit sur Kola DG (« Café torréfié à Bafoussam : un titre, deux boutons, trois fiches blanches », `oeil/critique-1/libre/libre.json`). Si l'idée lue est « aucune » ou générique, la question devient : que faudrait-il reprendre ?

### Jugement du désir

#### L14. Juger le désir avec la grille, et savoir si le juge voit ce que Junior voit
- **Ce qu'il fait.** Il demande, sur la page rendue, ce qui retient le regard et si la page donne envie, critère par critère, sans score. Et il vérifie que le juge machine s'accorde avec Junior.
- **Critères.** 8, et la lecture de toute la grille.
- **Où.** Grille validée (`grille-plafond.md`, P4) ; CFT-00 `/tmp/v18/design/savoir/qualite-creative.md` l.21-36 et revue sur capture l.39-43 ; `outils/oeil.py` l.48-53 et l.57-60 ; épreuve du juge préparée, jamais jouée (`3-preuves/bancs/etape11-chemin-studio/epreuve-oeil/PROTOCOLE.md`).
- **Statut.** Grille : validée sur le principe, jamais essayée. CFT-00 : V1.8, non branchée. Œil : actif, orienté défauts. Juge : non éprouvé (M3, M5).
- **Preuve.** Test du logo : « interchangeable » prédit 3 signaux tranchés sur 3, muet sur 5. Recherche §3.3 : un rubrique peut suivre le classement des modèles et rater ce que les designers choisissent (Contra) ; l'écart juges IA / designers n'est connu que par la presse.
- **Coût.** Moyen (juges), plus le temps de Junior pour comparer.
- **Risque.** Biais de juge ; grille appliquée comme un score ; juger le désir avant d'avoir une idée à juger.
- **Test le moins cher.** Sur papier : appliquer la grille aux trois pages Kola existantes, et comparer critère par critère aux verdicts écrits de Junior. On voit ainsi si la grille retrouve ce qu'il a dit, sans aucun run.

### Protections : règles du plancher à désamorcer

#### L12. Choisir sans sacrifier l'idée au fini
- **Ce qu'il fait.** Il empêche que l'ordinaire gagne parce qu'il est plus fini au stade de l'esquisse.
- **Critères.** 1, 2 (il protège l'idée choisie).
- **Où.** `1-vivant/dg-v4/outils/duel.py` l.48-49 (questions « fini » et « distinctif ») et l.215-216 (« au moins aussi fini ET plus distinctif ») ; constitution l.40 (avis instable : l'ordinaire reste) ; règle 2 l.24 (« La solution ordinaire reste permise, si tu le dis »).
- **Statut.** Actif. C'est la contradiction C3, et le bridage C2.
- **Preuve.** Kola : pour B contre A et C contre A, fini = ancienne, distinctif = nouvelle, quatre fois sur quatre (`esquisses/choix-juge.json`). Voir aussi le fait 1 de la section 0.
- **Coût.** Faible (changer une règle), mais son effet ne se voit que sur un choix.
- **Risque.** Protection seulement. À l'inverse, garder une idée audacieuse mais bâclée ; la porte du plancher (P4) reste devant.
- **Test le moins cher.** Sur papier : rejouer la décision de Kola avec les réponses déjà écrites, en appliquant d'autres règles (par exemple : l'idée d'abord, le fini jugé plus tard, sur la page construite). Regarder quelle piste chaque règle garde. Aucun appel n'est nécessaire, les réponses existent.

#### L13. Ne pas perdre les demandes qui servent l'idée pendant la critique et la finition
- **Ce qu'il fait.** Il empêche qu'une demande de matière ou d'idée soit classée « changement de goût » et reportée, et qu'une réparation soit annulée parce qu'elle touche une variable globale.
- **Critères.** 3, 5, et le plancher (contraste).
- **Où.** Constitution l.42 (un tour est une réparation ou un changement de goût ; réparation gardée si rien ne change hors zone) ; consigne Studio l.22 ; `outils/portee.py` ; `outils/finition.py`.
- **Statut.** Actif. Contradictions C4 et C5 ; défaut n°1 du harnais.
- **Preuve.** Kola : demande de dessin reportée (`journal.md` l.31) ; réparation annulée (l.35), 11 changements bloquants dont des couleurs de `:root` (`duels-critique/tour-1/portee.json`).
- **Coût.** Faible à moyen (correction d'outil, qui relève aussi des 9 défauts du harnais).
- **Risque.** Protection seulement. Élargir la portée peut laisser passer des changements hors sujet.
- **Test le moins cher.** Sur papier : suivre, remarque par remarque, ce que sont devenues les trois demandes de `remarques-1.txt` dans le journal et les lots. Puis relire `portee.json` pour voir quels changements bloquants servaient une demande de l'œil.

#### L15. Garder l'idée choisie jusqu'à la livraison
- **Ce qu'il fait.** Il vérifie que la page livrée porte encore l'idée de l'écran choisi, et que le retrait de finition ne retire pas ce qui porte l'idée.
- **Critères.** 2, 4.
- **Où.** `outils/fidelite.py` (docstring : fidélité du premier écran livré à l'écran choisi, alerte seulement) ; `fiches/atelier-finition.md` l.18 (« L'élément qui porte l'idée ne part pas ») ; `2-sources/claude-suivi/Pistes_25_novembre.md` R21-1 (« Le test de retrait protège ce qui porte l'idée »).
- **Statut.** Actif, « recette seulement » (`trouvailles.md` l.99).
- **Preuve.** Non mesuré. Sur Kola, l'idée choisie était l'ordinaire : la fidélité n'avait rien de fort à protéger.
- **Coût.** Faible.
- **Risque.** Protection seulement ; fidélité à une esquisse faible.
- **Test le moins cher.** Sur papier : lire ce que fidelite.py compare (charpente en gris, aire des images) et dire s'il verrait la perte d'une idée, ou seulement un changement de mise en page.

---

## 2. Table récapitulative

| N° | Levier | Moment | Existe où | Statut | Nature | Coût | Test le moins cher |
|---|---|---|---|---|---|---|---|
| L1 | Fouille du sujet | avant | i3-studio.md l.6 ; qualite-creative l.104 | actif | crée | faible | comparer l'inventaire Kola aux faits qui pourraient porter une idée |
| L2 | Produire beaucoup d'idées | idée | P3 ; existant limité à 2-5 phrases (consigne l.10) | absent comme production large | crée | faible | 30 idées écrites sur Kola, comptées au test P4, contre les 3 de carte.md |
| L3 | Tirage, rapprochement | idée | diriger.md l.217 ; parcours.py l.2272 ; qualite-creative l.100 | V1.8, laissé / absent de v4 | crée | faible | dans le même exercice, voir s'ils ajoutent des idées qui passent |
| L4 | Éliminer par tests vérifiables | idée | i3-studio l.8 ; règle 2 l.24 ; P3, P4 | actif en partie | trie | faible | appliquer aux 3 idées de Kola et à une idée d'usage |
| L5 | Juger et choisir sur texte | idée | constitution l.16 (Simple) ; P3 | actif en Simple, absent en Studio | trie | faible à moyen | Junior classe 6 à 8 idées écrites |
| L6 | Trois écrans à armes égales | direction | constitution l.39 ; direction.md l.14-29 | actif | crée | fort | relire les raisons des juges : manque d'idée ou manque de soin ? |
| L7 | Geste fort, poussé | direction | i3-studio l.12-35 ; règle 7 l.29 | fiche à la demande ; règle 7 active | crée | moyen | nommer le geste de chaque page Kola |
| L8 | Matière codée | direction | constitution l.37 ; reserve-v18 l.486-563 ; diriger.md l.44 | principe actif ; recettes en réserve | crée | moyen | écrire la matière d'une idée retenue, puis maquette isolée |
| L9 | Voix et système serré | direction | typo.md l.4-14 ; consigne l.17 | actif en partie | crée | faible | test « une autre maison pourrait-elle signer cette phrase ? » sur les titres Kola |
| L10 | Idée déclinée, pas répétée | direction | consigne l.17 ; sequence-sections l.4-15 | actif | crée | faible | section par section, déclinaison ou répétition, sur les pages Kola |
| L11 | Retravailler l'idée sur rendu | construction | direction.md l.37-50 ; atelier-finition l.10-14 | fiche à la demande | crée | moyen à fort | lecture sans texte des pages Kola |
| L12 | Choix sans sacrifier l'idée au fini | protection | duel.py l.215-216 ; constitution l.40 | actif, bridage C3 | protège | faible | rejouer le choix de Kola avec d'autres règles |
| L13 | Demandes de l'œil et portée | protection | constitution l.42 ; portee.py | actif, bridages C4, C5 | protège | faible à moyen | suivre les 3 remarques de l'œil jusqu'à la livraison |
| L14 | Juger le désir, éprouver le juge | jugement | grille P4 ; CFT-00 l.21-43 ; oeil.py l.48-60 | grille validée non essayée ; juge non éprouvé | trie | moyen | appliquer la grille aux 3 pages Kola, comparer à Junior |
| L15 | Garder l'idée jusqu'à la livraison | protection | fidelite.py ; atelier-finition l.18 | actif | protège | faible | voir ce que fidelite.py compare vraiment |

Quatorze leviers, dont L3 qui regroupe deux moyens proches.

---

## 3. Classement proposé, par ordre de travail

Ce classement est une proposition de lecture. Il ne décide rien à la place de Junior.

| Ordre | Levier | Nature | Pourquoi à cette place |
|---|---|---|---|
| 1 | L14 Juger le désir avec la grille | trie | La grille est validée mais jamais essayée. L'essayer sur les trois pages Kola dit si elle retrouve le jugement de Junior. Tous les tests suivants s'en servent pour dire « meilleur » ou non. Coût faible sur papier. |
| 2 | L12 Choix sans sacrifier l'idée au fini | protège | C'est le premier endroit où l'audace a été perdue sur Kola, et le test se fait sur des réponses déjà écrites. Inutile de produire de meilleures idées si le choix garde l'ordinaire. |
| 3 | L13 Demandes de l'œil et portée | protège | Deuxième et troisième pertes de l'audace sur Kola. Même raison : un frein se retire avant d'ajouter. Recoupe les 9 défauts du harnais, que P4 demande de fiabiliser. |
| 4 | L1 Fouille du sujet | crée | Déjà actif. Il faut seulement vérifier qu'il fournit des faits propres, puisque L2 en dépend. |
| 5 | L2 Produire beaucoup d'idées | crée | Le cœur du manque d'idée. Dépend de L1. Texte seulement, donc peu cher. |
| 6 | L3 Tirage et rapprochement | crée | À tester dans le même exercice que L2, comme sources d'idées en plus, pas comme étape séparée. |
| 7 | L4 Éliminer par tests vérifiables | trie | Dépend de L2 : il faut des idées à trier. |
| 8 | L5 Juger et choisir sur texte | trie | Dépend de L4, et de L14 pour savoir si le juge est fiable. C'est l'interrupteur de P3. |
| 9 | L6 Trois écrans à armes égales | crée | Dépend de L5 et de L12 : on ne sait pas quoi rendre tant que l'idée n'est pas choisie, ni comment choisir tant que la règle favorise le fini. |
| 10 | L10 Idée déclinée | crée | Dépend de l'idée choisie. Peu cher, et répond à un reproche direct de Junior. |
| 11 | L7 Geste fort | crée | Dépend de l'idée : pousser une idée faible ne la rend pas forte. |
| 12 | L8 Matière codée | crée | Dépend de l'idée et du geste : la matière doit servir l'idée (critère 5). |
| 13 | L9 Voix et système | crée | Dépend de l'idée ; peut avancer en parallèle de L7 et L8. |
| 14 | L11 Retravailler l'idée sur rendu | crée | Dépend de L12 et L13 : une reprise de l'idée serait aujourd'hui classée « changement de goût » ou annulée. |
| 15 | L15 Garder l'idée jusqu'à la livraison | protège | Utile seulement quand il y a une idée forte à protéger. |

**Protections (retirer un frein)** : L12, L13, L15.
**Créent** : L1, L2, L3, L6, L7, L8, L9, L10, L11.
**Trient** : L4, L5, L14.

**Pourquoi les protections avant l'idée.** Le cadre P2 range les leviers « idée, direction, matière codée, composition, finition ». Je place trois protections avant, parce qu'elles ont annulé l'audace sur Kola et parce que leurs tests sont les moins chers de tous (relecture de fichiers existants). C'est discutable : on peut aussi considérer que les protections relèvent du plancher et se traitent à part. C'est une des questions de la fin.

---

## 4. Doublons et leviers à écarter

### Doublons entre leviers
- **L2 et L3.** Le tirage et le rapprochement sont des façons de produire des idées, pas des étapes à part. Proposition : les traiter comme des sources à l'intérieur de L2.
- **L2 et L6.** Les trois écrans sont aussi une production d'idées, mais rendue, donc chère, et sur Kola elle a donné trois dispositions. Si L2 et L5 choisissent l'idée sur texte, L6 change de rôle : il ne cherche plus l'idée, il cherche comment la montrer.
- **L4 et L5.** L'élimination vérifiable et le jugement sur texte sont deux tris successifs de P3. Ils restent séparés parce que l'un se vérifie et l'autre relève du goût.
- **L7 et L10.** Pousser le geste et décliner l'idée se rejoignent : les deux font vivre l'idée. Ils restent séparés parce que l'un porte sur la force d'un élément, l'autre sur sa présence dans la page.
- **L12 et L15.** Les deux protègent l'idée, l'un au choix, l'autre pendant la construction.
- **Doublons déjà relevés par la carte** (D1 à D4) : la phrase d'idée écrite à cinq endroits, deux systèmes de divergence, l'ordre de composition, les leviers de caractère. Ils ne créent pas de levier de plus.

### Leviers à écarter, ou à laisser de côté pour l'instant
- **Références montrées** (constitution l.38, SKILL.md l.18). Facultatives, effet jamais isolé (D79), « Références : aucune » sur Kola, images hors dépôt. Une référence peut aussi fixer la composition (fixation, recherche-2026 citée dans recherche-plafond §1.1). À revoir seulement si Junior remet ses images à disposition.
- **Photos et images de sources ouvertes.** Junior a mis les photos de côté. L8 ne garde que la matière codée.
- **Seuils de sobriété, alertes « trop de tailles ou de couleurs », refs.py.** Réfutés ou en sommeil (carte C6, D95). Ils relèvent de l'« éviter », pas du plafond.
- **Nommer la modale, test du voisin, test de trame, marqueurs de vague** (direction.md l.4-12, SKILL.md l.19, charpente l.7, convergence.md). Utiles pour éviter, mais sur Kola, éviter le crème a mené à un gris sans identité (C7). Ils restent au service de L4 comme tests, sans être des leviers du plafond.
- **Rangs d'idée et probabilités déclarées** (qualite-creative l.106). Retirés par D37 : « le rang déclaré se trompe ».
- **Classements par score.** La grille refuse le score total (grille §3.1).
- **Recettes de comportement** (reserve-v18 l.16-480). Surtout des interfaces et du mouvement ; elles ne portent pas l'idée d'une vitrine comme Kola. À revoir pour un brief d'application.
- **Planche de comparaison** (pépite n°33). Outil de L6, pas un levier en soi.

---

## 5. Trous comblés par le web

Aucun. Chaque levier nécessaire selon la grille existe quelque part dans l'existant, en actif, en réserve ou dans la V1.8, ou bien il est déjà couvert par la recherche déjà faite :
- produire beaucoup d'idées (L2), absent comme étape, est couvert par `recherche-plafond.md` §3.2 et §4 ;
- juger l'idée avant de construire (L5) existe en Simple (constitution l.16) ;
- juger le désir (L14) existe dans la grille validée et dans CFT-00 ;
- retravailler l'idée sur rendu (L11) existe dans direction#reouvrir.

Aucune recherche web nouvelle n'a donc été lancée.

---

## 6. Questions pour Junior

1. Les protections (L12, L13) doivent-elles passer avant l'idée, comme proposé ici, ou être traitées à part, avec les 9 défauts du harnais, pendant qu'on travaille l'idée ?
2. Pour le premier test sur papier de L2, acceptes-tu que les 30 idées soient écrites par un agent, ou préfères-tu qu'on les écrive à la main, pour ne rien lancer qui ressemble à un run ?
3. Pour L5, es-tu d'accord pour classer toi-même 6 à 8 idées écrites sur Kola, afin d'avoir un repère avant de faire confiance à des juges machines sur du texte ?

---

## 7. Limites

- Aucune image de référence de Junior n'a été vue ; les exemples de la grille viennent de leur lecture écrite.
- Les esquisses A, B et C de Kola ne sont pas dans la copie de lecture : seules leurs idées écrites (`esquisses/carte.md`), les réponses des juges et la page livrée sont lisibles. Le test proposé pour L6 repose donc sur les réponses des juges.
- Les coûts sont des estimations relatives (faible, moyen, fort), pas des mesures.
- Un seul brief a été jugé au test 1 (Kola). Rien ici ne prouve qu'un levier marche.
- Les fichiers que la carte dit avoir seulement parcourus (Lot 20, Pistes innovantes, Exploration, sources-junior) n'ont pas été relus en entier pour cette liste.
