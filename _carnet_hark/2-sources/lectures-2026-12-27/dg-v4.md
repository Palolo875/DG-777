# Lecture critique de DG v4 (« DG amélioré »)
Hark, 27/12/2026. Lecture seule, rien n'a été modifié dans le dépôt.
Lu : `_carnet_hark/1-vivant/dg-v4/` (SKILL.md, coeur-annote.md, convergence.md, index.txt, les 12 fiches, MODE-EMPLOI, RESULTATS, RECETTE-DETECTEUR, docstrings et options des 16 .py, 3 fixtures), et dans `1-vivant/` : decisions.md (D0-D65), couches-v0.md, dg-cible-v0.md, ideal.md, asserts.md, corrections-junior.md, critere-reussite.md, grille-5-axes.md, propositions/architecture-2026-12-27.md. Pour argumenter la défaite, j'ai aussi lu `3-preuves/RESULTATS-bancs.md`, les RESULTATS des lots 1 et 2 du banc 7, la consigne B7, le checkpoint de B7 (lot 1) et le SKILL de frontend-design (bras F).

---

## 0. Thèse en une phrase
DG v4 est une **machine à justifier**, alors qu'il faudrait une **machine à vérifier** plus un **point de vue**. Ses outils de contrôle sont la meilleure chose du dépôt. Son texte (environ 7 Ko de procédure dans le cœur, environ 105 Ko de fiches) dépense l'attention du modèle à classer, déclarer, tracer et écrire des directions que personne ne rend. Pendant ce temps, frontend-design (9 Ko) dépense la sienne à **prendre position**. Le banc 7 ne dit pas « trop cher » : B7 tenait le coût (1,43-1,51×). Il dit « moins bon ». C'est plus grave, et c'est plus instructif.

---

## 1. Ce que contient chaque pièce

### Texte de run
| Pièce | Contenu (2-3 lignes) |
|---|---|
| **SKILL.md** (7,0 Ko) | Le cœur en 6 étapes : classer le brief (LITE / STANDARD / DIRECTION), 2-3 hypothèses, tests littéraux ; 2-3 références et test du voisin ; directions (4 esquisses, 3 directions écrites ou 1 seule) ; construire (accents par `data-accent-role`, milliers en U+00A0) ; porte en 3 tours, alertes, œil séparé ; checkpoint en 6 rubriques avec le coût. Il embarque un index de routes vers les fiches. |
| **index.txt** (2,9 Ko) | Deuxième index, plus détaillé que celui du SKILL (58 ancres). Il garde une ligne « atelier (hors run) » : RUN_CARD, GATE-B, etc. |
| **coeur-annote.md** (8,3 Ko) | Le même cœur, chaque ligne avec sa décision (Dxx) et l'échec qu'elle corrige (D21). C'est un brouillon du 20/12, en retard sur le SKILL (par exemple 3 rôles d'accent au lieu de 4). |
| **convergence.md** (4,8 Ko) | Liste datée des « marqueurs de vague » (crème, terre, serif en titre, mono, Lucide, surtitre…), chacun « actif » ou « à confirmer », sourcée avec un groupe témoin fait main (D58). `refs.py` la lit. |
| **reserve-v18.md** (35 Ko, hors périmètre demandé, survolé) | Pépites et 15 recettes de V1.8, en réserve et non routées. |

### Fiches (environ 8-9,5 Ko chacune, sections Signal / Geste / Condition / Source)
| Fiche | Contenu |
|---|---|
| **brief** | Ordre d'arbitrage d'un brief vague (vérité, direction, premier objet, finition) ; chaîne promesse → objet de preuve → geste ; frontière du contenu d'exemple (prix plausible marqué, adresse jamais inventée) ; tableau des contextes à fort enjeu. |
| **direction** | Nommer la modale ; diverger (4 esquisses ou 3 directions écrites, au moins 2 dimensions sur 7) ; « armes égales » (défendre et pousser la modale avant de la battre) ; déclaration vue / non vue vérifiable sur capture ; table de réouverture. |
| **charpente** | Filtre avant les tables, test de trame, signaux de structure convergente ; ordre de composition de V1.8 ; **contrat de style** (4-6 couleurs par rôle, une police, l'intention de surface) ; prompt voisin ; codes SUPPORT / GRID / SCENE, une ligne chacun. |
| **sequence-sections** | Rôle de chaque section (comprendre, croire, choisir, agir) ; opérations arc / série / fil ; cartes et recomposition mobile ; leviers contre les réflexes pour Fonctionnalités, Preuve, Tarifs, FAQ, Contact, Inscription, Pied de page. |
| **typo** | Voix comparée sur le vrai titre (2-3 candidates, leviers) ; titre et budget de caractères ; réglages au-delà de 40 px ; échelle et lecture (16 px, 45-80 signes, micro-libellés à 12 px) ; écriture d'interface (« une autre entreprise pourrait-elle imprimer la phrase ? »). |
| **donnees-micro** | Palette par rôles et question de convergence ; valeur d'abord en OKLCH, fonds voisins lisibles en gris ; accent et rôle `marque` ; encodage (polarité, ordre, repère, jamais la couleur seule) ; jeu de données unique et cohérent. |
| **etats-formulaire** | 8 états ; accueil vide et démo remplie ; troncature interdite sur l'information critique ; saisie et erreurs (label, aria-describedby, autocomplete) ; clavier et focus (dialog, tablist) ; flux d'engagement sans dark pattern ; mobile (cibles, 320 px, WCAG 1.4.12). |
| **media-image** | Routes d'image selon ce que l'image montre ; génération seulement avec accord ; texte sur image (contraste au pire point) ; lot d'images ; matière comparée à une photo ; vérité (marquer le fictif, aucun faux signe de preuve). |
| **techniques** | Chercher une méthode avant de coder ; mouvement (durées, transform / opacity, 2 effets au plus) ; transitions (FLIP, view transitions) ; perf et a11y du cinétique ; optique (verre, ombres, accent sur texte, SVG) ; mobile natif ; hors web (print, slides). |
| **atelier-finition** | Tour d'atelier sur capture ; lecture sans texte ; variante de retrait ; table défaut → geste ; passe de finition par lots ; parties ordinaires (une seule propriété empruntée à la direction) et écriture des boutons. |
| **i3-studio** | Inventaire de 8-12 éléments propres au sujet et test du concurrent ; « pousser » sur une ou deux dimensions ; table des 10 caractères avec leviers et piège réflexe ; critique (cohérence ≠ harmonie, vocabulaire observable). |
| **identite** | Livrables d'une identité ; construire le signe (le littéral est l'étiquette d'une catégorie) ; planche de divergence en noir ; épreuves (16-32 px, inversé, miroir) ; seuils ; limites juridiques. |

### Outils
| Outil | Ce qu'il fait |
|---|---|
| **porte.py** (602 lignes) | Enveloppe `check_render.py` de V1.8 et trie le résultat. **Bloquants** : contraste, asserts, tous les débordements, focus masqué (WCAG 2.4.11), 320 px, texte masqué, milliers hétérogènes, page vide sans JavaScript (en site). **Alertes** : plus de 5 tailles ou 4 couleurs, rayons emboîtés, accents sans rôle, gabarit, D59. Compte les tours (3, puis 4e refusé). Une mesure ratée sort en NON VÉRIFIÉ, jamais en silence. |
| **detecteur.py** (256 lignes) | Alertes « personne n'a choisi », jamais bloquantes. Actifs : marge < 16 px, barre ≠ sa valeur (7), nombre ou unité coupés (8), métadonnées (6, en site). En essai : faux gras, image < 2×, filets partout, valeurs de kit, ordre des barres (9), total ≠ somme (10). |
| **mesure.py** | Instrument partagé par porte et médianes, au premier écran : tailles, couleurs (converties par canvas), axes. |
| **medianes.py** | Seuils de tailles et couleurs tirés de la médiane des références, plafonnés à 5 / 4 si c'est l'agent qui les a choisies. Produit une alerte, donc une contre-version réduite. |
| **refs.py** (304 lignes) | Mesure le rendu (fond réel, police rendue via CDP, couleurs) contre les références. Un marqueur absent de toutes les références déclenche D35 : la version des références devient la principale. |
| **controle.py** | Une seule commande qui enchaîne médianes, porte et refs, avec un contrat de panne. Vérifie aussi l'existence des 3 traces de `traces.md` (références, typo, capture). |
| **compteur.py** | Coût d'un run contre le témoin (tours, appels, durée) sur la trace .jsonl de Claude Code. Plafonds 1,2 / 2 / 3×. |
| **oeil.py** | Prépare un œil séparé : vues et vignette 390 à 25 % en couleur et en gris, plus une consigne de « DA senior » (3 défauts localisés, verdict fermé). Il n'appelle aucun modèle. |
| **fiches.py / couverture.py** | Maintenance du paquet : fidélité mot pour mot à V1.8 ou Dxx, sections ≤ 2 Ko, jargon, couverture des ancres de l'index. |
| **read_route_fiches.py / references_timeout.py** | Greffons injectés dans la copie de V1.8 (lecture `FICHE#section`, délai de `references` ramené à 15 s). |
| **test_controle_*.py / verif_mode_emploi.py** | Tests de panne et de traces de controle.py ; synchro du MODE-EMPLOI avec les `--help`. |
| **fixtures/** (environ 80) | Une paire positive et propre par contrôle (`det-barre-faux/propre`, `milliers/milliers-corrige`, `d59-*`, `focus-*`…), des traces, une trace jsonl. Exemples lus : `det-kit.html` (4 valeurs Tailwind et Bootstrap), `milliers.html` (« 9375 » parmi des « 120 000 »), `traces/complete.md`. |

Dépendance à noter : DG v4 n'est pas autonome. `parcours.py`, `check_render.py`, `planche.py` et `read_route.py` viennent de V1.8 par `preparer.sh`, et le SKILL renvoie à `scripts/`.

---

## 2. Ce qui est solide et réutilisable

1. **porte.py, c'est le produit.** C'est la seule pièce prouvée (A + porte : 1,4× à l'étape 4, 1,75× à l'étape 6, 1,54× au lot 1 du banc 7, 0 bloquant). L'ingénierie est saine : tous les débordements listés, conversion des couleurs par le navigateur, NON VÉRIFIÉ jamais silencieux, refus du 4e tour, non-régression sur fixtures avec le coût mesuré (+54 ms pour le focus).
2. **La discipline de recette du détecteur** est le meilleur morceau de méthode du dépôt. Chaque contrôle a une fixture qui alerte et une qui passe, il est essayé sur un corpus réel, et il est retiré s'il ne sépare rien : « foyer unique » et « 1 500 » ont été écartés avec leurs mesures. Les contrôles 7 et 8 sont nés d'un verdict de juge et ont attrapé ce que la prose n'avait pas empêché. C'est exactement le mécanisme d'apprentissage de la boucle de justesse.
3. **Asserts tirés du brief (D20, D32).** Ils s'appuient sur une recherche (spec → +19 à +38 points) et sur un cas réel (Lyon 1er / 9e). Faits locaux bloquants, faits externes NON VÉRIFIÉ : la distinction est juste et peu coûteuse.
4. **mesure.py** comme instrument unique, et les contrats de panne de controle.py : de la bonne hygiène.
5. **convergence.md** : liste datée, avec échéance, revue contre un groupe témoin (D58). C'est une bonne preuve, mais **c'est la même liste que frontend-design** (5 familles sur 5 se recoupent). Elle ne différencie donc pas DG.
6. **refs.py comme instrument** : la police rendue par CDP et la lecture du vrai fond sont techniquement remarquables. C'est la règle qu'il sert (D35) qui est fragile, pas la mesure.
7. **Le savoir de métier des fiches**, surtout là où il est vérifiable : etats-formulaire (presque entière), donnees-micro (encodage, donnees-exemple, valeur), typo (lecture-echelle, grand-texte, ecriture), media-image (texte-sur-image, verite), techniques (mouvement, optique, perf-a11y, hors-web), identite (epreuves, seuils, limites). C'est dense, juste, actionnable, et souvent convertible en contrôle.
8. **Quelques gestes de goût peu coûteux et forts** : i3-studio#idee (inventaire du sujet et test du concurrent), direction#vue-non-vue (intentions écrites en mots vérifiables sur capture), le contrat de style de charpente#ordre, typo#ecriture (« une autre entreprise pourrait-elle imprimer la phrase ? »). Ce sont les meilleurs embryons de la boucle de goût.

---

## 3. Ce qui est faible, et pourquoi DG v4 perd (hypothèse argumentée)

### 3.1 Les faits du banc 7, sans les adoucir
- Lot 1 (tableau de bord) : **A > F > B**. A gagne parce que ses barres sont **exactes** : c'est de la justesse, pas du goût. B7 a eu 0 bloquant et finit pourtant dernier : barres aplaties par flex-shrink, « 18 / h » coupé, carte orpheline à 390 px.
- Lot 2 (atelier) : **F > A > B** au verdict final, A > F > B au second avis. B7 finit dernier deux fois. C'était la plus honnête, mais « visuellement inachevée » : 3 cadres gris « Photo à fournir », dessins filaires, bouton WhatsApp inerte qui paraît actif.
- Coût de B7 : 1,51× et 1,43×, **dans le budget**. B7 a donc perdu sur la qualité, à coût tenu. Le récit « seul modèle + porte tient le coût » est vrai pour B6 (4,76×) et l'étape 3 (6,5×), pas pour le banc 7.

### 3.2 Mon hypothèse, en cinq causes (de la plus forte à la plus faible)
1. **Processus contre point de vue.** Le SKILL demande de classer, d'écrire des hypothèses, de prendre des références avec ce qu'on leur prend et s'interdit, le test du voisin, la modale, 3 directions écrites, les traces, 6 rubriques de checkpoint. Aucune ligne ne dit ce qu'est une bonne page. Frontend-design dit : « studio connu pour ne jamais être confondu, client qui a déjà refusé le cliché, prends un risque justifié », puis donne les mêmes marqueurs comme calibrage. **Le levier de goût, c'est la posture, pas la gouvernance.** Le modèle a déjà le savoir. Ce qui lui manque, c'est une ambition explicite et le droit de s'en servir.
2. **L'honnêteté appliquée comme un plafond visuel.** La chaîne media-image#routes (jamais une image trouvée ou générée pour « le vrai du client »), plus la génération seulement avec accord, plus une personne absente au banc, mène mécaniquement aux cadres gris. D62 (4) avait prévu « illustration honnête avant l'emplacement, emplacement habité, jamais vide ». B7 a quand même livré des cadres vides : la règle est écrite, pas appliquée. Le texte long ne transmet pas, il dilue. Et les juges punissent l'inachevé bien plus que les marqueurs de slop.
3. **Le système optimise ce que les juges pèsent peu.** A7 du lot 2 porte **6 marqueurs de slop** (crème, terre cuite, sérif italique, surtitres…) et finit 1er ou 2e. B7 a « slop très faible » et finit dernier. Toute la machine anti-vague (refs.py, D35, médianes, alertes de tailles et couleurs) attaque un défaut réel mais secondaire pour un juge face à une page qui marche et qui est finie.
4. **La prose n'empêche rien, seul un contrôle empêche.** donnees-micro#donnees-exemple dit bien « tout encodage se calcule depuis la valeur ». B7 a pourtant le même bug flex-shrink que F7. Il a fallu le contrôle 7 pour le tenir. C'est la meilleure preuve pour « le contrôle appelle le savoir », et contre « le savoir servi par tâche » (D64, couche 2).
5. **Le banc 7 a mesuré un DG amputé.** Les coupes D62b (un seul rendu, porte une fois en fin, pas de planche ni d'œil séparé en DIRECTION) étaient en place. Le seul DG complet, B7d, coûte 3,93× et n'est pas jugé. Ce n'est pas une excuse : cela veut dire que **DG v4 n'a pas de version qui soit à la fois complète et dans le budget**. C'est un verdict d'architecture.

### 3.3 Où je ne me plie pas au banc
- n = 2 briefs, un seul verdict transmis par lot (la règle des 2/3 n'a pas pu être vérifiée), et le lot 2d n'est pas inédit. Les juges se contredisent selon le rôle (studio L > K > M, ingénieur K > M > L), et DesignPref donne α = 0,25. **Le banc tranche nettement la justesse, faiblement le goût.**
- La planche aveugle ne récompense ni le checkpoint, ni le NON VÉRIFIÉ, ni l'absence de faux signes de preuve. F7 a inventé des phrases et une « visite gratuite » au lot 2, et gagne quand même. Il ne faut pas jeter l'honnêteté parce qu'elle ne paie pas sur une planche : il faut la rendre **peu coûteuse et invisible au juge** (marquer le fictif sans laisser de trou visuel).
- **Le test qui manque, et que je mettrais en premier : F + porte + détecteur.** Au lot 1, F7 perd sur des défauts de justesse que porte et contrôle 7 attrapent (2 bloquants de contraste, barres aplaties). Au lot 2, il gagne déjà. Il est probable que « frontend-design + porte + détecteur » batte tous les bras pour environ 1,6-2×. Si c'est le cas, la boucle 1 est presque résolue et le travail de DG se réduit à : contrôle + savoir au symptôme + une posture.

### 3.4 Faiblesses de forme
- **Taille** : cœur 7 Ko, fiches environ 105 Ko, réserve 35 Ko. La règle « section ≤ 2 Ko » est tenue, mais 12 fiches × 5-7 sections, c'est un manuel. Le critère n° 5 (« lisibilité du paquet ») mesure la forme, pas l'usage.
- **Fidélité à V1.8 comme contrainte** (fiches.py) : chaque phrase doit venir de V1.8 ou porter une Dxx. Cela verrouille le savoir dans la prose de V1.8, au lieu de l'indexer par effet observé. Le résultat : des fiches « (D44) » à chaque phrase, illisibles comme instruction.
- **Design Theater intégré**, au sens de D61 : 3 directions écrites en STANDARD dont 2 jamais rendues, et sans personne pour choisir au banc (voir le checkpoint de B7 : « Non rendue ») ; `traces.md` vérifié sur l'existence et pas la qualité ; test du voisin 4 axes en doublon de la modale ; codes SUPPORT / GRID / SCENE « pour contrôler, pas assembler », que rien ne contrôle.
- **Alertes sans pouvoir** : plus de 5 tailles / 4 couleurs, rayons, médianes. A7 en avait 7 au lot 1 et gagne. Une alerte qui « appelle une contre-version » qu'on ne construit pas (max 2, coupes) ne fait rien.

---

## 4. Ventilation : boucle de justesse, boucle de goût, à jeter

### Boucle 1 — justesse (toujours, ≤ 2×)
- **Contrôle** : porte.py (tel quel), detecteur.py (3, 6, 7, 8 actifs ; 9, 10 en essai), mesure.py, asserts du brief (extraits avant le build, valeurs littérales). Un `controle.py` réduit à porte + détecteur + asserts, sans traces ni médianes.
- **Savoir au symptôme**, réécrit en cartes « symptôme → geste → re-test », pas en fiches :
  - etats-formulaire : troncature, saisie-erreur, clavier-focus, mobile, engagement, etats
  - donnees-micro : encodage, donnees-exemple, valeur (contraste en OKLCH)
  - typo : lecture-echelle, grand-texte, milliers
  - media-image : texte-sur-image, verite
  - techniques : mouvement, perf-a11y, optique, hors-web, mobile-natif
  - brief : contenu-exemple, fort-enjeu (règles de vérité)
- **Nouveaux contrôles à tirer des défaites**, faciles à détecter :
  - « emplacement vide visible » (bloc gris + « à fournir » au premier écran) ;
  - « bouton d'apparence active sans destination » (élément stylé en bouton primaire, sans href ni handler) ;
  - « phrase de preuve inventée » : nombres et affirmations absents de donnees.md, ce que releves.py fait déjà au banc ;
  - « carte orpheline » à 390 px.
  C'est le chemin des contrôles 7 et 8 : un verdict de juge devient un contrôle.
- **Une règle de politique dans le noyau, pas dans une fiche** : « sans asset réel, livre une page finie : illustration ou composition typographique marquée, jamais un cadre vide au premier écran ». Le juste ne doit pas avoir l'air cassé.
- compteur.py : **sorti du run**, gardé comme instrument de banc.

### Boucle 2 — goût (payante, sur demande)
- **Posture** : un paragraphe à la manière de frontend-design. C'est peu coûteux, et à tester d'abord **dans la boucle 1** : c'est peut-être le gain principal, pour presque rien.
- **Contrat de style écrit avant** : charpente#ordre (4-6 couleurs par rôle, police et raison, intention de surface) fusionné avec direction#vue-non-vue (lignes vérifiables sur capture, jamais réécrites pour coller au rendu), et i3-studio#idee (« sur cette page, [élément propre au sujet] devient [dispositif] » + test du concurrent). Ce trio est la bonne graine du contrat.
- **Évaluateur séparé** : oeil.py comme harnais (images seules, brief, pas de journal). Mais il faut lui donner :
  - un **jugement par paire** (A contre B, comme le banc), pas un verdict absolu ;
  - une **grille à plusieurs axes** (studio / ingénieur / produit, puisque les juges divergent par rôle) ;
  - un **calibrage** sur les verdicts réels de Junior.
- **Caractéristiques pour l'évaluateur, pas règles pour l'agent** : refs.py (marqueurs mesurés), convergence.md, detecteur --essai (filets, kit).
- **Savoir de goût à la demande** : typo#voix, donnees-micro#palette, atelier-finition#lecture et #retrait, direction#armes-egales (défendre la modale : très bonne idée), media-image (routes, generation, lot), identite (fiche entière, mode identité seulement).

### À jeter (ou archiver hors run)
- La machinerie de classement LITE / STANDARD / DIRECTION, remplacée par deux modes annoncés (D63 et D64 le font déjà).
- Les 3 directions écrites non rendues ; le checkpoint en 6 rubriques (garder : vérifié / NON VÉRIFIÉ / coût).
- Le blocage de `traces.md` ; le test du voisin 4 axes ; D35 (inversion automatique de la principale).
- medianes.py et les alertes de tailles et couleurs comme déclencheur de contre-version (au mieux, des caractéristiques pour l'évaluateur).
- Les codes SUPPORT / GRID / SCENE, la table des caractères d'i3, sequence-sections (garder 4-5 lignes de sections-* comme liste de contrôle de contenu).
- index.txt en doublon, coeur-annote.md (historique), fiches.py et couverture.py (fidélité à V1.8 : contre-productif), greffons read_route et references_timeout s'ils ne servent plus, reserve-v18 hors run.

---

## 5. Contradictions internes relevées
1. **Plafond STANDARD** : SKILL ≤ 2× la durée (D56) ; critere-reussite.md ≤ 1,5× ; coeur-annote pose encore la question « tient-il ≤ 1,5× » ; RESULTATS.md (compteur brouillon 1) dit 1,5. Trois chiffres pour une règle.
2. **Rôles d'accent** : SKILL et porte en ont 4 (avec `marque`, D48) ; coeur-annote en a 3 (« liste fermée »).
3. **Questions à la personne** : SKILL « aucune question avant de construire » (et D63 « sans interroger ») contre direction#modale et media-image#generation, où l'accord « se demande à la prise de brief ». Au banc, cela donne un refus de générer et des cadres vides.
4. **Règle de retrait non appliquée** : charpente#ordre dit que les hypothèses (sacrifice, tension, surface achevée, loupe) sont « retirées si le bras qui les porte perd le banc 7 ». B a perdu 0/2, et elles sont toujours là.
5. **D40 contre l'étape 5 du SKILL** : i3 interdit d'ouvrir « pousser » sur le seul jugement de l'agent que le rendu est plat. Le SKILL demande pourtant à l'agent de regarder sa capture et de noter un constat. Cela donne un regard obligatoire mais sans effet possible en STANDARD.
6. **« Le goût ne s'interdit jamais »** (§0) contre D35, qui **retire la principale** à la version au marqueur sur une mesure automatique. Et la mesure compare des landings 1440 à des écrans d'app (biais reconnu dans RESULTATS).
7. **Deux index divergents** (SKILL et index.txt) ; index.txt garde des pièces d'atelier que D19 a sorties du run.
8. **Deux outils de rendu** : brief#premier-objet impose `check_render.py --in-frame` (« porte.py reste la porte »), etats-formulaire cite `check_render --click/--assert`. La porte n'est donc pas la seule autorité de preuve.
9. **D62 (4) contre B7** : « emplacement habité, jamais vide » est écrit, et B7 livre 3 cadres gris. Ce n'est pas une contradiction du texte, c'est la preuve que le texte ne gouverne pas le rendu.
10. **corrections-junior.md n'est pas une mémoire de goût** : ses 8 lignes portent toutes sur le processus (plan D62, réserve, détecteur). Les vraies données de goût sont dans les verdicts des juges (« barres exactes », « signature métier pochoir », « 6 marqueurs slop mais livrable »), et elles n'y sont pas versées. **La boucle 2 n'a aujourd'hui aucune donnée de calibrage.**
11. **Promesse** : critere-reussite (21/12) exige « ≥ V1.8 et > modèle seul » ; D63 (25/12) a retiré « niveau studio » et « dès la 1re proposition ». Le critère global n'a pas été réaligné.

---

## 6. Ce que je ferais ensuite (dans l'ordre)
1. **Banc F + porte + détecteur** sur les lots 1 et 2 existants (zéro nouveau brief), contre A + porte. C'est le test qui décide si la posture suffit pour la boucle 1.
2. **Verser les verdicts des juges dans un registre de goût** (une ligne par jugement : ce qui a fait gagner, ce qui a fait perdre, l'axe). Sans cela, l'évaluateur de la boucle 2 n'a rien sur quoi se calibrer.
3. Écrire les 3-4 contrôles « inachevé » (emplacement vide, bouton inerte, affirmation absente des données, carte orpheline) selon la recette du détecteur.
4. Seulement ensuite, un banc de la boucle 2 en **jugement par paire** : premier rendu contre rendu passé par contrat + évaluateur, au prix annoncé.

## Risques de l'hypothèse « deux boucles »
- « Savoir au symptôme » ne couvre que les symptômes qu'une machine voit. L'inachevé, la page sans idée ou l'affirmation inventée doivent devenir des contrôles, sinon ils retombent dans la prose.
- Un évaluateur calibré sur une seule personne, avec peu de verdicts et α = 0,25 entre juges, va sur-apprendre. Il faut garder plusieurs axes et le jugement par paire, et accepter qu'il départage des candidats plutôt qu'il ne note.
- Une boucle de goût qui ne produit pas d'**alternatives rendues** ne peut rien départager. Son coût réel, c'est le second rendu, pas l'évaluateur.
