# Checkpoint — Exploitation du jour, Mbolo Express

Livrables : `tableau-de-bord.html` (autonome, aucune ressource externe) ; `premier-ecran-1440px.png`, `page-entiere-1440px.png`, `premier-ecran-390px.png`, `page-entiere-390px.png` ; `traces.md`.

## Hypothèse porteuse et classement
- **Porteuse** : Clarisse Ndongo ouvre l'écran en cours de matinée pour décider quoi débloquer maintenant ; l'écran doit d'abord dire ce qui casse (quai d'Akwa saturé, moto en panne, pluie à venir), puis l'état chiffré de la journée.
- Public : responsable d'exploitation, sur poste de bureau et téléphone.
- Usage : consultation répétée dans la journée, lecture en quelques secondes, pas d'analyse.
- Classement : outil × créer → **STANDARD**. Catégorie « décision intensive / supervision » (brief#fort-enjeu) : hiérarchie et précision avant l'effet. Encaissements présents mais pas de flux de paiement : pas de flux sensible.

## Références (lues ; rendu par refs/parcours échoué, texte lu)
- Onfleet, Command Center — https://support.onfleet.com/hc/en-us/articles/35183133144980-Command-Center — pris : « Quick Stats » en tête (alertes, échecs, retards, terminés) puis le détail ; interdit : la table des tournées et la carte, que les données n'alimentent pas. Rendu par l'outil : NON VÉRIFIÉ (TimeoutError, puis Error dans refs.py).
- Bringg, Monitor Routes — https://help.bringg.com/v1/docs/monitor-routes — capture produit vue (enroute_routemonitor_general.png) : pris le trait rouge « heure actuelle » sur une frise, devenu le « Fil de la journée » ; interdit : la carte plein écran et les filtres en pastilles bleues.
- Spoke/Circuit, How to track your drivers — https://help.getcircuit.com/en/articles/6206833-how-to-track-your-drivers — pris : statuts par point + coche/croix, un code couleur doublé d'un libellé ; interdit : une couleur par livreur.
- Modale (ce que toute IA ferait) : barre latérale sombre, 4 cartes KPI identiques avec flèches « +x % » non situées, une carte de Douala inventée, dégradé bleu-violet. Habitude connue (crème, terracotta, serif) : absente.

## Directions (STANDARD)
1. **Principale — Convention de supervision, alertes d'abord** : fond gris froid #f2f4f6, cartes blanches, encre #15202b ; un accent marque (#0b5f73, logo seul), trois couleurs de statut (rouge, ambre, vert) toujours doublées d'un texte ; police système à chiffres tabulaires ; objet central : bandeau « À traiter maintenant » + frise de la journée ; refuse la carte inventée et les variations non situées.
2. Autre direction — **Journal de quart** : une seule colonne chronologique (6 h → maintenant → pluie), chaque chiffre accroché à l'heure où il change ; typo mono pour les heures ; refuse les cartes. Non rendue (charpente principale changée seulement si choisie).
3. Autre direction — **Deux entrepôts face à face** : écran coupé en Akwa | Bonabéri, livreurs et colis répartis par dépôt ; refuse la vue ville agrégée. Non rendue ; limite : les données ne ventilent par entrepôt que les colis en attente et la panne, le reste serait inventé.

## Écarts vérifiés / NON VÉRIFIÉS
- Faits locaux vérifiés (tests littéraux, porte 0 bloquant) : 912 + 247 + 125 = 1 284 ; 11 + 5 + 2 = 18 ; 34 + 3 + 1 = 38 ; 71 + 54 = 125 ; 41 / 912 = 4,5 % ; jeudi = 24/12/2026, lundi = 21/12 ; textes « 1 284 », « 3 486 500 », « 612 000 », « Jeudi 24/12/2026 », « 4,5 » présents. Milliers en U+00A0 partout.
- Encodages calculés depuis les valeurs : pile colis (71,03 / 19,24 / 9,73 %), livreurs (89,47 / 7,89 / 2,64 %), barres de semaine depuis zéro (échelle 4 000), rails quartiers (échelle 0-80 min, repère 42 min), jauge retard (échelle 0-10 %, repère 5 %).
- Frise 6 h – 18 h : échelle d'affichage seulement, ce n'est pas l'horaire de service (inconnu).
- « Plus de la moitié des 125 » (71/125 = 57 %) : déduit des données. « Ses colis sont à répartir » : action proposée, le nombre de colis du livreur en panne n'est pas donné.
- NON VÉRIFIÉ : la prévision « Météo Cameroun » est reprise telle que fournie, sans source ouverte.
- Boutons (« Ouvrir la file d'Akwa », « Réaffecter ses colis », « Prévenir les livreurs ») : non reliés, marqués en pied de page avec les données d'exemple.

## Vérifié / non vérifié
- Vérifié (check_render, Chromium, 390 et 1440 px) : aucun débordement, contraste AA, cibles ≥ 40 px, focus visible, lang/titre, stabilité 0. Porte (controle.py, tour 1/3) : **0 bloquant**, rôles d'accent tous déclarés (1 marque, 3 statut).
- Constats sur capture, non corrigés (coupe : un seul rendu) : l'étiquette d'axe « 18 h » passe sur deux lignes ; le trait « 10 h 40 » traverse l'étiquette « Panne moto · 9 h 55 » à 1440 px ; à 390 px la carte Livreurs reste seule sur une demi-largeur ; « < 5 % » se coupe avant « % » sous la jauge.
- Police : le rendu de capture a chargé **DejaVu Sans** (repli du bac à sable), pas Segoe UI/Roboto ; les mesures typographiques valent pour ce repli. refs.py relève le signal « police_defaut » sur le rendu (à confirmer) ; D35 : rien à inverser.
- Porte signalée « en PANNE » par controle.py (en-tête manquant) bien que sa sortie soit complète : statut formel NON VÉRIFIÉ ; médianes sur 2/3 références (Onfleet illisible).
- Alertes (3) : résilience à 390 px avec texte doublé (1 débordement, l'étiquette « 10 h 40 ») ; 8 points médians de gabarit ; 13 axes d'alignement au premier écran (plafond 3).
- Non simulé : état vide, chargement, erreur, hors ligne.

## Œil séparé
Déclenché (3 alertes, STANDARD) : `oeil.py` a échoué (« parcours.py critique n'a pas abouti »), non relancé — **non effectué**.

## Contre-versions
- Contre-version 1 (réponse aux alertes, non rendue) : retirer les points médians au profit de libellés, aligner les cartes du bas sur la grille des chiffres (4 colonnes) pour réduire les axes, et corriger les quatre constats de capture.
- Pas de contre-version au marqueur de vague (aucun relevé hors police_defaut).

## Coût
Non mesuré sans témoin. 20 appels d'outils environ (shell, recherche, lectures), un seul rendu de la page, une seule passe de porte.
