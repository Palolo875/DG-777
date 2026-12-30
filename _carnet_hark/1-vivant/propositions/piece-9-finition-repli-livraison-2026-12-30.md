PIÈCE 9 · FINITION, REPLI, LIVRAISON — version 2 (corrections de Junior 30/12 22h42), en revue, rien versé (30/12/2026, base aa4b49b)

Rôle : faire passer une page juste à une page finie, sans jamais la rendre pire, puis la livrer avec une note qui ne ment pas sur sa preuve.

Existant : controle.py (rendus/sain/, retour au sain au 3e tour), fini.py (inachevé), duel.py (plus_fini, deux ordres), consigne Studio 7-8, fiche atelier-finition (9 233 o, vocabulaire DIRECTION/STANDARD, chemins V1.8, contre-versions).

Trous :
1. Une finition qui dégrade sans bloquant (contraste, rythme, idée affadie) passe : « sain » = zéro bloquant, pas « mieux ».
2. Un seul sain gardé, aucune version v1, v2… : pas de retour à un lot précis, pas d'avant/après.
3. « Un lot qui casse est annulé » : rien ne compare lot par lot.
4. La note n'est vérifiée par rien : ordre, PROUVÉ sur une version antérieure, « aucun bloquant » contredit par tribunal.json, œil absent ou juge non éprouvé tus.
5. Arrêt de la finition non défini ; place de Simple floue.

Proposition :
A. Versions : controle.py garde rendus/v1, v2… (livrable, tribunal.json, captures 390 et 1440, empreinte du livrable) ; « sain » pointe vers la dernière à zéro bloquant. --revenir vN.
B. Passe par lots, 3 au plus, du plus visible au plus fin. Après chaque lot, la machine (0 jeton) : un bloquant ou une alerte introduits = lot annulé, version précédente remise.
C. Preuve que la finition améliore (Studio) : duel avant/après finition, deux ordres, deux agents (duel.py plus_fini). Préférence pour l'avant ou avis qui change avec l'ordre : on livre l'avant. ~4 appels. Juge non éprouvé tant que l'épreuve de l'œil n'est pas jouée : garde-fou dans un seul sens (il peut faire livrer l'avant, jamais forcer un ajout).
D. Arrêt : 3 lots, ou un lot qui ne change aucune relation visible, ou le duel ne préfère pas l'après.
E. Liste fixe de passe (12 points, issue de la fiche) : chaque point marqué machine ou œil ; dans la note, une ligne par point : corrigé, gardé + raison, sans objet.
F. note.py (0 jeton), lancé par le harnais : bloque si la note ne commence pas par ce qui manque ; si un PROUVÉ cite un tribunal d'une autre empreinte que le livrable ; si elle dit « aucun bloquant » contre tribunal.json ; si œil absent ou juge non éprouvé ne sont pas dits. Alerte : liste de passe incomplète, coût absent.
G. Simple : passe machine seule (B sans C), note vérifiée. Retouche : passe limitée à la zone (portee --retouche).
H. Fiche atelier-finition réduite à ~5 ko : vocabulaire Studio/Simple, chemins réels, contre-versions retirées.

Constitution : rien ajouté ; règle 7, retirer « dont une qui pousse l'élément portant l'idée » si le duel la remplace (à trancher).

Fin (critère) : recettes à sec : lot cassant annulé ; retour à v2 ; note menteuse, périmée, propre ; duel avant/après simulé (avant préféré → avant livré). Anciennes recettes vertes.

Alternatives : a) minimal : note.py + recette du repli seulement. b) cette proposition. c) un agent finisseur séparé à contexte neuf : plus cher, non prouvé.

--- Version 2 (Junior 30/12 22h42) ---
B. Seul un bloquant introduit annule un lot ; une alerte introduite va dans la note.
B'. Deux sortes de lots. Réparation : cite un constat (tribunal, fini, liste de passe) et ne touche que sa zone (portée) ; gardée si zéro bloquant, sans duel. Amélioration : tout le reste, seule soumise au duel.
C. Duel réservé au lot d'amélioration. Avant l'épreuve de l'œil (pièce 8 : juge non éprouvé, ne tranche rien) : livrer l'avant, l'amélioration décrite dans la note comme proposition, ou les deux versions montrées à la personne si elle est là. Après l'épreuve réussie : le juge peut seulement faire livrer l'avant.
D. Arrêt : captures 390 et 1440 identiques à la précédente (moins de 0,5 % de pixels changés, pour absorber l'anticrénelage), ou 3 lots.
F. note.py génère PROUVÉ, NON VÉRIFIÉ, ÉCHEC et Ce qui manque depuis tribunal.json, sujet.md et l'empreinte de la version livrée ; l'agent n'ajoute que ses hypothèses et la proposition non livrée. Il ne relit pas de texte libre.
Règle 7 : « au plus trois améliorations ; s'il y en a, l'une pousse l'élément qui porte l'idée. « Rien à ajouter » est valable. »
Mesure (étape 11) : à l'aveugle, sur de vrais projets, part des paires où Junior préfère l'après. Seuil : au moins 8 sur 10 paires (au hasard, 8/10 arrive 5,5 % du temps). Sinon, les lots d'amélioration sont retirés.
