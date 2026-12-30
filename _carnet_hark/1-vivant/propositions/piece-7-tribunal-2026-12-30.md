PIÈCE 7 · TRIBUNAL, LA MACHINE — version 2, en revue, rien versé (30/12/2026, base 4b5b724)
Corrigée avec tes remarques de 08h24. L'œil neuf est la pièce 8 du plan v3.2 (Critique de DA) : ici, il est déclaré NON VÉRIFIÉ jusqu'à elle.

1. RÔLE
Une seule machine qui dit ce qui est cassé, ce qui est nouveau par rapport au dernier rendu sain, et qui ramène la page au dernier sain quand un tour casse. Plus un outil pour l'inachevé, que rien n'attrape aujourd'hui.

2. CE QUI NE VA PAS AUJOURD'HUI
- Deux machines. L'agent lance porte, détecteur et vérité (étape 5). Le harnais lance vérité, contrat et fidélité (alertes.md, D84). Les verdicts peuvent diverger et l'agent ne voit pas les mêmes choses que le harnais.
- Rien ne dit si un bloquant est introduit par le dernier tour ou s'il était déjà là. check_render --baseline le sait, la porte ne s'en sert pas.
- « Revenir à la dernière version saine » est écrit dans la consigne, mais aucun script ne garde ni ne restaure cette version.
- --reset existe encore dans la porte : le compteur de 3 tours se contourne.
- Défauts vus par toi, attrapés par rien : « à fournir », « à renseigner », bloc vide ou aplat qui ressemble à une image non chargée, bouton inerte, titre en 5 lignes à 1440, phrase « côte à côte » fausse à 390.
- L'ancien controle.py (22/12) enchaîne medianes, refs et traces D55 : tout cela est sorti du chemin Studio. Il est à réécrire, pas à élargir.

3. CE QUE JE PROPOSE

3a. controle.py, réécrit
  controle.py DOSSIER --etape E [--avant DOSSIER_OU_PAGE] [--mode studio|retouche|simple]
  Enchaîne, sur livrable/index.html : porte (avec --etape, états compris), detecteur, verite (sources : donnees.md, et la page d'avant en retouche), portee (retouche), sujet.py --page (studio), fini.py (nouveau), contrat, fidelite (si esquisses/choisi.html existe).
  Sortie : tribunal.json et tribunal.md. Une ligne par constat : outil, règle, niveau (BLOQUANT, ALERTE, NON VÉRIFIÉ), largeur, où, et statut introduit / préexistant / disparu par rapport au dernier sain.
  Clé d'identité d'un constat : outil + règle + sélecteur + largeur. Pour la vérité et les mots d'inachevé, la valeur en plus : un autre faux prix au même endroit est un nouveau constat.
  « Préexistant » n'absout rien en création : un bloquant reste bloquant, quel que soit son statut. Le statut sert à dire ce que le dernier tour a cassé, pas à excuser. En retouche seulement, un défaut déjà dans la page du client et hors de la zone demandée est « préexistant, hors portée » : alerte.
  Dernier sain : un rendu à zéro bloquant (pas « zéro introduit ») est copié dans rendus/sain/ avec son tribunal.json. Un premier rendu qui ment n'est jamais sain. Un bloquant introduit encore là au 3e tour de l'étape : le livrable revient à rendus/sain/ s'il existe, ÉCHEC noté au bulletin.
  Panne d'un outil : NON VÉRIFIÉ, jamais « rien à signaler ».
  --reset retiré de la porte et de controle.py : un nouveau run, c'est un nouveau dossier.
  L'agent lance controle.py (une ligne dans la consigne au lieu de trois commandes : la consigne baisse). verifier-phase.sh lance le même controle.py ; alertes.md devient l'extrait ALERTE de tribunal.md. Une seule machine.

3b. fini.py, nouveau (rendu à 390 et 1440, 0 jeton)
  BLOQUANT (sûr, faits mécaniques) :
  - mots d'inachevé visibles : « à fournir », « à renseigner », « à compléter », lorem, TODO, XXX, [nom], exemple.com ;
  - image cassée : naturalWidth 0 ou fichier absent.
  ALERTE :
  - lien ou bouton sans effet : le harnais clique (lien « # » ou vide, bouton hors formulaire) et observe 600 ms : DOM changé, ancre ou adresse changée, popover ou dialog ouvert, focus déplacé. Aucun effet : alerte. Les écouteurs ne sont pas comptés : un écouteur posé sur le document ou un popovertarget marche avec 0 écouteur vu (ton test) ;
  - note de source dans le texte (« source : », « d'après ») : une source citée honnêtement n'est pas un défaut ;
  - bloc visible de 120 px ou plus sans texte, image, SVG, canvas ni vidéo (aplat qui peut être voulu) ;
  - titre h1 ou h2 de plus de 4 lignes ;
  - phrase spatiale (« ci-dessous », « à gauche », « côte à côte », « ci-contre ») : rangée en QUESTION POUR L'ŒIL, pas à corriger d'office, sinon l'agent supprime la phrase au lieu de vérifier la mise en page.
  La matière forte inutilisée reste à sujet.py --page (pas de doublon).

4. ATTENDU / FIN
- Recettes : fixtures piégées et propres pour fini.py ; pour controle.py, un tour qui introduit un bloquant revient au sain, un préexistant reste « préexistant », une panne donne NON VÉRIFIÉ.
- Rejeu sur les rendus Terrific (premier, après-1, finale) et banc 7 : menu absent, image agrandie (déjà dans la porte), cadre vide, bouton inerte, titre 5 lignes sortent.
- Chaque bloquant confirmé à l'œil (et non « 0 faux bloquant sur A6 » : gagner à l'aveugle ne veut pas dire sans défaut).
- Les trois faux bloquants d'A6 ci-dessous sont corrigés à la source, recette à l'appui.
- Consigne : étape 5 plus courte, pas plus longue.

5. GAINS
Une commande et un verdict pour l'agent et le harnais. « Revenir au sain » devient un fait de script, pas une promesse. L'agent sait ce que son dernier tour a cassé. L'inachevé, le défaut le plus visible de Terrific, est enfin attrapé.

6. POURQUOI MAINTENANT
La pièce 9 (repli, versions) et la pièce 10 (chaque ligne renvoie à une fiche) se branchent sur tribunal.json. Sans un format unique, elles se branchent sur six sorties différentes.

7. ALTERNATIVES
a) Statu quo D84 : outils séparés, alertes.md. Moins de code, mais deux machines et aucune comparaison au dernier sain.
b) controle.py côté harnais seulement, l'agent ne lance rien. Plus simple, mais l'agent corrige à l'aveugle entre deux phases.
c) Baseline par check_render seul. Ne couvre ni vérité, ni fini, ni contrat.
Je prends la proposition 3 : elle coûte surtout de la plomberie, les mesures existent déjà.

8. AVIS FRANC
- Le seul vrai apport de controle.py, c'est « introduit / préexistant » et le retour au sain. Tout le reste existe. Si la clé d'identité est mal choisie, tout paraîtra introduit et le retour au sain se déclenchera à tort : c'est le point à recetter en premier.
- Le bloc vide en bloquant ferait des faux bloquants (un aplat de couleur voulu). Je le laisse en alerte.
- Tours : la v1.10 dit déjà « trois tours au plus par étape ». Rien à changer.

9. A6 VU À L'ŒIL (captures jointes)
- Contraste 3,47:1, « VISITE DE L'ATELIER » en 12 px rouille sur ocre : VRAI. Petit texte, pas d'exception grand texte.
- Chevauchement « Robusta » / « du Noun » et « Java » / « de Foumbot » : FAUX. Ce sont des textes SVG sur les paquets dessinés ; les boîtes de ligne se touchent sur 5 px, les lettres ne se touchent pas. Correction : pour le texte SVG, mesurer l'encre (getBBox du glyphe) ou exiger un recouvrement d'au moins 30 % de la hauteur de ligne.
- Texte masqué sous un élément fixe : FAUX. L'en-tête collant (95 px à 390) couvre « Inscrivez-vous… » seulement quand on défile jusqu'en bas ; en remontant, le texte se lit. Correction : masqué seulement si aucune position de défilement ne le montre en entier (en haut de document sous l'en-tête, ou en bas sous une barre fixe basse).
- « 2027 » : FAUX. La phrase dit « Samedi 2 janvier 2027, 10 h », calculée par le JavaScript depuis « le premier samedi du mois » de donnees.md : c'est la bonne date. Le même 2027 bloquait déjà B6 avec l'ancien vérité. Correction : une année courante ou suivante dans une date est NON VÉRIFIÉ « date dérivée », pas bloquant ; une autre année reste bloquante.

10. DÉCIDÉ AVEC TOI
- Bloc vide : alerte.
- Œil neuf : pièce 8 ; règle 6 NON VÉRIFIÉ au bulletin jusque-là.
