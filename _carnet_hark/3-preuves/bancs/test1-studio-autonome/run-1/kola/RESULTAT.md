# Test 1, run 1 — Kola & Fils : résultat (1/1/2027, heure de Douala)

**DG (bras B) perd le brief Kola face au modèle seul (bras A).** Le test 1 est clos à 0/1 brief gagné par DG, après l'arrêt décidé par Junior (D126). Voir D127.

## Verdict et levée de l'aveugle
- Junior : « La page crème gagne nettement. Aucune des deux n'est encore au niveau studio. » Détails : [verdict-junior.md](verdict/verdict-junior.md).
- `aveugle.py reveler` : X = B (DG, page grise) ; Y = A (modèle seul, page crème). Clé : [cle.json](verdict/cle.json).
- Les deux juges machines grok-4.6 (bc-6e5e7049, bc-edddd81d) ont aussi préféré Y, dans les deux ordres : [juges-resultat.txt](verdict/juges-resultat.txt), [réponses et consignes](verdict/juges/).
- Accord juge machine / Junior : **1/1**. C'est un seul brief, donc rien de prouvé.

## Règle appliquée
Selon le protocole (D116-D122), DG gagne un brief seulement si Junior **et** le juge machine préfèrent B. Les deux préfèrent Y, donc A : Kola est perdu par DG. La garde de coût avait déjà échoué.

## Coût
| Bras | Durée | Agents |
|---|---|---|
| A — modèle seul | 14,64 min | — |
| B — DG | 45,97 min | 19 |

Ratio B/A : **3,14× > 3×** : garde de coût échouée. Détail ligne à ligne : [couts.tsv](../couts.tsv).

## Garde-fous
- A : **4 bloquants d'accessibilité** : contraste ×2, reflow à 320 px, texte sous un bouton. [garde-A.log](gardes/garde-A.log)
- B : **0 bloquant**. [garde-B.log](gardes/garde-B.log)

## Défaut non détecté
Junior a signalé que les titres de la page DG sont abîmés au rendu : les traits fins disparaissent, « Foumbot » se lit « Γoumbot » et « des » ressemble à « dcs ». La police a bien chargé, donc `contrat.py` ne voit pas ce défaut. Ajouter une épreuve de rendu des titres, par exemple relire le texte sur une capture et le comparer au DOM (défaut n°6 de [defauts-harnais.md](../defauts-harnais.md)).

## Leçons
- DG a retiré des défauts sans rien ajouter de désirable. Junior, sur la page DG : « elle n'a aucune identité ».
- **Aucune des deux pages n'est au niveau studio.** La page A, gagnante, reste un look par défaut selon Junior (fond crème, terracotta, italique, « 01, 02, 03 »).
- Il manque de la matière réelle et une idée propre à cette maison. Junior : « Les deux manquent de matière réelle : aucune photo du café, de l'atelier ni de Mireille Kola. Et aucune ne tient une idée propre à cette maison. »

## Contenu du dossier
- [A/livrable](A/livrable/index.html) et [B/livrable](B/livrable/index.html) : livrables finaux, identiques à ceux soumis au verdict.
- [autonome/X.html](autonome/X.html) et [autonome/Y.html](autonome/Y.html) : fichiers HTML autonomes.
- B/ : bulletin, choix, critiques, finition et journaux texte. Les captures de rendu, les versions intermédiaires et les copies des outils ne sont pas publiées.
- `verdict/cle.json` : clé réduite à Kola ; les correspondances préparées pour atelier et tdb (briefs arrêtés, D126) restent hors dépôt, pour pouvoir les reprendre à l'aveugle.
- Chemins absolus laissés tels quels : `/tmp/run/...` dans [B/rendus/finition/duel-2.cle.json](B/rendus/finition/duel-2.cle.json) et [B/rendus/finition/duel-3.cle.json](B/rendus/finition/duel-3.cle.json) (défaut n°2 du harnais) ; des chemins `/workspace/...` restent aussi dans certains fichiers.
