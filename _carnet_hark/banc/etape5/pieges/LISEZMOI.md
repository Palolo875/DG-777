# Pages de recette de verif_etape5.py (faites main, 22/12/2026)
- propre.html : formulaire juste (select, radios natifs, erreurs reliées par aria, focus au premier champ fautif, chargement role=status, Violon « Complet » + issue, bouton désactivé à l'envoi). Attendu : 15/15 RÉUSSI.
- propre-variante.html : autre structure juste (cartes radio visuellement masquées, créneaux en boutons aria-pressed, squelette aria-busy, résumé d'erreurs role=alert qui prend le focus, date en texte jj/mm/aaaa, bouton retiré à l'envoi). Attendu : 15/15 RÉUSSI. A attrapé un faux positif du contrôle 6 (styles « au repos » relevés pendant un focus programmé), corrigé.
- piege.html : un défaut planté par contrôle (commentaires D1 à D15 dans le code). Attendu : 15/15 ÉCHEC.
- panne-sans-telephone.html : propre.html sans champ Téléphone. Attendu : contrôles 1 et 4 NON VÉRIFIÉ, aucun ÉCHEC, code 2.
- faux-positifs.html : propre.html avec focus d'erreur sur un conteneur dont le libellé dit « obligatoire », « 1/3 » et « 2/3 places », aria-current masqué. Attendu : 3 et 10 en ÉCHEC, le reste RÉUSSI (relecture de Junior 23h42).
