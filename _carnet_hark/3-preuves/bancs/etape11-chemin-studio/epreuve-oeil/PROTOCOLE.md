# Épreuve du juge (pièce 8, D86) — préparée à sec, aucun run

Question : peut-on confier à l'œil neuf le choix et les duels de goût ? Seuils fixés par Junior le 30/12/2026, avant tout jeu.

## Ce que le juge doit tenir
| Critère | Mesure | Seuil |
|---|---|---|
| **Effet (principal)** | 6 pages réelles ; un tour qui ne corrige que ce que l'œil a nommé ; Junior à l'aveugle, avant/après, dans les deux ordres | après préférée dans les deux ordres ≥ 4/6, et 0 bloquant introduit |
| Accord | 8 paires au verdict aveugle connu de Junior (bancs 2, 6, 7) ; réussie seulement si son avis sort dans les deux ordres, deux agents distincts | ≥ 6/8 (au hasard : 0,42 %, 1 sur 236) |
| Rappel | 12 pages plantées (9 défauts invisibles à la machine : hiérarchie plate, deux foyers, rythme cassé ; 3 contrôles qu'elle voit) + les défauts déjà vus par Junior sur les pages réelles | ≥ 60 % |
| Fausses alertes | 6 pages réelles ; tout défaut que Junior ne confirme pas compte comme inventé | ≤ 1 par page en moyenne |
| Témoin | l'auto-critique (même images, « tu as construit cette page ») | l'œil retrouve plus, sans plus de fausses alertes |

Tout tenu : `eprouve` (il choisit et tranche les duels de goût, étiquette « goût vérifié par le juge »). Avant l'épreuve (`non eprouve`) : il choisit aussi, étiquette « goût choisi par un juge non éprouvé, NON VÉRIFIÉ » (D105). Un seuil manqué : `recale` (ne choisit jamais ; passer à une autre famille si disponible, sinon palier sans juge « design non jugé » ; une réparation reste gardée par la règle machine, D115). L'effet manqué : ses défauts restent des signaux, pas des ordres de tour.

À planter au run : texte sur un visage, sur une photo de Terrific (hors dépôt).

## Déroulé (feu vert de Junior et billing_status d'abord)
1. `python3 epreuve.py preparer --sortie /workspace/work/e11/epreuve-oeil` (0 jeton ; hors dépôt, la clé avec).
2. Accord : un agent neuf par dossier `accord/<paire>/agent-1` et `agent-2`, message = sa consigne.md (16 agents).
3. Critique et témoin : par dossier `critique/<page>` et `temoin/<page>` : appel 1 (libre/consigne-libre.md), `oeil.py figer`, appel 2 (questions/consigne-questions.md), `oeil.py clore` (36 agents, deux appels chacun).
4. Marquage par Junior (marquage-gabarit.json → marquage.json) : page plantée, défaut planté retrouvé ou non ; page réelle, défauts déjà vus retrouvés et défauts non confirmés. Junior marque sans savoir lequel est l'œil et lequel le témoin (Hark mélange les deux listes).
5. Effet : pour les 6 pages réelles, un agent neuf corrige seulement les défauts de oeil.md ; `controle.py` ; `duel.py poser` avant/après ; Junior répond sur agent-1 puis agent-2 sans voir la clé (effet-gabarit.json → effet.json).
6. `python3 epreuve.py noter /workspace/work/e11/epreuve-oeil` → resultat.md et juge-statut.json, copiés ici avec les réponses (la clé révèle les pages : après le verdict seulement).

## Coût prévu
16 + 36 × 2 + 6 (tours d'effet) = 94 appels d'agents environ, plus le temps de Junior : 18 pages à marquer, 12 comparaisons. À jouer en deux séances si le quota l'exige : accord d'abord (le moins cher, et il dit déjà si le juge vaut quelque chose).

## Limites
- Pages plantées et réelles préparées sans tribunal : pas de gros plans, l'appel 2 ne demande que « livrer ». Le rappel mesure le regard libre. Pour l'effet, controle.py tourne avant le tour, donc l'œil y reçoit ses questions.
- Les pages plantées le sont par CSS injecté : un défaut grossier, plus facile qu'un défaut réel. Le rappel y est un plafond, pas une mesure sur le terrain.
- Les 8 paires viennent de bancs où Junior a jugé une planche ; le juge voit des tranches. Même matière, autre présentation.
- VAB (art et photo) : un modèle retrouve l'image préférée 47 % du temps contre 87 % pour l'humain ; un indice, pas une mesure sur des interfaces.
