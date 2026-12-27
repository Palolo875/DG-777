# Checkpoint — écran d’accueil, suivi de dépenses d’un jeune couple

Livrables : `ecran-accueil.html` (autonome, police Figtree embarquée), `accueil-390-premier-ecran.png`, `accueil-390-page-entiere.png` ; contre-version : `contre-version-action-dans-le-budget.html` + `contre-version-390-premier-ecran.png`.

## Hypothèse porteuse et classement
- Classement : outil × créer → **STANDARD** (argent, budget : fort enjeu « décision », résolu par hiérarchie et clarté, pas par effet). Support : web mobile, capture 390 px.
- **Porteuse** : à l’ouverture, le couple veut savoir en une seconde « combien il nous reste ce mois-ci, et est-ce qu’on tient le rythme ». L’objet central est donc le reste à dépenser (137 500 FCFA) avec sa limite (450 000), sa jauge et un repère du jour.
- Autres : les deux partenaires saisissent les dépenses à la volée (action « Ajouter une dépense » toujours à portée du pouce) ; savoir qui a payé compte autant que le montant (pastilles Aïcha / Serge / commun).
- Données : exactement celles de `donnees.md` (Aïcha et Serge, Douala, FCFA, 22/12/2026), marquées « Données d’exemple » en pied d’écran.

## Écarts vérifiés / NON VÉRIFIÉS
- Vérifiés (tests littéraux, valeurs du brief, `porte.py --assert`, 0 bloquant) : somme des 6 postes = 312 500 = total affiché ; reste 137 500, budget 450 000, dépensé 312 500 ; revenus 620 000 = 340 000 + 280 000 ; épargne 410 000 / 1 000 000, manque 590 000 ; jours : 22/12/2026 mardi, 21 lundi, 20 dimanche, 19 samedi, 18 vendredi ; tous les libellés et montants des dernières dépenses présents. Milliers en U+00A0 partout.
- Calculs affichés et marqués « (calcul) », NON VÉRIFIÉS comme règle métier : 13 750 FCFA/jour = 137 500 / 10 jours (22 au 31 inclus) ; « un peu sous le rythme » = 69 % dépensé vs 71 % du mois écoulé (22/31), alors que le loyer est payé en une fois — le verdict est une hypothèse ; 98 333 FCFA/mois = 590 000 / 6 versements de janvier à juin 2027.
- Faits externes non vérifiés : rien d’ajouté hors données (Marché Sandaga, ENEO viennent du brief).

## Vérifié / non vérifié
- Vérifié : porte 390 px, 0 bloquant (débordement, contraste, 320 px) ; police rendue = Figtree (lue par `refs.py`, pas de repli) ; rôles d’accent déclarés : #2456B8 Aïcha et #B4235A Serge → personne, #0B6B4C épargne → donnee ; aucun marqueur de vague mesuré sur le rendu (`refs.py`, 3 références).
- Alertes (non bloquantes) : bouton flottant qui masque « 25 % » et « 32 500 » au premier écran ; 5 tailles et 3 couleurs de texte au premier écran contre des seuils 3,2 tirés de `medianes.py` (références = pages d’aide et vitrine, pas des écrans d’app : seuils peu comparables).
- Non vérifié : états vide, chargement, erreur, hors ligne (non construits) ; destinations des onglets et liens (ancres sans écran derrière) ; bouton « Ajouter une dépense » sans formulaire ; lecteur d’écran réel ; capture Honeydue lue seulement via la fiche App Store (pas d’image ouverte) ; coût.

## Œil séparé
Déclenché (3 alertes en STANDARD). `oeil.py` → `parcours.py critique` → `regard.py` a échoué, et aucun agent neuf n’était disponible : relecture faite par moi sur capture, donc **non indépendante**. Trois défauts localisés : (1) bouton flottant posé sur les lignes Courses/Transport au premier écran ; (2) liste « Où part le budget » haute (pourcentage sous le montant), la page s’allonge ; (3) repère « aujourd’hui » de la jauge porté par un fin trait clair, peu visible en petit. Verdict : tient pour un premier rendu ; (1) traité par la contre-version, (2) et (3) restent à reprendre si cette direction est gardée.

## Références (seule source de style)
- YNAB, centre d’aide, onglet Accueil de l’app mobile (captures iOS/Android) — https://support.ynab.com/en_us/spaces-in-the-mobile-app-S1iIZQoqgg — pris : pile de blocs, une alerte/objet d’état en tête, bouton flottant « + Transaction », barre d’onglets ; refusé : fonds en dégradé, illustrations. (Note : ce centre d’aide utilise aussi Figtree ; choix fait sur comparaison, voir plus bas.)
- Honeydue: Couples Finance, App Store — https://apps.apple.com/us/app/honeydue-couples-finance/id1157633945 — pris : chaque partenaire visible et distingué, budgets par catégorie partagés ; refusé : anneau de dépense coloré, ton « marketing ».
- Wave Mobile Money (référence locale, Afrique de l’Ouest, FCFA) — https://www.wave.com/fr/ — pris : sobriété, montant en grand, vocabulaire direct en français ; refusé : son bleu de marque.

## Directions
- Modale (refusée) : fond crème, accent terracotta, titre serif « Bonjour Léa & Malik », trois cartes de chiffres égales, donut multicolore, halo dégradé.
- **Principale, rendue — convention du genre** : blanc froid teinté vert (#F1F4F2), encre #15201C, deux couleurs de personnes et un vert d’épargne ; Figtree seule ; objet central = reste à dépenser + jauge avec repère du jour ; pile de blocs, bouton flottant, 4 onglets ; refuse donut, dégradés, illustrations.
- Direction 2 (écrite) « Fil commun » : l’accueil est le fil des dépenses par jour avec qui a payé, reste à dépenser en bandeau collant ; Instrument Sans (serrée, faite pour un fil dense) ; refuse le tableau de bord.
- Direction 3 (écrite) « Chacun sa part » : charpente en deux colonnes Aïcha | Serge (revenus, dépenses payées, part du commun), objet central = équilibre des contributions ; Manrope ; refuse la vue « budget global d’abord ». Plus fragile : les données ne disent pas qui doit quoi.
- Typo comparée sur le vrai titre à 390 px : Figtree (ouverte, chiffres les plus lisibles, ton détendu — retenue), Instrument Sans (serrée, chiffres tassés), Manrope (large, géométrique, plus froide).

## Contre-versions
1. `contre-version-action-dans-le-budget.html` : « Ajouter une dépense » dans le bloc budget (montant, limite et action ensemble), plus de bouton flottant, 4 tailles de texte. Résultat porte : 0 bloquant, alerte 3 couleurs de texte, et 1 débordement en test de résilience (texte doublé, span 394 > 390) à corriger si elle est choisie. Elle ne cache plus rien au premier écran.

## Coût
Non mesuré sans témoin (`compteur.py` : format de trace non reconnu, NON VÉRIFIÉ). 32 appels d’outils pour ce run.
