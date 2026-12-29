# Inventaire pièces 7 (Tribunal) et 8 (Critique de DA), 29/12/2026, lecture seule

O = `_carnet_hark/1-vivant/dg-v4/outils/` · V = V1.8 LOCAL (/tmp/v18) · P = `_carnet_hark/3-preuves/` · rien modifié ; `test_portee.py` et `test_verite.py` relancés : RÉUSSIES.

## A. Éléments (contenu · chemin · preuve · verdict)
**Machine**
1. porte.py 5.6 : « BLOQUANTS = cassé mécanique : tout RETURN de check_render » (O/porte.py:5) ; 61 fixtures, bancs 4/6 · PRENDRE.
2. Menu absent / image agrandie ×1,6 / menu sur photo (O/porte.py:625, 634, 639) : recette essai 11, attrape 3 défauts Terrific (O/RECETTE-PORTE-ESSAI11.md:13-15) · PRENDRE (menu sur photo reste ALERTE → question à l'œil).
3. `--etape` : 3 tours par page ET par étape (O/porte.py:411) · ADAPTER : supprimer `--reset` (O/porte.py:410), encore utilisé à Terrific (P/bancs/etape11-chemin-studio/terrific/RESULTATS.md:11-12).
4. Focus 2.4.11, 320 px, page vide sans JS, milliers, texte masqué (O/porte.py:556, 478, 465, 507, 547) · PRENDRE.
5. Alertes D59 (saut de titre, justifié, invisible au repos, survol) (O/porte.py:526) · PRENDRE (alerte).
6. Plafonds tailles/couleurs/axes + rayons + accents à rôle (O/porte.py:8-13) · ADAPTER : alertes seulement ; « les alertes de goût poussent au gris » (journal-projet.md:159, M > N).
7. Gabarit / typo fine de parcours.py finition (O/porte.py:16) · PRENDRE.
8. verite.py : « chaque chiffre… doit se retrouver dans une source donnée par le harnais » (O/RECETTE-VERITE.md:2) ; 8/10 inventions, 0 faux bloquant sur 6 pages · PRENDRE.
9. portee.py : « non déclaré = bloquant, déclaré = alerte » (O/RECETTE-PORTEE.md:2) ; piège + étape 10 · PRENDRE (Retouche).
10. detecteur.py 3, 6, 7, 8 par défaut (D65) : marge < 16 px, métadonnées, barre ≠ valeur, unité coupée (O/RECETTE-DETECTEUR.md:21, 31, 37-57) ; défauts réels A6, F7, B7 · PRENDRE (jamais bloquant).
11. Détecteur 1, 2, 4, 5, 9, 10 en essai : aucun défaut réel ; filets « signale aussi A6, gagnante » (O/RECETTE-DETECTEUR.md:24) · LAISSER en essai.
12. Écartés : « 1 500 » perdu, « foyer unique » flou, « ne sépare pas A6 de B6 » (O/RECETTE-DETECTEUR.md:33-35) · LAISSER.
13. check_render `--baseline` : « distingue un RETURN introduit, préexistant ou disparu » (V/scripts/check_render.py:27, testé dans test_check_render.py:72) · PRENDRE : porte écrit déjà le JSON (O/porte.py:437-438), il suffit de le garder et de le repasser.
14. regard.py contraste sur fond réel (« pixels les plus défavorables », V/scripts/regard.py:10-12) · PRENDRE (via check_render).
15. regard.py carte d'attention (V/scripts/regard.py:5-9) : « signal faible » · ADAPTER en essai : croiser les liens du menu avec le pic de saillance (menu sur sujet), non prouvé.
16. regard.py `comparer_antecedent` (V/scripts/regard.py:671) : typo/teinte reprises d'un projet à l'autre · ADAPTER plus tard (amplitude entre briefs), hors tribunal.
17. controle.py : « un appel au lieu de trois » + traces (O/controle.py:2-21) · ADAPTER : devient la commande unique (voir C).
18. refs.py / medianes.py (D35, D16) (O/RESULTATS.md:23-106) · LAISSER hors Studio : biais landing/app, références retirées du dépôt.
19. compteur.py : « n'a rien tracé », durée déclarée ×3 (P/bancs/etape11-chemin-studio/terrific/RESULTATS.md:14) · ADAPTER : durée mesurée par le harnais.
20. Asserts tirés du brief, « valeurs attendues littérales » (1-vivant/asserts.md:13-14) · PRENDRE (`--assert`).
21. verifier-phase.sh : arrêt de phase vérifié par le harnais (P/bancs/etape11-chemin-studio/verifier-phase.sh:7-12) · PRENDRE pour les étapes Studio.
22. parcours.py verifier, delta d'un appel à l'autre (V/scripts/parcours.py:1806) · LAISSER (`--baseline` couvre).

**Œil / critique**
23. oeil.py : « questions fermées sur la vignette, 3 défauts localisés, vocabulaire observable, verdict fermé » (O/oeil.py:6) · ADAPTER : « 5 corrections au plus » (O/oeil.py:35) → 3 ; ajouter les modes choix et duel.
24. parcours.py critique : « un seul point faible… trois changements… ne pas toucher » (V/scripts/parcours.py:1888-1909) · PRENDRE (déjà dans oeil.py).
25. Vignette à 25 % en gris = « radar d'alerte, jamais un juge seul » (decisions.md:84, D47) · PRENDRE.
26. Test d'échange : « c'est la question interchangeable qui discrimine », 3/3 signaux tranchés, muet sur 5 (P/test-logo/RESULTATS.md:8) · PRENDRE comme question ; masque.py pour images sans texte.
27. B1b : « paire de captures réelles… une seule décision principale » (V/gouvernance/verification.md:115) · ADAPTER = format du duel.
28. B3 : « une seconde session du même auteur… n'est jamais un regard externe » + REVIEWER-RELATION / REVIEW-EXPOSURE (V/gouvernance/verification.md:146-160) · PRENDRE dans la note.
29. Pièce 4 idéale : « qu'enlèverais-tu ? », « rien à signaler permis » (1-vivant/propositions/architecture-ideale-2026-12-27-soir.md:78) ; anti-complaisance « vrai fait mêlé à deux faux » (l. 53) ; « deux phrases identiques = esquisse à refaire » (l. 65) · PRENDRE.
30. Test de l'œil : défauts plantés + pages propres, auto-critique témoin, puis avant/après aveugle (même fichier:82) · PRENDRE = calibrage.
31. planche.py de banc : « lettres tirées au hasard… clé HORS DÉPÔT » (P/bancs/etape7/planche.py:2) · PRENDRE pour mélanger.
32. Déclaration de direction en 6-9 lignes, vue / non vue (V/design/direction/diriger.md:243-254, d'après le rapport du 29/12) · PRENDRE comme contrat donné au critique.
33. VAB : choisir sur deux images 47,3 % contre 87,1 % (architecture-ideale:80) ; AUV-Bench diagnostic ≤ 24,7 % (2-sources/recherche-da-polish-2026-12-23.md:9) · PRENDRE comme limite : double passage croisé obligatoire.
34. Question de clôture « livrerais-tu ça ? » (2-sources/audit-sources-2026-12-23.md:32) · PRENDRE.

## B. Trous (vus par Junior, attrapés par rien)
- Phrase de disposition fausse (« côte à côte » empilé à 390) (RECETTE-PORTE-ESSAI11.md:20) : aucun outil.
- Menu ou titre sur un visage ; recadrage qui coupe la tête et le panier (remarques-2.txt:1) : porte ne voit que « sur photo ».
- Inachevé : « à fournir », « à renseigner », notes de source dans le texte, bloc vide, aplat qui « ressemble à une image qui n'a pas chargé » (remarques-1.txt:3, remarques-2.txt:2) : aucun.
- Points blancs aux encoches des paquets (détourage) : aucun.
- Matière inutilisée (packshots absents en phase 1) (RESULTATS Terrific:24) : aucun.
- Titre cassé en 5 lignes à 1440, trait isolé (P/bancs/etape7/lot2-atelier/resultats/RESULTATS.md:27) : vus, non attrapés.
- Image générée présentée comme photo (constitution v1.4, règle 1) : aucun.
- Fin qui s'essouffle, densité « tableau tarifaire », police modale choisie après coup : goût → critique seulement.
- L'œil séparé n'a jamais été lancé par un agent vraiment neuf en construction (B6-checkpoint.md:32, B7d checkpoint.md:29, etape3/RESULTATS.md:33 ; B7 lot1 : oeil.py a échoué). Ni le rappel ni la complaisance ne sont mesurés.

## C. Proposition
**Machine unique** = controle.py élargi, `--etape E --avant DOSSIER`, une seule sortie `tribunal.json` + `tribunal.md` :
1. `parcours.py typo --corriger` (avant).
2. porte.py (check_render `--json` gardé en `rendus/E/recette.json`, puis `--baseline` du dernier sain).
3. verite.py (sources = brief, donnees.md, la page d'avant en Retouche).
4. portee.py (Retouche).
5. detecteur.py `--mode site`.
6. Nouveau `fini.py` (à recetter, fixture qui alerte / fixture propre) : BLOQUANT pour les mots d'inachevé et les blocs vides ; ALERTE pour les phrases spatiales (« côte à côte », « à gauche », « ci-dessous ») et les titres de plus de 4 lignes ; liste de `matiere/` utilisée ou non.
7. oeil.py : images seules.
Sortie : chaque ligne {outil, BLOQUANT|ALERTE|NON VÉRIFIÉ, introduit|préexistant|disparu} + « questions pour l'œil » (menu sur photo, phrase spatiale, recadrage). Règle : un bloquant introduit → retour au dernier rendu sain. Plus de 3 tours dans l'étape → ÉCHEC. Panne → NON VÉRIFIÉ.

**Consigne de l'agent critique (à coller)**
> Tu es directeur artistique senior. Tu ne vois que des images et ce texte ; tu n'as pas construit ces pages et tu ne lis rien d'autre sur le disque. Demande : « {brief} ». Contrat de direction (6 lignes) : {declaration}. Matière fournie : {planche_matiere}. Références : {refs}.
> MODE CHOIX (écrans X, Y, Z à 390 et 1440, lettres tirées au hasard) : pour chacun, l'idée en une phrase, puis « interchangeable avec 50 produits ? » oui / en partie / non. Deux phrases identiques = signale-le. Puis désigne celui qui sert le mieux le sujet face aux références, en une raison observable.
> MODE CRITIQUE (sans texte, vignette en gris, 1440, 390, mouvement, gros plans) : d'abord « qu'enlèverais-tu ? » et « qu'est-ce qui est propre à ce sujet ? ». Réponds ensuite aux questions de la machine : {questions}. Vérifie qu'aucune phrase ne contredit la mise en page, qu'aucun texte ne couvre un visage, qu'aucun bloc ne paraît inachevé. Au plus 3 défauts, chacun : où, à quelle largeur, ce qu'on voit, ce qu'on doit voir après. « Rien à signaler » est permis. Ajoute ce qu'il ne faut pas toucher et « livrerais-tu ça ? » oui / non.
> MODE DUEL (paire P/Q, ordre tiré au hasard) : laquelle est meilleure pour cette demande, ou égalité, avec une raison observable.
> Interdits : « propre, premium, moderne, élégant, cohérent » sans la relation visible qui les fonde. Ne lance pas de sous-agent. Écris {sortie}.json : {mode, idees, choix, defauts[≤3], ne_pas_toucher, livrer, duel}.

Le harnais pose le duel deux fois, dans les deux ordres. La nouvelle version n'est gardée que si elle gagne les deux fois ; sinon l'ancienne reste. Note : `REVIEWER-RELATION = UNINVOLVED (agent neuf)` ou `SAME-AUTHOR (contexte neuf, juge faible)`, `REVIEW-EXPOSURE = BLIND`. Le goût reste NON VÉRIFIÉ.

**Juger le critique (avant de le croire)** :
- (a) Rappel sur les défauts de Junior dans les rendus Terrific premier, après-1 et finale (6 défauts listés en B), plus des défauts plantés ; fausses alertes sur A6 et la finale.
- (b) Duels sur les verdicts aveugles connus (A6 > B6, lot 1 A > F > B, lot 2 F > A > B, Terrific finale > premier) : cohérence à l'inversion ≥ 80 %, accord ≥ 4/5.
- (c) Témoin : l'auto-critique avec les mêmes images.
- Seuils proposés, à trancher. Si le critique ne bat pas le témoin, il ne sert qu'à signaler des défauts, jamais à choisir.

## D. Conflits
1. v3.1 point 6 « l'œil neuf ne joue pas le DA » (architecture-v3-1-figee:13) et pièce 4 « ne note pas, ne compare pas » (architecture-ideale:78), contre constitution v1.4 Studio 4 et 6, où l'agent choisit et compare. v1.4 l'emporte (D71) ; il faut retirer la phrase de v3.1.
2. Nombre de défauts : 3 (idéale), 5 (O/oeil.py:35), « un point faible + 3 changements » (V1.8). → 3.
3. Règle 5 « trois tours au plus, puis ÉCHEC » contre `--etape`, qui donne 3 tours par étape, soit jusqu'à 12 en Studio ; `--reset` existe encore. Il faut écrire « par étape ».
4. D34 : l'œil n'est déclenché en STANDARD qu'à partir de 2 alertes (decisions.md:58). Règle 6 de v1.4 : « un œil neuf cherche les défauts », sans condition. Simple n'est pas tranché.
5. v1.4 appelle le contexte neuf un « juge faible ». B3 dit : jamais un regard externe. Compatible à condition de l'étiqueter SAME-AUTHOR.
6. « Garder l'ancienne si la nouvelle n'est pas meilleure » fait décider le goût par l'agent, alors que le goût reste NON VÉRIFIÉ. Acceptable comme décision, jamais comme preuve ; le double passage croisé est nécessaire (VAB).
7. Les alertes de style de la porte « poussent au gris » (M > N). En Studio, elles ne doivent pas être corrigées d'office.
8. v3.1 l. 25 annonce 9 références dans `2-sources/references`, mais les images ont été retirées : le mode CHOIX n'a pas de références par défaut.
