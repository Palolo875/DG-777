# Critère de réussite global de DG amélioré — VALIDÉ par Junior (21/12 23h54)
DG amélioré réussit s'il fait mieux que V1.8 et que le modèle seul, à coût tenu, sans tricher sur la preuve. Mesuré au banc (palier 1 puis 2), jamais affirmé sans run.

1. Rendu : sur chaque brief du banc, DG amélioré ≥ V1.8 et > modèle seul, à l'aveugle, pour au moins 2 juges dont Junior (planche sans nom de bras). Égalité avec V1.8 = échec du gain, pas de la sécurité.
2. Correction : 0 bloquant `porte.py` à la livraison ; 0 fait inventé (avis, note, chiffre de preuve, statut confirmé non confirmé, D45) ; 0 donnée personnelle sans accord (D38).
3. Coût : `compteur.py` contre le témoin (modèle seul, même brief) dans le budget D5 : LITE ≤ 1,2×, STANDARD ≤ 1,5×, DIRECTION ≤ 3×. Sans témoin ou sans trace .jsonl comparable : « non mesuré sans témoin », jamais compté comme validé.
4. Routage : sur le test de routage, l'agent ouvre la bonne fiche#section sans qu'on la lui donne dans ≥ 5 cas sur 6.
5. Lisibilité du paquet : cœur ≤ 7 Ko ; chaque section de fiche ≤ 2 Ko, lisible seule (fiches.py 0 défaut).
Échec franc si : un bras DG livre un bloquant ou un faux signe de preuve ; ou le gain de rendu n'apparaît chez aucun juge ; ou le coût dépasse le plafond du mode.
