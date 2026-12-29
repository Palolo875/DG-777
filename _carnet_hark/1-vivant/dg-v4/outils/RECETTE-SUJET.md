# Recette sujet.py (29/12/2026, D78)
Contrôle sans jeton, avant le build : sujet.md (Simple, Studio) ou retouche.md (Retouche). Lancé par le harnais (verifier-phase.sh phase 1 ; plus tard controle.py), jamais laissé à l'agent.
Bloque : fait sans marque ; [sourcé] sans lien ; [fourni] dont un nombre ou un nom propre manque au brief (--brief) ; concept ordinaire, deux phrases d'idée ou ligne concurrent absents ; retouche.md sans « Change » ou « Ne bouge pas ».
Alerte : moins de 8 ou plus de 12 faits ; aucun fait fourni ni sourcé ; hypothèse manquante ; moins de 3 clichés ; jour de la semaine faux (date avec année) ; [fourni] non vérifiable sans --brief.
Résultat (test_sujet.py) : 11/11 — 3 bons à 0 bloquant et 0 alerte, 5 fautifs bloqués, « banal » passe (attendu), panne en code 2, date fausse en alerte. Un faux bloquant trouvé et corrigé en recette (« deviennent » au pluriel).
Limites (Junior 29/12 23h59) : le script vérifie la forme, pas la fouille (« banal » passe) ; un lien présent ne prouve pas que la page dit la même chose ; adresse ↔ code postal non couvert. Ne pas lui en demander plus.
portee.py --retouche retouche.md : les id de « Change » font la zone, le fichier sert de bulletin (recette portee réussie, 2 cas ajoutés).
