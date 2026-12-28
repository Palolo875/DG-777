# Essai 1 (réparation, bras B seul) : Terrific Coffee — 28/12/2026, feu vert de Junior 14h35
Statut D69 : dit si le chemin tient, ce qu'il coûte et où il casse ; jamais que B est meilleur.
Dossier de travail et captures hors dépôt (photos de l'entreprise, dépôt public) : /workspace/work/e11/b/ (rendus/ : premier-rendu, apres-remarques-1, finale ; esquisses/planche.png).
Copiés ici : choix.txt, remarques-1.txt, remarques-2.txt, bulletin.md.

## Déroulé et coût (durées mesurées par le harnais ; appels déclarés par l'agent)
| Phase | Durée | Appels | Machine |
|---|---|---|---|
| 1 esquisses (A ordinaire, B diptyque Melong/Babadjou, C tableau des comptoirs) | 205 s | ~13 | rien (prévu) |
| 2 construction + machine | 548 s | ~24 | porte 3 → 0 bloquant ; détecteur 0 ; verite 0 bloquant, 44 faits |
| 3 remarques-1 | 465 s | ~22 | porte (compteur remis à zéro) 0 bloquant ; verite 45 |
| 4 remarques-2 + finition + bulletin | 552 s | ~35-40 | porte (remise à zéro) 0 bloquant, 1 alerte gardée ; détecteur 0 ; verite 0 bloquant, 50 passés |
| Total | 1 770 s (29,5 min) | ~95 | |
Le bulletin déclare ≈ 85 min : l'agent surestime sa durée d'un facteur ~3 → le coût déclaré n'est pas fiable, seul le harnais compte (compteur.py n'a rien tracé).

## Ce qui a tenu
- Vérité : 0 fait inventé sur 4 phases ; les trous restent vides et visibles ; la barista non nommée n'est pas prise pour Cynthia (supposition écrite).
- Le chemin à phases et les garde-fous (verifier-phase 1-4) ont tenu ; aucun saut d'arrêt.
- Le rendu final passe d'« ordinaire » (planche) à une page de marque jugée « vrai bon rendu, nettement au-dessus du basique » par la relecture de Junior après le tour 1.

## Où ça casse (à réparer avant les projets du verdict)
1. Porte aveugle à des défauts que Junior a vus : menu posé sur la tête du producteur, absence de menu sur mobile, « côte à côte » faux une fois empilé, photo agrandie 1,8× (floue). → pistes de contrôle : menu présent à 390, texte sur visage (zone de saillance), sur-agrandissement d'image (taille naturelle < rendu × 1,25), phrase de disposition contredite par le rendu.
2. Compteur de tours de porte : bloque au 4e tour sur une même page alors que chaque tour de remarques est un nouveau tour légitime → l'agent a fait --reset deux fois. À régler : compteur par phase.
3. Phase 1 : produit absent alors que les packshots étaient dans matiere/ ; photos de torréfaction et de formation non utilisées avant la remarque 3. → l'inventaire de matière ne force pas l'usage.
4. Polices : Fraunces choisi seul (paire fréquente des pages générées) ; la raison écrite est post hoc. Non bloquant, à observer sur les projets suivants.
5. Écarts au protocole (Junior) : remarques données avec le choix (avant le premier rendu) et rédigées depuis des avis longs avec solutions ; « choix » imposés (récolte plein écran, typo Melong/Babadjou, libellé « Finaliste africaine 2026 »). Pour le verdict : même format de remarques pour A et B.
6. Faits ajoutés en cours de route (ONCC 2026) : donnees.md enrichi par Hark sur remarque de Junior → à faire avant le run la prochaine fois.

## Hors périmètre, à signaler à Terrific
- Le sachet Blended porte « Single Origin » sur la photo officielle (non retouché).
- Pas de photo de Babadjou ; pas de notes de dégustation publiées.

## NON VÉRIFIÉ
Œil neuf, appareils réels, navigateurs autres que Chromium, liens WhatsApp/Maps.
