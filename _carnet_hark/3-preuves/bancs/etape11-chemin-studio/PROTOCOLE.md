# Étape 11 : chemin studio (Pistes, v3.1, D68), protocole (28/12/2026, zéro run)
Statut : préparé à sec. Aucun run sans feu vert de Junior et billing_status. Règle de verdict : D69.

## Essai 1 (réparation) : bras B seul
But : savoir si le chemin tient debout, ce qu'il coûte et où il casse. Il ne dit pas que B est meilleur (D69).
1. **Entreprise** : une vraie entreprise de Douala choisie par Junior, avec de bonnes photos publiques. Usage d'étude, jamais mis en ligne.
2. **Préparation (zéro run)** : SOURCE/donnees.md = faits relevés sur ses pages publiques, chaque ligne avec sa page ; SOURCE/matiere/ = ses photos ; 3 à 5 références de 2-sources/references/ choisies pour le sujet ; 2 ou 3 vraies pages de studio du même secteur (boussole, D68), hors dossier de l'agent.
3. **Contrôle de l'instrument avant run** : verite.py sur la page actuelle de l'entreprise avec --source donnees.md → 0 bloquant attendu ; sinon corriger donnees.md. Puis sur une copie avec un faux prix → bloquant attendu.
4. `bash preparer.sh --presence personne|sans-personne [--juge PALIER] [--statut juge-statut.json] SOURCE /workspace/work/e11/b B ref1 ref2` (2 références au plus, D81 ; `--presence` obligatoire, D105/D114)
5. **Phases** (un agent neuf par phase, consigne : « Lis constitution.md, puis consigne-studio.md, puis journal.md et PHASE.txt ; fais la phase ») :
   - Phase 1 esquisses → `verifier-phase.sh DOSSIER 1` → planche envoyée à Junior → choix.txt (X, Y ou Z).
   - Phase 2 construction + machine → `verifier-phase.sh … 2` → page envoyée → remarques-1.txt.
   - Phase 3 critique 1 (`remarques-1.txt` exigé) → `… 3` → `remarques-2.txt` optionnel (1 ou 2 tours selon Studio 6). Phase 4 critique 2 éventuelle, finition, bulletin → `… 4`.
6. **Remarques** : au plus 3 par tour ; dire ce qui ne va pas (faible, tiède, de trop), jamais la solution.
7. **Relevés** : rendus gardés après chaque phase (rendus/apres-phase-N, premier-rendu.html) ; porte, détecteur, verite sur chaque rendu ; durée et appels par phase ; remarques classées choix / réparation.
8. **Sortie** : RESULTATS.md : ce qui a cassé, ce qui a coûté, ce qui est à réparer avant l'essai 2. Consigne figée ensuite pour les projets du verdict.

## Projets du verdict (après réparation) : A contre B
- Trois projets ou plus, deux bras chacun ; même dossier, mêmes références, mêmes arrêts, même nombre de remarques ; A sans constitution, sans consigne, sans outils (consigne-temoin-A.md). A et B joués en alternance, phase par phase.
- Premiers rendus des deux bras gardés (avant toute remarque).
- **Test 1 (D116-D122, 31/12)** : le verdict pré-enregistré est dans `../test1-studio-autonome/PROTOCOLE.md`. Pour ce test, A est le modèle seul en un appel (`consigne-toute-ia.md`), et les juges sont Junior à l'aveugle plus le juge machine Grok 4.6. La règle « trois juges : Junior + deux naïfs » ci-dessous ne s'applique pas au test 1.
- Jugement à l'aveugle : A, B et la page actuelle de l'entreprise, pages de studio à côté comme repère. **Trois juges : Junior + deux personnes qui n'ont rien vu** ; victoire à 2 voix sur 3. En cas de désaccord entre Junior et les deux naïfs d'accord entre eux, les naïfs l'emportent (Junior a vu les pages en les corrigeant) ; Junior départage seulement si les naïfs sont partagés. À défaut de deux naïfs : victoire seulement si Junior et le naïf sont d'accord, sinon nul (D96).
- **Bras à l'aveugle pendant le travail (D96)** : `python3 aveugle.py tirer PROJET DOSSIER_A DOSSIER_B --cle CLE` avant la phase 1 ; tout ce que Junior reçoit (planches, pages) passe par `aveugle.py envoyer` sous X / Y ; ses choix et remarques reviennent par `aveugle.py ecrire --etiquette X|Y`. Clé hors de vue (pas dans les envois) jusqu'au verdict, puis `aveugle.py reveler`. Recette : test_aveugle.py.
- **Brief commun (D96)** : SOURCE/brief.md, une ligne, identique pour A, B et le rendu toute IA.
- Critères fixés d'avance (D69) : préférence à l'aveugle et « la livrerais-tu ? » ; proximité des pages de studio ; part de réparations dans les remarques ; coût (durée, appels) ; 0 bloquant de vérité et d'accessibilité.

## Fichiers
aveugle.py + test_aveugle.py (D96) ; consigne-toute-ia.md (D96).
consigne-studio.md (lue après la constitution v1.13 ; taille suivie par justification ligne à ligne, D109, plus par un plafond d'octets) ; consigne-temoin-A.md ; preparer.sh ; verifier-phase.sh. Essai à sec du preparer le 28/12 (dossier factice) : B et A préparés, garde-fou de phase 1 actif.
- Toute IA : rendu **indépendant**, un agent neuf modèle seul par projet (consigne-toute-ia.md), jamais le rendu du bras A : sinon B est construit contre A (D96, remplace la règle « pas de doublon » de D82).
- Choix : quand choix.txt est écrit, le harnais copie l'esquisse choisie en esquisses/choisi.html (fidelite.py la compare au livré) ; la personne choisit, sinon le juge choisit toujours (D105, « choisir n'est pas certifier ») ; seule l'étiquette dépend de son statut : juge éprouvé, goût vérifié par le juge ; sinon « goût choisi par un juge non éprouvé, NON VÉRIFIÉ ». Outils du juge : `oeil.py preparer --mode choix` (idée de chaque écran, même idée ?) puis `duel.py choix` et `duel.py trancher-choix` (B, C contre A, deux agents par paire, règle D82). juge-choix.md est retiré (D86).

## Œil neuf (pièce 8, D86)
- Sur chaque page neuve (après les phases 2 et 4), le harnais : `oeil.py preparer livrable/index.html --brief … --sortie oeil/critique-N --tribunal tribunal.json` ; appel 1 (agent neuf, consigne-libre.md) ; `oeil.py figer` ; appel 2 (le même agent, consigne-questions.md) ; `oeil.py clore` → oeil.md.
- Essai 1 : oeil.md n'est pas donné à l'agent ; il est rangé à côté des remarques de Junior (rappel sur une page réelle) et cité au bulletin. Sans personne, le juge choisit même s'il n'est pas éprouvé ; seule l'étiquette change (D105).
- Duels sans personne : `duel.py poser` puis `duel.py trancher --nature gout|reparation` (réparation : défaut cité, portee.py sans rien hors zone, aucun bloquant introduit). Changement de goût : gardé seulement s'il gagne dans les deux ordres, quel que soit le statut du juge ; seule l'étiquette en dépend (D105).
- Épreuve du juge : epreuve-oeil/ (PROTOCOLE.md, epreuve.py), jouée avant les projets du verdict, feu vert et quota requis. Son juge-statut.json est lu par duel.py.
- **Câblé (31/12, D105/D114/D115)** : `sans-personne.py` (recette `test_sans_personne.py`), `preparer.sh --presence`, `verifier-phase.sh`, `duel.py`, `finition.py`, `note.py`.
## Mode sans personne : rôle de l'orchestrateur (D105, D114, D115)
Aucun script du harnais n'appelle de modèle : la session qui pilote le run (l'orchestrateur) lance chaque agent neuf (constructeur par phase, et agents juges). Le harnais (`preparer.sh`, `verifier-phase.sh`, `sans-personne.py`) prépare les dossiers, écrit `choix.txt` et `remarques-N.txt` depuis les réponses des juges, et vérifie les empreintes (`rendus/harnais-gardes.json`).

Paliers (`juge.txt`) : `personne` · `autre-famille` · `meme-modele` (palier plus bas, dit dans la note) · `sans-juge` (contrôles machine seulement : A au choix, changements de goût retirés en critique (réparations valides gardées), note « design non jugé »). Un juge recalé (`juge-statut.json = recale`) ne choisit jamais : utiliser une autre famille, sinon le harnais bascule au palier `sans-juge`.

Séquence complète sans personne :
1. **Préparation** : `bash preparer.sh --presence sans-personne --juge PALIER [--statut juge-statut.json] SOURCE DOSSIER B [REF1 REF2]`. Déposer le rendu `toute-ia/` (un agent neuf, `consigne-toute-ia.md`).
2. **Phase 1 (esquisses)** : lancer un agent constructeur neuf (`constitution.md`, `consigne-studio.md`, `journal.md`, `PHASE.txt`), puis `bash verifier-phase.sh DOSSIER 1`.
3. **Choix** : `python3 sans-personne.py preparer-choix DOSSIER`.
   - Au palier `sans-juge` (ou juge recalé) : `choix.txt` (piste A) est déjà écrit, aucun appel de juge.
   - Sinon : lancer 1 agent juge neuf sur `oeil/choix/libre` (`consigne-libre.md` → `libre.json`) et 6 agents juges neufs distincts sur `duels-choix/{B-contre-A,C-contre-A,C-contre-B}/agent-{1,2}` (`consigne.md` → `reponse.json`), puis `python3 sans-personne.py clore-choix DOSSIER`.
4. **Phase 2 (construction)** : lancer un agent constructeur neuf, puis `bash verifier-phase.sh DOSSIER 2` (vérifie la garde de `choix.txt`, copie `choisi.html`, écrit `alertes.md`).
5. **Critique 1** : `python3 sans-personne.py preparer-critique DOSSIER 1`.
   - Au palier `sans-juge` : `remarques-1.txt` est déjà écrit (« design non jugé »).
   - Sinon : lancer un agent œil neuf (appel 1 : `oeil/critique-1/libre/consigne-libre.md` → `libre.json`), exécuter `python3 oeil.py figer DOSSIER/oeil/critique-1`, relancer le même agent (appel 2 : `questions/consigne-questions.md` → `questions.json`), puis `python3 sans-personne.py clore-critique DOSSIER 1`.
6. **Phase 3 (retouches)** : lancer un agent constructeur neuf et attendre la fin de ses retouches. Pour un changement de goût : `python3 sans-personne.py poser-duel DOSSIER 1`, lancer 2 agents juges neufs sur `duels-critique/tour-1/agent-{1,2}`, puis `python3 sans-personne.py trancher-duel DOSSIER 1 --nature gout` (si perdu ou réponse manquante, l'ancienne version revient). Ensuite seulement, `bash verifier-phase.sh DOSSIER 3` (vérifie l'empreinte de `remarques-1.txt` et `oeil.json`, et garde la version retenue, qui sert de base au tour 2).
   - **Réparation d'un défaut nommé**, à tous les paliers : après les retouches, lancer `controle.py` sur le livrable, puis directement `python3 sans-personne.py trancher-duel DOSSIER 1 --nature reparation --cite "CLÉ OU DÉFAUT"` (ajouter `--zone "#id"` si le défaut ne donne pas lui-même sa zone). Aucun juge nécessaire. La réparation est gardée si rien ne change hors zone et qu'aucun bloquant n'apparaît. Ne pas mélanger réparation et goût dans le même tour.
   - À la fin, `verifier-phase.sh DOSSIER 3` remet la version précédente si le livrable a changé sans verdict valide pour cette version exacte. Il en va de même pour le tour 2, au début de `finition.py debut` ou, sans finition, à `verifier-phase.sh DOSSIER 4`.
7. **Critique 2 (optionnelle, Studio 6 : 1 ou 2 tours)** : mêmes commandes avec `2` (`preparer-critique 2`, `clore-critique 2`, `poser-duel 2`, `trancher-duel 2`). `verifier-phase.sh 4` vérifie `remarques-2.txt` s'il existe.
8. **Phase 4 (finition et livraison)** : lancer un agent constructeur neuf. Pour chaque lot d'amélioration où `finition.py` pose un duel (`rendus/finition/duel-N`), lancer 2 agents juges neufs sur `agent-1` et `agent-2`, puis `python3 outils/finition.py DOSSIER trancher`. Clore par `bash verifier-phase.sh DOSSIER 4` (`note.py` écrit `bulletin.md` avec palier, statut et étiquette).

Limites du harnais : les gardes détectent une absence, une incohérence ou une altération de `choix.txt` / `remarques-N.txt`, mais ne peuvent pas empêcher un orchestrateur de rédiger lui-même les réponses de juge ni vérifier techniquement la famille de modèle utilisée.
