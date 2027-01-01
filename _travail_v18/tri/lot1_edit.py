from pathlib import Path
R = Path('/workspace/dg-v18-base')
def rep(path, old, new, count=1):
    p = R / path
    s = p.read_text(encoding='utf-8')
    n = s.count(old)
    assert n == count, (path, old[:60], n)
    p.write_text(s.replace(old, new), encoding='utf-8')

rep('design/direction/cadrer.md',
 "remplis-la d’un contenu plausible **marqué comme exemple** plutôt que d’emplacements vides : elle doit se lire comme une page, pas comme un gabarit. Une mention discrète, en pied de page, dit ce qui est exemple ; le détail va dans la trace.",
 "compose sans l’élément absent : elle doit se lire comme une page finie, sans emplacement vide ni « à fournir ». Ce qui manque va dans `## Manque`, note à part ; jamais dans la page livrée.")
rep('design/direction/cadrer.md',
 "Une photo manquante devient un emplacement conçu pour elle (recette `emplacement-photo` : ratio, cadrage voulu, légende, ton attendu, « photo à fournir »), jamais un objet codé qui la remplace : la page se conçoit pour ses vraies images.",
 "Une photo manquante ne devient ni un emplacement « photo à fournir » ni une consigne de prise de vue dans la page : compose sans elle, avec ce qui est vrai (texte, typographie, forme codée), et signale-la dans `## Manque`.")
rep('design/direction/cadrer.md',
 "Le marquage est discret dans l’interface (« exemple », « à confirmer ») et explicite dans la réponse, qui liste ce qu’il faut fournir.",
 "Ce qui manque est explicite dans la réponse, sous `## Manque`, qui liste ce qu’il faut fournir.")

rep('design/direction/diriger.md',
 "l’inventaire du sujet classé du plus évident au moins évident ; cinq directions avec leur probabilité et le rang du fait qui les porte, dont la modale",
 "l’inventaire du sujet ; cinq directions, dont la modale")
rep('design/direction/diriger.md',
 "trois esquisses moins probables, tirées d’un fait de deuxième rang ou au-delà,",
 "trois esquisses, tirées d’un fait propre au sujet,")
rep('design/direction/diriger.md',
 "Détail : `DIRECTION/DIVERGENCE`.\n<!-- noyau:fin DIR-LEVIERS-LIGNE -->",
 "Détail : `DIRECTION/DIVERGENCE`. *En attente de décision : cinq directions et tirage, ou choix de l’idée sur texte.*\n<!-- noyau:fin DIR-LEVIERS-LIGNE -->")
rep('design/direction/diriger.md',
 "et classe-le du plus évident au moins évident : le premier rang est ce que tout agent prendrait pour ce sujet.",
 ".")
rep('design/direction/diriger.md',
 "Écris ensuite cinq directions de premier écran, chacune avec la probabilité estimée qu’un modèle la produise pour ce brief et le rang du fait de l’inventaire qui la porte.",
 "Écris ensuite cinq directions de premier écran, chacune avec le fait de l’inventaire qui la porte.")
rep('design/direction/diriger.md',
 "la modale au second degré, l’idée astucieuse que tout agent trouverait, ne s’estime pas : c’est ta première idée astucieuse, écrite telle qu’elle vient avant les pistes ; elle ne gagne qu’en battant les autres ; les probabilités sont un ordre de grandeur, jamais une preuve de rareté ; le rang du fait dit d’où vient l’idée, mais ne mesure pas non plus sa rareté : un agent ne voit pas sa propre modale",
 "la modale au second degré est l’idée astucieuse que tout agent trouverait : c’est ta première idée astucieuse, écrite telle qu’elle vient avant les pistes ; elle ne gagne qu’en battant les autres ; un agent ne voit pas sa propre modale")
rep('design/direction/diriger.md',
 "Garde trois directions moins probables, dont une issue de `python3 scripts/parcours.py tirage`, chacune portée par un fait de deuxième rang ou au-delà et tirée",
 "Garde trois directions autres que la modale, dont une issue de `python3 scripts/parcours.py tirage`, chacune portée par un fait propre au sujet et tirée")
rep('design/direction/diriger.md',
 "nomme les directions, leurs probabilités et le rang du fait qui les porte,",
 "nomme les directions et le fait qui porte chacune,")

rep('design/savoir/qualite-creative.md',
 "**Classer.** Range ensuite l’inventaire du plus évident au moins évident. Le premier rang est ce que tout agent prendrait pour ce sujet (pour un fleuriste, les fleurs ; pour une boulangerie, le pain) : des agents qui lisent le même brief dressent le même inventaire, et le premier rang les fait converger. L’idée gardée vient d’un fait de deuxième rang ou au-delà, sauf si le premier gagne sur la planche (`DIRECTION/DIVERGENCE`) ; la trace dit de quel rang elle vient.",
 "**Le plus évident.** Ce que tout agent prendrait pour ce sujet (pour un fleuriste, les fleurs ; pour une boulangerie, le pain) fait converger les agents qui lisent le même brief : méfie-toi de l’idée qui en part, et passe-la au test du concurrent. La trace dit de quel fait vient l’idée gardée.")

rep('references/examples.md', "idée : rang [n] de l’inventaire ;", "idée : [le fait de l’inventaire qui la porte] ;")
rep('references/examples.md', "idée : rang 2 de l’inventaire, le traitement des pièces ;", "idée : le traitement des pièces ;")
rep('references/examples.md', "idée : fait de rang 2 de l’inventaire, contre la modale défendue ;", "idée : un fait de l’inventaire, contre la modale défendue ;")

rep('design/direction/boucle.md',
 "relance `verifier` seulement après un changement qui peut modifier un défaut.",
 "relance `verifier` seulement après un changement qui peut modifier un défaut. Si un tour empire, reviens à la dernière version saine (`check_render.py page.html --json avant.json`, puis `--baseline avant.json` sur la version suivante).")
rep('design/produit/finition.md',
 "Avant de livrer, la passe de finition, par lots, jusqu’à ce que `verifier` ne laisse aucun signal sans correction ni raison.",
 "Avant de livrer, la passe de finition, par lots, jusqu’à ce que `verifier` ne laisse aucun signal sans correction ni raison ; puis porte.py, fini.py (dont les trois alertes mobiles : bande image, action d’en-tête, lien d’évitement) et contrat.py (épreuve de rendu des titres). Ne déclare jamais « aucun bloquant » toi-même : recopie le verdict machine.")

p = R/'references/recettes.md'
s = p.read_text(encoding='utf-8')
a = s.index('## emplacement-photo\n'); b = s.index('## grille-modulaire\n')
new = """## emplacement-photo

**Problème.** Sans photo réelle du lieu, du produit ou des personnes, la page risque de montrer un cadre vide, une mention « photo à fournir » ou une consigne de prise de vue : elle se lit comme un chantier.

**Quand.** La catégorie vend par l’image (commerce, lieu, service, portfolio, restaurant) et les photos manquent. **Pas quand** les photos sont fournies, ou quand la page n’a pas besoin d’image.

**Procédé.** Compose sans la photo absente : la page se lit finie, sans emplacement vide, sans « photo à fournir » et sans consigne de prise de vue. La place prévue pour l’image porte ce qui est vrai : le texte réel, la typographie, une forme ou une matière codée au service de l’idée. La photo qui manque, et la prise de vue à faire, vont dans `## Manque`, note à part, jamais dans la page livrée. Aucune fausse photo, aucune image trouvée ou générée présentée comme celle du client.

**La direction décide.** Ce qui occupe la place de l’image absente, et comment la page accueillera la vraie photo quand elle arrivera ; cette intention reste dans la note.

**Vérifier.** À 1440 et 390 px, aucun cadre vide, aucune mention « à fournir », aucune consigne de prise de vue ; la page ne contient aucune image qui se donne pour une vraie photo du client (`fini.py`).

"""
p.write_text(s[:a] + new + s[b:], encoding='utf-8')

rep('design/savoir/images-et-sources.md',
 "au bout des routes, retiens `SANS-ASSET` ou un emplacement marqué, et dis-le (`DIRECTION/VISUAL_TARGET`).",
 "au bout des routes, retiens `SANS-ASSET` : compose sans l’image absente et signale-la dans `## Manque` (`DIRECTION/VISUAL_TARGET`).")
rep('design/savoir/images-et-sources.md',
 "· 3. emplacement marqué |",
 "· 3. `SANS-ASSET` : composer sans, signalé dans `## Manque` |")
print('ok')
