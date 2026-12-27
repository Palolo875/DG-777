# Phase 1 — lignes par étape du cœur, 2026-12-20 ~12h10
## Faits V1.8 (SKILL.md 32,9 k)
§1 rôle 3,6k ; §2 classer 2,1k ; §3 contenu/premier objet 4,0k ; §4 diverger/direction 1,6k ; §5 trame 0,3k ; §6 composition/typo/couleur 2,3k ; §7 moyens/vérité 1,2k ; §8 boucle d'édition 1,9k ; §9 réponse/trace 4,7k ; §10 signal 8,0k.
Le découpage par étape existe déjà ; le problème = tout est lu d'office et les lignes ne disent pas quelle erreur elles évitent.
## Recherche
Anthropic, « Effective context engineering for AI agents » (29/09/2025, ouvert 20/12/2026) : plus petit ensemble de tokens à fort signal ; minimal ≠ court ; partir d'un prompt minimal et ajouter des consignes d'après les échecs observés ; pas de liste d'exceptions, des exemples canoniques ; contexte « juste à temps » ; notes structurées.
## Proposition : 6 étapes, 1 ligne chacune dans le cœur (~1 Ko), le détail ≤2 Ko lu à l'étape
1. Lire le brief — but + portée → mode (D12) ; 2-3 hypothèses + la porteuse (D18) ; faits du brief → tests + contrôle de réalité (D20). Évite : Run 26 mal classé, Run 22 erreur livrée.
2. Regarder avant de dessiner — 2-3 refs du brief (D2) ; écrire ce que toute IA ferait (trame + voisin, D15) et le rompre. Évite : squelette commun mini-runs 01/02.
3. Décider — une direction, son objet de preuve, ce qu'on refuse ; alertes tailles/couleurs (D16). Évite : modale.
4. Construire — vrai texte, vraie typo comparée sur le vrai titre, contenus d'exemple marqués, aucun faux signe de preuve (D3, D10). Évite : faux réalisme.
5. Regarder le rendu — verifier + œil séparé sur écran neuf (D14) ; porte de fin, max 3 tours (D10). Évite : critique séparée 0/18.
6. Livrer — checkpoint : hypothèse porteuse, écarts de réalité, vérifié/pas, contre-versions ≤2, coût ; sans réponse le choix tient (D11). Évite : traces longues non lues.
Règle d'écriture : chaque ligne nomme l'échec observé qu'elle corrige ; une ligne sans échec observé sort du cœur (panier 2 ou 3, D19).
Test : au banc, l'agent saute-t-il une étape ? une ligne ne change jamais le rendu → la retirer.

## Index compressé (12h15)
- Vercel, « AGENTS.md outperforms skills in our agent evals » (27/01/2026, ouvert 20/12/2026) : sans doc 53 % ; skill non invoquée dans 56 % des cas → 53 % ; skill + consigne explicite 79 % (fragile selon la formulation) ; index compressé 8 Ko dans AGENTS.md 100 % (40 Ko → 8 Ko sans perte), format pipe chemin→fichiers + « IMPORTANT: Prefer retrieval-led reasoning over pre-training-led reasoning ».
- Nuance : leur gain porte sur un savoir ABSENT de l'entraînement (API Next.js 16) ; le savoir design est en partie connu du modèle → l'index sert ici surtout à remplacer l'habitude (convergence), non démontré.
- V1.8 §10 = déjà un index signal→route, 8,0 k, en tableau prose, couvre les 85 routes.
- Brouillon : carte/index-brouillon.txt, 1,26 Ko, rangé par les 6 étapes (D21), seulement paniers 1-2, atelier en 1 ligne, consigne clé en tête.
