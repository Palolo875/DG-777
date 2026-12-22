# Checkpoint : écran d'accueil, suivi de dépenses du couple

**Classement** : outil × créer, donc STANDARD. Argent/solde lu en route `brief#fort-enjeu` (décision fréquente, sans paiement dans cet écran).
**Hypothèses** : (porteuse) le couple ouvre l'app pour une seule question, « combien il nous reste ce mois-ci, et est-ce qu'on tient le rythme ? » ; usage au téléphone, souvent dehors, à 390 px ; chacun veut voir qui a dépensé quoi sans s'accuser.

## Ce qui a été fait
- Principale (convention du genre, apps bancaires/budget) : carte de solde « Reste à dépenser 137 500 FCFA » en tête, jauge dépensé 69 % contre mois écoulé 71 %, rythme ≈ 13 750 FCFA/jour sur 10 jours (aujourd'hui compris), puis dernières dépenses, postes, épargne, revenus ; barre d'onglets avec « Ajouter » au centre. Fond neutre froid légèrement vert, une seule teinte marque vert profond (#0E5E52), une couleur par personne (Aïcha violet, Serge ambre, commun bleu), police système, chiffres tabulaires, milliers en U+00A0.
- Modale nommée : carte dégradée violet/bleu, donut des catégories, grotesque large, plus l'habitude relevée (fond crème, terracotta, serif, Léa & Malik), tous évités.
- Autres directions écrites, non rendues : (2) « Qui a payé quoi » : charpente en deux colonnes Aïcha/Serge avec équilibre des contributions en objet central ; refuse le solde unique. (3) « Calendrier du mois » : grille des 31 jours colorée par dépense quotidienne, reste en sous-titre ; refuse les listes de catégories.
- Contre-versions : aucune (0 alerte au tour final).

## Contrôles (controle.py, mode app, 390 px, 3 tours sur 3)
- Tour 1 : 2 bloquants (texte masqué par le bouton flottant) + 5 alertes (débordement texte doublé, points médians, rayon emboîté, accent sans rôle, 2 teintes marque). Corrigé : bouton devenu onglet central, retour à la ligne permis, séparateurs en virgules, encadré du rythme remplacé par un filet, rôles déclarés.
- Tour 2 : 1 bloquant (débordement de la barre d'onglets à 320 px). Corrigé ; ajout d'un h1.
- Tour 3 : **porte sans bloquant, 0 alerte**. Tests littéraux passés : 137 500, 312 500, 450 000, 620 000, 410 000, « Marché Sandaga », « Aïcha et Serge ».
- Faits locaux vérifiés à la main : postes sommés = 312 500 = dépensé ; 340 000 + 280 000 = 620 000 ; 450 000 − 312 500 = 137 500 ; 410 000/1 000 000 = 41 %. Aucun jour de semaine affiché.
- Œil séparé : non déclenché (0-1 alerte).

## Non vérifié
- Références : aucune ouverte (consigne : rien hors du dossier), donc marqueurs de vague NON VÉRIFIÉS (`refs` non lancé).
- Capture 390 px produite (livrable/captures/capture-390px.png) mais pas regardée à l'œil : la consigne interdit l'outil de lecture hors shell.
- États vide, chargement, erreur, hors ligne : non dessinés.
- `parcours.py typo --corriger` : 1 correction aux tours 1 et 2 ; au tour 3, réponse « Rien à corriger, ou page qui n'est pas déclarée en français » (pourtant lang="fr") : ambigu.
- Le contenu est marqué « Données d'exemple » en pied de page.
- Coût : non mesuré sans témoin.
