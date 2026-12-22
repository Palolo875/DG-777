# Remesure du bras B seul (2026-12-22, 09h43-09h46 WAT, commit 3339b69)
Même brief (Run 26), mêmes données (donnees.md), STANDARD, sous-agent Hark, même modèle. Témoin A NON relancé (7 appels / 1,2 min, banc étape 2).

| | B étape 2 (1806e58) | B remesure (3339b69) | A témoin |
|---|---|---|---|
| Appels d'outils déclarés | 32 | 9 (7 shell + 2 écritures) | 7 |
| Appels shell tracés | 25 | 8 | 4 |
| Durée tracée | 5,7 min | 2,4 min | 1,2 min |
| Octets lus (sorties d'outils) | non mesuré | 33 149 o | non mesuré |
| Octets écrits (commandes + fichiers) | non mesuré | ≈ 7 KB commandes + 15 KB fichiers | non mesuré |
| Tours de contrôle | — | 3/3 (controle.py) | — |
| Verdict final | 0 bloquant, 1 alerte | 0 bloquant, 0 alerte, 7 tests littéraux OK ; refs NON VÉRIFIÉ (code 2) | 1 bloquant, 6 alertes |
| Références lues | 3 | 0 | 0 |

Ratios provisoires contre A : 1,3× en appels, 2,0× en durée.
Tokens : NON COMPTÉS (le harnais ne donne pas de compteur). Estimation sur octets (≈ 3,5 o/token) : ≈ 9 500 tokens de contenu lu, ≈ 6 000 écrits hors raisonnement ; l'entrée réelle cumulée (contexte relu à chaque tour, prompt système) est plus grande et inconnue.

## Biais de la mesure (ne pas lire comme définitif)
- Consigne du harnais « n'ouvre rien hors du dossier » + « lis par le shell » : l'agent n'a ouvert AUCUNE référence (étape 2 : 3) ni regardé sa capture. Une part de la baisse vient de là, pas des coupes C2/C3. À refaire avec le web autorisé pour comparer à 1806e58.
- Commandes très chaînées (une commande = typo + contrôle + captures) : le nombre d'appels baisse sans que le travail baisse autant ; la durée est le chiffre le plus sûr.
- Une seule trace ; qualité non jugée à l'aveugle.
- `parcours.py typo` au tour 3 : « Rien à corriger, ou page qui n'est pas déclarée en français » sur une page lang="fr" : message ambigu à revoir.
