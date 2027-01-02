# Lot 3 — idée et divergence : liste ordonnée des décisions

Proposition seulement. Base : `travail-v18` à `59cecff` (lot 2 clos, D154 publiée). Aucun fichier du dépôt modifié, rien de commité. Les chemins du paquet partent de `_travail_v18/base-v18/`.
Critère appliqué partout : corriger ou garder une règle utile, déplacer une règle redondante vers un fichier à la demande, ne rien supprimer.
Les numéros D155 et suivants sont proposés ; ils ne sont pas encore au journal.

## Périmètre relevé

- `REPRISE-V18.md:39-41` : lot 3 = idée et divergence, avec deux points inscrits : le défaut de Kola (`qualite-creative.md:108`) et la phrase facultative sur la transposition dans CFT-01 (195/196 o).
- `inventaire.md:137` : lot 3 = `diriger.md` (DIVERGENCE), `qualite-creative.md` (CFT-00/01/02), `choisir.md`, `styles.md`, commandes `tirage`, `chantier`, `leviers`.
- `inventaire.md:241` et `greffes-v4.md:52` : conflit « cinq directions rendues avec rangs » contre choix sur texte (D130). Déjà tranché au lot 1 : `SKILL.md:72` et `diriger.md:209`, :224 disent « choisir sur texte », sans rangs (D136). Rien à rouvrir.
- `greffes-v4.md:20`, :24-26, :35-36 : `direction.py`, `oeil.py` + `idee_vue`, `duel.py`, `sujet.py`, D129, D130 + D135 classés au lot 3.
- D139 (profils STYLE à la demande) et D141 (un seul tirage par page, leviers gardés) ont déjà tranché `styles.md`, `tirage`, `chantier` et `leviers`.
- D142 : la transposition s’ajoute à la juxtaposition ; le défaut de Kola n’est pas traité.
- D144 (`/workspace/dg-propositions/D144.md:221`) : « Lot 3 : idée et divergence, pépites de `pipeline.md` ». Ces pépites (`pipeline.md:55`, :61, :91 avant D144) sont déjà dans `agent/regles-conservees.md:72` et :102. Rien à refaire.
- `savoirs-depot.md:44-46` (build.py) range `connexions.md`, `contexte.md` et `fondements.md` au lot 3 ; `inventaire.md:139` les range au lot 5. À confirmer ; non inclus ici.
- Preuves Kola : v4, les trois idées sont des dispositions du premier écran (`kola/B/esquisses/carte.md:4`, :9, :14 ; `protections-plafond.md:36`). V1.8 a ouvert `DIRECTION/DIVERGENCE` (`tri/kola-cmds.txt:14`, :23, :26) et `SAVOIR/CRAFT/CFT-01` (:17), a écrit « le lot de 12 kg devient un calendrier de torréfaction » (`tri/kola-assistant.txt:138`), puis a gardé C « Maison FCFA », choisie sur la planche (:228). Sa trace dit « idée : rang 3 » et « choisi par : auteur du rendu, sur la planche » (`kola-v18/trace.md:3`).

Mesures à `59cecff` (sortie standard de `read_route.py`) : SKILL.md 32 702 / 33 000 ; tronc DIRECTION 37 794 / 39 000 ; ESQUISSES 20 793 / 27 000 ; CONSTRUCTION 27 342 / 29 000 ; STANDARD 7 796 / 7 800 ; ITER 6 200 / 6 300 ; LITE 8 835 / 8 900 ; SYSTÈME 8 555 / 8 600. CFT-01 servi : 7 572 o ; `DIRECTION/DIVERGENCE` servi : 13 634 o. Ni l’un ni l’autre n’est dans le tronc DIRECTION, ESQUISSES ou CONSTRUCTION.

## Décisions, dans l’ordre

1. **D155 — Le dispositif n’est pas seulement une disposition du premier écran.** Ajouter dans `qualite-creative.md:108`, après la définition du dispositif : « Le dispositif n’est pas seulement une disposition du premier écran : il se voit sans explication et tient au-delà. » Dans la même décision, aligner `diriger.md:215` « cinq directions de premier écran » sur « cinq directions d’une ligne », comme `SKILL.md:72`. Pourquoi : faute réelle, les trois idées de Kola v4 sont des dispositions (`carte.md:4`, :9, :14), et le détail lu par Kola V1.8 présente les directions comme des directions « de premier écran ». Le test du plafond demande qu’une idée « tienne au-delà du premier écran » (`chantier-plafond.md:10`) ; aucun texte du paquet ne le dit. Taille : +119 o sur CFT-01 et −4 o sur `DIRECTION/DIVERGENCE`, 0 o sur SKILL.md et les lectures plafonnées. Aucune obligation de trace.
2. **D156 — Phrase facultative sur la transposition.** Ajouter à la demande dans CFT-01, près de « Idée par rapprochement » (`qualite-creative.md:100`), la phrase de D142 : « Une idée peut aussi transposer… ». Pourquoi : D142 a tranché le sens, mais l’essai P8 (n = 1, idées non rendues) n’a montré aucune transposition devant « lot et sachet » ; CFT-00 dit déjà « Une relation extraite d’un autre domaine devient un choix propre au produit » (`qualite-creative.md:31`), et `diriger.md:220` demande une recherche hors du domaine. Recommandation provisoire : décision de journal, sans la phrase, sauf si Junior la veut. Taille : 0 o, ou +196 o sur CFT-01 ; 0 o sur les lectures plafonnées.
3. **D157 — `direction.py`.** Ne pas le copier : il vérifie seulement que les sept lignes de la fiche sont remplies dans `idee.md` (2 368 o), jamais en run, et V1.8 n’a pas de fichier `idee.md` imposé. La fiche en sept lignes est déjà demandée (`SKILL.md:74`, `diriger.md:242-254`). Pourquoi : contrôle de forme sans faute vue. Taille : 0 o ; 2 368 o s’il était copié.
4. **D158 — `sujet.py` pour l’inventaire de matière.** Ne pas le copier : il lit `sujet.md` et `matiere/` du harnais v4, et « vérifie la forme, pas la fouille ». L’inventaire du sujet est déjà demandé par CFT-01 (`qualite-creative.md:104`) et `diriger.md:215`. Le seuil photo de 120 px a été écarté par D153. Taille : 0 o ; 15 140 o s’il était copié.
5. **D159 — `oeil.py` et `idee_vue` (D132).** Ne pas le copier : `parcours.py critique` prépare déjà un regard séparé sur images seules, dont l’étape 1 demande « quelle idée se lit en une seconde » (`parcours.py:1927`). `idee_vue` compare ensuite à `idee.md`. Coût : un agent de plus. Garder comme candidat hors paquet. Taille : 0 o ; 17 219 o s’il était copié.
6. **D160 — `duel.py`.** Ne pas le copier : il suppose des juges séparés et deux ordres, et D130/D135 l’ont réduit à vérifier que l’idée tient à l’écran. V1.8 fait cette vérification à l’écran (`diriger.md:226`). Taille : 0 o ; 18 685 o s’il était copié.
7. **D161 — CFT-00, CFT-02, `choisir.md` (TENSION, SIGNATURE, SELECT, DERIVE).** Garder. CFT-02 et TENSION ont été gardés par D139, qui a écarté leur fusion ; TENSION décrit la structure, et Kola a nommé ses axes (`tri/kola-assistant.txt:254`). Aucun défaut de run relevé contre ces textes. Décision de journal, sauf si la contre-revue trouve une redite. Taille : 0 o.
8. **D162 — `tirage`, `chantier`, `leviers`.** Garder D141 : un seul tirage par page, leviers conservés sans `--poles`, style imposé prioritaire. Rien de reporté au lot 3. Décision de journal seulement si la contre-revue le demande ; sinon, simple constat dans le plan. Taille : 0 o.

Hors liste, à confirmer : `connexions.md`, `contexte.md`, `fondements.md` (lot 3 selon `tri/build.py:44-46`, lot 5 selon `inventaire.md:139`).

## Choix ouverts pour Junior

- D155 : ajouter aussi l’alignement de `diriger.md:215`, ou s’en tenir à `qualite-creative.md:108` comme inscrit.
- D155 : formulation courte inscrite (+71 o, « n’est pas seulement une disposition du premier écran ») ou formulation avec les deux tests du plafond (+119 o).
- D156 : écrire la phrase (+196 o sur CFT-01) ou décision de journal.
- Savoirs `connexions.md`, `contexte.md`, `fondements.md` : lot 3 ou lot 5.
