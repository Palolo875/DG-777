# Direction du plafond DG : proposition sur papier (étape 4, leviers L6 à L11)

Rédigé le 1er janvier 2027 (heure de Douala). **Rien n'est appliqué** : aucun fichier de DG ni du dépôt n'a été modifié, aucun agent cloud ni run payant n'a été lancé, aucune image n'a été générée. Les seuls fichiers créés sont ce document, un dossier d'essais locaux gratuits (`_carnet_hark/1-vivant/plafond/direction-essais/`) et des copies de sources (`sources-direction/`).

**Chemins.** Ceux du dépôt partent de `_carnet_hark/`, lu dans un clone détaché en lecture seule, au commit `62d7d00` (vérifié). La V1.8 est lue dans le zip `2-sources/Design_Governance_V1_LOCAL_R2026-11-25k.zip`, dézippé dans `_carnet_hark/1-vivant/plafond/direction-essais/v18/`. « Kola/B » désigne `3-preuves/bancs/test1-studio-autonome/run-1/kola/B/`. Les captures du verdict sont lues dans `3-preuves/bancs/test1-studio-autonome/run-1/` (verdicts de Junior). Chaque ligne citée a été vérifiée.

**Sens des mots.** *Direction* : la façon dont une idée déjà choisie devient une matière, un système et une voix. *Matière* : ce que l'œil voit en dehors du texte (photo, dessin, forme, texture). *Système* : l'ensemble des choix de typographie, de couleur, de grille et d'échelle, jugé au rôle de chaque choix, pas à leur nombre. *Voix* : les mots et le ton. *Geste fort* : l'élément qui porte l'idée, poussé, pendant que le reste reste calme.

---

## 0. En bref

1. **La direction n'est pas absente de DG : elle est écrite, mais rien ne la relie à l'idée.** DG v4 demande déjà « un fait du sujet se voit et change le design » et « l'audace à un seul endroit » (constitution v1.13 l.24), « chaque choix visible a une raison liée au sujet » (l.25), une charte où chaque couleur a un rôle (consigne Studio l.17), et une ligne par section qui dit « comment l'idée s'y poursuit » (l.17). Sur Kola, ces règles ont été suivies à la lettre et n'ont rien produit : la ligne de section dit « l'idée de vitrine commence par le nom Kola & Fils » (Kola/B `sujet.md` l.42), et le lot de finition qui devait « pousser l'idée de vitrine » a été refusé (Kola/B `journal.md` l.41-44). La direction ne peut pas être meilleure que l'idée qu'elle sert.
2. **Ce qui manquait sur Kola, c'est un endroit où l'on décide, avant de coder, quelle matière, quel geste, quel système et quelle voix portent l'idée.** La déclaration de direction de la V1.8 avait neuf lignes, dont ASSET, REGISTRE et MOBILE (`diriger.md` l.240-252). Elle a été ramenée à une carte de cinq lignes (IDÉE, AXE, MATIÈRE, REFUSE, MOBILE), puis à trois lignes par esquisse : IDÉE, MATIÈRE, REFUSE ; AXE et MOBILE ont été laissés (`trouvailles.md` l.53). Les trois esquisses de Kola écrivent « MATIÈRE : aucune » (`esquisses/carte.md` l.5, 10, 15).
3. **Proposition : une fiche de direction écrite dans `idee.md`, juste après le choix de l'idée sur texte et avant le premier rendu.** Elle tient en sept lignes : matière, honnêteté, geste fort, système, voix, déclinaison section par section, mobile. Elle ne coûte aucun rendu ni aucun tour de plus. Elle sert ensuite de référence au duel de vérification, au registre des demandes et à la question finale à l'œil.
4. **Deux contradictions trouvées en chemin.** La V1.8 dit que, sans photo, « une atmosphère construite […] vaut mieux qu'un aplat ou qu'un dessin » (`diriger.md` l.44), alors que la constitution v1.13 dit « Sans photo : dessin en code, typographie ou forme » (l.37). Et le duel de vérification de l'idée recale encore l'idée quand les deux juges préfèrent l'ordinaire (`duel.py` l.199 et l.216), ce qui revient à choisir.
5. **Rien de tout cela n'est prouvé.** Un seul brief a été joué, fictif et mince, et aucune direction tirée d'une idée n'a encore été rendue.

---

## 1. Déjà dans le dépôt / trous comblés

### 1.1 Ce que les recherches et comparatifs du dépôt disent déjà de la direction

| Fichier | Ce qu'il dit déjà sur la matière, le système, la voix ou le geste |
|---|---|
| `1-vivant/plafond/recherche-plafond.md` | §2.1 l.64 : le skill frontend-design d'Anthropic demande de tirer les choix du sujet, d'écrire un plan (4 à 6 couleurs nommées, polices, mise en page), de le relire avec un prompt voisin, et dit « Spend your boldness in one place ». l.82 : les trois options de Google Labs restent « trois thèmes (palette, polices, rayons), pas trois idées ». §4 l.165 : une grande idée est « vraie pour la marque, distinctive, élastique ». §4 l.167 : les studios séparent l'idée, le choix entre directions, puis l'exécution. |
| `1-vivant/plafond/grille-plafond.md` | l.104 : un juré d'Awwwards, « A single strong idea carried through every section beats three competing ideas ». l.107 et l.118 : le système serré ne se juge pas au nombre de couleurs, mais au rôle de chacune (la sobriété comme juge a été réfutée). l.125 : D&AD place « Is the idea inspiring? » avant « Is it brilliantly executed? ». l.106 : la matière est au centre pour Junior, et la matière codée reste dans le périmètre. |
| `2-sources/recherche-2026.md` | l.15 : le test du « plan générique » avant de coder (mini-système de jetons, puis prompt voisin). |
| `2-sources/recherche-da-polish-2026-12-23.md` | l.3 : contrat de style explicite, « la direction écrite doit être tenue jusqu'au rendu et contrôlée contre lui » (WebWeaver ; le chiffre est relu et nuancé dans recherche-plafond l.46). l.10 : le skill d'Anthropic, « Dépense ton audace à un seul endroit », et le prompt voisin. l.6 : Google Labs, trois options structurées. |
| `2-sources/sources-comparatif-2026-12-27.md` | Comparatif de taille et de mécanique des skills, rien sur la direction au plafond (recherche-plafond l.30). |
| `2-sources/audit-sources-2026-12-23.md` | l.43 et l.47 : garder la comparaison sur « silhouette, opération dominante, matière, typo, objet de preuve » et l'ordre de composition V1.8. |
| `2-sources/revue-convergence-2026-12.md` | Liste de marqueurs de vague : elle sert à éviter, pas à viser (recherche-plafond l.31). |
| `2-sources/reserve-composition-finition.md` | l.8-11 : ordre de composition, « un point de vue par sacrifice », « une surface achevée (jamais aplat neutre, flou seul ou cadre vide) ». l.31 : « détail signature poussé jusqu'au bout ». l.37 : « une seule main d'illustration ». |
| `2-sources/discussion-pipeline-composition-2026-12-23.md` | l.6 : « presque rien pour construire foyer, masse, échelle, rythme ». l.13 : « créativité = une décision poussée loin + reste impeccable ». l.44 : « Le goût vient surtout du modèle ; DG ne peut pas en ajouter, il peut : retirer la convergence, nourrir de matière […] ». |
| `2-sources/inventaire-v18.md`, `2-sources/tri-v18.md` | inventaire l.116 : les fiches ne citent que 8 des 25 recettes. tri l.109 : l'écart porte sur « 1 ou 2 dimensions choisies (matière, typo, couleur, échelle) ». tri l.168 : matière observée seulement quand une matière est déclarée. |
| `2-sources/lectures-2026-12-27/` | v18-savoir l.246 : la V1.8 pousse vers la matière codée, essayée contre l'aplat. sources l.18 : « l'écart se pousse à fond sur une ou deux dimensions tirées du sujet ». sources l.61 : l'aveu du 23/12 cité plus haut. |
| `1-vivant/travaux-analyse/pepites-v18.md` | l.37 : trois recettes de moyens créatifs en réserve ; l.38 : recette `matiere` partielle ; l.33 : tokens de système partiels. |
| `1-vivant/travaux-analyse/recherche-web.md` | Surtout des outils, des juges et l'accessibilité ; rien de propre au passage de l'idée à la matière. |
| `1-vivant/trouvailles.md` | l.31 : recette `matiere` reprise dans la fiche. l.53 : déclaration de direction réduite de 9 à 3 lignes (AXE et MOBILE laissés). |
| `2-sources/references/LISEZMOI.md` | l.7 : Setter, « une idée tirée du sujet décline image, typo, voix et objets ». l.17 : « une idée liée au sujet + de la matière + de la retenue (un seul geste fort) ». |

**Constat.** Le dépôt sait déjà dire ce qu'est une bonne direction : une idée qui se décline, un geste, une matière, des choix qui ont chacun un rôle. Il ne dit presque rien de **la façon de passer** d'une idée écrite à ces choix, ni de ce qui sépare une direction juste d'une direction seulement propre.

### 1.2 Trous comblés par une recherche fraîche

Trois sources nouvelles, lues et copiées dans `sources-direction/` :

- **Awwwards, commentaire d'un juré** (hontran.dev, 22/07/2026, `awwwards-jure-hontran.txt` l.136-140). Pour le critère Design (40 %, `awwwards-evaluation.txt`) : « A single strong idea carried through every section beats three competing ideas » ; empiler les effets « as a lack of control » ; les sites les mieux notés « feel inevitable — every decision looks like the only right one ». *Portée* : praticien, aucune mesure. *Usage ici* : appuie le système serré comme un ensemble où chaque choix paraît nécessaire, et la déclinaison d'une seule idée.
- **RIOT, glossaire « Art Direction »** (`riot-art-direction.txt` l.13 et l.36). La direction artistique « keeps a hundred separate executions […] inside one visual idea » ; elle « is not the step where things are made pretty after the idea is settled; it is part of the idea ». *Portée* : agence, affirmation. *Usage ici* : la direction se décide avec l'idée, pas en finition.
- **Michael Bierut (Pentagram), « How Pentagram's Michael Bierut Picks A Typeface »** (2017, copie brandknewmag, `bierut-typeface-brandknew.txt`). Treize raisons de choisir une police, dont « Because it works », une histoire liée au client, et « Because it's boring » : Tibor Kalman voulait une police qui « got in the way of the ideas » le moins possible, et ils ont pris Trade Gothic (l.77 et suivantes). *Portée* : témoignage. *Usage ici* : une police se choisit pour ce qu'elle fait à l'idée, et une police neutre est un choix valable quand elle laisse l'idée parler.

Ce que ces sources **ne donnent pas** : aucune méthode mesurée pour passer d'une idée à une matière. Les sources de prix déjà dans le dépôt (D&AD, TDC) jugent l'idée puis l'exécution, sans décrire ce passage. La proposition ci-dessous reste donc une hypothèse de travail.

---

## 2. L6. Divergence rendue : trois premiers écrans à armes égales

### 2.1 Aujourd'hui
- **DG v4.** Depuis P9 (D130), l'idée se choisit sur texte : « Ne rends ensuite que l'idée choisie (I) et l'ordinaire (A) à armes égales » (`fiches/direction.md` l.55 ; SKILL.md l.22). La fiche garde pourtant l'ancienne divergence : « `DIRECTION` : 4 esquisses rendues, la modale comprise » (`direction.md` l.16), et les armes égales demandent que chaque esquisse reçoive « sa matière (grain, papier, lumière) si elle en a une » (l.26).
- **Consigne Studio.** La l.13 ajoute le choix sur texte, puis continue avec l'ancien texte : « B et C : chacun diffère de A sur deux dimensions au moins, dont la structure », avec la carte A, B, C. La phase 2 (l.16) choisit encore entre X, Y et Z. `REPRISE.md` l.3 le note : « le chemin autonome du banc garde aussi l'ancien choix entre les esquisses A, B, C ».
- **V1.8 en réserve.** « Diverger sur image » : inventaire du sujet, trois directions moins probables gardées, esquisses puis choix sur la planche (`diriger.md` l.209-224). La déclaration de direction qui suit compte neuf lignes, dont ASSET (« l'image principale et son traitement ; si elle manque, comment la construire », l.247) et MOBILE (« ce que devient l'idée à 390 px », l.251).

### 2.2 Sur Kola
- Les trois idées écrites sont des dispositions : « devient une vitrine », « deviennent trois colonnes », « deviennent les deux moitiés » (`esquisses/carte.md` l.4, 9, 14). Chacune porte « MATIÈRE : aucune » (l.5, 10, 15).
- L'œil du choix a décrit l'écran Y par « trois aplats vides » et a choisi l'ordinaire (`leviers-plafond.md` l.95). Les armes n'étaient donc pas égales, et la divergence portait sur la mise en page, pas sur l'idée.

### 2.3 Options
| Option | Contenu | Coût | Avec humain | Sans humain |
|---|---|---|---|---|
| A. Garder trois esquisses pour chercher la direction | L'idée est choisie, puis trois façons de la montrer sont rendues | Fort : deux rendus de plus, et des juges | Junior choisit la direction sur rendu | Les juges choisissent, avec le risque de préférer le plus fini |
| B. Aucune divergence : une seule direction écrite | La fiche de direction est écrite, puis I et A sont rendus | Nul ou presque : du texte | Junior peut relire la fiche avant le rendu | La fiche est écrite par l'agent, sans contrôle humain |
| C. Divergence écrite | Deux ou trois directions écrites pour la même idée, une seule rendue | Faible : du texte | Junior choisit sur texte, comme pour l'idée | Les juges choisissent sur texte, non vérifié |

### 2.4 Recommandation : B, avec une trace des directions écartées
L6 change de rôle, comme `leviers-plafond.md` l.256 le prévoyait : il ne cherche plus l'idée, il décide comment la montrer. Fichier visé : `3-preuves/bancs/etape11-chemin-studio/consigne-studio.md` l.13 et l.16, et `fiches/direction.md` (nouvelle section `#direction-fiche`).

Texte proposé, à ajouter dans `idee.md` après « Idée retenue » :
> **Direction de l'idée retenue** (écrite avant tout rendu, sans rendu de plus) : MATIÈRE (quoi, d'où elle vient, réelle ou dessinée) · HONNÊTETÉ (comment on voit que le dessiné est dessiné) · GESTE FORT (l'élément qui porte l'idée, et ce qu'on retire autour) · SYSTÈME (typographie, couleur, grille, échelle : chaque choix avec son rôle lié à l'idée) · VOIX (ton, titre, deux ou trois phrases tirées des faits) · DÉCLINAISON (une ligne par section : ce que l'idée y devient, et en quoi c'est différent de la section précédente) · MOBILE (ce que deviennent le geste et la matière à 390 px). Si une autre direction a été envisagée, une ligne dit laquelle et pourquoi elle est écartée.

Nettoyage proposé : retirer de la consigne l.13 la phrase « B et C : chacun diffère de A… » et la carte A, B, C, et réécrire la phase 2 (l.16) pour le duel I contre A. C'est le reste signalé par `REPRISE.md` l.3.

### 2.5 Vérification
- **Sans run** : relire la consigne et vérifier qu'elle ne demande plus B et C ; écrire la fiche pour l'idée E (voir §8) et vérifier que chaque ligne se contrôle sur une capture.
- **À l'écran seulement** : si une direction écrite donne une page où l'idée se voit.

---

## 3. L7. Un geste fort, poussé, le reste calme

### 3.1 Aujourd'hui
- Constitution v1.13 l.24 : « Une idée principale, l'audace à un seul endroit. » L.29, règle 7 : « s'il y a une amélioration, l'une pousse l'élément qui porte l'idée ».
- `fiches/i3-studio.md` l.14 : « Le geste qui porte l'idée […] se pousse jusqu'au bout ; la retenue porte sur le reste, pas sur lui. » L.15 : « un champ calme qui occupe la plus grande part de la surface. Ce champ n'est pas un vide à remplir ». L.16 : « La retenue n'est pas le vide ». L.19-31 : table des caractères et de leurs leviers.
- `fiches/atelier-finition.md` l.19 : une variante qui intensifie « ne se construit […] que si la capture montre l'idée timide ».
- V1.8 : `standard.md` l.27, même formule de poussée. `qualite-creative.md` l.48 : « Substance. La retenue n'est pas le vide. »
- Junior a écarté l'élargissement de « un geste fort » à la composition et au rythme (grille, corrections P6).

### 3.2 Sur Kola
- Page DG : « Le titre est grand, mais il ne porte pas d'idée. La moitié basse est un vide » (`essai-grille-kola.md` l.43). Junior : « aucune identité » et « grand vide à droite » (verdict l.12).
- Le lot 2, qui devait pousser « l'idée de vitrine », a été refusé ; le lot 3 a agrandi les noms et les prix (`journal.md` l.41-48). Pousser a donc porté sur la taille du texte, pas sur un geste.
- Page V1.8 : « La photo est le geste le plus grand », mais « Elle attire l'attention sans porter le café » (`essai-grille-kola.md` l.60).

### 3.3 Options
| Option | Contenu | Coût | Avec humain | Sans humain |
|---|---|---|---|---|
| A. Garder la règle 7 telle quelle | Le geste est poussé en finition | Nul | Inchangé | Inchangé, et sur Kola la finition a poussé des tailles |
| B. Nommer le geste dans la fiche de direction | Le geste est décidé avant le rendu, avec ce qu'on retire autour | Nul | Junior peut contester le geste sur texte | Le geste est écrit, donc vérifiable ensuite |
| C. Imposer un type de geste (échelle, rupture) | Un levier fixé d'avance | Nul | Risque de recette appliquée partout | Même risque, sans regard humain |

### 3.4 Recommandation : B
Fichier visé : la ligne GESTE FORT de la fiche de direction. Texte proposé :
> GESTE FORT : nomme l'élément qui porte l'idée, où il se trouve, et ce qui le rend fort (taille, place, contraste, matière). Nomme aussi ce qui est retiré ou calmé autour de lui. Le calme est un repos voulu : une zone vide sans rôle se remplit par le contenu ou se coupe, jamais par un ornement. Un seul geste par page.

### 3.5 Vérification
- **Sans run** : sur les trois pages Kola, nommer le geste, ou « aucun ». Résultat attendu : aucun geste ne porte d'idée (déjà relevé par l'essai de la grille).
- **À l'écran** : si le geste écrit se voit en une seconde, à 1440 et à 390 px, et si le calme autour n'est pas un vide.

---

## 4. L8. Matière codée au service de l'idée

### 4.1 Aujourd'hui
- Constitution v1.13 l.37 : « Sans photo : dessin en code, typographie ou forme. » Règle 1, l.23 : une image générée « ne montre jamais le produit ».
- `fiches/media-image.md` l.6 : le vrai du client, s'il manque, peut devenir une « illustration de l'objet tirée des données (forme, couleur, matière réelles), marquée « illustration » ». L.29-31 : la matière observée ne s'applique que « si la direction déclare une matière », et se juge « observée ou dessinée ». L.36 : « Un artefact fictif le dit visiblement ».
- Réserve : superposition, découpe-masque, grille-rompue, « jamais proposés d'office » (`reserve-v18.md` l.484).
- V1.8, `diriger.md` l.44 : « Au niveau haut, la planéité se choisit : une matière codée […] s'essaie contre l'aplat ». Mais aussi : « Un sujet figuratif […] ne se dessine que si la direction choisit un registre dessiné et le dit. Sans photo, une atmosphère construite […] vaut mieux qu'un aplat ou qu'un dessin. »
- Grille, critère 5 : réelle ou dessinée ; une matière dessinée qui peut passer pour le réel va au plancher.

### 4.2 Sur Kola
- Kola/B : « Matière : aucune » (`sujet.md` l.29), aucun `<svg>` dans la page livrée (seul le lien vers `favicon.svg`, l.11).
- L'œil a demandé « Une photographie ou un dessin du café (grains, sachet ou torréfaction) qui occupe la masse principale » (`remarques-1.txt` l.3). La demande a été classée « changement de goût » et « Gardé pour le tour 2 » (`journal.md` l.31), qui n'a pas eu lieu.
- Modèle seul : des sachets dessinés, mais « Ces dessins peuvent aussi passer pour le vrai emballage » et « Les noms débordent des étiquettes » (verdict l.8).
- V1.8 : une vraie photo, mais « La photo montre la ville et un ciel d'orage, pas le café » (verdict V1.8 l.14), en bande de 112 px sur mobile (l.10), avec « Photo à fournir » dans la page (l.9).
- Junior : « Les deux manquent de matière réelle » (verdict l.14).

### 4.3 Options
| Option | Contenu | Coût | Avec humain | Sans humain |
|---|---|---|---|---|
| A. Matière décidée seulement si elle est déclarée | Règle actuelle | Nul | Inchangé | Sur Kola, aucune matière |
| B. Matière obligatoire dans la fiche, tirée de l'idée, avec sa règle d'honnêteté | Chaque idée dit sa matière avant le rendu | Faible : du texte, puis le dessin dans le rendu prévu | Junior peut demander une photo réelle au client | La matière est dessinée, et dite dessinée |
| C. Demander des photos au client avant de dessiner | Question fermée sur les photos | Faible, mais attend une réponse | Possible | Impossible sans humain : il faut composer sans |

### 4.4 Recommandation : B, avec C seulement si Junior le veut
Fichier visé : lignes MATIÈRE et HONNÊTETÉ de la fiche. Texte proposé :
> MATIÈRE : dis ce que l'on voit en dehors du texte, et pourquoi cela montre l'idée. Elle vient d'une photo fournie, ou elle est dessinée en code (forme, schéma, motif, typographie). Une matière dessinée montre le sujet sans imiter une photo ni un emballage réel : formes simples, aplats, trait visible, aucune texture de faux produit.
> HONNÊTETÉ : si la matière dessinée peut être prise pour le réel, elle porte une mention visible en langage produit (« dessin », « schéma »), une seule fois, près d'elle. Aucune forme, couleur ou mention ne présente comme vrai ce que le brief ne donne pas. Si une photo réelle manque et changerait la page, note-le dans ## Manque ; avec une personne, cela peut devenir une question fermée.

Contradiction à trancher dans le texte : la phrase V1.8 « vaut mieux qu'un aplat ou qu'un dessin » (`diriger.md` l.44) n'est pas dans DG v4, mais elle reste lisible dans le zip. Elle ne doit pas servir à écarter un dessin qui porte l'idée.

### 4.5 Vérification
- **Sans run** : pour E et B, écrire la matière et vérifier qu'elle montre le sujet et qu'elle ne peut pas passer pour un vrai emballage (fait sur papier au §8).
- **À l'écran** : si le dessin se lit comme un dessin, s'il tient à 390 px, et si Junior le juge comme une matière ou comme un décor.

---

## 5. L9. Voix propre et système serré

### 5.1 Aujourd'hui
- `fiches/typo.md` l.6 : comparer deux ou trois voix sur le vrai titre. L.12 : « Un titre fort dit une chose vraie que seul ce sujet peut dire ». L.30 : « une autre entreprise pourrait-elle imprimer la phrase telle quelle ? ».
- `fiches/charpente.md` l.28 : contrat de style, « 4 à 6 couleurs nommées par rôle ». L.29 : prompt voisin.
- SKILL.md l.32 : « Chaque couleur d'accent porte son rôle ». Consigne Studio l.17 : « Charte dans :root (couleurs par rôle…) ».
- Constitution l.25 : « Chaque choix visible a une raison liée au sujet ou à l'usage. »
- V1.8 : `typographie.md` l.43-47, choix de voix par construction puis comparaison ; `identite.md` l.16, « peu de couleurs, chacune avec son rôle ».

### 5.2 Sur Kola
- Page DG : « Système très réduit et constant », mais « Le rendu des titres abîme pourtant ce système » ; titres qui « sont des étiquettes qu'une autre maison pourrait imprimer » (`essai-grille-kola.md` l.45-46). La police des titres est « Noto Serif Display » (`livrable/index.html` l.23), en graisse 700 (l.120, 179, 224).
- Page crème : rôles cohérents, mais look par défaut (`essai-grille-kola.md` l.98).
- V1.8 : « Vous commandez en FCFA » (verdict V1.8 l.14).

### 5.3 Options
| Option | Contenu | Coût | Avec humain | Sans humain |
|---|---|---|---|---|
| A. Garder contrat de style et comparaison de voix | Rôles nommés, sans lien obligatoire à l'idée | Nul | Inchangé | Inchangé |
| B. Système et voix tirés de l'idée | Chaque choix dit quel rôle il joue pour l'idée ; la voix reprend les mots des faits de l'idée | Faible | Junior juge le ton sur texte | Test du voisin sur les phrases, vérifiable |
| C. Fixer une palette et une police « de studio » | Un style DG | Nul | Crée un look DG | Même risque |

### 5.4 Recommandation : B
Texte proposé :
> SYSTÈME : pour la typographie, chaque couleur, la grille et l'échelle, écris le rôle lié à l'idée. Un choix sans rôle se retire. Le nombre de couleurs ou de tailles ne juge rien. La police des titres doit garder ses traits fins à la graisse choisie, vérifié au zoom : pas de « Noto Serif Display » en 700.
> VOIX : le titre et les phrases marquantes reprennent les faits qui portent l'idée, avec leurs nombres exacts. Test : une autre maison pourrait-elle imprimer cette phrase ? La page ne commente pas son design.

### 5.5 Vérification
- **Sans run** : appliquer le test du voisin aux titres Kola (déjà fait par l'essai de la grille), puis aux titres proposés pour E (§8).
- **À l'écran** : si la voix et le système se reconnaissent comme propres à Kola, et si les titres restent intacts au zoom.

---

## 6. L10. Idée déclinée dans toute la page, pas répétée

### 6.1 Aujourd'hui
- Consigne Studio l.17 : « une ligne par section : son rôle, comment l'idée s'y poursuit ».
- `fiches/sequence-sections.md` l.12 : « Fil : un objet du produit revient et change d'état ».
- `fiches/atelier-finition.md` l.36 : chaque partie ordinaire « emprunte à la direction une seule propriété ».
- L4 a rendu « déclinable sur toute la page » éliminatoire, avant l'utilité (P8).

### 6.2 Sur Kola
- Les lignes de sections ont été écrites (`sujet.md` l.41-47), mais autour de « l'idée de vitrine » (l.42).
- Page DG : « Répétition seulement » (`essai-grille-kola.md` l.42). V1.8 : « les trois cafés sont listés deux fois » (verdict V1.8 l.14). Page crème : « Achat direct » répété (verdict l.9).

### 6.3 Options
| Option | Contenu | Coût | Avec humain | Sans humain |
|---|---|---|---|---|
| A. Garder la ligne par section | Existe, mais suit l'idée telle qu'elle est | Nul | Inchangé | Inchangé |
| B. Ligne par section dans la fiche, avec la transformation | Chaque section dit ce que l'idée y devient et en quoi c'est différent | Faible | Junior relit la suite sur texte | Vérifiable : compter les endroits et dire déclinaison ou répétition |
| C. Un fil visuel répété | Un motif repris partout | Faible | Risque de répétition | Même risque |

### 6.4 Recommandation : B
Texte proposé :
> DÉCLINAISON : une ligne par section. Pour chacune : le rôle de la section, ce que l'idée y devient, et ce qui change par rapport à l'endroit précédent (échelle, place, fonction, état). Une section où l'idée revient à l'identique est une répétition : transforme-la ou retire la reprise. Un fait déjà donné ne revient pas une seconde fois sous la même forme.

### 6.5 Vérification
- **Sans run** : écrire la déclinaison de E et de B (§8), et vérifier qu'aucune ligne ne répète la précédente.
- **À l'écran** : si chaque retour de l'idée se voit comme une transformation.

---

## 7. L11. Retravailler l'idée sur le rendu

### 7.1 Aujourd'hui
- `fiches/direction.md` l.44 : « Direction faible, interchangeable ou contradictoire » → rouvrir. L.49 : « Une réouverture par run ».
- `fiches/atelier-finition.md` l.12 : « c'est l'idée qui se reprend, pas le nom ». L.41-44 : registre des demandes (`défaut`, `idée`, `matière`), soldé à la livraison, et question finale `idee_vue`.
- Constitution l.29, règle 7 : au plus trois lots, et une amélioration pousse l'élément qui porte l'idée.

### 7.2 Sur Kola
- La demande de dessin a été gardée pour un tour 2 qui n'a pas eu lieu (`journal.md` l.31).
- La lecture sans texte a été servie deux fois, sans reprise de l'idée (`leviers-plafond.md` l.147).
- Sur Kola, il n'y avait pas d'idée forte à reprendre (`leviers-plafond.md` l.242).

### 7.3 Options
| Option | Contenu | Coût | Avec humain | Sans humain |
|---|---|---|---|---|
| A. Rouvrir la direction | Une réouverture par run | Moyen à fort | Possible | Risque de revenir à l'ordinaire |
| B. Reprendre la direction, pas l'idée, dans les lots existants | Si l'idée ne se voit pas, on corrige matière, geste ou déclinaison ; si l'idée elle-même échoue, repli P9 | Nul : lots existants | Junior peut demander la reprise | La demande est inscrite au registre et soldée |
| C. Un tour de plus dédié à l'idée | Nouveau tour | Moyen | Possible | Ajoute du coût |

### 7.4 Recommandation : B
Texte proposé, pour `atelier-finition#demandes` :
> Si l'œil ne voit pas l'idée retenue, compare la page à la fiche de direction. Si la matière, le geste ou une déclinaison manque, c'est une demande `idée` ou `matière`, traitée dans les lots de finition existants. Si l'idée elle-même ne tient pas à l'écran, applique le repli de P9 sur l'idée suivante. Ne rouvre pas vers l'ordinaire pour cette raison.

### 7.5 Vérification
- **Sans run** : sur les pages Kola, dire si une reprise aurait porté sur la direction ou sur l'idée. La demande de dessin était une demande de matière.
- **À l'écran** : si une reprise de direction rend l'idée visible sans tour de plus.

---

## 8. Cas concret : Kola, idée E

**Idée E.** Le lot de 12 kg torréfié deux fois par semaine, posé côte à côte avec le sachet de 250 g, en dessin simple. Pas de balance. Aucun nombre de sachets par lot. Le brief ne dit pas si les 12 kg sont pesés avant ou après torréfaction (`donnees.md` l.3 : « torréfaction par petits lots de 12 kg, deux fois par semaine »).

### 8.1 Matière
- **Quoi.** Deux dessins au trait ou en aplats simples, côte à côte : une forme simple et grande qui représente le lot, sans contenant précis, car le brief ne dit pas dans quoi le lot est torréfié légendée « Lot de 12 kg », et un sachet légendé « Sachet de 250 g ». Le lot est dessiné plus grand que le sachet, sans graduation, sans plateau, sans rapport chiffré.
- **D'où elle vient.** Des faits F4 et F5 seulement (`bloc-idee-kola.md` l.21 et l.22). Aucune photo n'est fournie (`donnees.md` l.11).
- **Réelle ou dessinée.** Dessinée. On le dit par le style (trait, aplats, pas d'ombre réaliste, pas d'étiquette imitée) et par une mention unique « Dessin » sous la paire, si le style ne suffit pas.
- **Interdits.** Pas de balance (P8 : elle dit une équivalence fausse). Pas de « 48 sachets ». Pas de couleur d'emballage présentée comme celle de Kola : le brief ne donne aucune couleur de sachet. Pas de grains dessinés de façon réaliste.

### 8.2 Geste fort
La paire lot / sachet au premier écran, grande, est le seul geste. Autour, le titre, les prix et la commande restent calmes. Le vide à droite de la page DG est occupé par cette paire, pas par un ornement.

### 8.3 Système
| Choix | Rôle lié à l'idée |
|---|---|
| Titres dans une police qui garde ses traits fins, pas « Noto Serif Display » en 700 | Le titre doit rester lisible ; le défaut de Kola DG venait de cette graisse |
| Une seule couleur de trait pour les deux dessins | Les deux objets appartiennent à la même fabrication |
| Une couleur d'accent réservée à la commande | L'action reste trouvable sans concurrencer la paire |
| Grille à deux colonnes au premier écran : texte, puis paire | La paire occupe la masse principale |
| Échelle : le lot plus grand que le sachet, sans mesure | On voit deux échelles de la même chose, sans rapport chiffré |
| À 390 px : la paire passe sous le titre, côte à côte si les légendes restent lisibles, sinon l'une sous l'autre, jamais en bande étroite | L'idée doit survivre au mobile |

### 8.4 Voix
- Titre possible : « Torréfié par lots de 12 kg, deux fois par semaine. »
- Légendes : « Lot de 12 kg » et « Sachet de 250 g ».
- Ton : factuel, tiré des faits, sans « Le café de l'Ouest » ni « Vous commandez en FCFA ».
- La voix de comptoir du bloc d'idées (S6, `bloc-idee-kola.md` l.212) peut servir de ton pour les cafés, mais elle n'est pas l'idée.

### 8.5 Déclinaison, sans répétition
| Section | Ce que l'idée y devient |
|---|---|
| Premier écran | La paire lot / sachet, en grand |
| Les trois cafés | Chaque café est un sachet de 250 g : la petite forme revient une fois, petite, à côté de « 250 g », sans redessiner le lot |
| Atelier | Le lot revient seul, avec « deux fois par semaine », sans le sachet |
| Commande | On commande des sachets de 250 g : la petite forme sert de repère de quantité, sans total inventé |
| Visite | La visite de l'atelier, le premier samedi du mois à 10 h, à Bafoussam : une ligne avec ces faits seulement, sans redessiner la paire et sans dire ce qu'on y voit, car le brief ne le dit pas |
| Pied | La marque seule |

### 8.6 Faits absents (P8)
- Avant ou après torréfaction : ne rien déduire.
- Aspect réel des sachets et du lot : ne pas l'imiter.
- Jours de torréfaction : non donnés (`bloc-idee-kola.md` l.247).
- Question fermée possible, seulement avec une personne : « Avez-vous une photo du lot ou des sachets ? » Ce n'est pas un fait de l'idée, c'est un moyen.

### 8.7 Idée B, plus court
**Idée B.** Kola vend différemment selon la ville : on dit où l'on est, et la page montre ce qui existe pour soi, sans rien cacher à qui achète pour une autre ville.

- **Matière.** Pas de carte dessinée qui inventerait des routes. Trois blocs typographiques, un par ville, avec ce qui est annoncé : Bafoussam, boutique Tamdja et visite ; Douala, boutique Bonapriso et livraison ; Yaoundé, livraison. Les trois restent visibles, ou accessibles sans être effacés.
- **Geste fort.** Les trois villes et leurs façons d'acheter, au premier écran.
- **Système.** Un même gabarit pour les trois villes, pour qu'on les compare. Une marque discrète sur la ville choisie, sans masquer les deux autres.
- **Voix.** « À Bafoussam, à Douala, à Yaoundé : voici ce qui existe pour vous. » Ne pas écrire « pas de livraison à Bafoussam ».
- **Déclinaison.** Boutiques par ville ; commande qui peut reprendre la ville choisie ; pied qui rappelle la livraison une seule fois.
- **Faits absents.** Bafoussam livrée ou non ; retrait en boutique (`bloc-idee-kola.md` l.246). Questions fermées seulement avec une personne.

---

## 9. Interactions : coût et protections

- **Coût.** La fiche de direction est du texte écrit avant le rendu de I. Elle n'ajoute ni rendu, ni juge, ni tour. Elle remplace la carte A, B, C. Le rendu toute-IA reste compté (P11). Le coût réel de cette écriture n'est pas mesuré.
- **Duel de vérification (P9).** Le duel compare I et A. La fiche donne ce qu'il faut vérifier : la matière prévue est-elle là, le geste se voit-il, l'idée tient-elle sans défaut du plancher. **Découverte** : `duel.py` l.199 définit `juge_ancienne = avis == ["ancienne", "ancienne"]`, et l.216 exige `not juge_ancienne`. Si les deux juges préfèrent l'ordinaire, l'idée est recalée même si elle est visible et sans défaut de plancher (l.221 : « l'ordinaire préféré dans les deux ordres »). Le duel rechoisit donc encore.
- **Registre des demandes (P10).** Une demande de matière, comme le dessin demandé sur Kola, se range en `matière` et se solde dans les lots existants. La fiche dit quelle matière était prévue, donc une demande peut être jugée par rapport à elle.
- **Question finale à l'œil (L15).** L'œil dit l'idée qu'il voit, sans lire `idee.md`. La fiche ne doit pas lui être montrée. Elle sert seulement ensuite, pour savoir si l'écart vient de l'idée ou de la direction.
- **Avec ou sans humain.** Avec humain : Junior peut relire la fiche avant le rendu, sans obligation. Sans humain : la fiche est écrite par l'agent et reste non vérifiée, comme l'idée.

---

## 10. Questions pour Junior

1. **La direction de l'idée retenue s'écrit-elle dans `idee.md`, avant le premier rendu, sans rendu de plus ?** Recommandation : oui. C'est la fiche en sept lignes du §2.4. Elle remplace la carte A, B, C encore présente dans la consigne.
2. **Une matière dessinée doit-elle porter une mention visible « dessin », ou un style schématique suffit-il ?** Recommandation : le style schématique d'abord ; la mention seulement si le dessin peut encore passer pour le réel, une seule fois, près de lui.
3. **Faut-il retirer du duel d'idée la condition « l'ordinaire préféré dans les deux ordres » ?** Recommandation : oui. Sinon le duel continue de choisir, contre P9.

---

## 11. Ce qui reste incertain

- Aucune direction tirée d'une idée n'a été rendue. Tout ce document est sur papier.
- Kola est fictif et mince : la direction de E peut rester « prometteuse, pas encore propre à Kola », comme l'idée elle-même.
- Les sources fraîches sont des avis de praticiens, sans mesure.
- Le coût de l'écriture de la fiche n'est pas mesuré.
- Le chemin autonome garde l'ancien choix A, B, C dans la phase 2 : tant que ce n'est pas nettoyé, la direction écrite peut être contournée.

## Décision de Junior (01/01/2027 12:37)
Q1 validée : fiche de direction en sept lignes dans idee.md, avant le premier rendu (P12).
Q2 : choix délégué à Review. Le style d'abord, la mention « dessin » seulement si le dessin peut passer pour le réel au zoom (P13).
