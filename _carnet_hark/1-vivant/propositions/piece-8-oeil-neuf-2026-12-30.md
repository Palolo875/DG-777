# Pièce 8 · œil neuf — v1 envoyée 30/12 09h25, corrigée par Junior 13h21, v2 acceptée 15h13 (« Oui »), D86

PIÈCE 8 · L'ŒIL NEUF (CRITIQUE DE DA) — en revue, rien versé (30/12/2026, base 1b9aecc)

1. RÔLE
Un agent qui n'a pas construit la page la regarde en images seulement. Trois emplois, une seule consigne :
- CRITIQUE : sur chaque page neuve, au plus 3 défauts (règle 6, Simple compris, arbitrage du 29/12).
- CHOIX : désigner l'écran gardé parmi X, Y, Z quand tu n'es pas là (juge-choix.md, D82).
- DUEL : dire si la nouvelle version bat l'ancienne (Studio 6 : garder l'ancienne si la nouvelle ne gagne pas deux fois).
Et une épreuve écrite d'avance qui dit si on peut le croire.

2. CE QUI NE VA PAS AUJOURD'HUI
- Jamais lancé par un agent vraiment neuf en construction (B6, B7d, étape 3) ; au lot 1 du banc 7, oeil.py a échoué. Ni son rappel ni sa complaisance ne sont mesurés.
- oeil.py demande « 5 corrections au plus » (la règle dit 3), l'autorise à chercher des références sur le web (les références sont les 2 de Junior, D81), et se déclenche seulement à partir de 2 alertes (D34), alors que la règle 6 dit « chaque page neuve ».
- Deux juges du choix : juge-choix.md et l'étape 4 de la constitution ne décrivent pas le même (tu l'as relevé).
- Le duel n'est pas scripté : « dans les deux ordres » n'est garanti par rien.
- Le tribunal (pièce 7) produit des QUESTIONS POUR L'ŒIL (phrase spatiale…) que personne ne reçoit.

3. CE QUE JE PROPOSE

3a. oeil.py, réécrit (0 jeton, prépare seulement)
  oeil.py DOSSIER --mode critique|choix|duel [--avant PAGE]
  Crée DOSSIER/oeil/<mode>-<n>/ avec : les images, consigne.md, et rien d'autre. L'agent neuf ne lit que ce dossier.
  Images CRITIQUE : vignette du premier écran à 25 % en gris ; le même sans texte ; premier écran 390 et 1440 ; page entière 390 et 1440 ; gros plans des endroits que le tribunal a marqués (QUESTION et ALERTE), sans dire pourquoi.
  CHOIX : la planche X, Y, Z (planche_ecrans.py). DUEL : deux pages P et Q, lettres et ordre tirés au hasard, clé hors du dossier.
  Plus de parcours.py de V1.8 ni de recherche web.

3b. La consigne (une seule, trois modes ; elle remplace juge-choix.md et l'étape 4 de la constitution renvoie à elle)
  Tu es directeur artistique senior. Tu ne vois que ces images et ce texte ; tu n'as pas construit ces pages. Demande : « {brief} ». Références (0 à 2) : {refs}.
  D'abord libre : qu'est-ce qui est propre à ce sujet ? qu'enlèverais-tu ? Ensuite seulement, les questions de la machine : {questions}.
  CRITIQUE : au plus 3 défauts, chacun : où, à quelle largeur, ce qu'on voit, ce qu'on doit voir après. « Rien à signaler » est permis. Puis ce qu'il ne faut pas toucher, et « livrerais-tu ça ? » oui / non.
  CHOIX : l'idée de chaque écran en une phrase ; « interchangeable avec 50 produits ? » oui / en partie / non. Deux idées identiques : dis-le. Puis l'écran qui sert le mieux ce sujet, une raison observable.
  DUEL : laquelle est meilleure pour cette demande, ou égalité, une raison observable.
  Interdits : « propre, premium, moderne, élégant, cohérent » sans la relation visible qui les fonde. Pas de sous-agent. Réponse dans reponse.json.

3c. duel.py (le harnais, 0 jeton hors appels)
  Pose chaque paire deux fois, dans les deux ordres, avec des lettres nouvelles. Règle : la nouvelle version n'est gardée que si elle gagne les deux fois ; un avis qui change avec l'ordre = l'ancienne reste. Même règle pour le choix (B ou C contre A, D82).
  La note porte : REVIEWER-RELATION = UNINVOLVED (agent neuf) ou SAME-AUTHOR (même modèle, contexte neuf : juge faible), REVIEW-EXPOSURE = BLIND, et « goût NON VÉRIFIÉ ».

3d. L'épreuve du juge (écrite et préparée à sec ici, jouée à l'étape 11, feu vert requis)
  Seuils fixés avant de jouer :
  - Rappel : sur 12 pages à défauts plantés (inachevé, titre 5 lignes, menu absent, image agrandie, phrase « côte à côte » fausse, texte sur un visage…) et sur les défauts que tu as vus aux bancs 6 et 7, il en retrouve au moins 60 %.
  - Fausses alertes : au plus 1 défaut inventé par page propre (A6 hors contraste, lot 2 A7).
  - Cohérence : sur tes verdicts aveugles connus (A6 > B6 ; lot 1 A > F > B ; lot 2 F > A > B ; Terrific finale > premier rendu), même réponse dans les deux ordres au moins 80 % du temps, et ton avis retrouvé au moins 4 fois sur 5.
  - Témoin : l'auto-critique (l'auteur, mêmes images). L'œil neuf doit la battre en rappel, à fausses alertes égales.
  Échec à un seuil : il ne sert qu'à signaler des défauts, jamais à choisir ni à trancher un duel.

4. ATTENDU / FIN
- oeil.py : recette sur fixtures (le dossier ne contient que des images et consigne.md ; les lettres changent d'un tirage à l'autre ; la clé reste hors du dossier).
- duel.py : recette avec des réponses simulées (gagne deux fois → gardée ; avis qui change → ancienne ; égalité → ancienne).
- Le jeu d'épreuve prêt : pages, défauts attendus, clés, seuils, sans aucun appel de modèle.
- Constitution : étape 4 renvoie à la consigne unique ; D34 (« à partir de 2 alertes ») retiré ; la phrase de v3.1 « l'œil ne joue pas le DA » retirée.

5. GAINS
Un seul juge décrit une seule fois. Un duel croisé garanti par le harnais, pas par la bonne volonté de l'agent. Un critique qui doit gagner son droit de choisir avant qu'on lui confie le choix.

6. POURQUOI MAINTENANT
L'étape 11 compare Studio au modèle seul sans toi : sans juge éprouvé, le choix et les duels y seraient tranchés par un juge dont on ne sait rien.

7. ALTERNATIVES
a) Garder oeil.py tel quel : branché sur V1.8, 5 corrections, web ouvert. Non.
b) Pas d'œil agent, toi seul : le plus sûr pour le goût, mais l'étape 11 ne peut plus être autonome.
c) Trois juges qui votent : coût ×3 ; à garder pour le duel seulement si l'épreuve montre un juge seul trop instable.

8. AVIS FRANC
- La recherche est dure : un modèle qui choisit entre deux images se trompe souvent (VAB : 47 % contre 87 % pour l'humain). Le duel croisé ne rend pas le juge bon, il empêche seulement qu'un avis au hasard passe pour un avis.
- Le vrai risque n'est pas l'erreur, c'est la pente vers le gris : un critique pousse vers le sûr. D'où « qu'est-ce qui est propre à ce sujet » avant tout, et « ne pas toucher ».
- Les questions de la machine après le regard libre, jamais avant : sinon il ne voit que ce qu'on lui montre.
- Le même modèle en contexte neuf reste SAME-AUTHOR. Je ne prétends pas plus.

9. QUESTIONS POUR TOI
1) Les seuils (rappel 60 %, 1 fausse alerte par page propre, cohérence 80 %, accord 4 sur 5) : tu les fixes comme ça ?
2) Jusqu'à ce que l'épreuve soit jouée, en autonomie, qui tranche un duel : l'ancienne version reste (mon choix), ou le critique ?

---

PIÈCE 8 v2 · L'ŒIL NEUF — tes corrections intégrées, en revue, rien versé (30/12/2026, base 1b9aecc)
Ne change que ce qui suit ; le reste de la v1 tient.

1. REGARD LIBRE PUIS QUESTIONS : deux appels, garantis par le harnais
- Appel 1 (agent neuf) : dossier oeil/<mode>-<n>/libre/ = tranches d'écran + consigne-libre.md. Pas de gros plans, pas de questions de la machine. Il écrit libre.json.
- Appel 2 (même agent, en suite de conversation) : le harnais ne dépose qu'ensuite questions/ = gros plans des endroits marqués + consigne-questions.md. Il répond sans réécrire libre.json : le harnais le fige (empreinte) avant l'appel 2 et refuse un libre.json changé.
- Les défauts trouvés à l'appel 1 et ceux trouvés à l'appel 2 sont comptés à part : on saura ce que l'œil voit seul.

2. LES DEUX ORDRES : deux agents neufs distincts
- Ordre P-Q à un agent, Q-P à un autre, chacun avec ses lettres tirées. Aucun ne voit l'autre réponse.
- Vaut pour le duel, pour le choix (B ou C contre A) et pour l'épreuve.

3. TRANCHES D'ÉCRAN
- Page entière découpée en tranches de la hauteur d'écran (390×844, 1440×900), avec 10 % de chevauchement pour qu'un bloc coupé reste lisible, numérotées de haut en bas. Plus d'image de 6 000 px.
- Plafond : 8 tranches par largeur ; au-delà, l'œil reçoit les 8 premières et la note dit « page vue en partie ».

4. SEUILS DE L'ÉPREUVE (remplacent ceux de la v1)
- Accord : 8 paires où ton avis est connu. Une paire n'est réussie que si le juge donne ton avis dans les deux ordres. Il faut 6 sur 8. Un juge au hasard y arrive avec une chance de 0,42 % (1 sur 236). Remplace la cohérence 80 % et l'accord 4 sur 5.
- Rappel : 60 %, sur des défauts plantés surtout invisibles à la machine : deux foyers, hiérarchie plate, rythme cassé, texte sur un visage, plus deux ou trois que le tribunal voit déjà (pour contrôle).
- Fausses alertes : au moins 6 pages propres ; tout défaut que tu ne confirmes pas compte comme inventé ; au plus 1 par page en moyenne.
- Témoin : l'auto-critique, inchangé.

5. TON DERNIER CRITÈRE : LES PAGES SONT-ELLES MEILLEURES APRÈS SON PASSAGE ?
C'est la vraie fin de l'épreuve, et je propose d'en faire la condition de réussite principale :
- 6 pages réelles (bancs et Terrific). Pour chacune : la version avant, et la version après un tour où l'agent ne corrige que ce que l'œil a nommé.
- Toi, à l'aveugle, deux ordres : avant ou après ?
- Réussite : tu préfères la version après au moins 4 fois sur 6, et aucune version après n'introduit de bloquant machine.
- Si l'œil réussit l'accord et le rappel mais pas ceci, il voit juste mais ses corrections n'aident pas : on garde ses défauts comme signaux, pas comme ordres de tour.

6. AVANT L'ÉPREUVE : QUI TRANCHE UN DUEL
- Changement de goût : l'ancienne reste.
- Réparation d'un défaut nommé et visible : la nouvelle est gardée si les trois tiennent :
  a) le tour cite le défaut de l'œil qu'il répare (où, ce qu'on voyait) ;
  b) portee.py ne montre aucun changement hors de la zone de ce défaut (sinon c'est un changement de goût) ;
  c) controle.py ne trouve aucun bloquant introduit.
  La note porte « réparation gardée, goût NON VÉRIFIÉ ».
- Mon apport : le b), pour qu'une refonte ne passe pas pour une réparation.

7. VAB
Ce que j'écris désormais : « Sur l'art et la photo (VAB), un modèle choisit l'image préférée 47 % du temps contre 87 % pour l'humain. C'est un indice, pas une mesure sur des interfaces. »

8. AVIS FRANC
- Les deux appels coûtent un tour de plus par critique ; je le prends, c'est la seule façon de mesurer le regard libre.
- Le point 5 te coûte du temps : 12 comparaisons. Je ne vois pas de substitut honnête.
- La condition a) repose sur le texte de l'agent ; le b) est la vraie garde.

QUESTION
Le point 5 devient la condition principale de réussite, et le point 6 b) te va ?

---
Corrections de Junior (13h21) : deux appels (libre puis questions) ; deux agents neufs distincts pour les deux ordres ; tranches d'écran ; accord 6/8 dans les deux ordres ; rappel 60 % sur défauts invisibles à la machine ; ≥ 6 pages propres, non confirmé = inventé ; avant l'épreuve : goût → l'ancienne, réparation d'un défaut nommé → la nouvelle sans bloquant introduit ; VAB = indice. « Elle sera excellente si les pages sont meilleures après son passage » → critère principal.
