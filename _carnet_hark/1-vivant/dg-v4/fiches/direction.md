# direction — étape 3 (décider)
Fiche v2 validée (D42, D44, D45, D46), sur le modèle de brief.md. Chaque section se lit seule. Une phrase absente de V1.8 porte sa décision (Dxx). Source : Design_Governance_V1_LOCAL_R2026-11-25k (V1.8).

## modale
**Signal.** Décision visuelle ouverte (`DIRECTION`, ou `STANDARD` à 3 directions écrites), avant le premier rendu (D36, D44).
**Geste.** Avant tout rendu, nomme la modale en une ligne : ce que n'importe quelle IA produirait ici (structure, palette, typo, assets), habitude relevée du cœur comprise (étape 2) (D44). En `DIRECTION`, elle est l'une des 4 esquisses ; en `STANDARD`, elle est nommée à côté des 3 directions et n'en fait pas partie (D36, D44). Après le rendu, `python3 refs.py PAGE --ref URL` mesure ses marqueurs (D35, D44).
Ta première idée astucieuse est la modale au second degré : écris-la telle qu'elle vient, avant les pistes ; si elle devient une direction, elle ne gagne qu'en battant les autres ; elle n'ajoute pas d'esquisse (D44).
Atteindre avant de déclarer : un plafond (un niveau sous celui d'un produit fini de son genre) ne se déclare qu'après un essai, pour chaque couche qui porte l'idée (typographie, surface, image principale, objet de preuve, données), écrit dans la trace (ton journal de run) : atteinte, échec ou interdite (D44). Ce qui est codable se code ; un sujet figuratif ne se dessine pas de mémoire : il vient d'un asset fourni, d'une source ouverte, d'une génération d'atmosphère marquée, sinon on compose sans et la note le dit (D44, D72).
Une génération d'image, ou un outil branché sur le compte de la personne (connecteur, MCP, clé), attend son accord, même pour une démonstration : il se demande à la prise de brief ; sans accord, la route n'est pas prise et la réponse dit ce qu'elle aurait apporté.
**Condition.** Pas pour une retouche (LITE) (D44). Une demande simple garde un rendu simple : le niveau porte sur la justesse et la finition, pas sur la quantité.
Renvoi (D44) : coût d'une génération (3 à 4 par image retenue, image marquée) → coeur/fiches/media-image.md.
Source : design/direction/diriger.md · CREATIVE-BOOT (l. 16, 29, 37, 42) ; DIVERGENCE (l. 216).

## diverger
**Signal.** Premier écran, identité ou page d'une surface dont la décision visuelle est ouverte ; pas pour un correctif local (D36, D44).
**Geste.** `DIRECTION` : 4 esquisses rendues, la modale comprise (D36). `STANDARD` : 3 directions écrites hors modale (palette, typo, objet central, charpente, ce qu'elle refuse) ; en app, la direction rendue suit la convention du genre et les 2 autres peuvent changer de charpente ; l'une d'elles ne devient principale que si la personne la choisit au checkpoint (D7, D11, D36, D44). Pour chaque direction autre que la modale (D44) :
1. Pas de costume : l'objet imprimé du monde du sujet (ticket, étiquette, horaire, carte) nourrit un détail, il ne déguise pas le rendu en document (D44).
2. Une source par piste : cherche ses références à partir de son idée, pas de la catégorie (`python3 scripts/parcours.py references` avec les mots de l'idée), dont une hors du domaine (pour un boulanger : un four, un ticket de pesée, pas une autre boulangerie) (D44).
3. Test du lien : le procédé dit une idée du sujet, il ne décore pas (D44).
Les directions gardées diffèrent de la modale et entre elles sur au moins deux des sept dimensions du registre (composition, matière, représentation, époque et culture, densité, interaction, voix), pas seulement par l'idée (D46). Un lieu nommé dans le brief se calibre par ses références locales, pas par un registre « luxe » importé (D44).
**Condition.** Un changement de couleur seul ne teste pas la structure. Une direction sans différence de structure nommable n'est pas une nouvelle direction : remplace-la ; à défaut, livre-en 2 et dis pourquoi (D44). Ni pourcentage ni rang pour une idée (D37). La suite de la page se construit dans la direction gardée (sequence-sections.md) et se vérifie sur la vignette de la page entière de `parcours.py verifier` (D44).
Source : design/direction/diriger.md · DIVERGENCE (l. 216-222, 228, 232) ; design/savoir/qualite-creative.md (l. 181) ; design/formes/choisir.md (l. 80).

## armes-egales
**Signal.** Avant de choisir : planche `DIRECTION` (Studio) (D36, D44, D72).
**Geste.** Chaque esquisse, la modale comprise, reçoit ce que reçoit la plus aboutie : sa source, l'élément qui porte son idée poussé au niveau d'expression visé (sobre, affirmé ou expressif, déduit du sujet, du public et de la destination), sa voix typographique, sa matière (grain, papier, lumière) si elle en a une (D44). Une esquisse qui perd faute d'avoir été poussée n'a pas été éprouvée : pousse-la, ou dis pourquoi elle ne peut pas l'être ; `planche.py` signale une page nettement plus plate que les autres. Défends la modale en une ligne, ce qu'elle ferait de mieux pour ce sujet, et esquisse-la sous cet angle : une modale bâclée est une victoire facile. Une esquisse ne l'emporte que si elle bat à la vue la modale ainsi défendue ; sinon garde la modale et dis pourquoi.
Planche : `python3 scripts/planche.py planche.png modale.html a.html b.html c.html --bureau-seul` ; sans `--bureau-seul` pour une app ; un site garde l'option, la gardée est vérifiée ensuite à 390 (D33, D44). Marqueur typographique (une voix de l'habitude relevée, ou relevée par `refs.py`) : la variante d'atelier de l'esquisse qui le porte essaie une autre voix qui a du caractère, pas une voix neutre facile à battre ; la modale garde la sienne (D3, D35, D44).
**Condition.** Chaque esquisse tient le niveau d'un produit fini au premier écran bureau ; la gardée le tient à toutes ses largeurs (D44). Corrige sur capture les défauts de mise en page avant de juger. Nomme ce que la retenue perd. Le choix est celui de l'agent, sauf si un marqueur est absent des références (la version alignée s'impose, D35) ou sans réponse (les références l'emportent, D11) (D44) ; en choisir une autre au checkpoint est une retouche (D7).
Source : design/direction/diriger.md · DIVERGENCE (l. 224, 246) ; design/produit/premier-rendu.md (l. 14) ; design/produit/finition.md (l. 53).

## vue-non-vue
**Signal.** Direction gardée écrite (palette, typo, objet central, charpente, ce qu'elle refuse), puis première capture (D33, D36, D44).
**Geste.** Écris ces lignes avant de construire, comme pour un autre designer, avec des mots qui se vérifient sur la capture (« calendrier visible au premier écran », pas « chaleureux ») ; l'objet central se lit toujours au premier écran (D36, D44). Une ligne vague se rend vérifiable avant de juger, en gardant son sens (D44). Après la capture, marque chaque ligne vue ou non vue ; vue = vue à chaque largeur de la porte (D33, D44). Une ligne non vue se corrige, recapturée ; elle se retire seulement si elle ne porte pas la direction, jamais l'objet central (D44). Ne la réécris jamais pour coller au résultat (D44). Au checkpoint, une ligne restée non vue va sous « NON VÉRIFIÉS » (D33).
**Condition.** La déclaration est une intention, non un verdict : la capture dit si la direction tient (D44). Un nom ou une vision qu'un concurrent pourrait signer se reprend. « Premium », « beau » ou « créatif » ne constituent pas une preuve de clôture.
Source : design/direction/diriger.md · DIVERGENCE (l. 254, 258) ; DIRECTION-ATELIER (l. 195).

## reouvrir
**Signal.** Rendu observé sur capture, avant tout polish (D44).
**Geste.** Choisis la suite qui correspond au diagnostic :
| Diagnostic | Suite appropriée |
|---|---|
| Défaut local et direction intacte | Corriger l'artefact puis réobserver. |
| Défaut de finition | Un geste de coeur/fiches/atelier-finition.md, puis réobserver (D44). |
| Direction faible, interchangeable ou contradictoire | Rouvrir : `DIRECTION`, rendre l'esquisse de la planche qui corrige ce défaut ou une nouvelle direction écrite ; `STANDARD`, rendre une des 2 autres directions écrites ; prends celle qui corrige le défaut observé, une nouvelle seulement si aucune ne le corrige (D36, D44). |
| Risque ou périmètre changé | Reclasser et revoir l'hypothèse porteuse (cœur, étape 1) (D44). |
| Preuve insuffisante | Déclarer la limite et produire la prochaine preuve proportionnée. |
| Décision établie | Livrer au checkpoint sans prolonger le polish (D11, D44). |
Signaux de réouverture (D44) : promesse non perceptible au premier écran ; attention dispersée ; titre ou page qui marcherait pour un autre produit ; objet de preuve (ce qui rend la promesse visible) absent, décoratif ou trompeur ; un état critique ou le mobile casse ce que le premier écran doit montrer ; une source ou un claim devient non vérifiable.
**Condition.** La modification change ce qu'on voit à l'écran, une tâche, une preuve ou la robustesse ; une variante décorative ou une reformulation n'est pas une correction (D44). Une réouverture par run, hors des 3 tours de la porte (bloquants) ; ensuite la limite est dite au checkpoint (D5, D10, D44).
Source : design/direction/boucle.md · BOUCLE, Boucle d'édition, Signaux de réouverture.

## choix-idee
**Signal.** Avant de coder plusieurs esquisses en DIRECTION (P8, P9, amende D82).
**Geste.** Choisis l'idée sur texte dans `idee.md` (une idée retenue, deux autres pistes, et les idées conditionnelles si un fait manque au brief). Avec humain : pose au plus 1-2 questions fermées pour les idées conditionnelles, puis fais choisir. En autonome : les juges choisissent parmi les idées inconditionnelles ; le bulletin porte « choisie sans humain, non vérifiée », les 2 autres pistes, les conditionnelles + questions, et « plafond limité par le brief » si aucune idée ne part d'un fait propre à la maison.
Ne rends ensuite que l'idée choisie (I) et l'ordinaire (A) à armes égales. Le duel (`duel.py poser --question idee`) ne choisit plus l'idée : il vérifie qu'I est visible et sans défaut de plancher ; sinon repli sur l'idée suivante de `idee.md` (A seulement si le repli échoue aussi).

## fiche-direction
**Signal.** Idée retenue écrite dans `idee.md`, avant le premier rendu (P12, P13).
**Geste.** Écris dans `idee.md`, section `## Direction`, sept lignes remplies, sans rendu ni tour de plus : MATIÈRE (ce que l'on voit hors du texte, d'où cela vient, réel ou dessiné, au service de l'idée) ; HONNÊTETÉ (le style d'abord : trait simple, aplats, aucune imitation d'un emballage ou d'un objet réel ; la mention visible « dessin » seulement si, au contrôle au zoom, le dessin peut encore passer pour le réel ; sans photo, dessin en code, typographie ou forme) ; GESTE FORT (l'élément qui porte l'idée, et ce qui est retiré ou calmé autour) ; SYSTÈME (typographie, couleur, grille, échelle : chaque choix avec son rôle lié à l'idée) ; VOIX (ton, titre et phrases tirés des faits de l'idée) ; DÉCLINAISON (une ligne par section : ce que l'idée y devient, et ce qui change par rapport à la section précédente) ; MOBILE (ce que deviennent le geste et la matière à 390 px). Vérifie avec `python3 outils/direction.py .` avant de rendre I et l'ordinaire A.
**Condition.** La fiche remplace la carte A, B, C. Elle sert de référence au duel d'idée, au registre `demandes.md` et à la question finale à l'œil, sans être montrée à l'œil. Une direction faible se reprend dans les lots existants ; si l'idée elle-même ne tient pas, applique le repli de `choix-idee`.
