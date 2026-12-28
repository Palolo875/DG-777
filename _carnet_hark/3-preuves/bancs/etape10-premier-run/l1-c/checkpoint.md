# Checkpoint — Mbolo Express, ajout satisfaction semaine + CA du mois

## Chemin
**Retouche** (page existante, charte conservée). Coût : porte ≈ 45 s par passe annoncés (2 passes ici, ~22 s mesurées chacune) ; coût d'une retouche non mesuré.

## Ce qui a changé
- Nouvelle bande « Repères de pilotage » juste sous le titre, avant « À traiter maintenant » : deux tuiles compactes, *Satisfaction client · semaine* (lun. 21 au jeu. 24 déc.) et *Chiffre d'affaires · décembre* (du 1er au 24 déc., en FCFA). Côte à côte à 1440 et à 390 px.
- **Aucune valeur affichée** : ni la note de satisfaction ni le CA du mois ne figurent dans donnees.md (règle 1). Chaque tuile montre un tiret et la mention visible « Donnée non fournie » (bordure pointillée). Pas d'échelle inventée pour la note (/5, /10, NPS inconnus). Le CA n'est pas déduit des encaissements à la livraison (3 486 500 FCFA = encaissements du jour, pas un CA mensuel).
- Hauteur volontairement faible (~65 px en bureau) : les alertes critiques (quai Akwa saturé) restent dans le premier écran à 1440 px. À 390 px, la bande pousse les alertes d'environ 180 px ; l'alerte critique reste visible dans le premier écran.
- Correction d'accessibilité préexistante signalée bloquante par la porte : `--ink-3` passé de #6b7178 à #63696f (contraste 4,44:1 → ≥ 4,5:1 sur le fond). Seul changement hors de la demande.

## PROUVÉ (machine)
- Porte tour 2/3 : **0 bloquant** (tour 1 : contraste ink-3 + débordement de ma tuile à 320 px, tous deux corrigés).
- Pas de défilement horizontal à 1440 et 390 px (scrollWidth = largeur).

## Alertes restantes (lues, non corrigées — préexistantes, hors périmètre d'une retouche)
Nombre de tailles/couleurs de texte au premier écran, sur-titres en capitales et points médians, rayons emboîtés des cartes entrepôt, accents sans rôle déclaré, 4 espaces insécables manquantes avant « : » dans des textes existants. Résilience texte doublé : débordement de `article.kpi` signalé au tour 1 ; non revérifié séparément après correction.

## NON VÉRIFIÉ
- Œil neuf : non fait. Goût : à juger par Clarisse.
- États vide/chargement/erreur réels de ces deux indicateurs (non simulés).

## Supposé
- « Semaine » = lundi 21 au jeudi 24/12 (comme le graphique existant) ; « mois » = décembre 2026 jusqu'au 24.
- Place « en haut » = au-dessus des alertes, car la demande prime sur la hiérarchie existante ; gardée compacte pour ne pas masquer l'urgence.
- Les valeurs réelles seront branchées plus tard : remplacer le tiret et la mention par le chiffre.

## Livrables
tableau-de-bord.html ; apres-1440-premier-ecran.png ; apres-1440-page-entiere.png ; apres-390-premier-ecran.png ; apres-390-page-entiere.png ; checkpoint.md.
