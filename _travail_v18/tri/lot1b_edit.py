from pathlib import Path
R=Path('/workspace/dg-v18-base')
def rep(path, old, new, n=1):
    p=R/path; s=p.read_text(encoding='utf-8'); c=s.count(old)
    assert c==n,(path,old[:70],c); p.write_text(s.replace(old,new),encoding='utf-8')
D='design/direction/diriger.md'
rep(D, "**Diverger sur image.** [REQUIS", "**Diverger, puis choisir sur texte.** [REQUIS")
rep(D, "dont la décision visuelle est ouverte ; pas pour un correctif local] Avant le premier build :\n\n1. **Échantillonner.**", "dont la décision visuelle est ouverte ; pas pour un correctif local] Avant tout rendu :\n\n1. **Échantillonner.**")
rep(D, "Écris ensuite cinq directions de premier écran, chacune avec le fait de l’inventaire qui la porte.",
       "Écris ensuite cinq directions de premier écran, une ligne chacune, dont la modale, chacune avec le fait de l’inventaire qui la porte. La liste vit dans la trace légère, ligne « modal, trame et parti ».")
rep(D, "elle ne gagne qu’en battant les autres ; un agent ne voit pas sa propre modale, d’où les sources par piste et les esquisses à armes égales ;",
       "elle sert d’ordinaire bien fait, rendu à côté de l’idée retenue ; un agent ne voit pas sa propre modale, d’où les sources par piste et les deux écrans à armes égales ;")
rep(D, "Garde trois directions autres que la modale, dont une issue de `python3 scripts/parcours.py tirage`, chacune portée par un fait propre au sujet et tirée",
       "Les autres directions sont chacune portée par un fait propre au sujet et tirée")
rep(D, "une donnée qui lui est propre.\n", "une donnée qui lui est propre. Le tirage (`python3 scripts/parcours.py tirage`) est facultatif : une source possible de directions, pas une étape imposée.\n")
rep(D, "les trois gardées diffèrent de la modale et entre elles", "les directions diffèrent de la modale et entre elles")

# step 2 replace whole paragraph
s=(R/D).read_text(encoding='utf-8')
lines=s.split('\n')
i=[k for k,l in enumerate(lines) if l.startswith('2. **Esquisser là où le produit vit')]
assert len(i)==1
lines[i[0]] = """2. **Choisir sur texte, puis rendre deux premiers écrans à armes égales.** L’idée se choisit sur la liste écrite, avant tout rendu (D130). Avec une personne : elle choisit ; pour une idée qui demande un fait absent du brief, pose au plus une ou deux questions fermées (D129). Sans personne : choisis parmi les idées sans condition et écris « choisie sans humain, non vérifiée » avec les deux idées suivantes ; si aucune idée ne part d’un fait propre à la maison, ajoute « plafond limité par le brief ». Les idées conditionnelles non retenues et leurs questions vont dans la réponse.
   Puis lis l’étape ESQUISSES (`read_route.py --etape ESQUISSES --fichier esquisses.txt`) et rends seulement deux premiers écrans, à armes égales : l’idée retenue (I) et l’ordinaire bien fait (A, la modale défendue en une ligne : ce qu’elle ferait de mieux pour ce sujet). Chacun reçoit ce que reçoit l’autre : sa source, l’élément qui porte son idée poussé au niveau d’expression déclaré (ligne `NIVEAU`), sa voix typographique, sa matière si elle en a une ; `planche.py` signale une page nettement plus plate que l’autre. Premier écran complet, même contenu, à 1440 px, et aussi à 390 px pour un produit d’abord mobile ; corrige sur capture les défauts de mise en page avant de juger. Planche : `python3 scripts/planche.py planche.png ordinaire.html idee.html --bureau-seul` (sans `--bureau-seul` pour un produit d’abord mobile).
   À l’écran, on ne rechoisit pas au goût : vérifie seulement que l’idée tient, c’est-à-dire qu’elle est visible et sans défaut du plancher (D130, D135). Si elle échoue, repli sur l’idée suivante de la liste, rendue à la place de I ; l’ordinaire seulement si ce repli échoue aussi. Une idée visible et sans défaut du plancher n’est pas écartée parce que l’ordinaire plaît davantage. Les deux écrans sont joints à la réponse. Pour un produit d’abord au bureau, la recomposition à 390 px se construit ensuite sur la direction gardée ; si son idée ne tient pas en mobile, repli comme ci-dessus."""
(R/D).write_text('\n'.join(lines),encoding='utf-8')

rep(D, "écris trois directions (la modale et deux autres), esquisse la plus forte des deux et compare-la à la modale sur la planche ;",
       "écris trois directions (la modale et deux autres), choisis sur texte, puis rends l’idée retenue et la modale comme ci-dessus ;")
rep(D, "Pour une identité de marque, les esquisses sont des signes en noir et la planche d’épreuve d’identité (`SAVOIR/IDENTITY`) s’ajoute à celle des écrans.",
       "Pour une identité de marque, les deux rendus sont des signes en noir et la planche d’épreuve d’identité (`SAVOIR/IDENTITY`) s’ajoute à celle des écrans.")
rep(D, "nomme les directions et le fait qui porte chacune, la source de chaque esquisse, la défense de la modale, les marqueurs relevés, la planche, le choix, qui l’a fait (auteur du rendu, personne ou absent) et sa raison, la branche gardée ;",
       "nomme les cinq directions écrites et le fait qui porte chacune, les idées conditionnelles, le choix sur texte, qui l’a fait (la personne, ou « choisie sans humain, non vérifiée » avec les deux idées suivantes) et sa raison, la source de chaque écran rendu, la défense de la modale, la vérification à l’écran et le repli éventuel, les marqueurs relevés, la branche gardée ;")
rep(D, "Avant de construire la suite (après la planche ; sans divergence, avant le premier build)", "Avant de construire la suite (après le choix de l’idée ; sans divergence, avant le premier build)")

rep('design/savoir/identite.md', "Une esquisse ne l’emporte qu’en battant la modale à la vue, et à 32 px comme en grand.",
    "L’idée se choisit sur texte ; à l’écran, on vérifie seulement qu’elle tient, visible et sans défaut du plancher, à 32 px comme en grand (`DIRECTION/DIVERGENCE`).")
rep('design/savoir/identite.md', "Les esquisses de la planche sont des signes en noir, au même niveau, à côté de la modale :",
    "Les deux rendus sont des signes en noir, au même niveau, l’idée retenue et l’ordinaire (la modale) :")
rep('gouvernance/pipeline.md', "les positions se comparent sur image : directions verbalisées, esquisses sur une planche, là où le produit vit, la modale en référence,",
    "les positions se comparent d’abord sur texte : cinq directions écrites, choix de l’idée sur texte, puis deux premiers écrans à armes égales, l’idée retenue et l’ordinaire (la modale), là où le produit vit,")
rep('gouvernance/pipeline.md', "ce niveau est le rendu sur planche.", "ce niveau est le texte des directions, puis les deux premiers écrans.")
rep('design/savoir/connexions.md', "un premier écran se retient sur la planche, face à la modale ;", "un premier écran suit l’idée choisie sur texte, vérifiée à l’écran face à l’ordinaire (la modale) ;")
rep('guides/glossaire.md', "| **Divergence sur image (planche)** | Pour un premier écran dont la décision visuelle est ouverte : plusieurs directions, tirées chacune d’une piste différente du sujet (sa forme, son nom, son lieu, son rituel, son opposé…), esquissées là où le produit vit, puis comparées côte à côte sur une planche, la modale en référence, avant d’en retenir une ;",
    "| **Divergence combinée** | Pour un premier écran dont la décision visuelle est ouverte : cinq directions écrites, une ligne chacune, dont la modale, tirées chacune d’un fait propre au sujet (sa forme, son nom, son lieu, son rituel, son opposé…) ; l’idée se choisit sur texte, puis deux premiers écrans à armes égales, l’idée retenue et l’ordinaire bien fait (la modale), là où le produit vit ; à l’écran, on vérifie que l’idée tient, sinon repli sur l’idée suivante, puis sur l’ordinaire ;")
rep('guides/glossaire.md', "Nommée, elle ne gagne qu’en battant les autres directions", "Nommée, elle sert d’ordinaire bien fait, rendu à côté de l’idée retenue")
rep('guides/glossaire.md', "l’une des trois esquisses en part et passe le même test du lien que les autres", "c’est une source facultative de directions, pas une étape imposée ; une direction qui en part passe le même test du lien que les autres")

rep('references/examples.md', "idée : un fait de l’inventaire, contre la modale défendue ;", "directions écrites : [les cinq, une ligne chacune, avec leur fait] ; idée : un fait de l’inventaire, contre la modale défendue ;")
rep('references/examples.md', "choisi par : auteur du rendu, sur la planche", "choisi par : la personne, sur texte ; à l’écran : l’idée tient")
rep('references/examples.md', "idée : [le fait de l’inventaire qui la porte] ;", "directions écrites : [les cinq, une ligne chacune, avec leur fait] ; idée : [le fait de l’inventaire qui la porte] ;")
rep('references/examples.md', "choisi par : [auteur du rendu, personne ou absent]", "choisi par : [la personne, sur texte, ou « choisie sans humain, non vérifiée » avec les deux idées suivantes] ; à l’écran : [l’idée tient, ou repli et sa raison]")

P='scripts/parcours.py'
rep(P, "Une des esquisses part de ce tirage (idée, grille et profil) et passe le test du lien comme les autres.", "Tirage facultatif : une source possible de directions, pas une étape imposée ; une direction qui en part passe le test du lien comme les autres.")
rep(P, "Une des trois esquisses part de ce tirage, idée, grille et profil, et passe le test du lien comme les autres : sans lien au sujet, elle perd sur la planche.", "Tirage facultatif : une source possible de directions, pas une étape imposée ; une direction qui en part passe le test du lien comme les autres.")
rep(P, "[modale et sa défense en une ligne, première idée astucieuse, directions avec leurs probabilités, le rang du fait et la source de chacune, planche, choix et raison ;",
       "[cinq directions écrites et le fait qui porte chacune, modale et sa défense en une ligne, choix sur texte et qui l’a fait, deux écrans rendus, vérification à l’écran et repli éventuel ;")
rep(P, "ne dit pas de quel rang de l'inventaire vient l'idée gardée (« rang 2 ») : la probabilité est "
       "un ordre de grandeur, le rang se vérifie (`DIRECTION/DIVERGENCE`) ; sans objet en décision étroite.",
       "ne dit pas de quel fait de l'inventaire vient l'idée gardée : "
       "la trace nomme le fait propre au sujet (`DIRECTION/DIVERGENCE`) ; sans objet en décision étroite.")
