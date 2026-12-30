# Recette pièce 7, tribunal machine (D85, 30/12/2026)
| Recette | Résultat |
|---|---|
| test_controle.py (sain, introduit, valeur dans la clé, préexistant toujours bloquant, retour au sain au 3e tour, 4e tour refusé, nouvelle étape, premier rendu qui ment jamais sain, panne = NON VÉRIFIÉ code 2, inachevé) | 9/9 |
| test_fini.py (piège, propre avec popovertarget et écouteur sur le document, SVG encre touchée / séparée) | 6/6 |
| test_reparations.py (harnais à blanc, alertes.md tiré de tribunal.md) | 16/16 |
| test_etats_contrat_fidelite, test_verite, test_portee, test_amplitude, test_sujet | réussies |
Étape 6 après corrections : porte A6 = 1 bloquant (contraste 3,47:1, vrai) ; chevauchement SVG requalifié en alerte (encre comparée sur trois captures) ; texte sous l'en-tête collant en bas de page n'est plus bloquant (lisible en remontant). Vérité : 2027 des deux pages = NON VÉRIFIÉ « date dérivée ». B6 : menu absent (bloquant, antérieur).
fini.py sur les bancs : B6 et B7 « à fournir », B7 « à confirmer » (bloquants) ; titres de 5 lignes B7 (390) et F7 (1440) ; tableau de bord A7 : 16 boutons sans effet (alertes, maquette). A6 : rien.
Corrigé en route : verite lisait « "0" counter(x) » comme un 0 affiché (test_verite échouait depuis D84) ; seules les chaînes pures de ::before/::after sont lues.
Limites : le bouton sans effet ne voit pas un effet seulement réseau ; un lien « # » hors en-tête est signalé sans clic ; la clé d'identité ignore le texte hors vérité, inachevé et sujet ; le tribunal ne remplace pas l'œil neuf (pièce 8).
