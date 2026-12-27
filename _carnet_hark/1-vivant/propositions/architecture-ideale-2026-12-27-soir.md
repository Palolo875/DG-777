# Architecture idéale de DG — discussion du 27/12/2026 soir (projet Hark « Architecture DG »)
Discussion pas à pas entre Junior et Hark, 19h05–20h00 WAT. Aucun run, aucune modification de DG (main, V1.8). Sources externes : 2-sources/sources-comparatif-2026-12-27.md.

## Consignes de Junior pour cette discussion
- 19h11 : ne pas se reposer seulement sur le dépôt ni sur les bancs ; être malin, rigoureux, contester, confronter aux ressources externes, innover. « On discute. »
- 19h16 : relire la PROMESSE d'origine (carnet.md, 20/12 02h05), pas seulement D63.
- 19h18 : DG ne doit PAS servir le goût personnel de Junior.
- 19h41 : ne pas suivre la seule voie « gouvernance » en laissant le design ou le goût de côté ; ne pas être aveuglé par les bancs.
- 19h44 : architecture à deux piliers égaux VALIDÉE (« Ça me va ») → D66.

## Lecture de la promesse (carnet.md, 20/12 02h05)
- D63 a retiré « dès la première proposition » et « niveau studio » : Hark juge que la cible a été baissée pour coller à des bancs ratés.
- Critère déjà présent dans la promesse et peu utilisé : « sans tout corriger » = zéro demande de réparation (une demande de choix n'est pas une réparation).
- « La personne » reste (pas le goût de Junior, 19h18).
- Proposition de réécriture (non tranchée) : « … DG apprend de chacun de ses choix. Une règle qui ne se prouve pas sort. »

## « Désirable » sans goût personnel (proposé, non tranché)
1. Métier de consensus (ce sur quoi les bons designers s'accordent) : en partie mesurable.
2. Justesse au contexte du brief (public, usage, lieu) : le « situé » de V1.8.
3. Parti pris singulier : là où les goûts divergent légitimement (α = 0,25 entre designers, Peng et al. 2026) ; DG montre des pistes, la personne qui commande choisit.
Conséquence pour les bancs : plusieurs juges, ne compter que leurs accords ; un désaccord relève de l'étage 3.

## D66 — deux piliers à égalité (validé 19h44)
- Gouvernance (le cadre) : vérité, preuve, coût annoncé, qui juge quoi ; le constructeur ne se juge jamais lui-même.
- Design (le cœur) : méthode de studio — comprendre le sujet, références réelles, un concept, esquisses divergentes, critique de designer, détail signature, finition de métier.
- Forme du savoir : des gestes (quoi faire, à quel moment) et des exemples annotés (avant / après, pourquoi), servis au moment où le geste compte ; jamais de la prose lue d'office. La méthode et les recettes de V1.8 sont la matière première du pilier design.
- Correction de Hark : B7 a perdu peut-être parce que le savoir était mal servi (Design Theater), pas parce que le design est inutile ; frontend-design 91,9 contre 85,8 sans skill sur 5 briefs (Rams) ; critiques de designers → modèles meilleurs que GPT-5 (CHI 2026).

## Les six pièces (ordre de discussion)
1. Constitution (vue, à revalider avec D66)
2. Comprendre le sujet + contrat de brief (révisée après critique, 19h58)
3. Direction artistique : sujet → références → concepts → esquisses (PROCHAINE)
4. Tribunal : machine + critique de designer (œil neuf) + la personne
5. Finition : détail signature, métier
6. Jurisprudence hors run : réparations → contrôles ou exemples annotés, protocole d'admission, clause d'expiration

### Pièce 1 — Constitution (≤ 2 Ko, toujours lue)
Promesse en 2 phrases ; 5 invariants (jamais faux ; dire prouvé / non ; jamais d'avis, chiffre ou client inventé ; le constructeur ne se déclare pas réussi ; mode et coût annoncés) ; déroulé en une ligne ; deux modes et leur prix. Avec D66 : elle porte aussi l'ambition de design (concept, singularité, détail signature).
Alternatives : modèle seul (écarté : invente, se juge) ; persona frontend-design 9 Ko (meilleure rivale : emprunter sa liste des défauts IA comme contrôles) ; noyau compilé V1.8 33 Ko (écarté) ; liste de règles Vercel / Impeccable (à transformer en contrôles).
Test : modèle seul contre modèle + constitution ; si elle dégrade le rendu à l'aveugle ou ne réduit pas les faits inventés, elle ne sert à rien.

### Pièce 2 — Sujet + contrat (révisée)
1. Fouille du sujet (matière, vocabulaire, lieu concret, objet de preuve, inventaire du plus au moins évident), chaque fait marqué fourni / sourcé / supposé (réutiliser OBSERVED / ILLUSTRATIVE de V1.8) ; un supposé n'est jamais publié comme vrai ; emplacements visibles pour prix, témoignages, chiffres absents.
2. Contrat de 5 lignes (public, usage dominant, contexte, asserts, interdits) ; chaque assert classé script / œil / invérifiable (l'invérifiable sort NON VÉRIFIÉ).
3. Une question au plus, sous forme de choix avec défaut, seulement si la réponse change le concept (Sketch2Code : 7 praticiens sur 8 préfèrent un agent qui questionne, mais les questions des agents y sont souvent inefficaces).
4. Exigence : au moins un fait visible, qui change le design si on le retire ; l'œil neuf doit le pointer sur la capture.
5. Lieu par le concret (langue, FCFA, WhatsApp, connexion), lui aussi marqué supposé ; pas de carte postale.
Test : appariement de pages et de briefs sur 4 ateliers (hasard 1/24 pour un appariement complet), + préférence, + zéro cliché relevé par l'œil neuf.


### Pièce 2 — retouches de Junior (20h02), adoptées
- Test d'appariement : masquer noms, logos et lieux ; 4 ateliers du même métier.
- Œil neuf non complaisant : lui demander d'abord, sans la fiche, ce qui est propre à cet atelier ; ou lui présenter le vrai fait mêlé à deux faux.
- Liste des clichés du métier écrite AVANT de générer.
- Le test à 4 briefs va au banc (modèle seul en témoin), hors du déroulé ; le déroulé = points 1 à 4.
- Vocabulaire : deux axes distincts. Provenance d'un fait (interne) : fourni / sourcé / supposé. Ce qu'affiche la page (V1.8, TRUTH/*) : OBSERVED ou ILLUSTRATIVE ; dans V1.8, ILLUSTRATIVE = fiction AFFICHÉE et dite visiblement (« données d'exemple »), glossaire l. 46, diriger l. 177. Règle : un supposé peut guider le design sans être affiché ; s'il est affiché, il est ILLUSTRATIVE et marqué visiblement, jamais OBSERVED ; seul un fourni ou un sourcé peut être OBSERVED.

### Pièce 3 — Direction artistique (proposée 20h05, à discuter)
1. Références : 2-3 travaux réels de haut niveau du genre, vus en image, qui fixent la barre (finition), jamais la composition (D2).
2. Version modale écrite d'abord : ce que n'importe quelle IA ferait (prompt voisin), et sa liste de clichés.
3. Concepts : 3 partis, chacun = une phrase-idée + le fait du sujet qui le porte + ce qu'il sacrifie ; divergents sur ≥ 2 des 7 dimensions (D46).
4. Esquisses : premier écran brut de chaque parti (390 et 1440), pas une page finie.
5. Choix : mode Pistes, la personne choisit sur planche ; mode simple, l'agent garde le parti le plus éloigné de la modale qui passe la porte, et le dit.
Alternatives : une seule direction (frontend-design) = moins cher, converge ; direction tirée d'une bibliothèque (Taste) = singularité de catalogue ; 5 directions + 3 esquisses (V1.8) = complet mais lourd ; best-of-N avec juge IA (WebGen-Agent) = l'IA juge mal le beau.
Risque : 3 variantes cosmétiques du même parti. Garde-fou : un œil neuf doit nommer en une phrase l'idée de chaque esquisse ; deux phrases identiques = une esquisse à refaire.
Test (banc) : la piste choisie contre le premier rendu du modèle seul, multi-juges, et nombre de réparations.

### Pièce 3 — retouches de Junior (20h14), adoptées → FIGÉE
- Mode simple : 3 concepts en texte, on garde celui que le fait du sujet porte le mieux (vérifiable par le test « fait visible »), on ne dessine que lui. Retiré : « le plus éloigné de la modale » (récompense l'étrange, et l'agent jugerait la distance).
- Divergence : sur ≥ 2 des 7 dimensions, dont au moins une de structure (composition, hiérarchie ou parcours).
- Garde-fou anti-cosmétique : phrases-idées différentes ET esquisses comparées en niveaux de gris, même contenu ; si elles se ressemblent, en refaire une.
- Test (banc) : témoin = modèle seul avec 3 essais et le même choix par la personne ; plusieurs juges ; nombre de réparations.
- Vocabulaire : témoignages, prix et chiffres supposés ne passent jamais par ILLUSTRATIVE : emplacement vide et visible.
- La modale écrite en pièce 3 sert de liste de clichés déclarée d'avance pour le test de la pièce 2.

### Pièce 4 — Tribunal (proposé 20h18, retouches de Junior 20h21 adoptées → FIGÉE)
1. Machine (porte, détecteur, asserts « script ») : bloquant non négociable, 3 tours au plus. Sortie : encore bloquant après 3 tours → livré avec ÉCHEC déclaré. Faux positif : seule la personne accorde une exception, notée, et le détecteur est corrigé.
2. Œil neuf (autre agent, n'a pas construit) : reçoit captures couleur, gris, sans texte, le contrat et la liste de clichés, pas le raisonnement du constructeur ; répond d'abord « qu'enlèverais-tu ? » et « qu'est-ce qui est propre à ce sujet ? » ; rend AU PLUS 3 défauts localisés avec geste, « rien à signaler » explicitement permis ; ne note pas, ne compare pas.
3. Machine repasse après les corrections de l'œil (une retouche de hiérarchie peut casser le mobile).
4. Personne : choisit le parti, voit défaut et contre-version côte à côte et tranche ; absente → version du constructeur gardée, désaccord déclaré. Chaque demande comptée : choix ou réparation.
Appui externe, écrit comme extrapolation : VAB (COLM 2026) porte sur art, photo, illustration, pas sur des interfaces ; meilleur et pire d'un lot : 26,5 % contre 68,9 % ; sur deux images : 47,3 % contre 87,1 % (chiffres vérifiés par Junior). Les VLM sont stables mais sans direction (étude 2026).
Test (banc) : pages existantes avec défauts plantés que la machine ne voit pas (deux foyers, hiérarchie plate, rythme cassé) + vrais défauts relevés par Junior, mêlées à des pages propres ; l'auto-critique reçoit les mêmes captures et la même consigne ; mesurer défauts trouvés et fausses alertes sur pages propres ; puis avant / après à l'aveugle : la page corrigée selon l'œil est-elle préférée ? Sinon l'œil sort.

### Pièce 5 — Finition (proposée 20h25, retouches de Junior 20h36 adoptées → FIGÉE)
- Tour unique = choix de prudence et de coût, PAS appuyé sur Choubey 2026 (référence mal citée par Hark, voir plus haut).
- Avant le tribunal (pas du polish) : états vide / erreur / chargement et mouvement réduit ; un état manquant est un défaut.
- Détail signature : poussé au bout, jamais touché par la finition sauf pour l'intensifier. Test : on le retire et l'œil neuf nomme l'idée de la page ; s'il la retrouve encore, ce n'était pas la signature.
- Survie de l'idée : l'œil neuf nomme l'idée avant et après finition, en gris ET en couleur.
- Finition de métier par lots, au symptôme (recettes V1.8, signaux parcours.py), plus une courte passe systématique pour la micro-copie et l'optique (sans symptôme mesurable).
- Un lot qui casse quelque chose est annulé ; « rien à retirer » et « aucun mouvement » sont permis. La machine repasse.
- Test (banc) : avant / après à l'aveugle, plusieurs juges ; témoin = même page, même budget, seule consigne « améliore-la » ; et l'appariement page / atelier doit encore réussir.

### Pièce 6 — Jurisprudence (proposée 20h58, retouches de Junior 21h15 adoptées → FIGÉE)
- Hors run. Un cas = une demande de réparation (pas un choix), un défaut de l'œil neuf confirmé, ou un faux positif. Noté : brief, capture avant / après, la demande en mots, qui, catégorie (juste, métier, contexte, goût) ; l'agent propose la catégorie, la personne la confirme.
- Promotion selon la catégorie : « juste » (prix inventé, bouton cassé), reproductible une fois → candidat aussitôt ; métier / contexte → au moins 3 cas, 2 briefs et 2 personnes ; goût → jamais promu (témoin de divergence pour la pièce 3).
- Contrôle (mesurable) : écrit sur des cas connus, admis sur un cas caché + zéro faux positif sur le corpus de pages propres ; en alerte d'abord (comme 7-8, D65). Une fausse alerte → on corrige et reteste ; archivé seulement s'il recommence.
- Exemple annoté (non mesurable) : entre seulement s'il améliore le rendu au banc ; appelé par le type de défaut que signale l'œil neuf.
- Expiration : jamais pour les règles « juste » (rare mais grave) ; vise ce qui coûte de l'attention (prose, exemples) qui n'a servi à rien en 20 runs.
- Les choix de la personne sont notés aussi (peu coûteux, vérité pour les bancs, permet de revenir sur l'abandon du modèle de goût) ; aucun juge prédictif de ses choix.
- Test (rejeu, zéro run neuf) : corrections existantes séparées en deux : celles qui servent à écrire les règles, et des pages tenues à part pour les juger. Trop peu de cas → conclure « pas encore démontré », pas « ça n'apprend rien ».

## Comparatif (résumé ; chiffres et sources dans 2-sources/sources-comparatif-2026-12-27.md)
- Lu d'office : V1.8 DIRECTION ≈ 138 k car. ; DG v4 7 Ko + fiches ; frontend-design ≈ 9 Ko ; Taste 4 683 mots (39 Mo au total) ; Impeccable 1 729 mots + références ; UI UX Pro Max 2 476 mots.
- Rams (vendeur, scripts coupés, note le code pas le look, 2 briefs) : UI UX Pro Max 95, Impeccable 88,5, frontend-design 88,2, sans skill 87,2, Taste 81,3 ; hors pages plafonnées, tous entre 92,5 et 95.
- Le marché converge vers « texte court + vérificateur » (Impeccable 63 règles + hook + CI ; Taste contrôle navigateur ; Vercel 100+ règles).
- Ce que personne n'a : juge séparé du constructeur, choix humain structuré entre partis, apprentissage des réparations, coût mesuré contre le modèle seul.
- Où DG est en retard : outillage (hook, CI), nombre de contrôles (10).

## Idées neuves à garder (non tranchées)
- Les planches aveugles passées sont un jeu de données de préférences.
- Protocole d'admission d'un signal (Choubey et al. 2026) : d'accord avec des juges, sensible à la cause, impossible à tricher, stable.
- Divergence avant la boucle : choix de prudence. CORRIGÉ 20h36 (Junior) : Choubey et al. 2026 ne prouve pas que les boucles homogénéisent ; chez eux la boucle apporte l'essentiel du gain et la singularité ne baisse que légèrement (modèle 4B entraîné par RL, récompense de juges IA).
- Mesurer la qualité par minute d'attention de la personne, pas seulement en × le modèle seul.

## Reprendre ici
Pièces 1 (à revalider avec D66), 2 et 3 figées ; pièce 4 figée (20h21) ; pièces 2 à 6 figées (21h15) ; pièce 1 réécrite avec D66 : 1-vivant/propositions/constitution-v0.md (1,4 Ko, 21h50), en attente de Junior (garder ou non « dès la première proposition » et « bon studio ») ; puis assembler l'architecture complète.
