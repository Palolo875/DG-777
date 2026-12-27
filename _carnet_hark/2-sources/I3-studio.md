# I3 — du « propre » au « niveau studio » (v2, 20/12/2026 23h50)
Base : brouillon transmis par Junior (23h38), corrigé par Hark selon D37-D39. Hypothèse à éprouver au banc, pas une règle acquise.

**Constat.** Test de fumée (banc/palier1/dg-hark/RESULTATS.md) : Z > X >> Y, 1 juge. Z est juste, lisible, sans tic d'IA, mais « sage, peu de signature » ; « Loyer atteint » de la même encre ; « 19 000 FCFA restants » frôle le bouton +. X est plus singulier mais porte la vague 2026.

**Thèse.** La première seconde tient l'ordre attendu du genre ; l'écart se pousse à fond sur une ou deux dimensions tirées du sujet (objet, donnée, voix, détail) ; la retenue porte sur le reste. (fondements.md « Classique et expressif » ; standard.md « Pousser le geste » ; D1, D36.)

## 1. Pépites V1.8 retenues (lots 1 à 3)
| Moment | Règle courte (source) | Défaut visé |
|---|---|---|
| Diverger | Inventaire du sujet + test du concurrent, sans rang ni % (CFT-01, D37) ; jamais en costume de l'objet ; une source par piste ; modale au second degré défendue en une ligne et esquissée à armes égales (DIVERGENCE, D38) | idée évidente ou gadget (Run 25, X) |
| Décider | Classique et expressif + pousser le geste : 1-2 dimensions poussées, le reste calme ; Substance : la retenue n'est pas le vide (D37) | Z « sage » |
| Construire, données | Variable visuelle (polarité, grandeur, ordre, CFT-05) + EXD-01 (un seul jeu de données, tout encodage calculé depuis la valeur) | « Loyer atteint » plat (Z) ; montants non refaisables (X) |
| Construire, typo | Voix comparée sur le vrai titre (TYPE-VOIX) ; tabulaires en colonne seulement ; > 40 px, interligne et approche serrés | typo réflexe, prix desserré |
| Construire, détails | Un élément de caractère tiré du sujet ; retirer habillage de gabarit (mesuré par porte.py 5.2) et marques de démonstration | effet gabarit ou démo |
| Regarder | Revue 4 questions (CFT-00) ; après capture, chaque ligne déclarée vue ou non vue, non vue = corrigée ou retirée (D38) | cohérent mais monotone |
| Critiquer | Vocabulaire observable : « propre », « premium », « moderne » ne concluent rien sans la relation visible qui les fonde (styles.md, D39) | verdict mou de l'œil séparé |

## 2. Manques
**A. Image-first, DIRECTION seulement, avec l'accord de la personne.** 1-2 esquisses générées depuis la direction déclarée (objet de preuve, cadrage avec zone calme, lumière, à éviter = la modale ; « Diriger une génération », D39), 3-4 variantes choisies sur planche, comparées à la modale, puis reconstruites en code et passées à porte.py et refs.py. Coût annoncé avant l'accord (3-4 générations par image retenue, D38). Si la direction ne repose que sur des images générées, le checkpoint le dit en une phrase. Toute image générée est marquée comme telle, sans baisser le niveau visuel (VER-AUDIENCE, D38) ; sa provenance va dans la trace. Risque : fixation visuelle, dépassement de D5 ; jamais par défaut en STANDARD.
(Le volet STANDARD, des captures d'app au lieu de landings, est déjà au cœur : D37, étape 2.)

**B. Vue réduite en app : brancher plutôt qu'inventer.** V1.8 a déjà `parcours.py critique` (sans texte, puis réduite, puis haute définition), jamais lancé en 18 runs. Sa réduite fait 360 px de large : 25 % à 1440, mais 92 % à 390, donc aucune vue réduite en app, et aucune version en gris. Proposé : l'œil séparé passe par `critique`, avec à 390 une réduite à 25 % (~98 × 211 px) et sa version en gris, regardées avant la haute définition, avec deux questions fermées : où tombe la masse n° 1 ? qu'est-ce qui s'écrase ou se confond ? Coût : redimensionnement local, une petite image de plus pour l'œil.
**Fait (20/12 23h55)** : `coeur/outils/oeil.py` branche `parcours.py critique` sans le modifier ; en app, il retire les vues bureau et ajoute `2-vignette-390.png` (premier écran à 25 %, couleur et gris côte à côte, 98 × 211 px chacune). Sur Z, la vignette se lit : masse n° 1 = le montant principal ; barre « Loyer » de la même encre que les autres. Prérequis sandbox : scipy (regard.py).
Collisions texte-contrôle, porte.py 5.3 : texte masqué en fin de page sous un élément fixe = bloquant ; texte collé (< 2 px) à un contrôle, ou caché au premier écran sous un bouton flottant isolé = alerte. 0 faux positif sur les 10 autres fixtures. **Correction** : sur Z, « 19 000 FCFA restants » n'est pas une collision. Le + est dans la barre de navigation fixe pleine largeur : la ligne est coupée par le pli, ce qui relève de l'œil (vignette), pas de la porte.

## 3. Intégration
- Cœur : au plus une phrase (la thèse), à la place d'une ligne existante ; le cœur reste vers 6,5-7 Ko (6,67 Ko au 20/12).
- Le reste : une micro-fiche à la demande (coeur/fiches/i3-studio.md, ~2-3 Ko), lue d'office en DIRECTION ; en STANDARD, ouverte sur signal de l'œil séparé (D34) ou de la personne, jamais parce que l'agent juge seul son rendu « plat » (nuance de Junior, 20/12 23h49).

## 4. Tests de réfutation (banc D6, D28)
- T1 : sur 2 briefs (une app, une landing), cœur + I3 bat cœur seul en aveugle, au moins 2 juges dont Junior, sans hausse des marqueurs refs.py ni dépassement de D5 (trace .jsonl contre .jsonl).
- T2 : en DIRECTION, image-first reconstruit en code bat code-first à coût ≤ 3× et passe porte.py ; sinon, option manuelle seulement.
- T3 : avec la réduite 25 % + gris à 390, l'œil séparé relève plus de défauts de masse confirmés par Junior qu'avec la seule haute définition, sans bruit. Vérifier que le modèle lit la vignette sans halluciner ; sinon, planche couleur et gris à ~130 px (nuance de Junior).

## 5. Suite
1. ~~Outils : brancher `critique` (390 à 25 % + gris) ; collision texte-bouton dans porte.py.~~ Fait le 20/12 (oeil.py, porte.py 5.3).
2. Trou D10 (états critiques, contenus d'exemple) ; extraction des micro-fiches.
3. Revue de CONVERGENCE avant 2027-01, puis banc palier 1 (sans DG / V1.8 / DG amélioré, + I3 si le quota le permet), références d'app en fixture du banc, jamais dans le paquet (décision du 19/12 : pas de bibliothèque de références).
