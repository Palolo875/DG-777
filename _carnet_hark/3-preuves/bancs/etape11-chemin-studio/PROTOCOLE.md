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
- Jugement à l'aveugle : A, B et la page actuelle de l'entreprise, pages de studio à côté comme repère. Junior + au moins une personne qui n'a rien vu (2 juges sur 3 pour une victoire).
- Critères fixés d'avance (D69) : préférence à l'aveugle et « la livrerais-tu ? » ; proximité des pages de studio ; part de réparations dans les remarques ; coût (durée, appels) ; 0 bloquant de vérité et d'accessibilité.

## Fichiers
consigne-studio.md (2 035 o, lue après la constitution v1.2, 2 504 o) ; consigne-temoin-A.md ; preparer.sh ; verifier-phase.sh. Essai à sec du preparer le 28/12 (dossier factice) : B et A préparés, garde-fou de phase 1 actif.
- Toute IA et témoin : au banc, le rendu « toute IA » sert de premier rendu du bras A (modèle seul) quand le brief et les fichiers sont identiques ; pas de doublon (D82).
- Choix : quand choix.txt est écrit, le harnais copie l'esquisse choisie en esquisses/choisi.html (fidelite.py la compare au livré) ; le choix revient à la personne, sinon au juge séparé (juge-choix.md) (D83).
