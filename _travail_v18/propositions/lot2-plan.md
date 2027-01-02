# Lot 2 — vérité et finition : liste ordonnée des décisions

Proposition seulement. Base : `travail-v18` à `ca3e756` (lot 1 clos). Aucun fichier du dépôt modifié, rien de commité.
Critère appliqué partout : corriger ou garder une règle utile, déplacer une règle redondante vers un fichier à la demande, ne rien supprimer.
Les numéros D145 et suivants sont proposés ; ils ne sont pas encore au journal.

## Périmètre relevé

- `A-FAIRE-lot2.md` : copier `porte.py` (49 880 o), `fini.py` (10 770 o), `contrat.py` (10 577 o), `mesure.py` (2 722 o), `horloge.py` (1 290 o) ; adapter le repli de `porte.py` ; trancher `medianes.py` ; `--baseline` compare sans restaurer ; `recettes.md` cite `fini.py`.
- Sources réelles : `/workspace/DG-777/_carnet_hark/1-vivant/dg-v4/outils/`. Le chemin `/workspace/dg777/...` écrit dans `A-FAIRE-lot2.md:7` n’existe pas.
- `REPRISE-V18.md:38` et :57 : lot 2 = copier et adapter les outils du contrôle final ; après `verifier`, lancer les trois outils ; retour à la dernière version saine.
- D140 (`decisions.md:208`) : la livraison reste la trace en six lignes écrite par l’agent ; `note.py` reste candidat du lot 2 et dépend du tribunal v4. `parcours.py:2805-2807` : le signal ne couvre que `verifier`, la ligne de verdict machine du lot 2 reste la vraie correction.
- `lot1-diff.md` : les restes « emplacement marqué » de `diriger.md:44`, :123 et `images-et-sources.md:131` sont déjà alignés à `ca3e756` (relu). Ils ne rouvrent pas de décision.
- Inventaire et greffes : `verite.py` (lot 2, vérité), D80 photo ≥ 120 px (candidat, non vérifié sur Kola), marquage des faits, registre D131, `controle.py` comme enveloppe possible.
- Deux signalements préexistants de `validate_design_governance.py` : `A-FAIRE-lot2.md` fichier inattendu, et `references/recettes.md` → `fini.py` absent.

## Décisions, dans l’ordre

1. **D145 — Copier les outils du contrôle final.** Copier `porte.py`, `fini.py`, `contrat.py`, `mesure.py` et `horloge.py` dans `scripts/`, les inscrire aux deux manifestes, fermer le repli `/tmp/v18/scripts`, sortir `A-FAIRE-lot2.md` du paquet sans le supprimer. Pourquoi : SKILL.md:110, `finition.md:41` et `recettes.md:379` demandent déjà des outils absents, et les deux signalements du validateur viennent de là. Taille : environ 75 200 o de paquet, +5 fichiers, 0 o sur les lectures plafonnées.
2. **D146 — Seuils de `porte.py`.** Garder les défauts, 5 tailles et 4 couleurs, sans copier `medianes.py` (6 751 o) ni `refs.py` (19 209 o). Pourquoi : `--seuils` n’a pas de source dans V1.8, et rien dans un run ne montre que les défauts ont trompé. Taille : 0 o si les défauts restent ; environ 26 000 o si les deux fichiers suivent.
3. **D147 — Ligne de verdict machine.** Faire écrire par la machine une ligne de verdict qui lit `porte.py` et `fini.py`, en plus du `recette.json` de `verifier`, et étendre le signal D140 à cette ligne. Pourquoi : la trace Kola V1.8 disait « aucun bloquant » (`trace.md:1`, :5) alors que le contrôle en trouvait 2 (D128) ; le signal actuel ne voit pas `porte.py` ni `fini.py` (`parcours.py:2805-2807`). Taille : petit ajout de code, 0 o de lecture si SKILL.md:110 reste tel quel.
4. **D148 — `note.py`.** Ne pas le copier : il lit `tribunal.json` de `controle.py` et `finition.json`, absents de V1.8, et D140 a gardé la trace écrite par l’agent. Le garder comme candidat hors paquet, pas le supprimer. Pourquoi : duplication de la trace tant que le tribunal n’existe pas. Taille : 0 o ; 17 576 o s’il était copié, plus `controle.py`.
5. **D149 — `verite.py`.** Ne pas le copier dans ce lot sans un essai : il compare les faits de la page aux sources, il a été trop strict au run 1 étape 11 et corrigé par D90. Le laisser hors paquet, candidat. Pourquoi : faute de vérité possible, mais outil à adapter et non mesuré ici. Taille : 0 o ; 18 234 o s’il était copié.
6. **D150 — Correction de D147.** Empreinte de la page et de ses fichiers locaux liés ; la ligne partielle nomme les bloquants des sorties disponibles, et un bloquant passe avant « non vérifié » dans le signal. Pourquoi : deux limites relevées par Bot Review (D148). Taille : petite.
7. **D151 — Où nommer les trois commandes.** Garder l’ordre de §8 (après `verifier`, les trois outils) sans les brancher dans `verifier`, et ne rien ajouter à `ACTION/GATE-A/CONTROLES` (`plancher.md`), servi dans les troncs STANDARD, ITER et LITE, qui n’ont que 4, 100 et 65 o de marge. Si une aide manque, l’ajouter à `scripts/README.md`, hors lectures plafonnées. Pourquoi : l’inventaire proposait la fin de `verifier` et GATE-A ; §8 le dit déjà, ce serait une redite coûteuse. Taille : 0 o de lecture ; quelques lignes de `scripts/README.md` au plus.
8. **D152 — Retour à la dernière version saine.** Garder la règle de `boucle.md:22` et `check_render.py --baseline`. Rien à copier. Dire, si un texte le laisse croire, que `--baseline` compare et ne restaure pas le fichier. Pourquoi : `A-FAIRE-lot2.md:23` ; la règle utile est déjà là. Taille : 0 o, ou une précision courte hors cœur.
9. **D153 — Photo à 120 px (D80) et défauts mobiles.** Garder les trois alertes mobiles de `fini.py` comme contrôle de la photo en bande, de l’action d’en-tête et du lien d’évitement. Ne pas ajouter le seuil D80 de 120 px tant qu’il n’est pas vérifié sur Kola. Pourquoi : défaut n°7, trois défauts mobiles non vus ; `fini.py` les signale depuis 3b15b40, en alerte et non en bloquant. Taille : 0 o.
10. **D154 — Marquage des faits et registre D131.** Vérifier d’abord si `cadrer.md` et `images-et-sources.md` portent déjà la distinction fourni / sourcé / supposé. Si oui, ne rien ajouter. Le registre D131 dépend de `note.py` : le laisser avec D148. Pourquoi : greffe prévue au lot 2, non mesurée isolément ; risque de redite. Taille : 0 o si déjà porté, une ligne sinon, à mesurer.

## Choix ouverts

- D146 : défauts 5 et 4, ou copie de `medianes.py` et `refs.py`.
- D148 : `note.py` reste dehors (recommandé), ou on l’adapte sans tribunal.
- Les tests copiés : dans le paquet, avec leurs fixtures, ou seulement hors paquet pour la vérification. D145 propose de les garder hors paquet.
