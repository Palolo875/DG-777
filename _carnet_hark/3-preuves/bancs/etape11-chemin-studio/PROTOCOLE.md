# Étape 11 : chemin studio (Pistes, v3.1, D68), protocole (28/12/2026, zéro run)
Statut : préparé à sec. Aucun run sans feu vert de Junior et billing_status. Règle de verdict : D69.

## Essai 1 (réparation) : bras B seul
But : savoir si le chemin tient debout, ce qu'il coûte et où il casse. Il ne dit pas que B est meilleur (D69).
1. **Entreprise** : une vraie entreprise de Douala choisie par Junior, avec de bonnes photos publiques. Usage d'étude, jamais mis en ligne.
2. **Préparation (zéro run)** : SOURCE/donnees.md = faits relevés sur ses pages publiques, chaque ligne avec sa page ; SOURCE/matiere/ = ses photos ; 3 à 5 références de 2-sources/references/ choisies pour le sujet ; 2 ou 3 vraies pages de studio du même secteur (boussole, D68), hors dossier de l'agent.
3. **Contrôle de l'instrument avant run** : verite.py sur la page actuelle de l'entreprise avec --source donnees.md → 0 bloquant attendu ; sinon corriger donnees.md. Puis sur une copie avec un faux prix → bloquant attendu.
4. `bash preparer.sh SOURCE /workspace/work/e11/b B ref1 ref2` (2 références au plus, D81)
5. **Phases** (un agent neuf par phase, consigne : « Lis constitution.md, puis consigne-studio.md, puis journal.md et PHASE.txt ; fais la phase ») :
   - Phase 1 esquisses → `verifier-phase.sh DOSSIER 1` → planche envoyée à Junior → choix.txt (X, Y ou Z).
   - Phase 2 construction + machine → `verifier-phase.sh … 2` → page envoyée → remarques-1.txt.
   - Phase 3 critique 1 → `… 3` → remarques-2.txt. Phase 4 critique 2, finition, bulletin → `… 4`.
6. **Remarques** : au plus 3 par tour ; dire ce qui ne va pas (faible, tiède, de trop), jamais la solution.
7. **Relevés** : rendus gardés après chaque phase (rendus/apres-phase-N, premier-rendu.html) ; porte, détecteur, verite sur chaque rendu ; durée et appels par phase ; remarques classées choix / réparation.
8. **Sortie** : RESULTATS.md : ce qui a cassé, ce qui a coûté, ce qui est à réparer avant l'essai 2. Consigne figée ensuite pour les projets du verdict.

## Projets du verdict (après réparation) : A contre B
- Trois projets ou plus, deux bras chacun ; même dossier, mêmes références, mêmes arrêts, même nombre de remarques ; A sans constitution, sans consigne, sans outils (consigne-temoin-A.md). A et B joués en alternance, phase par phase.
- Premiers rendus des deux bras gardés (avant toute remarque).
- Jugement à l'aveugle : A, B et la page actuelle de l'entreprise, pages de studio à côté comme repère. **Trois juges : Junior + deux personnes qui n'ont rien vu** ; victoire à 2 voix sur 3. En cas de désaccord entre Junior et les deux naïfs d'accord entre eux, les naïfs l'emportent (Junior a vu les pages en les corrigeant) ; Junior départage seulement si les naïfs sont partagés. À défaut de deux naïfs : victoire seulement si Junior et le naïf sont d'accord, sinon nul (D96).
- **Bras à l'aveugle pendant le travail (D96)** : `python3 aveugle.py tirer PROJET DOSSIER_A DOSSIER_B --cle CLE` avant la phase 1 ; tout ce que Junior reçoit (planches, pages) passe par `aveugle.py envoyer` sous X / Y ; ses choix et remarques reviennent par `aveugle.py ecrire --etiquette X|Y`. Clé hors de vue (pas dans les envois) jusqu'au verdict, puis `aveugle.py reveler`. Recette : test_aveugle.py.
- **Brief commun (D96)** : SOURCE/brief.md, une ligne, identique pour A, B et le rendu toute IA.
- Critères fixés d'avance (D69) : préférence à l'aveugle et « la livrerais-tu ? » ; proximité des pages de studio ; part de réparations dans les remarques ; coût (durée, appels) ; 0 bloquant de vérité et d'accessibilité.

## Fichiers
aveugle.py + test_aveugle.py (D96) ; consigne-toute-ia.md (D96).
consigne-studio.md (2 035 o, lue après la constitution v1.2, 2 504 o) ; consigne-temoin-A.md ; preparer.sh ; verifier-phase.sh. Essai à sec du preparer le 28/12 (dossier factice) : B et A préparés, garde-fou de phase 1 actif.
- Toute IA : rendu **indépendant**, un agent neuf modèle seul par projet (consigne-toute-ia.md), jamais le rendu du bras A : sinon B est construit contre A (D96, remplace la règle « pas de doublon » de D82).
- Choix : quand choix.txt est écrit, le harnais copie l'esquisse choisie en esquisses/choisi.html (fidelite.py la compare au livré) ; la personne choisit, sinon le juge choisit toujours (D105, « choisir n'est pas certifier ») ; seule l'étiquette dépend de son statut : juge éprouvé, goût vérifié par le juge ; sinon « goût choisi par un juge non éprouvé, NON VÉRIFIÉ ». Outils du juge : `oeil.py preparer --mode choix` (idée de chaque écran, même idée ?) puis `duel.py choix` et `duel.py trancher-choix` (B, C contre A, deux agents par paire, règle D82). juge-choix.md est retiré (D86).

## Œil neuf (pièce 8, D86)
- Sur chaque page neuve (après les phases 2 et 4), le harnais : `oeil.py preparer livrable/index.html --brief … --sortie oeil/critique-N --tribunal tribunal.json` ; appel 1 (agent neuf, consigne-libre.md) ; `oeil.py figer` ; appel 2 (le même agent, consigne-questions.md) ; `oeil.py clore` → oeil.md.
- Essai 1 : oeil.md n'est pas donné à l'agent ; il est rangé à côté des remarques de Junior (rappel sur une page réelle) et cité au bulletin. Sans personne, le juge choisit même s'il n'est pas éprouvé ; seule l'étiquette change (D105).
- Duels sans personne : `duel.py poser` puis `duel.py trancher --nature gout|reparation` (réparation : défaut cité, portee.py sans rien hors zone, aucun bloquant introduit). Changement de goût : gardé seulement s'il gagne dans les deux ordres, quel que soit le statut du juge ; seule l'étiquette en dépend (D105).
- Épreuve du juge : epreuve-oeil/ (PROTOCOLE.md, epreuve.py), jouée avant les projets du verdict, feu vert et quota requis. Son juge-statut.json est lu par duel.py.
- **Pas encore câblé (31/12, D105)** : aucun script du harnais (preparer.sh, verifier-phase.sh) n'appelle oeil.py ni duel.py ; verifier-phase.sh exige remarques-N.txt, écrit par la personne. Le mode sans personne n'existe donc pas encore dans le code. duel.py, finition.py et note.py suivent encore l'ancienne règle (juge non éprouvé : goût non tranché ; juge recalé : A reste) : à aligner sur D105 lors du câblage.
