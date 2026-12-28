# Architecture de DG, v3.1 figée (28/12/2026)

Dessin : `architecture-v3-1.png` (régénérer : `python3 architecture-v3-1.py`, matplotlib). Base : `architecture-v3-figee-2026-12-28.md` (v3), complétée par la discussion du 28/12 matin (projet Hark « Architecture v3 retouche ») et corrigée par Junior (10h40) avant gel. Constitution associée : `constitution-v1.2.md`.

## Ce qui change par rapport à la v3
Cible élargie (Junior 10h09) : rendus de haut niveau (DA, créativité, polish, fini), pas seulement vrais ou basiques. Le plancher (rien de faux, rien de cassé) est gardé ; le plafond vient de la matière, des références montrées, du choix sur rendu et de la critique de DA, pas de règles de vérification.

1. **Modes.** Retouche et Simple restent économes : budget ≤ 2× **visé, à mesurer** (surtout avec matière et références). **Pistes devient le chemin « studio »** : matière, références, 3 premiers écrans, choix, critique, finition ; budget levé et annoncé. Pas de quatrième mode.
2. **Nouvelle étape « Matière + références » (S, P).** Photos fournies → au centre de l'idée. Absentes → matière honnête (SVG sur mesure, typo, image générée **marquée**) et liste de prises de vue livrée au client. 3 à 5 références montrées, choisies pour le sujet (bibliothèque : `2-sources/references/`).
3. **Direction (S, P).** P : 3 premiers écrans **rendus** sur 3 axes différents, dont la solution ordinaire bien faite ; la personne choisit sur rendu.
4. **Construction.** Contrat de style tenu dans les variables CSS de la page, sans fichier de plus. À tester avec et sans ; il mesure la cohérence, pas le fini.
5. **Tribunal : machine renforcée.** + **contrôle de vérité** : chaque prix, chiffre, nom ou avis affiché est retrouvé dans le brief ou une source, jamais dans un fichier écrit par l'agent ; une affirmation reformulée reste NON VÉRIFIÉ. + **contrôle de portée** en Retouche (avant / après). `verite.py` versé le 28/12 (dg-v4/outils, recette RÉUSSIE, voir RECETTE-VERITE.md) ; `portee.py` versé le 28/12 (recette RÉUSSIE, voir RECETTE-PORTEE.md).
6. **Nouvelle étape « Critique de DA », 2 tours (P).** La personne qui commande dit ce qui est faible, tiède ou de trop : ce sont des choix, pas des réparations. **La machine repasse après chaque tour ; on garde la dernière version saine.** **Sans personne : les tours sont sautés et le goût est déclaré NON VÉRIFIÉ** ; l'œil neuf ne joue pas le directeur artistique.
7. **Finition (S, P).** Savoir tiré au symptôme + une courte passe bornée (liste fixe) pour les défauts sans symptôme.
8. **Repli.** La machine bloque au contrôle final → retour à la **dernière version saine vue par la machine** ; bloque encore → ÉCHEC déclaré.
9. **Savoir servi.** Tiré au symptôme, jamais lu d'office : références montrées, recettes V1.8 (`2-sources/v18-plafond/`), I3, atelier-finition. La liste des déclencheurs reste à écrire.
10. **Jurisprudence.** « Juste » → contrôle dès 1 cas reproductible, **jamais d'expiration, retest à chaque nouveau modèle**. Métier / contexte → 3 cas, 2 briefs, 2 personnes ; inutile en 20 runs → expire. Goût → jamais promu. Les choix de la personne en critique de DA valent pour ce projet, pas comme règle (D66).
11. **Constitution v1.2.** Règle 1 : aucune image générée ne passe pour une vraie photo (marquée). Ambition et méthode dans le texte lu : à trancher par ablation. Texte lu ≈ 2,4 Ko.

## Règle de fond et boussole
- Chaque pièce se juge avec et sans elle, dans l'ensemble ; le modèle seul reste le témoin (D67).
- **Boussole du plafond : des pages de studio réelles.** On mesure si l'on s'en rapproche, sans exiger de les battre ; ce n'est pas une porte.

## Ce qui existe / ce qui reste à écrire
- Existe : porte.py, detecteur.py, asserts, compteur ; constitution v1.2 ; 2-sources/references (9) et v18-plafond.
- Versé : verite.py brouillon 2 (valeur liée à son unité), recette test_verite.py.
- Versé : portee.py brouillon 1, recette test_portee.py.
- À écrire : œil neuf ; liste des déclencheurs du savoir servi ; passe bornée de finition ; fiches de référence.
- À tester : contrat de style (variables CSS, avec / sans) ; ambition dans la constitution (ablation).
