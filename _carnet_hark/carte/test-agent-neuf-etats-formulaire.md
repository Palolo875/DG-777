# Test de l'agent neuf — etats-formulaire.md (2026-12-21, D42 garde-fou 7, D45 : 2 tests au plus)
## Test v0 (19h50, fiche entière) — mobile money non confirmé, budget couple au premier lancement, carte de dépense longue, saisie « 12,5k », réglages (suppression + bascule), Premium couple, tableau comparatif + graphique lent
etats, engagement AUTONOME ; 5 À REPRENDRE (léger). Bloquant hors situations : l'index du cœur ne renvoie à aucune fiche (systémique, toutes fiches) → à trancher par Junior.
Corrigé en v1 : check_render situé (outil appelé par porte.py) ; « aucun des deux » précisé ; libellé de transaction secondaire sauf s'il identifie seul ; formats de saisie acceptés et valeur comprise ; aria-live ; tablist vs radiogroup ; focus initial sur l'action sûre ; « modale » → « boîte de dialogue » (homonyme du cœur) ; essai gratuit ; défilement du seul tableau.
## Test v1 (19h52, chaque section lue seule) — pharmacie, cabinet dentaire, liste de rendez-vous, téléphone incomplet, menu au survol, annulation avec frais, 40 produits
mobile AUTONOME ; 6 À REPRENDRE (léger) ; aucun bloquant.
Corrigé en v2 (sans retest, D45) : statut inconnu → jamais repayer, vérifier le statut avec délai ; démo « dans la livraison » ; « nom d'une personne (client, patient, payeur) » ; « réserve » → alerte à juger (D33) ; incomplet refusé à la sortie du champ, format externe NON VÉRIFIÉ ; conduite d'un menu ; bouton nommé par son effet, jamais « Annuler » seul quand annuler coûte ; valeurs d'espacement agrandi.
**etats-formulaire.md v2 bouclée.**
