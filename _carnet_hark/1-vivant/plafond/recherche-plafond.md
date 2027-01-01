# Recherches et concurrents sur le plafond de DG

Revue de lecture, 1er janvier 2027. Réponse à la question de Junior : « Que disent les recherches et les concurrents ? ». Aucun fichier du dépôt n'a été modifié, aucun run n'a été lancé. Les chemins du dépôt partent de `_carnet_hark/` (copie de lecture `/workspace/lecture-plafond`, commit `b768527`). Les copies des pages lues sont dans `_carnet_hark/1-vivant/plafond/sources-recherche/`.

**Mots employés.**
- **Plafond** : ce qui rend une page désirable (idée tirée du sujet, direction artistique, matière, composition, finition).
- **Plancher** : ce qui garantit une page juste, accessible et non cassée.
- **Modale** : ce que n'importe quelle IA produirait pour ce brief.
- **Manques de la carte** : M1 juger la force d'une idée avant de construire ; M2 produire beaucoup d'idées puis trier ; M3 juger le désir ; M4 retravailler l'idée sur rendu ; M5 un juge éprouvé ; C3 la règle de choix « aussi fini ET plus distinctif » qui garde l'ordinaire.

**Niveaux de preuve utilisés.**
- **A, papier évalué** : publié dans une conférence ou une revue avec relecture.
- **B, prépublication** : arXiv, document de travail, avec chiffres mais sans relecture connue.
- **C, éditeur ou banc d'éditeur** : blog, documentation ou banc publié par l'entreprise qui vend l'outil ou le service.
- **D, retour d'usage** : test d'un praticien, petit échantillon, souvent un seul juge.
- **E, praticien ou vulgarisation** : méthode décrite, sans mesure.

Pour chaque constat : ce qui est **mesuré** et ce qui est seulement **affirmé**.

---

## 1. Ce que le dépôt savait déjà (étape 1, rien n'est refait)

### 1.1 Par fichier

| Fichier | Ce qui y est établi sur le plafond | Statut |
|---|---|---|
| `2-sources/recherche-2026.md` (20/12/2026) | Le goût relève d'un évaluateur séparé, pas de la porte mesurable (Anthropic, « Harness design », 24/03/2026). Le goût diverge même entre experts : DesignPref, 20 designers, 12 000 paires, α = 0,25. Une référence fixe la barre de finition mais transmet aussi sa composition (fixation, CHI 2024, N = 60). WebDev Arena : 26 % d'égalités, 18 % de votes « les deux mauvais ». ArtifactsBench : un juge multimodal guidé par checklist atteint 94,4 % de cohérence de classement avec WebDev Arena. Trois idées notées comme manquantes : évaluateur séparé qui navigue la page et note qualité, originalité, finition, fonctionnalité ; test du « plan générique » avant de coder (skill frontend-design) ; liste anti-marqueurs versionnée. Design Arena et WebDev non exploités (« classements volatils »). | Sources vérifiées plus tard (recherche-web, 31/12) |
| `2-sources/recherche-da-polish-2026-12-23.md` | Design Creativity Bench : originalité 0,592 (modèle-modèle) contre 0,764 (humain-modèle) ; amplitude 0,581 contre 0,902 ; conformité > 90 %. « Le trou n'est pas la conformité, c'est l'amplitude. » Google Labs : 3 options pondérées par conventionnalité, tirage externe. WebWeaver : contrat de style, « environ 45 % à 90 % ». CHI 2026 : retours de designers. Homogénéisation : méta-analyse à effet faible mais significatif ; diversité à injecter au niveau de la spécification ; personas + chaîne de pensée. Constat gênant noté : « une grande part du cœur DG recouvre le SKILL.md public d'Anthropic ». | Seules 2 sources ouvertes à l'époque (lectures-2026-12-27/sources.md l.154) |
| `2-sources/sources-comparatif-2026-12-27.md` | Comparatif de skills : frontend-design (~9,4 Ko), Taste (39 Mo, gate.mjs), Impeccable (détecteur + hook), UUPM (catalogue). Banc Rams (vendeur) : sans skill 87,2, frontend-design 88,2, Taste 81,3 sur 2 briefs. Recherche citée : Peng 2026, Choubey 2026, VAB, WebGen-Agent. | Comparatif de taille et de mécanique, pas de mesure du plafond |
| `2-sources/revue-convergence-2026-12.md` et `1-vivant/dg-v4/convergence.md` | Liste datée des marqueurs de vague, tirée surtout du skill frontend-design d'Anthropic et de relevés avec groupe témoin (D58). Un marqueur nomme la modale, il n'interdit rien. Verre dépoli retiré (pas un signe avec témoin). | Plancher / éviter, pas plafond |
| `2-sources/audit-sources-2026-12-23.md` et `2-sources/contre-verification-2026-12-23.md` | Audit des sources de tendance : seules celles avec groupe témoin font foi. AUV-Bench : diagnostic exact ≤ 24,7 %, un modèle juge mal ses défauts. Pépites V1.8 : « plus beau n'est pas une observation ». Gamma et Design Arena non ouverts. | Vérifié par lecture directe |
| `2-sources/I3-studio.md` (20/12/2026) | Thèse : la première seconde tient l'ordre attendu du genre ; l'écart se pousse sur une ou deux dimensions tirées du sujet ; retenue sur le reste. Divergence : inventaire du sujet, test du concurrent, modale au second degré esquissée à armes égales. Critique en vocabulaire observable. | Hypothèse, tests de réfutation T1-T3 prévus |
| `2-sources/I9-apprendre.md` | DesignPref (goût personnel) ; « Hidden Costs of Personalization » : profil + mémoire aggravent la complaisance et rétrécissent les préférences. Apprendre ce que la personne corrige, pas ce qu'elle aime. | Proposition |
| `1-vivant/travaux-analyse/recherche-web.md` (31/12/2026) | Audit de 28 sources : 24 vérifiées, 2 dites « déformées » (RefCraft « ICLR 2027 » ; WebWeaver « 45 % → 90 % » absent du résumé), 2 non vérifiables (403). Propositions : tournoi par paires au lieu d'un choix à 3 écrans (VAB : 47,3 % sur 2 images → 6,7 % sur 4) ; checklist par page pour l'œil ; banc contre design-bench. Juges : biais de position (49 % de choix de la 1re image, 60 % de renversement au réordonnancement, « When the Judge Acts »). | Voir 1.2 |
| `1-vivant/travaux-analyse/00-synthese.md` | « Aucune version de la skill n'a encore battu le modèle seul. » Mêmes deux réserves sur RefCraft et WebWeaver. | |
| `2-sources/claude-suivi/Convergences_observees.md` | Des agents indépendants retrouvent la même idée sur le même brief (céladon sur grès, trois et quatre fois ; marées, trois fois), alors que l'agent estimait sa rareté à 5-8 %. « Le rang déclaré se trompe. » | Observation interne |
| `2-sources/claude-suivi/Pistes_innovantes.md` (21/11/2026) | P4 « modale empirique » : mesurer la modale par 8 à 10 tirages courts au lieu de l'estimer. P3 : œil délégué, avec la réserve « environ 59 % d'accord » des juges d'interface. P5 : spécimens de goût. | Pistes, non intégrées |
| `2-sources/claude-suivi/Pistes_25_novembre.md` | I : inventaire des faits propres au sujet avant les pistes (convergence 3 sur 3). J : question vérifiable au lieu de la rareté chiffrée. K : mesure de variété d'une série. N : atelier symétrique, retrait et intensification. | Pistes |
| `2-sources/claude-suivi/Verif_modale_esquissee.md` (19/11/2026) | La modale esquissée est parfois moins construite (runs 10 et 12). Surtout : « le concurrent le plus difficile n'est jamais sur la planche », et « on choisit en vignette ». | Mesure interne, 4 runs |
| `2-sources/references/LISEZMOI.md` (28/12/2026) | « Le haut niveau = une idée liée au sujet + de la matière + de la retenue (un seul geste fort). » | Lecture de Junior |

### 1.2 Ce qui a été vérifié ou contesté

- **VAB 47,3 % → 6,7 %** : relu aujourd'hui dans le texte (arXiv 2605.12684) : « the best model falls from 47.3% on two-image tasks to 6.7% on four-image tasks, while human experts decline from 87.1% to 43.6% ». Sourcé. Réserve déjà notée dans le dépôt : VAB porte sur l'art, la photo et l'illustration, pas sur des interfaces.
- **WebWeaver ~46,88 % → 89,73 %** : relu aujourd'hui dans le PDF (Findings of EMNLP 2026, p. 12288, tableau 2, Gemini-2.5) : « Style Avg. » 46,88 % pour le LLM seul et pour Bolt.diy, 89,73 % pour WebWeaver. Sourcé. Nuance : c'est un taux de victoire par paires du juge automatique WebJudge sur la moyenne de quatre dimensions (simplicité, diversité, couleur, savoir-faire), pas une note d'esthétique absolue. L'audit du 31/12 avait seulement constaté que le chiffre n'était pas dans le résumé.
- **RefCraft** : l'audit du 31/12 disait « cité ICLR 2027 alors que c'est un préprint ». Le PDF v3, mis en ligne le 23/12/2026, porte en tête « Published as a conference paper at ICLR 2027 ». L'accusation était donc fausse. Les chiffres (300 tâches, 9 modèles, meilleur 52,12/100 ; palette 92,4, mise en page 83,1, caractère visuel 58,8) sont exacts.

### 1.3 Ce que le dépôt ne couvrait pas

- Les constructeurs grand public (v0, Lovable, Bolt, Figma Make, Framer, Stitch, Relume, Magic Patterns) vus sous l'angle de la direction distinctive.
- Les mesures publiées sur l'effet des skills de design (Slop Bench, tests de praticiens).
- La génération d'idées en quantité, l'ordre des idées, les personas, avec résultats mesurés.
- Les juges IA comparés à des designers sur des sites web (Contra).
- Le banc Contra Frontier Design, et ce que Design Arena mesure vraiment.
- La pratique des studios : concept avant visuel, nombre de directions, critique.

---

## 2. Concurrents et outils (axe a)

### 2.1 Anthropic, skill frontend-design
- **Source** : https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md, dernière modification le 03/09/2026 (historique GitHub). Blog d'éditeur (C), consignes sans mesure publiée par Anthropic.
- **Ce qu'il demande** : se comporter comme « the design lead at a design studio known for giving every client a distinct visual identity » ; tirer les choix du sujet (« industry, subject matter, materials, and vernacular ») ; ouvrir sur « the most characteristic thing in the subject's world » ; écrire un plan (4-6 couleurs nommées, polices, mise en page en ASCII, principes), puis le relire avant de coder : « if any part of it reads like the generic default you would produce for any similar page (work through a similar prompt to see if you arrive somewhere similar)… revise » ; « Spend your boldness in one place » ; cinq familles de looks IA listées comme « defaults rather than choices », le brief l'emportant toujours.
- **Mesuré vs affirmé** : rien de mesuré par Anthropic. Effet mesuré par des tiers, voir 2.2.
- **Lien avec la carte** : c'est la seule consigne publique qui place un contrôle de l'idée **avant** le code (test du prompt voisin). Le dépôt l'avait déjà noté (recherche-2026, idée manquante n°2). Touche M1.

### 2.2 Mesures de l'effet des skills de design
- **Slop Bench, daily.dev, 28/12/2026** : https://daily.dev/blog/best-anti-slop-skill-opus-5-6/ (D, banc d'un média, méthode décrite). 500 pages, 20 configurations, 5 briefs, 5 runs chacun, Claude Code. Score = part de 14 « signes d'IA » trouvés sur la page (plus bas = mieux).
  - Sur Opus 5.6 : Google DESIGN.md 4,8 ; rien d'installé 9,3 ; Anthropic frontend-design 9,6 (10e) ; Impeccable 9,6 ; Taste 11,0 (pire que rien). 11 des 18 skills font pire que rien.
  - Le classement change avec le modèle : Google DESIGN.md était 13e sur Opus 5.5 ; unslop passe de 1er à 7e.
  - **Mesuré** : des signes d'IA comptés. **Pas mesuré** : la qualité, l'idée, le désir.
- **Tabish Hassan, 18/11/2026, mis à jour 21/12/2026** : https://tabishapps.com/blog/ai-slop-design-skills-test/ (D, un brief, un run par version, juge = auteur). Landing de torréfacteur, Claude Opus 5.5. Prompt seul, guidelines Vercel et skill Emil Kowalski : 5 signes sur 10 chacun, et « almost the same page » (Fraunces + Inter, fond crème, mêmes emoji 🌱 🔥 📦). Frontend-design : 0 sur 10, idée « harbour-and-chalkboard », tableau « roasted this week » avec le jour de torréfaction de chaque café. L'auteur note que sa grille recoupe la liste d'Anthropic, ce qui avantage cette version.
- **Lecture** : les deux tests mesurent l'absence de tics, pas la présence d'une idée. Le second montre au passage qu'un skill peut produire une idée tirée du sujet (le tableau de torréfaction), sur un brief de café proche de Kola.
- **Lien avec la carte** : confirme que « éviter » se mesure facilement, et que le désir ne l'est pas (M3). Rappelle aussi le constat C7 : fuir les tics ne donne pas une identité.

### 2.3 Google Labs : Stitch et l'exploration créative
- **Source** : « Enabling Creative Exploration for Vibe Design Agents », arXiv 2609.15078 v4, 02/12/2026 (B, Google Labs) ; page de présentation https://labs.google/code/experiments/stitch-creative-exploration (C).
- **Méthode** : avant le code, le modèle propose 3 options de thème étiquetées « Safe (conventional) », « Premium (visually refined) », « Experimental (unexpected) », avec un poids de conventionnalité ; un tirage externe choisit ; le code est généré à réglage fixe.
- **Mesuré** : sur 168 prompts, les runs répétés passent de 1,00 option retenue à 2,84-2,94 sur 3 ; similarité des captures 0,6765 → 0,5438. Le tirage des thèmes ne change presque pas la préférence du juge LLM (35,3 % → 38,8 %). Le tirage des prompts d'image donne 1,32 victoire/défaite sans changer la similarité globale. En production (54 jours, 3,39 M tâches) : corrections stables, moins de « pouce baissé » avec un intervalle qui croise zéro, latence et erreurs en hausse.
- **Affirmé par les auteurs eux-mêmes** : « judge win rates reflect model rather than human taste » ; « judge scores cannot substitute for blinded evaluations by human designers ».
- **Lien avec la carte** : c'est le tirage V1.8 (R1) sous une forme mesurée. Il augmente la **variété**, pas la préférence. La variété n'est pas le désir. Touche M2, et rappelle que trois options restent trois thèmes (palette, polices, rayons), pas trois idées.

### 2.4 Lovable, v0, Bolt, Framer AI
- **Source** : sailop.com, « v0 vs Lovable vs Bolt vs Framer AI », 13/06/2026, mis à jour 19/11/2026 (D/E, lecture des documentations des éditeurs). La page dit avoir retiré une version antérieure qui décrivait des pages générées sans trace des runs.
- **Lovable** : quand le prompt laisse le look ouvert, il pose des questions de design avant de construire (palette, duo de polices, mise en page, jusqu'à 4 options chacune, de « asymmetric » à « card grid ») et présélectionne la première option. La documentation Lovable « design guidance » n'a pas pu être ouverte directement (redirigée vers une bibliothèque de prompts) ; le constat vient donc de ce tiers.
- **v0** : « trained on the default implementations of the shadcn/ui components » ; la sortie passe par un système de design fourni (Design Systems 2.0).
- **Bolt** : son propre blog reconnaît qu'un prompt vague donne « a workable but cookie-cutter app ».
- **Framer AI** : génère sur un canevas que l'on retouche à la main.
- **Mesuré** : rien. Ce sont des mécanismes documentés.
- **Lien avec la carte** : ces outils délèguent la direction à l'utilisateur (questions, système de design, retouche). Aucun ne prétend trouver seul une idée tirée du sujet. Lovable présélectionne la première option, donc la plus probable.

### 2.5 Figma Make, Relume, Magic Patterns
- **Figma Make** : agrégateur d'avis usefulai.com (D), « Generic output from prompts » cité dans 8 avis ; la réponse de Figma est le « Make kit » (bibliothèque, variables, composants) pour rester dans la marque.
- **Relume** : plan du site, wireframes en composants non stylés, puis « style guide concept » (documentation, C). Il sépare structure et style, sans mécanisme d'idée publié.
- **Magic Patterns** : « Presets » et systèmes de design pour la cohérence (documentation, C).
- **Mesuré** : rien sur le plafond. **Lien avec la carte** : ces outils visent la cohérence avec une marque existante. Pour un brief sans marque ni photo, comme Kola, ils n'apportent pas de direction propre.

### 2.6 Skills de goût publiés (Taste, Impeccable, autres)
- **Taste Skill 2.6** (fichier lu : https://raw.githubusercontent.com/Leonxlnx/taste-skill/main/skills/taste-skill/SKILL.md, C) : tire un style par script (`style.mjs`), garde « about five fits », permet 3 alternatives en planche, interdit une liste de tics (« accent italics, 01/02, eyebrows… »), impose « at least eight distinct sections ».
- **Mesuré par des tiers** : Taste 11,0 contre 9,3 sans rien sur Opus 5.6 (daily.dev, 28/12/2026) ; Taste 81,3 contre 87,2 sans skill dans le banc Rams cité par le dépôt (sources-comparatif).
- **Lien avec la carte** : un skill lourd, orienté « éviter » et gabarit, ne garantit rien, et peut nuire. Cela rejoint le résultat du test 1 (DG v4 à 3,14× le coût, perdant).

### 2.7 Anthropic, « Harness design for long-running apps » (24/03/2026)
- **Source** : https://www.anthropic.com/engineering/harness-design-long-running-apps (C, déjà cité dans le dépôt).
- **Ce qui touche le plafond** : quatre critères donnés au générateur et à un évaluateur séparé : qualité de design, originalité, savoir-faire, fonctionnalité. L'auteur pondère davantage qualité et originalité, car « Claude already scored well on craft and functionality by default ». L'évaluateur navigue la page avec Playwright ; 5 à 15 itérations ; après chaque évaluation, le générateur choisit de raffiner ou de « pivot to an entirely different aesthetic ».
- **Affirmé, non chiffré** : « the wording of the criteria steered the generator » (« museum quality » fait converger les designs) ; l'auteur préférait « regularly » une itération intermédiaire.
- **Lien avec la carte** : c'est le seul dispositif trouvé où un évaluateur note explicitement l'originalité, séparément du savoir-faire, et où l'itération peut rouvrir la direction (M3, M4). Il reste un jugement de modèle, calibré sur le goût d'une personne.

### 2.8 Ce que les concurrents publient comme mesure
- Aucun éditeur trouvé ne publie une mesure de la **force d'une idée** ou du **désir**.
- Les mesures publiées portent sur : la variété entre runs (Google Labs), le nombre de signes d'IA (Slop Bench, tests de praticiens), la préférence par votes (Design Arena, Contra), la conformité à un style demandé (WebWeaver).

---

## 3. Recherche (axe b)

### 3.1 Homogénéisation et convergence
- **Design Creativity Bench**, arXiv 2610.11539 v2, 14/10/2026 (B, Kombai). Déjà dans le dépôt, relu : originalité 0,592 entre modèles contre 0,764 humain-modèle ; amplitude 0,581 contre 0,902 ; conformité > 90 %. L'introduction note que reformulation, prompts « créatifs », température et autres réglages simples « often have limited effects ».
- **Wenger et Kenett**, « We're Different, We're the Same », arXiv 2501.19361, 31/01/2025 (B ; version PNAS Nexus 2026, 5, pgag042, A, page de l'éditeur inaccessible : fetch refusé). Les réponses créatives des LLM se ressemblent plus entre elles que celles des humains entre elles, même entre modèles différents.
- **Verbalized Sampling**, Zhang et al., arXiv 2510.01171 v4, 15/07/2026 (B, accepté à COLM 2026 selon proceedings.mlr.press). Cause avancée : le « typicality bias » des données de préférence, les annotateurs préférant le texte familier. Parade : demander plusieurs réponses avec leurs probabilités. Diversité en écriture créative ×1,6 à 2,1 par rapport au prompt direct.
- **kirupa, 24/12/2026** : https://www.kirupa.com/ai_fundamentals/why_ai_made_interfaces_look_alike.htm (D). Même brief de promenade de chiens, 5 fois sur 3 modèles récents : 15 pages sur 15 crème, « Happy » dans les 15 titres. Ajouter les faits du sujet supprime « Happy » et les faux clients (0 sur 6) mais 4 pages sur 6 restent crème ; le crème ne part qu'en nommant les couleurs. Demander « Make it unique » laisse GPT et Gemini en crème (4 sur 4).
- **Handfixed, 15/12/2026** : https://handfixed.com/ai-slop-design/ (D/E). « When you tell a tool "not that," it reaches for the next safe answer, and the next safe answer turned out to be the same for everyone. » Le look anti-IA (crème, serif, mono) devient le nouveau look IA.
- **Lien avec la carte** : explique C7 (DG fuit le crème et tombe dans un gris sans identité). Touche M2 : la diversité doit être provoquée, pas demandée.

### 3.2 Génération d'idées : quantité, ordre, personas, rapprochement
- **Meincke, Mollick, Terwiesch, « Prompting Diverse Ideas »**, document de travail Wharton, 27/01/2024 (B), PDF lu. Les lots d'idées de GPT-4 sont moins divers que ceux de groupes humains ; la chaîne de pensée (100 idées courtes, puis les rendre « bold and different », puis les décrire) donne la plus grande diversité, proche des humains. Annexe B : les idées les plus fréquentes « often occur early in a completion request and hence running longer, more exhaustive, requests could be beneficial ». Les auteurs préviennent : la diversité peut s'obtenir en sacrifiant la qualité, et il reste à montrer qu'elle donne une meilleure meilleure idée.
- **PCWorld, 23/07/2026** (D, anecdote) : demander 100 noms de café ; les 10 premiers sont « The Daily Grind », « Bean There », « Brewed Awakening »… ; après révision pour diversité, « Blue Hour », « Borrowed Sugar ».
- **Deng, Brucks, Toubia (Columbia)**, « Two Mechanisms of LLM Idea Convergence », arXiv 2602.20408 v2, 04/11/2026 (B). Deux mécanismes : absence de partage des connaissances entre sessions, et fixation sur les premières idées. Les personas ordinaires augmentent la diversité entre sessions mais amplifient la fixation ; la chaîne de pensée réduit la fixation ; les deux ensemble donnent la plus grande diversité, « outperforming humans ». Mesure : diversité des idées, pas leur qualité.
- **« Breaking Homogeneity: Diversifying Persona Sets »**, arXiv 2609.30492, 24/09/2026 (B). Sur la tâche des usages alternatifs, des personas générés par évolution : diversité +78,8 %, originalité +26,1 %, validité 98,5 %. Hors design web.
- **Rapprochement de domaines** : « Unlocking LLM Creativity in Science through Analogical Reasoning », arXiv 2605.11258 (B), porte sur la science. Aucune mesure trouvée sur le design web. L'idée par rapprochement de la V1.8 (R2) n'a donc pas d'appui mesuré dans ce domaine.
- **Tirage aléatoire de contraintes** : aucune étude mesurée trouvée sur ce levier précis pour le design. Le plus proche est le tirage pondéré de Google Labs (2.3).
- **Lien avec la carte** : M2. Les résultats soutiennent « produire beaucoup, puis trier », avec deux réserves : ils mesurent la diversité, pas la force ; et la sélection reste à faire.

### 3.3 Juges de l'esthétique et du désir
- **Contra Labs, Frontier Design Benchmark** : page source https://contralabs.com/frontierdesign/blog (C, banc d'une place de marché de designers ; date de lancement novembre 2026 selon la presse). 33 briefs réels ou tirés de briefs réels, designers professionnels votant à l'aveugle.
  - Le rubrique de 35 dimensions suit le classement des modèles par les designers (r = 0,94). Mais les sites de référence faits par des humains n'y obtiennent que 73,6, sixièmes sur 16, alors que les designers les choisissent dans 74 % des votes (427 sur 577). Conclusion de Contra : le rubrique « doesn't measure "taste", which is what the designers were voting on ».
  - Écart juges IA / designers, rapporté par Web Designer Depot (21/12/2026) et Coastal Media Brand (31/12/2026) : sur les comparaisons humain contre modèle, les designers préfèrent le travail humain dans 75 % des votes, dix juges IA dans 32 % en moyenne (560 votes, 396 paires). **Non retrouvé sur la page source de Contra** : à considérer comme rapporté par la presse.
- **VAB**, arXiv 2605.12684 (B). Les notes scalaires d'une image s'accordent mal avec les comparaisons directes des mêmes experts ; la comparaison directe donne un meilleur accord entre annotateurs. Voir 1.2 pour les chiffres.
- **« AI Judges in Design »**, Edwards et al., arXiv 2504.00938, 01/04/2025, version du 24/08/2026 (B). Sur des croquis d'ingénierie, le meilleur juge VLM (exemples texte + image, avec raisonnement) atteint l'accord des experts pour l'unicité et la qualité du dessin, et égale ou dépasse des novices formés. Contredit en partie l'idée que les juges IA sont toujours mauvais : cela dépend de la tâche et du calibrage.
- **Juges de nouveauté**, « Old Ideas, Novel Problems », arXiv 2610.02022 v3 (B). Sur six juges, dire au juge que des relecteurs ont trouvé une idée nouvelle change son verdict sur plus de la moitié des paires identiques, parfois sous le hasard. Juger la nouveauté d'une idée par un LLM est instable.
- **Biais de raccourci**, « The Silent Judge », arXiv 2509.26072 (B). Les juges favorisent la réponse étiquetée « nouvelle » (2025 contre 1950) et suivent une hiérarchie de provenance (expert > humain > LLM), sans le mentionner dans leurs raisons. « Style over Substance », arXiv 2409.15268 (B) : les juges privilégient style et complétude.
- **Déjà dans le dépôt** : biais de position des juges visuels, DesignPref (α = 0,25), AUV-Bench (≤ 24,7 %).
- **Lien avec la carte** : M1, M3, M5, C3. Un juge peut bien classer des modèles entre eux et mal juger ce que des designers préfèrent. Un rubrique de défauts ne mesure pas le goût. La nouveauté d'une idée est particulièrement mal jugée par un LLM.

### 3.4 Best-of-N et sélection par juge
- **« Best-of-N Selection with Discrete Judges »**, arXiv 2612.10757, 07/12/2026 (B). Quand le juge donne des notes discrètes, les ex æquo limitent la sélection ; la qualité sélectionnée plafonne au niveau des meilleurs candidats à égalité en tête. Théorique, pas appliqué au design.
- **Google Labs** (2.3) : la sélection se fait par tirage, pas par juge ; la préférence est ensuite mesurée par un juge LLM dont les auteurs limitent eux-mêmes la portée.
- **Lien avec la carte** : C3. Si le juge ne distingue pas finement, la règle de sélection décide à sa place. Aucune étude trouvée ne montre qu'un best-of-N jugé par un modèle améliore le désir d'une interface.

### 3.5 Benchmarks de design web
- **Design Arena**, méthodologie https://www.designarena.ai/about (C). Quatre modèles anonymes, tournoi par paires, Bradley-Terry, votes de la communauté. Thanor (10/11/2026, D) note que les écarts du haut du tableau « websites » sont petits et que l'ordre bouge chaque semaine. Mesure une préférence moyenne de visiteurs, sur des prompts courts, sans critère d'idée.
- **WebDev Arena** : déjà dans le dépôt (26 % d'égalités, 18 % « les deux mauvais »). La page du blog n'a pas pu être relue aujourd'hui (contenu non rendu).
- **Contra** (3.3) : briefs réels de 138 mots en médiane, designers professionnels, et le constat que le rubrique et le goût divergent sur les sites humains.
- **Lien avec la carte** : M3, M5. Les classements publics mesurent une préférence, pas une idée ; le seul banc trouvé qui compare à des sites de designers (Contra) montre que les grilles et les juges IA ratent ce que les designers choisissent.

---

## 4. Pratique des studios (axe c)

- **NN/g, « Facilitating an Effective Design Studio Workshop »**, Kate Kaplan, 02/07/2017 : https://www.nngroup.com/articles/facilitating-design-studio-workshop/ (E, source reconnue en UX). Quatre temps : esquisser plusieurs idées chacun ; présenter et critiquer ; converger ; prioriser. « It is critical to give participants a quantity goal rather than a quality goal » ; la contrainte de temps « keeps participants from censoring ideas too early ». Crazy 8s : 8 idées en 5 minutes. La critique porte sur « how well a design does or does not satisfy established design criteria ».
- **Moonb, « The Graphic Design Process, Step by Step »**, 28/01/2026 (E, praticien). Idéation « quantity over quality », objectif « forty thumbnails, because the first ten ideas are almost always the obvious ones ». Puis convergence vers « two or three distinct directions, each a different valid reading of the same brief », chacune présentée avec sa raison d'être, « because the moment a client picks on taste alone, the conversation stops being about the work ».
- **Battle of the Bit, processus de mood board**, 12/10/2026 (E, studio). Écrire la phrase de direction avant d'ouvrir un outil d'images ; « two or three distinct directions », dont une « safe-but-elevated », une de différenciation, une « stretch » ; les montrer une par une ; poser des questions structurées (« Which board would be hardest for your closest competitor to copy? ») plutôt que « do you like it? ».
- **The Good Canvas, processus d'identité**, 10/05/2026 (E, studio). Position inverse : « We usually develop one strong concept rather than three half-baked ones. Three options force you to choose between compromises. »
- **« The Big Idea »**, Fabulous Media (E, marketing). Une grande idée est « true to the brand », « distinctive », « elastic » : elle peut produire beaucoup d'exécutions. Test proposé : esquisser dix exécutions d'une idée ; si l'équipe bloque après trois, c'est une exécution, pas une idée. Écrire les idées en phrases avant toute exécution.
- **AIGA, « How to Survive a Critique »**, Karen Cheng (E). La critique part du concept : « the group can then discuss whether or not your basic concept is compelling. If the concept is viable, participants should try to offer suggestions that might improve the design execution. » Le concept se juge avant l'exécution.
- **Lien avec la carte** : M1, M2, C3. Les studios séparent trois moments : beaucoup d'idées sans jugement, choix entre deux ou trois directions réellement différentes, puis exécution et finition. Le concept se juge avant le fini. Le critère d'élasticité (combien de parties de la page l'idée peut porter) est un test de force formulable en mots.

---

## 5. Contradictions entre sources

1. **Effet de frontend-design** : seul skill qui change le design chez Tabish (18/11/2026, Opus 5.5, 1 run) ; 10e sur 20 et presque égal à rien chez daily.dev (28/12/2026, Opus 5.6, 25 pages). Les modèles et les grilles diffèrent ; les deux mesurent des signes d'IA.
2. **Juges IA** : « AI Judges in Design » trouve un juge VLM au niveau des experts sur des croquis ; VAB trouve un grand écart sur l'art et la photo ; Contra (via la presse) trouve que les juges IA préfèrent les sites IA quand les designers préfèrent les sites humains. Le verdict dépend de la tâche, du format (note ou comparaison) et du calibrage.
3. **Rubrique contre goût** : Contra trouve une forte corrélation rubrique-Elo entre modèles (r = 0,94) et une divergence sur les sites humains. Une grille peut classer des modèles sans mesurer ce qui fait choisir un designer.
4. **Diversité contre qualité** : Google Labs augmente la variété sans gain net de préférence pour les thèmes ; Meincke prévient que la diversité peut sacrifier la qualité. Plus d'options ne veut pas dire meilleure page.
5. **Nombre de directions** : la plupart des studios présentent deux ou trois directions ; The Good Canvas en défend une seule, bien travaillée.
6. **Personas** : Columbia trouve que les personas ordinaires augmentent la diversité entre sessions mais amplifient la fixation dans une session ; l'étude sur les personas évolutifs rapporte des gains nets. Les protocoles diffèrent.

---

## 6. Ce que ça implique pour nos manques (constats seulement)

- **M1, juger la force d'une idée** : les studios jugent le concept avant l'exécution (AIGA) et disposent de critères formulables : propre au sujet, distinctif, capable de porter plusieurs parties de la page (Fabulous Media). Côté machines, les juges de nouveauté sont instables (arXiv 2610.02022). Le seul contrôle amont répandu est le test du prompt voisin de frontend-design, qui vérifie qu'une idée n'est pas générique, pas qu'elle est forte.
- **M2, produire beaucoup puis trier** : appuyé par des mesures de diversité (Meincke 2024, Verbalized Sampling, Columbia) et par la pratique (NN/g, Moonb : les premières idées sont les plus évidentes). Réserve : ces travaux mesurent la diversité, pas la force de l'idée retenue.
- **M3, juger le désir** : les mesures publiées comptent des signes d'IA, de la variété ou des votes. Contra montre qu'un rubrique de 35 dimensions suit le classement des modèles mais déclasse les sites humains que les designers choisissent. Aucune mesure du désir lui-même n'a été trouvée.
- **C3, le fini contre l'idée** : aucune source ne valide une règle qui exige « aussi fini » au stade de l'esquisse. Les studios jugent la direction sur des planches ou des phrases, avant la finition. Les juges IA sont sensibles à des indices de surface (style, récence, position).
- **M4, retravailler l'idée sur rendu** : Anthropic décrit une boucle où le générateur peut changer entièrement de direction après une évaluation ; c'est un récit d'éditeur, sans chiffres.
- **M5, juge éprouvé** : les résultats sont contradictoires selon la tâche (3.3). Le dépôt a déjà retenu le double passage croisé ; les sources ajoutent que l'accord avec des designers doit être vérifié sur la tâche précise, ici des pages web.
- **Concurrents** : aucun outil trouvé ne publie de méthode mesurée pour trouver une idée tirée du sujet. Ils proposent des questions de style (Lovable), des systèmes de design (v0, Figma, Magic Patterns), des listes anti-tics (skills), ou plusieurs options de thème (Stitch, Google Labs).

---

## 7. Limites

- **Non ouverts ou inaccessibles** : PNAS Nexus (Wenger et Kenett, fetch refusé) ; documentation Lovable « design guidance » (redirigée) ; blog WebDev Arena (contenu non rendu) ; SSRN (délai dépassé).
- **Rapporté par la presse seulement** : l'écart 75 % contre 32 % entre designers et juges IA (Contra).
- **Petits échantillons** : Tabish (1 brief, 1 run par version, juge = auteur) ; kirupa (1 brief principal, 71 pages) ; Handfixed (12 sites).
- **Mesures indirectes** : Slop Bench compte des signes d'IA ; Google Labs juge par LLM ; les études d'idéation mesurent la diversité d'idées produit ou textuelles, pas des pages web.
- **Non cherché à fond** : le tirage aléatoire de contraintes en design, et le rapprochement de domaines appliqué au web. Aucune source mesurée trouvée, ce qui ne prouve pas qu'il n'en existe pas.
- **Dates** : certaines pages d'agrégateurs n'affichent pas de date de publication ; elles ne sont pas utilisées comme preuve.
