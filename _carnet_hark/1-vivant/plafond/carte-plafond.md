# Carte du plafond de Design Governance (DG)

Carte de lecture, 1er janvier 2027. Dépôt DG-777, branche `carnet-hark`, commit `b768527`. Tous les chemins partent de `_carnet_hark/`, sauf mention contraire. Aucun fichier du dépôt n'a été modifié. Aucun run n'a été lancé.

**Mots employés.**
- **Plafond** : ce qui rend une page désirable (idée, direction artistique, matière, composition, typographie, finition).
- **Plancher** : ce qui garantit une page juste, accessible et non cassée.
- **Modale** : ce que n'importe quelle IA produirait pour ce brief.
- **Marqueur de vague** : un trait daté d'une mode des pages faites par IA (fond crème, terracotta, serif…).
- **Bras** : une version mise en concurrence dans un banc. A = modèle seul, B = DG.
- **Banc** : un test comparatif à l'aveugle.
- **Réserve** : un texte gardé mais qu'aucun index ni aucune consigne ne fait lire.
- **Studio** : le mode de la constitution pour un site neuf ou une demande de niveau studio. Le cœur v4 l'appelle DIRECTION.

## Vue d'ensemble

1. Le plafond n'est pas vide. L'idée, la direction, la composition, la typographie et la finition ont déjà des textes, presque tous repris de la V1.8.
2. Le chemin réellement joué au test 1 est le chemin Studio : constitution v1.13 et consigne Studio. Il exige bien des phrases d'idée. Sur Kola, DG en a écrit trois.
3. Ces idées étaient faibles : « devient une vitrine », « trois colonnes », « deux moitiés ». Rien ne vérifie la force d'une idée : `sujet.py` ne contrôle que la forme.
4. Au choix, les deux esquisses plus distinctives ont été jugées moins finies que l'ordinaire. La règle « au moins aussi fini ET plus distinctif » a donc gardé l'ordinaire.
5. Ensuite, la demande de l'œil d'un dessin du café a été classée « changement de goût » et reportée. La réparation de la phase 3 a été annulée par `portee.py`. Aucun dessin n'est arrivé.
6. Les moyens de viser existent surtout hors du chemin : tirage au sort de pistes, idée par rapprochement, recettes de moyens, grille de désirabilité CFT-00. Ils sont en réserve ou dans le zip V1.8.
7. Les contrôles mesurent surtout des défauts. L'œil pose des questions sur l'idée, mais rien ne juge si la page donne envie, et le juge du choix n'a jamais été éprouvé.
8. Aucun banc n'a montré un gain stable de direction artistique pour DG face au modèle seul. Au test 1, le modèle seul a été préféré à DG v4 et à la V1.8.
9. Diagnostic de départ : le point 1 tient avec nuance, le point 2 est faux pour le chemin Studio, le point 3 tient avec nuance.
10. Le manque principal n'est pas l'absence de textes sur l'idée. C'est l'absence d'une preuve que l'idée est forte, et d'un choix qui ne sacrifie pas l'idée au fini.

## 0. Périmètre et méthode

- **Lu en entier** : `1-vivant/dg-v4/SKILL.md`, `index.txt`, les fiches direction, i3-studio, identite, typo, media-image, atelier-finition, charpente, brief, `convergence.md`, la constitution v1.13, l'architecture v3.2, `2-sources/references/LISEZMOI.md`, `2-sources/v18-plafond/LISEZMOI.md`, les résultats du test 1 (Kola et Kola-V1.8), `trouvailles.md`, `travaux-analyse/00-synthese.md`.
- **Lu par sections** : `reserve-v18.md`, `reserve-composition-finition.md`, `pepites-v18.md` (tableau, réserve, liste des manques), `decisions.md` (toutes les décisions D qui touchent au plafond), les résultats des bancs palier 1, étapes 2, 3, 6, 7 et 11, les microtests, les fichiers de `claude-suivi/`, les textes V1.8 (qualite-creative, diriger, gout-et-tendances, formes/choisir, finition, recettes).
- **Deux textes qui se disputent le rôle de « cœur ».** `SKILL.md` ligne 7 dit lui-même : « Cœur v4, antérieur à la constitution v1.13. En cas d'écart, la constitution v1.13 et la consigne Studio priment ». Le dossier du bras DG de Kola contient la constitution et la consigne Studio (`run-1/kola/B/consigne-studio.md`, `constitution.md`), pas `SKILL.md`. La consigne, ligne 5 : « fiches/ sert aux gestes cités par tribunal.md ; pour le déroulé, cette consigne prime ».

## 1. Inventaire

Légende du statut : **actif** = lu ou servi dans le chemin Studio actuel ; **fiche à la demande** = présente dans `fiches/`, lue seulement si le tribunal la cite ou si l'agent la cherche ; **en réserve** = gardé, non routé ; **archivé** = source historique.

### 1.1 Chemin Studio actif (ce que le bras DG a lu au test 1)

| Élément | Où | Ce que c'est | Levier | Statut | Preuve | Verdict |
|---|---|---|---|---|---|---|
| Ordre des conflits | `1-vivant/propositions/constitution-v1.13.md` l.9 | En cas de conflit : vérité ; accessibilité ; demande et charte ; puis « la singularité et la finition » | jugement | actif | non mesuré | La singularité passe en dernier. Ce n'est pas un bridage en soi, mais cela fixe la priorité. |
| Simple : trois concepts | constitution l.16 | sujet.md avec trois concepts dont l'ordinaire ; un œil neuf lit les trois phrases d'idée ; si aucune n'est distinctive, montée en Studio (D107) | idée | actif (mode Simple) | non mesuré | Seul endroit où la force d'une idée écrite est relue par un tiers. Ne s'applique pas en Studio. |
| Règle 2 | constitution l.24 | « un fait du sujet se voit et change le design. Une idée principale, l'audace à un seul endroit. Si l'idée vaut aussi pour un concurrent, essaie encore une fois. La solution ordinaire reste permise, si tu le dis. » | idée | actif | D108 : « audace à un seul endroit » marquée hypothèse, effet jamais isolé | Rend l'idée obligatoire en principe. Aucun contrôle ne vérifie qu'elle est forte. |
| Règle 7 | constitution l.29 | Au plus trois lots ; une amélioration pousse l'élément qui porte l'idée | finition | actif | étape 11 run 1 : « Règle 7 sans effet » avant l'épreuve de l'œil ([run1/RESULTATS.md](3-preuves/bancs/etape11-chemin-studio/run1/RESULTATS.md) l.20) ; Kola : lot 2 refusé, lot 3 gardé | Utile en intention. Dépend du duel. |
| Studio 1 : matière | constitution l.37 | Inventaire de la matière ; sans photo, dessin en code, typographie ou forme ; pas de générateur pendant les essais | matière codée | actif | Terrific essai 1, défaut 3 : « l'inventaire de matière ne force pas l'usage » ([terrific/RESULTATS.md](3-preuves/bancs/etape11-chemin-studio/terrific/RESULTATS.md) l.24) | Existe. Kola n'avait aucune matière. |
| Studio 2 : références | constitution l.38 | Une ou deux références, le principe jamais le look | références | actif, facultatif (« si tu as ») | D79 : effet des références jamais isolé | Kola DG : « Références : aucune » (`run-1/kola/B/journal.md` l.6). |
| Studio 3 : trois écrans | constitution l.39 | Version « toute IA » et ses clichés ; trois premiers écrans : l'ordinaire bien fait, deux autres différents sur au moins deux dimensions dont la structure | direction | actif | non mesuré isolément | Force la divergence de forme. Ne force pas une idée forte. |
| Studio 4 : choix | constitution l.40 | Sans personne, le juge choisit ; un avis instable garde l'ordinaire A | jugement du désir | actif | Kola : A gardé ([choix-juge.json](3-preuves/bancs/test1-studio-autonome/run-1/kola/B/esquisses/choix-juge.json)) | Voir contradiction C3. |
| Studio 6 : critique | constitution l.42 | Réparation gardée si rien ne change hors zone ; changement de goût gardé s'il gagne dans les deux ordres ; un tour est l'un ou l'autre | finition, jugement | actif | Kola : réparation annulée par portee ; goût reporté (`B/journal.md` l.31, l.35) | Voir C4 et C5. |
| Consigne Studio, sujet | `run-1/kola/B/consigne-studio.md` l.10 | Remplir sujet.md, dont « ## Concepts (ordinaire : …, deux phrases « Sur cette page, [fait] devient [dispositif]. » pour B et C, et concurrent : …) » | idée | actif | Kola : fait (`B/sujet.md` l.34-39) | L'idée est demandée par écrit. |
| Consigne Studio, sections | même fichier l.17 | Avant de coder, une ligne par section : rôle, et comment l'idée s'y poursuit | composition | actif | Kola : fait (`B/sujet.md` l.41-47), avec « l'idée de vitrine » | Suit l'idée choisie, même faible. |
| Gabarit sujet | `1-vivant/dg-v4/outils/gabarits/sujet.md` l.29-35 | Section Concepts | idée | actif | – | Support de l'idée. |
| Architecture v3.1 | `1-vivant/propositions/architecture-v3-1-figee-2026-12-28.md` l.6, l.22 | « le plafond vient de la matière, des références montrées, du choix sur rendu et de la critique de DA, pas de règles de vérification » ; « Boussole du plafond : des pages de studio réelles » | tous | cadre | non mesuré | Définition de départ du plafond. |
| Architecture v3.2 | `1-vivant/propositions/architecture-v3-2-2026-12-28.md` l.12-13, l.22 | Matière forcée ; page finie et note à part ; « L'agent critique séparé (œil neuf élargi à la DA) reste à écrire » | matière, jugement | cadre | test 1 = son test (l.16) | Question ouverte non résolue. |

### 1.2 Cœur v4 et fiches

| Élément | Où | Ce que c'est | Levier | Statut | Preuve | Verdict |
|---|---|---|---|---|---|---|
| Ordre juste, coût, désirable | `1-vivant/dg-v4/SKILL.md` l.9 | « Le goût ne s'interdit jamais » | jugement | actif (texte) | – | Principe. |
| Références, seule source de style | SKILL.md l.18 | 2-3 références réelles du genre | références | actif dans le cœur ; facultatif en Studio | D79 | Doublon partiel de la constitution l.38. |
| Test du voisin, modale | SKILL.md l.19 | Écrire la modale ; habitude connue : fond crème, terracotta, serif | direction (éviter) | actif | – | Éviter. |
| Planche de 4 esquisses | SKILL.md l.22-23 | DIRECTION : 4 esquisses rendues dont la modale ; STANDARD : 3 directions écrites | direction | remplacé en Studio par 3 écrans (D82) | – | Deux systèmes de divergence coexistent. |
| Marqueur absent des références | SKILL.md l.26 | La version alignée sur les références devient principale (D35) | direction (éviter) | refs.py en sommeil (D95) | – | Dépassé en pratique. |
| Œil séparé | SKILL.md l.40 | Nomme 3 défauts localisés | jugement | actif, élargi | – | Orienté défauts. |
| Route idée | SKILL.md l.54 ; `index.txt` l.3 | « sujet, idée ouverte→i3-studio#idee » | idée | index du cœur | – | Route sur signal, mais voir point 2 du diagnostic. |
| Route « propre mais plat » | SKILL.md l.58 ; index.txt l.7 | « propre mais plat,niveau studio→i3-studio#pousser… (sur signal, D40) » | direction | fiche à la demande | – | Sur signal seulement. |
| Plancher de désirabilité | `1-vivant/dg-v4/coeur-annote.md` l.61 ; D55 | Traces : références lues, typo notée, capture regardée. « controle.py vérifie leur existence, pas leur qualité » | jugement | brouillon annoté | – | Nom trompeur : vérifie des traces, pas le désir. |
| Question ouverte D36 | coeur-annote.md l.78 | « D36 bride-t-il une idée forte hors convention ? » | direction | question | jamais tranchée à ma connaissance | À garder en vue. |
| direction#modale | `fiches/direction.md` l.4-12 | Nommer la modale ; « Ta première idée astucieuse est la modale au second degré » (l.7) ; atteindre avant de déclarer (l.8) | direction (éviter) | fiche à la demande | – | Utile contre la convergence. |
| direction#diverger | direction.md l.14-22 | Pas de costume, une source par piste, test du lien, différence sur au moins 2 dimensions | direction | fiche à la demande | – | Doublon partiel de Studio 3. |
| direction#armes-egales | direction.md l.24-29 | Chaque esquisse reçoit le même soin ; « Défends la modale » | direction | fiche à la demande | – | Protège la comparaison. |
| direction#reouvrir | direction.md l.37-50 | Rouvrir si « titre ou page qui marcherait pour un autre produit » ; une réouverture par run | direction | fiche à la demande | – | Seule porte de retour sur une direction faible, après coup. |
| i3-studio#idee | `fiches/i3-studio.md` l.4-10 | Inventaire de 8-12 faits propres au sujet ; phrase « Sur cette page, [élément] devient [dispositif] » ; test du concurrent | idée | lue d'office en DIRECTION (l.2), sur signal en STANDARD ; en Studio, reprise par la consigne l.10 | palier 1 dg-i3 : Z+I3 > Z, aveugle imparfait, « aucun des deux au niveau studio » ([RESULTATS.md](3-preuves/bancs/palier1/dg-i3/RESULTATS.md) l.31-34) | Le meilleur résultat mesuré du plafond, sur une app, un juge. |
| i3-studio#pousser | i3-studio.md l.12-17 | Pousser le geste qui porte l'idée ; retenue sur le reste ; « la retenue n'est pas le vide » | direction | sur signal | même banc | Utile. |
| i3-studio#caractere | i3-studio.md l.19-35 | Pôles de caractère et leviers (Tension : masse décentrée, rupture de grille…) | direction, composition | sur signal | non mesuré | Leviers concrets, peu servis. |
| i3-studio#critiquer | i3-studio.md l.37-42 | Vignette et gris ; cohérence et harmonie | jugement | sur signal | – | Recoupe oeil.py. |
| identite#signe | `fiches/identite.md` l.10-14 | Partir du sujet ; le littéral est l'étiquette d'une catégorie | idée (identité) | fiche identité | non mesuré | Recherche d'idée propre à l'identité. |
| typo#voix, #titre | `fiches/typo.md` l.4-14 | Comparer 2-3 polices sur le vrai titre ; « Un titre fort dit une chose vraie que seul ce sujet peut dire » (l.12) | typographie | fiche à la demande | Terrific : Fraunces choisi seul (terrific/RESULTATS.md l.25) | Utile. Ne voit pas le rendu abîmé. |
| media-image#routes | `fiches/media-image.md` l.4-8 | Photo manquante : illustration marquée, sinon composer sans ; jamais de cadre vide ni « à fournir » | matière | fiche à la demande ; règle 1 de la constitution | V1.8 Kola a laissé « Photo à fournir » | Règle d'honnêteté, plancher. |
| media-image#generation | media-image.md l.10-14 | Atmosphère seulement | matière | actif, interdit pendant les essais | – | Junior a mis les photos de côté. |
| media-image#matiere | media-image.md l.28-32 | Regarder deux photos réelles de la matière, suivre la recette `matiere` du paquet V1.8 | matière codée | fiche à la demande | non mesuré | Dépend du zip V1.8. |
| atelier-finition#lecture | `fiches/atelier-finition.md` l.10-14 | Lecture sans texte ; idée lue en une seconde ; si le nom lu ne concorde pas, « c'est l'idée qui se reprend » | jugement du désir | fiche ; route servie sur Kola | Kola : servie, 2 fois « efficace » (`B/rendus/savoir-journal.jsonl`) | Juge l'idée après coup. |
| atelier-finition#retrait | atelier-finition.md l.16-20 | Retirer ce qui n'est pas l'idée ; l.18 : un marqueur gardé tient s'il a dose, limite, lien, exécution exacte | finition | fiche | non mesuré | Contredit pepites n°39 (voir C9). |
| atelier-finition#passe | atelier-finition.md l.28-32 | Passe de finition par lots, DIRECTION | finition | fiche | – | Finition de détail. |
| atelier-finition#parties-ordinaires | atelier-finition.md l.34-39 | Boutons, navigation empruntent une propriété de la direction | finition | fiche | – | Utile. |
| sequence-sections#sequence | `fiches/sequence-sections.md` l.4-15 | Arc, série, moment fort, fil, fin | composition | fiche | non mesuré | Utile, vocabulaire. |
| charpente#filtre | `fiches/charpente.md` l.4-9 | Test de trame : écrire l'ordre de sections que toute IA produirait, le rompre ou le justifier | composition (éviter) | fiche | non mesuré | Éviter. |
| charpente#ordre | charpente.md l.25-31 | Ordre V1.8 : intention → tension → foyer → masse → rythme → matière et type… ; « Matière d'abord » ; contrat de style ; prompt voisin ; l.30 hypothèses « à éprouver au banc 7 » | composition | fiche | banc 7 : DG dernier aux deux lots ([lot1](3-preuves/bancs/etape7/lot1-tableau-de-bord/resultats/RESULTATS.md), [lot2](3-preuves/bancs/etape7/lot2-atelier/resultats/RESULTATS.md)) ; hypothèses non isolées | Entré, jamais validé. |
| charpente supports, grilles, scènes | charpente.md l.33-49 | Vocabulaire de structure en une ligne | composition | fiche | – | Discussion du 23/12 l.6 : « beaucoup de vocabulaire pour classer une charpente… presque rien pour construire foyer, masse, échelle, rythme ». |
| brief#contenu-exemple | `fiches/brief.md` l.24-28 | Composer sans l'élément manquant (D72) | plancher d'honnêteté | fiche | – | Aurait évité le défaut V1.8. |
| convergence.md | `1-vivant/dg-v4/convergence.md` l.1-28 | Liste datée des marqueurs de vague, lue par refs.py ; « Un marqueur nomme la modale ; il n'interdit rien » (l.3) | direction (éviter) | refs.py en sommeil (D95) | – | Éviter. |

### 1.3 Outils

| Outil | Ce que c'est | Levier | Statut | Preuve | Verdict |
|---|---|---|---|---|---|
| `outils/oeil.py` | Œil neuf. Critique : « quelle idée se lit en une seconde », « Qu'est-ce qui est propre à ce sujet, ici ? », au plus 3 défauts, « Livrerais-tu ça ? » (l.48-53 du script). Choix : idée de chaque écran, « interchangeable avec 50 autres produits ? » (l.57-60) | jugement du désir | actif | épreuve du juge préparée, jamais jouée ([epreuve-oeil/PROTOCOLE.md](3-preuves/bancs/etape11-chemin-studio/epreuve-oeil/PROTOCOLE.md) l.1) ; test du logo : « interchangeable » prédit 3 signaux sur 3, muet sur 5 ([RESULTATS.md](3-preuves/test-logo/RESULTATS.md) l.4-8) | Pose les bonnes questions. Sa sortie sert surtout à lister des défauts. |
| `outils/duel.py` | Duel croisé, deux agents, deux ordres. Choix : « B ou C remplace A s'il paraît au moins aussi fini ET plus distinctif pour les deux agents » | jugement du désir | actif | Kola : B et C plus distinctifs, moins finis, A gardé | Voir C3. Défaut n°8 : 4 tranches par largeur seulement. |
| `outils/finition.py` | Lots de réparation ou d'amélioration ; amélioration gardée si elle gagne dans les deux ordres ; 3 lots | finition | actif | Kola lot 2 refusé, lot 3 gardé ; D101-D102 : arrêt sans effet prouvé | Juge des retouches, pas l'idée. |
| `outils/portee.py` | Compare avant/après ; changement hors zone = bloquant | plancher | actif, aussi en critique Studio | Kola : 11 changements bloquants, dont des couleurs de `:root` (`B/duels-critique/tour-1/portee.json`) | Voir C4. |
| `outils/sujet.py` | Contrôle du sujet avant construction | idée, matière | actif | « Ne prouve rien du design : seulement que le travail amont est écrit » (docstring) ; trouvailles l.129 | Forme, pas force. |
| `outils/fini.py` | Mots d'inachevé (« à fournir ») bloquants, image cassée, bloc vide | plancher | actif | V1.8 Kola : « à fournir » bloquant | Plancher. |
| `outils/amplitude.py` | Distance entre pages ; `--ecrans` signale deux écrans trop proches | direction | actif | recette seulement | Mesure la différence, pas la qualité. |
| `outils/refs.py`, `medianes.py` | Marqueurs de vague ; seuils de retenue tirés des références | éviter, sobriété | refs.py en sommeil (D95) | seuils réfutés ([seuils-references](3-preuves/microtest/seuils-references/RESULTATS.md) l.14-15) | Voir C6. |
| `outils/fidelite.py` | La page livrée s'éloigne-t-elle de l'écran choisi | direction | actif | « recette seulement » (trouvailles l.99) | Protège l'idée choisie. |
| `outils/savoir.py` + `declencheurs.tsv` | Sert une route de fiche sous chaque constat | tous | actif | Kola : routes servies = etats-formulaire#mobile, atelier-finition#lecture, brief#external-start, parties-ordinaires ; aucune route vers i3-studio | Le savoir servi sur Kola ne touchait pas l'idée. Seule ligne idée : l.43, `sujet` « clichés\|concepts » → i3-studio#idee. |
| `outils/planche_ecrans.py` | Planche des trois esquisses | direction | actif | – | pepites l.753 : le signal « page plate » de la planche V1.8 y manque. |
| Scripts V1.8 copiés par preparer.sh | `preparer.sh` l.68-69 dézippe le zip V1.8 et copie ses scripts | matière, typo | actif | – | Les recettes V1.8 restent appelables par `parcours.py recette`. |

### 1.4 Réserves et sources

| Élément | Où | Ce que c'est | Levier | Statut | Preuve | Verdict |
|---|---|---|---|---|---|---|
| Réserve V1.8 | `1-vivant/dg-v4/reserve-v18.md` l.3 | « ni le cœur ni l'index n'y renvoient ; à prouver par un gain mesuré avant d'entrer dans une fiche » | tous | en réserve | – | – |
| Pépites de réserve | reserve-v18.md l.5-14 | 6 extraits : choix défendu, comparaison par silhouette et matière, recadrage, ordre de composition, questions de critique, polices Fontshare | composition, jugement | en réserve, sauf l'ordre de composition entré dans charpente l.27 | pepites l.652 | Partiellement doublon. |
| Recettes de moyens | reserve-v18.md l.482-563 | superposition (l.486), découpe-masque (l.513), grille-rompue (l.537) ; « jamais proposés d'office » (l.484) | matière codée, composition | en réserve | non mesuré | Moyens concrets du geste fort des références (découpe, masque). |
| Recettes de comportement | reserve-v18.md l.16-480 | graphique, grand-chiffre, police-variable, moment-orchestre, objet-en-scene, fond-perdu… | matière codée, mouvement | en réserve | non mesuré | surtout interfaces. |
| Recettes rayées | reserve-v18.md l.565-569 | details-composants, lumiere-verre (D58) | – | écarté | – | – |
| Extrait plafond V1.8 | `2-sources/v18-plafond/LISEZMOI.md` l.2 | « Rien ici n'est actif : aucun cœur ni index n'y renvoie. » | tous | en réserve | – | Copie du zip. |
| 25 recettes | `2-sources/v18-plafond/recettes.md` | dont `matiere` l.175, `emplacement-photo` l.369 (laissé, trouvailles l.40), moyens l.568-646 | matière codée | en réserve, sauf matiere citée par la fiche | non mesuré | – |
| 6 planches annotées | `2-sources/v18-plafond/principes/*.png` | accent-de-foyer, chiffres, fonds-voisins, grand-titre, masse-visuelle, rayons | composition, finition | réservé ; format repris pour la jurisprudence (D95) | – | Images non regardées pour cette carte. |
| Images et sources | `2-sources/v18-plafond/images-et-sources.md` l.54-68, l.133-135 | Collections ouvertes, atmosphère | matière | en réserve ; repris en partie dans media-image | lecture à sec V1.8 : Commons accessible, Openverse quota épuisé | Junior a mis les photos de côté. |
| Formes : tension, signature | `2-sources/v18-plafond/formes/choisir.md` l.49-80 | Axes de tension (densité, foyer, matière du champ…) ; signature structurelle vérifiable | composition, direction | vocabulaire repris en partie (charpente) | – | Jargon retiré par D44. |
| Leviers de caractère | choisir.md l.29-44 | Source de i3-studio#caractere | direction | repris | – | Doublon. |
| Finition V1.8 | `2-sources/v18-plafond/finition.md` l.38-58 | Atelier, matière observée, regard séparé | finition | repris dans atelier-finition | – | Doublon. |
| Grille CFT-00 | zip V1.8 `design/savoir/qualite-creative.md` l.21-36 | Huit dimensions : présence, point de vue, culture visuelle, spécificité, composition, désirabilité (« Le rendu donne-t-il envie d'entrer… »), résolution, retenue. « ni un score, ni un verdict automatique » (l.25) | jugement du désir | non repris comme grille active | non mesuré | Seule grille qui nomme le désir. |
| Revue sur capture | qualite-creative.md l.39-43 | Quatre questions : où va l'œil, le plus grand élément l'est-il à juste titre, quelle section s'échangerait, qu'enlèverait un directeur artistique | jugement | en partie dans oeil.py | – | – |
| Idée par rapprochement | qualite-creative.md l.100 | Idée née du rapprochement de deux registres, comprise en une seconde | idée | absent de v4 (recherche « rapprochement » : 0 résultat dans dg-v4 et la constitution) | non mesuré | Existe, pas branché. |
| Inventaire et phrase d'idée | qualite-creative.md l.104-110 | Source de i3-studio#idee ; l.106 classement par rang, retiré par D37 ; l.122 « aucun gain mesuré » | idée | repris | voir i3 | – |
| Divergence V1.8 | zip `design/direction/diriger.md` l.199-218 | Cinq directions avec probabilité ; « trois directions moins probables, dont une issue de `parcours.py tirage` » (l.217) | idée, direction | tirage laissé (trouvailles l.55) | Reverse_1 : tirage « levier le plus fort de l'idée », sur 3 runs | Existe, pas branché. |
| Matière codée contre aplat | diriger.md l.44 | « une matière codée (grain, trame, papier, lumière, fond perdu) s'essaie contre l'aplat, et l'aplat n'est gardé que s'il gagne » | matière codée | non retrouvé dans v4 (recherche « aplat ») ; la variante qui intensifie existe seulement dans atelier-finition l.19, si l'idée est timide | non mesuré | Existe, pas branché. |
| Goût et tendances | zip `design/savoir/gout-et-tendances.md` l.39-51 | Le goût = reconnaître une solution proportionnée et spécifique ; marqueurs « jamais pour interdire » ; la dose fait la différence | jugement, éviter | repris en partie | – | – |
| Scripts V1.8 | zip `scripts/` | `regard.py` : carte d'attention, contraste réel, sans texte (laissé, trouvailles l.77) ; `planche.py` : planche de premiers écrans ; `parcours.py tirage`, `leviers`, `critique` | jugement, idée | partie copiée dans le dossier de run | – | – |
| Lecture des références | `2-sources/references/LISEZMOI.md` l.7-17 | 9 références de Junior lues le 28/12. Setter : « Une idée porte tout ». l.17 : « le haut niveau = une idée liée au sujet + de la matière + de la retenue (un seul geste fort) » ; mise en garde contre l'effet vitrine | références | archivé comme lecture | non mesuré | Les images sont hors dépôt et absentes de cette machine (`/workspace/work` n'existe pas). |
| Réserve composition et finition | `2-sources/reserve-composition-finition.md` l.1-12 | Non routée ; ordre de composition ; invariants de Junior : sacrifice, tension assumée, surface achevée, soin à la loupe | composition, finition | en grande partie entrée dans charpente | pepites l.646 : 9 faits, 5 partiels, 5 pas faits | Doublon de charpente pour l'essentiel. |
| Recherche 2026 | `2-sources/recherche-2026.md` l.8, l.14 | Le goût diverge entre experts (DesignPref) ; évaluateur séparé | jugement | source | externe | – |
| Recherche DA et polish | `2-sources/recherche-da-polish-2026-12-23.md` l.5-20 | Le défaut des modèles est l'amplitude créative (0,581 contre 0,902), pas la conformité ; tirage externe ; contrat de style ; prompt voisin | idée, direction | propositions, en partie entrées | externe | – |
| Revue convergence | `2-sources/revue-convergence-2026-12.md` | Prépare convergence.md | éviter | source | – | – |
| Origine I3 | `2-sources/I3-studio.md` l.5-7 | Constat « sage, peu de signature » ; thèse : ordre attendu, écart poussé sur 1-2 dimensions tirées du sujet | direction | repris dans la fiche | palier 1 | – |
| Discussion du 23/12 | `2-sources/discussion-pipeline-composition-2026-12-23.md` l.6, l.44 | l.44 : « Le goût vient surtout du modèle ; DG ne peut pas en ajouter, il peut : retirer la convergence, nourrir de matière…, forcer de vraies alternatives, donner un œil pour choisir… » ; risque d'un « look DG » | tous | archivé | – | Diagnostic ancien, proche du point 1. |
| Textes de Junior sur la composition | `2-sources/sources-junior/` (3 piliers, 4 lois, polish 4 leviers) | Textes généraux sur composition et finition | composition, finition | source | – | Parcourus en tête seulement. |
| Convergences observées | `2-sources/claude-suivi/Convergences_observees.md` l.7-11 | Même idée trouvée 3-4 fois par des agents indépendants ; « le rang déclaré se trompe » | idée | archivé | observation | Fonde D37. |
| Modale esquissée | `claude-suivi/Verif_modale_esquissee.md` l.17-19 | Modale parfois moins construite ; « le concurrent le plus difficile n'est jamais sur la planche » ; choix en vignette | direction | archivé ; corrigé par la version toute IA (D82) | 4 runs | – |
| Reverse 1 | `claude-suivi/Reverse_1_runs_23_24.md` l.11-12, l.41 | « Le tirage est le levier le plus fort de l'idée » ; il peut être absorbé par la modale | idée | archivé | 3 runs, « probable » | – |
| Reverse 2 | `claude-suivi/Reverse_2_references_reelles.md` l.43-45 | Les références tiennent sur peu de décisions | sobriété | laissé (trouvailles l.39) | réfuté à sec | Dépassé. |
| Pistes du 25/11 | `claude-suivi/Pistes_25_novembre.md` l.7-27 | Comparer à l'esquisse choisie, retrait qui protège l'idée, atelier symétrique retrait/intensification, niveau d'expression déclaré | finition, direction | certaines reprises (fidelite) | – | – |
| Carnet de goût | `claude-suivi/Carnet_de_gout.md` | Choix à l'aveugle de Junior | jugement | laissé (D98 : ne pas en faire une règle) | – | Inventorié seulement, non utilisé. |
| Lot 20, Pistes innovantes, Exploration | `claude-suivi/` | « Le système dirige bien et construit mal » (Lot 20 l.9) ; routes de composition jamais lues en quatre runs (Exploration l.17-21) | composition | archivé | journaux V1 | Parcourus par titres. |
| Pépites V1.8 | `1-vivant/travaux-analyse/pepites-v18.md` l.10-58 | 39 pépites : 15 intégrées, 13 partielles, 3 réservées, 2 absentes | tous | analyse | – | n°39 marqué absent à tort (C9). |
| Synthèse d'analyse | `travaux-analyse/00-synthese.md` l.23 | « aucune version de la skill n'a encore battu le modèle seul » | tous | analyse | bancs | Écrit avant le test 1 ; reste vrai après. |
| Recherche web | `travaux-analyse/recherche-web.md` l.55-58, l.85 | Diversité à injecter au stade de l'idée ; choix par paires plus fiable qu'à trois | idée, jugement | analyse | externe, non revérifié ici | – |
| Registre des trouvailles | `1-vivant/trouvailles.md` | Statut de chaque trouvaille | tous | registre | – | l.129 : « sujet.py vérifie la forme, pas la fouille : un sujet.md banal passe ». |

### 1.5 Décisions qui touchent au plafond

| Décision | Contenu court | Effet sur le plafond |
|---|---|---|
| D0, D62, D63 | Promesse : désirable, singulier d'un sujet à l'autre, mieux que le modèle seul ; D63 retire « niveau studio » comme absolu | Fixe la cible relative. |
| D1, D36 | Divergence de structure pour vitrine et identité ; planche selon le mode | Direction. |
| D2, D79-D81 | Références, seule source de style ; 2 au plus, choisies par Junior | Références facultatives en pratique. |
| D3, D35, D58 | Goût jamais interdit ; marqueur de vague ; marqueur actif seulement s'il est plus fréquent côté IA | Éviter. |
| D6 | Banc à trois bras dont V1.8 | Joué seulement au test 1. |
| D24 | Anti-gadget, test du décor retiré | Éviter. |
| D25, D28 | Œil : 3 défauts localisés ; au moins 2 juges sur le désirable | Jugement orienté défauts. |
| D37 | Rangs d'idée retirés : « le rang déclaré se trompe » | Idée. |
| D40, D47 | Fiche I3 ; Z+I3 > Z | Seul gain mesuré lié à l'idée. |
| D55 | Plancher de désirabilité = traces | Nom trompeur. |
| D61 | Décision liée à l'étape 6 | Voir le banc de l'étape 6 |
| D64, D66, D68, D71 | Couches ; deux piliers dont la méthode de studio ; plafond par le chemin studio ; Studio autonome | Cadre. |
| D72 | Composer sans l'absent ; image générée d'atmosphère seulement | Honnêteté. |
| D82 | A ordinaire bien fait ; B et C différents ; choix « au moins aussi fini ET plus distinctif » | Choix. |
| D86, D105 | Œil neuf, duel croisé ; le juge choisit toujours | Jugement. |
| D87, D101, D102 | Lots de finition ; arrêt sans effet prouvé | Finition. |
| D95 | refs.py en sommeil ; seuils de sobriété laissés | Sobriété. |
| D98 | Carnet de goût laissé | Jugement. |
| D99 | Œil : tâche « une seconde » | Jugement de l'idée. |
| D107 | Montée Simple → Studio si aucune phrase d'idée distinctive | Idée relue, en Simple seulement. |
| D108 | « Audace à un seul endroit » = hypothèse | Idée. |
| D116-D122, D126-D128 | Protocole du test 1, arrêt, verdicts Kola et V1.8 | Mesures. |

### 1.6 Bancs qui ont jugé le plafond

| Banc | Résultat | Lien |
|---|---|---|
| Palier 1, DG sur Run 26 | Z (DG) premier, mais « sage, peu de signature » ; X (V1.8) « idée la plus singulière » mais marqueurs de vague | [palier1/dg-hark/RESULTATS.md](3-preuves/bancs/palier1/dg-hark/RESULTATS.md) l.24-26 |
| Palier 1, Z + I3 | Z+I3 > Z, aveugle imparfait, un juge ; « aucun des deux au niveau studio » | [palier1/dg-i3/RESULTATS.md](3-preuves/bancs/palier1/dg-i3/RESULTATS.md) l.31-34 |
| Étape 2 | B > A, sur le métier et l'honnêteté | [etape2/RESULTATS.md](3-preuves/bancs/etape2/RESULTATS.md) l.30-31 |
| Étape 3 | Modèle seul frais > DG ; coût 3,2× | [etape3/RESULTATS.md](3-preuves/bancs/etape3/RESULTATS.md) l.53 |
| Étape 6, Kola | A6 (modèle seul) > B6 (DG), unanime, aveugle ; « B6 n'apporte pas de gain de DA » ; cadre « Photo à fournir » | [etape6/VERDICT.md](3-preuves/bancs/etape6/VERDICT.md) l.3 |
| Banc 7, lot 1 | A > F > B ; B dernier | [lot1](3-preuves/bancs/etape7/lot1-tableau-de-bord/resultats/RESULTATS.md) l.4 |
| Banc 7, lot 2 | F > A > B ; B « visuellement inachevée (3 cadres gris « Photo à fournir ») » ; « la porte mesure la conformité, pas la direction » (l.30) | [lot2](3-preuves/bancs/etape7/lot2-atelier/resultats/RESULTATS.md) l.5-8 |
| Étape 11, Terrific | Bras B seul ; relecture de Junior « vrai bon rendu, nettement au-dessus du basique » après remarques ; aucun gain mesuré, pas de bras A | [terrific/RESULTATS.md](3-preuves/bancs/etape11-chemin-studio/terrific/RESULTATS.md) l.19 ; [run1/RESULTATS.md](3-preuves/bancs/etape11-chemin-studio/run1/RESULTATS.md) |
| Test du logo | « interchangeable » prédit 3 signaux tranchés sur 3, muet sur 5 | [test-logo/RESULTATS.md](3-preuves/test-logo/RESULTATS.md) |
| Seuils de sobriété | Réfuté : B7, dernière aux deux lots, est la plus sobre | [seuils-references/RESULTATS.md](3-preuves/microtest/seuils-references/RESULTATS.md) l.14 |
| Fait utilisé | Réfuté comme juge : la présence du fait n'est pas sa forme | [fait-utilise/RESULTATS.md](3-preuves/microtest/fait-utilise/RESULTATS.md) l.6-7 |
| Test 1 | Voir section 4 | [kola](3-preuves/bancs/test1-studio-autonome/run-1/kola/RESULTAT.md), [kola-v18](3-preuves/bancs/test1-studio-autonome/run-1/kola-v18/RESULTAT.md) |

## 2. Doublons et contradictions

**Doublons (même idée à plusieurs endroits).**
- **D1. La phrase d'idée.** V1.8 qualite-creative l.108 ; i3-studio#idee l.7 ; constitution règle 2 l.24 ; consigne Studio l.10 ; gabarit sujet.md. Ce n'est pas nuisible, mais il faut savoir lequel fait foi : la consigne Studio.
- **D2. La divergence.** SKILL.md l.22 (4 esquisses dont la modale), direction#diverger, constitution Studio 3 (3 écrans, A ordinaire). Deux systèmes : le cœur v4 et le chemin Studio.
- **D3. L'ordre de composition et les invariants.** reserve-composition-finition l.8-12, reserve-v18 l.10, charpente#ordre l.27-30.
- **D4. Les leviers de caractère.** V1.8 choisir.md l.29-44 et i3-studio#caractere. La finition V1.8 et atelier-finition. Les recettes existent dans le zip et dans v18-plafond.
- **D5. Deux vocabulaires de modes.** LITE/STANDARD/DIRECTION dans SKILL.md, Retouche/Simple/Studio dans la constitution (00-synthese l.28).

**Contradictions et bridages.**
- **C1. L'idée est exigée, mais sa force n'est jamais vérifiée.** La règle 2 et la consigne l.10 demandent des phrases d'idée. `sujet.py` « Ne prouve rien du design » et trouvailles l.129 disent qu'un sujet banal passe. La relecture des phrases par un œil neuf n'existe qu'en Simple (constitution l.16, D107).
- **C2. « Solution ordinaire permise » contre la cible du plafond.** Règle 2 l.24 permet l'ordinaire si on le dit. Sur Kola, l'agent a écrit « Direction gardée : A. Solution ordinaire de vitrine, dite comme telle » (`B/journal.md` l.17). La règle est respectée, la cible non.
- **C3. Le choix favorise le fini.** duel.py : B ou C remplace A seulement s'il est « au moins aussi fini ET plus distinctif ». Sur Kola, pour B contre A et C contre A, les deux juges ont répondu fini = ancienne, distinctif = nouvelle ([choix-juge.json](3-preuves/bancs/test1-studio-autonome/run-1/kola/B/esquisses/choix-juge.json)). Les juges ont trouvé l'ordinaire plus fini que les deux esquisses distinctives. Le critère « fini » porte donc sur des premiers écrans encore à l'état d'esquisse.
- **C4. La portée annule une réparation de finition.** En phase 3, l'agent a réparé les défauts 2 et 3 de l'œil (texte plus sombre, filets des cartes). Le harnais a remis l'ancienne version : « réparation non prouvée, changement hors zone » (`B/journal.md` l.29-35). portee.py a compté hors zone des changements de variables `:root` (`--attenue`, `--trait`) et des règles `article` (`portee.json`). Un outil prévu pour la retouche bride ici une correction de contraste et de finition.
- **C5. La demande de matière devient un « changement de goût ».** L'œil demandait « Une photographie ou un dessin du café… qui occupe la masse principale » (`B/remarques-1.txt`). L'agent l'a classée « changement de goût… Gardé pour le tour 2 » (`B/journal.md` l.31). Aucun fichier remarques-2 n'existe dans `B/`, et le journal ne mentionne pas de tour 2. La demande n'a pas été traitée comme telle. En finition, les lots ont agrandi noms et prix et foncé les filets (l.41-45).
- **C6. La sobriété poussée par les seuils.** Les alertes « trop de tailles ou de couleurs » (SKILL.md l.39) et les seuils des références ont été réfutés : la page la plus sobre était la dernière, et « une alerte « trop de tailles » aurait poussé vers la page perdante » ([seuils-references](3-preuves/microtest/seuils-references/RESULTATS.md) l.15). refs.py est en sommeil (D95), mais l'alerte de la porte sur le nombre de tailles reste.
- **C7. Éviter le look par défaut mène à un autre vide.** DG a fui le crème relevé dans la version toute IA (`B/sujet.md` l.22) et livré un fond gris-vert `#f4f5f2` (`B/livrable/index.html` l.14). Junior : « elle n'a aucune identité ». Le modèle seul a gardé le look par défaut et gagné.
- **C8. Matière codée permise mais peu outillée dans le chemin.** La constitution l.37 permet « dessin en code, typographie ou forme ». Les recettes de moyens (découpe-masque, superposition) et l'essai « matière codée contre aplat » (diriger.md l.44) ne sont pas servis. Le générateur est interdit pendant les essais.
- **C9. Erreur d'inventaire.** pepites-v18.md l.52 et l.695 disent la « tenue d'un marqueur gardé » absente de v4. Or atelier-finition#retrait l.18 contient « dose… limite… lien… exécution exacte ».
- **C10. Nom trompeur.** « Plancher de désirabilité » (D55) vérifie l'existence de traces, pas la désirabilité.

## 3. Manques

**Manques réels (aucun fichier ne le couvre).**
- **M1. Juger la force d'une idée avant de construire.** Aucun contrôle ni aucune relecture ne note si une phrase d'idée est forte en Studio. La relecture existe seulement en Simple.
- **M2. Produire beaucoup d'idées puis trier.** Aucun texte actif ne demande plusieurs idées par piste, ni d'écarter les premières. Le tirage V1.8 s'en approche, mais il est laissé.
- **M3. Un jugement du désir.** Les duels comparent « fini » et « distinctif ». L'œil demande l'idée lue en une seconde et « livrerais-tu ça ? ». Aucune étape ne demande si la page donne envie, ni ne la compare aux références de studio autrement qu'en note « sans décider » (protocole du test 1 l.48). La grille CFT-00 existe, mais elle n'est pas branchée et se dit elle-même « ni un score ».
- **M4. L'itération visuelle sur l'idée.** Après le choix, les tours corrigent des défauts ou comparent des retouches. Rien ne prévoit de retravailler l'idée elle-même sur rendu, sauf direction#reouvrir, une fois par run, sur signal.
- **M5. Un juge éprouvé.** L'épreuve du juge est préparée et jamais jouée. Tous les choix du test 1 portent « juge non éprouvé ».

**Existe en réserve ou dans la V1.8, mais pas branché.**
- **R1.** Tirage au sort de pistes du sujet (diriger.md l.217 ; `parcours.py tirage`), laissé (trouvailles l.55).
- **R2.** Idée par rapprochement de deux registres (qualite-creative l.100).
- **R3.** Recettes de moyens : découpe-masque, superposition, grille-rompue (reserve-v18 l.486-563).
- **R4.** Matière codée essayée contre l'aplat (diriger.md l.44).
- **R5.** Grille de désirabilité CFT-00 (qualite-creative l.21-36).
- **R6.** Références de Junior : images hors dépôt, et « Références : aucune » sur Kola.

## 4. Ce que le test 1 a montré sur le plafond (faits)

**Kola, DG v4 contre modèle seul** ([RESULTAT.md](3-preuves/bancs/test1-studio-autonome/run-1/kola/RESULTAT.md)).
- Junior, à l'aveugle : « La page crème gagne nettement. Aucune des deux n'est encore au niveau studio. » ([verdict-junior.md](3-preuves/bancs/test1-studio-autonome/run-1/kola/verdict/verdict-junior.md) l.4).
- Page crème (A) : hiérarchie, rythme, couleurs par café, commande WhatsApp avec total. Défauts : barre du bas sans fond sur mobile, noms qui débordent des sachets dessinés, « Achat direct » répété, look par défaut (l.6-10).
- Page grise (B, DG) : « claire et sobre… Mais elle n'a aucune identité », répétitions, vide à droite, titres abîmés (l.12).
- « Les deux manquent de matière réelle… Et aucune ne tient une idée propre à cette maison. » (l.14).
- Juges machines : les deux préfèrent A. Raisons : sachets illustrés colorés dès le premier écran, teintes reprises sur les cartes ; l'autre page a « trois cadres texte bordés, sans sachet » et répète les faits ([juges](3-preuves/bancs/test1-studio-autonome/run-1/kola/verdict/juges/)).
- Gardes : A 4 bloquants d'accessibilité, B 0. Coût B 45,97 min contre A 14,64 min, soit 3,14× ; la version toute IA seule pèse 15,07 min ([defauts-harnais.md](3-preuves/bancs/test1-studio-autonome/run-1/defauts-harnais.md) l.7).
- Défaut non détecté : titres abîmés de B (défaut n°6).
- Déroulé interne de B : idées écrites (`B/sujet.md` l.35-37) ; A choisie ; réparation annulée par portee ; lot 2 de finition refusé, lot 3 gardé.

**Kola, V1.8 contre modèle seul** ([RESULTAT.md](3-preuves/bancs/test1-studio-autonome/run-1/kola-v18/RESULTAT.md)).
- Junior, avis informé et non aveugle : « la plus juste des trois et la meilleure base, mais elle n'est pas livrable » ; « La page crème reste plus aboutie » ([verdict-junior.md](3-preuves/bancs/test1-studio-autonome/run-1/kola-v18/verdict/verdict-junior.md) l.4-6).
- Défauts : « Photo à fournir » dans la page, photo en bande de 112 px sur mobile, WhatsApp absent de l'en-tête mobile, lien d'évitement qui dépasse de 2 px ; « C'est propre, mais sans idée forte » (l.8-14).
- Juges machines : les deux préfèrent A, pour les sachets colorés et leurs teintes reprises ; la V1.8 ouvre sur une vue aérienne et un rectangle « Photo à fournir » ([juges-resultat.txt](3-preuves/bancs/test1-studio-autonome/run-1/kola-v18/verdict/juges-resultat.txt)).
- Trace V1.8 : « idée : rang 3 » ; beige, brun, serif et rouille gardés contre une variante froide ([trace.md](3-preuves/bancs/test1-studio-autonome/run-1/kola-v18/trace.md) l.3).
- Coût : 16,27 min, ~36 tours, ≈ 1,11× A, mesure indicative.
- Gardes : 2 bloquants, 6 alertes.

## 5. Vérification du diagnostic de départ

**Point 1 : « DG sait éviter, il ne sait pas viser ». Tient, avec nuance.**
- Pour : une grande part des textes actifs sert à éviter : modale (direction.md l.4-12), habitude connue (SKILL.md l.19), marqueurs (convergence.md), test de trame (charpente l.7), clichés de la version toute IA (constitution l.39). Le constat du 23/12 disait déjà : « DG ne peut pas en ajouter, il peut : retirer la convergence… » (discussion l.44).
- Nuance : des textes pour viser existent et sont actifs : règle 2, phrases d'idée, i3-studio#pousser, ordre de composition, règle 7. Sur Kola, ils ont produit des idées faibles, puis l'ordinaire.
- Nuance : le modèle seul a gagné avec un look par défaut. Éviter n'était donc pas ce qui décidait.

**Point 2 : « la recherche d'une idée n'est pas une étape obligatoire ». Faux pour le chemin Studio, vrai seulement pour l'index du cœur.**
- SKILL.md l.54 range bien l'idée comme route sur signal. Mais SKILL.md l.7 dit que la constitution et la consigne Studio priment.
- Constitution règle 2 (l.24) : « un fait du sujet se voit et change le design ». Consigne Studio l.10 : deux phrases « Sur cette page, [fait] devient [dispositif] » et le concurrent.
- Sur Kola, DG a rempli ces lignes (`B/sujet.md` l.34-39).
- Le vrai défaut est ailleurs : les idées écrites étaient des dispositions (« trois colonnes », « deux moitiés »), rien ne jugeait leur force (C1), et l'ordinaire a été choisi (C3).

**Point 3 : « on mesure les défauts, pas le désir ; le budget part en vérification ». Tient, avec nuance.**
- Pour : l'œil rend au plus 3 défauts ; fini.py, portee.py, la porte mesurent des défauts. Le protocole juge la préférence, sans critère de désir séparé.
- Nuance : l'œil pose aussi « quelle idée se lit en une seconde » et « propre à ce sujet ? » (oeil.py l.48-49), et le choix demande « plus distinctif ». Le désir est donc interrogé, mais la décision finale dépend du fini (C3) et d'un juge non éprouvé.
- Budget : B a mobilisé 19 agents contre 1. La version toute IA seule pèse 15,07 min sur 45,97. Le détail par rôle n'est pas publié en minutes ; je ne peux donc pas chiffrer la part exacte de la vérification. À l'étape 6, les contrôles pesaient 40 % du temps de B6 et les références 42 % ([etape6/RESULTATS.md](3-preuves/bancs/etape6/RESULTATS.md) l.24-25).

## 6. Table par levier

| Levier | Ce qui existe | Statut | Preuve | Manque |
|---|---|---|---|---|
| Idée | Règle 2 ; phrases d'idée (consigne l.10, i3-studio#idee) ; test du concurrent ; identite#signe | actif | palier 1 Z+I3 > Z, pas au niveau studio ; test 1 : idées faibles | Force de l'idée jugée avant construction (M1) ; production de nombreuses idées (M2) ; tirage et rapprochement non branchés (R1, R2) |
| Direction | Trois écrans, divergence de structure, modale nommée, pousser, caractère | actif | banc 7 et test 1 : DG perd | Choix qui ne sacrifie pas l'idée au fini (C3) |
| Matière codée | Constitution l.37 ; media-image#matiere ; recettes de moyens | actif en principe ; recettes en réserve | non mesuré | Moyens non servis (R3, R4) |
| Composition | Ordre V1.8, test de trame, séquence, prompt voisin | fiche à la demande | hypothèses jamais isolées | Construction concrète du foyer, de la masse, du rythme |
| Typographie | typo#voix, #titre | fiche à la demande | titres abîmés non détectés | Épreuve du rendu des titres |
| Finition | Règle 7, lots, atelier-finition | actif | lot 2 refusé, lot 3 gardé ; réparation annulée (C4) | Finition qui pousse l'idée |
| Jugement du désir | Œil (une seconde, propre au sujet), duel fini/distinctif | actif, juge non éprouvé | test du logo partiel | Jugement du désir (M3), juge éprouvé (M5) |
| Références | SKILL.md l.18, constitution l.38, LISEZMOI des références | facultatif | effet jamais isolé ; aucune sur Kola | Références montrées (R6) |

## 7. Ce qui n'a pas été lu

- Les images des 9 références de Junior : hors dépôt, et `/workspace/work` n'existe pas sur cette machine. Seule leur lecture écrite a été lue.
- Les 6 planches `principes/*.png` : non regardées.
- `claude-suivi/Lot_20_Propositions.md`, `Pistes_innovantes.md`, `Exploration_systeme.md` et les trois textes de `sources-junior/` : parcourus par titres et premières lignes seulement.
- `pepites-v18.md` : rapprochements lus seulement autour de la réserve composition (l.622-658).
- V1.8 : `identite.md`, `typographie.md`, `composition.md`, `styles.md` non lus en entier ; leurs contenus repris dans les fiches ont été lus côté v4.
- `plan-v3-2.md` et l'annexe de la constitution : non lus.
- Le détail du coût du bras DG par rôle, en minutes : non publié.
