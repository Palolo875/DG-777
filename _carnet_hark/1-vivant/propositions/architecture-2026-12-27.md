# Proposition d'architecture (Hark, 27/12/2026, non tranchée, mise de côté par Junior 13h03)
Schéma : dg-cible-schema.png (source dg-cible-schema.py).

## Idée centrale
Le modèle construit seul ; le contrôle vérifie ; le savoir n'arrive qu'au symptôme. C'est le contrôle qui appelle le savoir, pas l'inverse.
1. Noyau ≤ 5 Ko : rôle, deux modes, pièges. Pas de routage, pas de gouvernance.
2. Mode annoncé avec son prix : simple (une piste) ou pistes (couche 3, sur demande).
3. Contrôle (couche 1, toujours, ≤ 2×) : porte + détecteur + parcours.py.
4. Savoir au symptôme (couche 2) : une recette ou un exemple annoté + checklist de 5 points, servi pour CE défaut.
5. Livraison honnête (PASS / NON VÉRIFIÉ) ; apprentissage hors run : mesurable → nouveau contrôle (comme 7-8), sinon exemple annoté. Rien n'entre sans banc gagnant.
Nuance avec D64 : la couche 2 est appelée par le symptôme, pas servie par tâche.

## Appuis hors bancs
- recherche-2026 : context rot, « plus petit ensemble de tokens à fort signal », SKILL < 5 000 tokens ; un agent qui juge son propre travail se surévalue.
- Carte V1.8 : run DIRECTION ≈ 138 k car. lus avant signal (noyau 33 k + tronc 35,4 k + étapes 31,2 k et 38,3 k) ; ≈ 223 Ko utiles sur 622 Ko de texte agent (estimation du 26/11) ; section 10 du noyau (routage) = 8,2 k.
- Détecteur : barres fausses et unités coupées n'ont été tenues qu'une fois devenues contrôles 7-8 (D65).
- Tests d'agent neuf : 2 tours par fiche, jargon, contradiction du cœur (l. 17 / l. 21).
## Limites
- Le goût ne se mesure pas (DesignPref α = 0,25) : choix humain sur planche.
- Un texte court peut gagner (F7, lot 2) : c'est le texte long qui perd.
## De V1.8, à garder comme squelette
Modes (LITE 8 k … DIRECTION 35 k), parcours.py (15 commandes), 25 recettes servies au symptôme (part utile ≈ 80 %), séparation agent / humain / atelier.
## Texte externe partagé par Junior (progressive disclosure, 5 couches)
DG v4 l'applique déjà et a perdu au banc 7. Idée retenue : exemples annotés + checklist courte plutôt que règles en prose (principes.py + 6 PNG de V1.8, aujourd'hui en couche 3).
