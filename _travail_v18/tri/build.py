import json
D=json.load(open('/workspace/dg-v18-tri/carte.json'))
inv={}
for line in open('/workspace/pub-plafond/_carnet_hark/2-sources/inventaire-v18.md'):
    if line.startswith('| '):
        c=[x.strip() for x in line.strip().strip('|').split('|')]
        if len(c)>=3: inv[c[0]]=(c[1],c[2])

HA="HORS AGENT"
P={}
def s(paths,kola,tri,prop,raison):
    for p in paths: P[p]=(kola,tri,prop,raison)

s(['SKILL.md'],'oui (lu 3 fois : début, puis relectures avant verifier et avant la finition)','inventaire 23/12 : « hors run » (classé avec licences et métadonnées, erreur de classement) ; cœur v4 tiré de ce fichier','MODIFIER','Lu à chaque run (32 923 o). À modifier : §4 impose « cinq directions avec leur probabilité et le rang du fait » (rangs retirés par l’ancien tri, D37) ; la trace Kola écrit « idée : rang 3 ». §3 renvoie à CNT-01, qui prescrit l’emplacement « photo à fournir ». Détail section par section dans inventaire.md, lot 1.')
# humain racine
s(['.github/workflows/validate.yml','.gitignore'],'non (absents du zip LOCAL)','hors run : licence, métadonnées, CI','HORS AGENT','CI et métadonnées du dépôt ; absents du zip LOCAL utilisé à Kola.')
s(['CHANGELOG.md','CITATION.cff','CONTRIBUTING.md','LICENSE','LICENSE-CC-BY-4.0.txt','README.en.md','RELEASE_NOTES.md'],'non','hors run : licence, métadonnées, CI ou présentation','HORS AGENT','Documentation ou licence pour les personnes ; jamais ouverte au run Kola.')
s(['README.md'],'non','hors run : présentation','HORS AGENT','Présentation pour les personnes ; jamais ouverte au run Kola. Écart : 13 871 o dans la carte, 13 083 o dans le zip LOCAL.')
# agent
s(['agent/README.md'],'oui (ouvert 1 fois au démarrage)','trié : déjà cité dans tri-v18','HORS AGENT','Sommaire de agent/ (608 o), sans règle propre ; ouvert une fois au démarrage, sans suite visible.')
s(['agent/chemins.md'],'oui (ouvert en entier 1 fois ; START/TREE servi ; RUN-DIRECTION dans le tronc)','hors run : arbre de classification, tronc, routes d’exécution (lu 23/12)','RÉDUIRE','43 189 o ouvert en entier au démarrage alors que le tronc sert déjà RUN-DIRECTION ; 14 routes, surtout classification des 5 modes et gouvernance de lecture. Garder l’arbre START/TREE et la ligne DIRECTION ; le reste À TRANCHER PAR JUNIOR (modes LITE/ITER/STANDARD/SYSTÈME).')
s(['agent/repondre.md'],'oui (HANDOFF servi 3 fois, vers la fin)','déjà couvert : réponse et trace = SKILL §9','RÉDUIRE','Route HANDOFF servie 3 fois en fin de run ; la trace légère et la réponse sont déjà décrites dans SKILL §9. Garder la forme de la trace légère, couper la partie trace complète / handoff de reprise. À TRANCHER PAR JUNIOR pour la trace complète.')
# design README humains
s(['design/README.md','design/direction/README.md','design/formes/README.md','design/produit/README.md','design/savoir/README.md'],'non','trié : couvert par les fiches v4','HORS AGENT','Sommaires de dossier pour les personnes ; jamais ouverts au run Kola.')
# direction
s(['design/direction/boucle.md'],'non (DOUBLE-LOOP jamais servi)','lot 2 : table boucle + 6 signaux de réouverture extraits ; preuve d’état et effet de bord gardés ; double-loop coupé','GARDER','Non servi à Kola, mais l’ancien tri y a gardé la règle « direction faible → rouvrir avant de polir » (6 signaux) : raison encore valable, le défaut d’idée de Kola relève de cette réouverture. Réduire la partie double-loop.')
s(['design/direction/cadrer.md'],'oui (EXTERNAL-START servi)','lot 2 : EXTERNAL-START à la demande ; prise de brief 1 ligne au cœur ; CNT-01 micro-fiche','MODIFIER','EXTERNAL-START servi à Kola. Mais CNT-01 (l. 44) dit : photo manquante = emplacement « photo à fournir ». C’est la source de la trace de chantier restée dans la page Kola (bloquant « à fournir »). À remplacer par la règle 1 v4 : composer sans l’absent, le dire dans une note à part.')
s(['design/direction/diriger.md'],'oui (tronc : CREATIVE-BOOT, VISUAL_TARGET ; DIVERGENCE servi 3 fois ; DIRECTION-ATELIER servi)','lot 2 : DIVERGENCE extraite sans % ni rangs ; CREATIVE-BOOT réduit (HON-03, MODAL) ; VISUAL_TARGET coupé ; ASSET-ROUTE à la demande','RÉDUIRE','Très utilisé à Kola, donc pas à supprimer. Mais DIVERGENCE demande encore probabilités et rangs (ancien tri : extraction sans % ni rangs), et VISUAL_TARGET porte la table de cible et SPECCED/RUN_CARD que l’ancien tri coupait.')
s(['design/direction/premier-objet.md'],'oui (tronc : FIRST-OBJECT)','lot 2 : FIRST-OBJECT gardé réduit ; EXD-01 et CTA honnête gardés ; GROUNDING coupé','RÉDUIRE','Servi par le tronc à chaque run DIRECTION. L’ancien tri gardait FIRST-OBJECT réduit, plus EXD-01 (données d’exemple cohérentes) et le CTA honnête ; raisons toujours valables.')
s(['design/direction/standard.md'],'oui (STANDARD servi)','trié (lots 1-5)','À TRANCHER PAR JUNIOR','STANDARD servi une fois à Kola (17 183 o servis) ; pas de décision de section détaillée retrouvée dans tri-v18.md. Pas de preuve pour trancher entre garder et réduire.')
# formes
s(['design/formes/catalogue.md'],'oui (tronc : SEQUENCE ; esquisses : SUPPORT, GRID, SCENE ; construction : OBJECT, SECTIONS)','lot 4 : SUPPORT/GRID/SCENE en micro-fiche charpente ; SEQUENCE entière gardée ; SECTIONS et OBJECT (objet du métier) gardés ; contrats, COMPAT, MODIFIER coupés','RÉDUIRE','Six de ses routes sont servies à chaque run DIRECTION (tronc + étapes). L’ancien tri gardait SEQUENCE entière, SECTIONS et l’objet du métier, et coupait les contrats : raisons encore valables.')
s(['design/formes/choisir.md'],'oui (esquisses : TENSION, SIGNATURE ; SELECT servi)','lot 4 : SELECT/Signaux + test de trame gardés ; table des caractères (READ) gardée pour I3 ; TENSION coupé ; SIGNATURE 2 phrases','RÉDUIRE','SELECT servi à Kola ; la table des caractères alimente `leviers`, utilisé une fois. TENSION (étape ESQUISSES) était coupé comme doublon de CFT-02. Réduire, ne pas supprimer.')
# principes
s(['design/principes/accent-de-foyer.png','design/principes/chiffres.png','design/principes/fonds-voisins.png','design/principes/grand-titre.png','design/principes/masse-visuelle.png','design/principes/rayons.png'],'non','trié : illustration du savoir, sans règle propre','À TRANCHER PAR JUNIOR','Jamais ouvertes à Kola. L’extrait « plafond » du 28/12 les garde comme « références montrées : 6 exemples annotés ». Preuves contradictoires : usage nul, mais valeur possible pour le plafond.')
# produit
s(['design/produit/finition.md'],'oui (ouvert en entier ; ATELIER-EDITION servi 3 fois)','lot 5 : ATELIER-EDITION gardé en DIRECTION ; GATE-C défaut→geste gardé ; regard séparé remplacé par oeil.py ; ANTI-SLOP coupé','MODIFIER','Ouvert et servi à Kola : l’atelier a eu lieu (planche actuel/retrait/intensifié). Mais la passe de finition s’arrête quand `verifier` est vide, et verifier n’a vu aucun des 2 bloquants relevés ensuite par la garde v4. Garder l’atelier ; brancher la fin de finition sur un contrôle qui attrape « à fournir » et le texte sous élément fixe (porte.py / règle 8).')
s(['design/produit/interface.md'],'oui (UI-UX-REALITY servi)','lot 5 : UI-UX-REALITY pépite (démo / premier usage), flux d’engagement gardé ; contrat de production coupé','GARDER','UI-UX-REALITY servi à Kola ; l’ancien tri y gardait des pépites. Réduire seulement le contrat de production.')
s(['design/produit/plancher.md'],'oui (tronc : GATE-A/CONTROLES ; RECETTE-RENDU servi)','lot 5 : CONTROLES mesurés par check_render ; RECETTE-RENDU = doc d’outil ; POLICIES tenu par la porte ; GATE-A contrat de portée hors run','MODIFIER','Servi à chaque run DIRECTION (tronc). Les contrôles V1.8 n’ont vu ni le texte masqué sous le bouton WhatsApp à 390 px ni « à fournir ». Compléter par les contrôles de porte.py / controle.py qui les ont trouvés.')
s(['design/produit/premier-rendu.md'],'oui (tronc : FIRST-RENDER)','lot 5 : doublon de la posture ; garder 1 ligne','RÉDUIRE','Servi par le tronc, mais l’ancien tri le juge doublon et n’en garde qu’une ligne ; rien à Kola ne contredit.')
s(['design/produit/preuve-visuelle.md'],'non','lot 5 : remplacé par porte et oeil.py ; 1 ligne HON-07 gardée','RÉDUIRE','Non servi à Kola ; captures faites par parcours.py captures (13 appels). Garder seulement la ligne « une capture prouve le rendu, pas le jugement ».')
# savoir
s(['design/savoir/composition.md'],'oui (étape CONSTRUCTION : STATE ; STATE reservi 2 fois)','lot 1 : jugement visuel coupé ; 5 gestes extraits ; états en micro-fiche','RÉDUIRE','STATE (17,5 k car.) est lu à chaque run DIRECTION puis reservi ; l’ancien tri en coupait « Jugement visuel situé » (sans geste) et gardait 5 gestes. Raisons encore valables.')
s(['design/savoir/connexions.md'],'non','lot 3 : couper / archiver, carte interne V1.8','SUPPRIMER','Jamais servi à Kola ; carte interne des connexions, sans geste. L’ancien tri : archiver.')
s(['design/savoir/contexte.md'],'non','lot 3 : micro-fiche à la demande (320 px, zoom, focus, cibles)','GARDER','Non servi à Kola, mais porte les règles responsive et accessibilité ; trois défauts mobiles ont échappé à Kola. Garder à la demande, réduit à ce qui se décide en concevant.')
s(['design/savoir/fondements.md'],'non','lot 3 : hors-run ; singularité gardée en 2 lignes pour I3','RÉDUIRE','Non servi à Kola ; `leviers` lit SAVOIR/FRAME (« Classique et expressif »). Garder la singularité, le reste hors run.')
s(['design/savoir/gout-et-tendances.md'],'oui (MOYENS servi 2 fois ; CONVERGENCE servi)','lot 1 : CONVERGENCE gardée (revue due avant 2027-01) ; MOYENS 2 lignes ; claims hors-run','GARDER','MOYENS et CONVERGENCE servis à Kola ; la variante « sans marqueurs » a été comparée sur planche. Revoir la liste CONVERGENCE (échéance 2027-01 notée par l’ancien tri).')
s(['design/savoir/identite.md'],'oui (IDENTITY servi)','lot 3 : micro-fiche, mode identité','GARDER','Servi à Kola alors que le brief n’est pas une identité : lecture en trop possible, mais pas de défaut lié. À la demande seulement.')
s(['design/savoir/images-et-sources.md'],'oui (SOURCE servi)','lot 3 : routes par rôle gardées ; diriger une génération en micro-fiche ; DESIGN-ATLAS hors-run','MODIFIER','SOURCE servi à Kola ; la photo sourcée de Bafoussam est une force vue par Junior. Mais l. 68 autorise « un emplacement marqué » quand rien d’honnête n’est trouvé : à aligner sur la règle 1 v4 (composer sans, note à part).')
s(['design/savoir/qualite-creative.md'],'oui (ouvert en entier ; CFT-01, CFT-02, CFT-00 servis)','lot 1 : CFT-00 extrait ; rangs retirés (D37) ; CFT-02 coupé sauf 1 phrase ; CFT-04 coupé','RÉDUIRE','Ouvert en entier (49 151 o) en plus des routes servies. CFT-01 porte le classement par rangs retiré par D37, et la trace Kola écrit « idée : rang 3 ». Garder inventaire du sujet, test du concurrent et revue 4 questions.')
s(['design/savoir/styles.md'],'oui (étape ESQUISSES : STYLE, 12,6 k car.)','lot 3 : profils hors-run ; vocabulaire observable gardé','RÉDUIRE','Lu à chaque run DIRECTION dans l’étape ESQUISSES (le plus gros bloc de l’étape). L’ancien tri mettait les profils hors run ; la trace Kola déclare « profil STYLE/EDITORIAL_PRECISION », tiré par chantier. Garder le vocabulaire observable. Profils : À TRANCHER PAR JUNIOR.')
s(['design/savoir/systeme-de-design.md'],'non','lot 3 : optionnel, multi-écrans seulement','GARDER','Non servi à Kola ; utile seulement en multi-écrans. À la demande, pas de raison de supprimer.')
s(['design/savoir/techniques.md'],'non','lot 3 : 3 micro-fiches ; socle progressif et « chercher une méthode » gardés','GARDER','Non servi à Kola ; routes de recours quand une technique n’est pas sûre. Rien ne montre un défaut.')
s(['design/savoir/typographie.md'],'oui (tronc : TYPE ; TYPE-VOIX servi)','lot 1 : preuve typographique coupée ; TYPE-VOIX micro-fiche ; échelle restreinte gardée','RÉDUIRE','TYPE servi par le tronc à chaque run ; typo lisible = force vue par Junior. Couper « Preuve typographique » (taxonomie), garder équilibre du titre, échelle, TYPE-VOIX.')
# gouvernance
s(['gouvernance/README.md'],'non','trié','HORS AGENT','Sommaire pour l’atelier ; jamais ouvert à Kola.')
s(['gouvernance/cloture.md'],'non','hors run : paquet de clôture, RUN_CARD (lu 23/12)','HORS AGENT','Trace complète seulement ; Kola était en trace légère, rien servi.')
s(['gouvernance/integrite.md'],'non','hors run : intégrité, délégation, statuts (lu 23/12)','HORS AGENT','Jamais servi à Kola ; raison de l’ancien tri tient.')
s(['gouvernance/pipeline.md'],'non','hors run : pipeline DIRECTION (lu 23/12)','HORS AGENT','Jamais servi à Kola. Deux pépites relevées le 23/12 (solution la plus simple à défendre ; comparer sur silhouette, matière, typo) : à récupérer avant de sortir le fichier.')
s(['gouvernance/principes.md'],'non','trié','HORS AGENT','Jamais servi à Kola ; portée d’action et frontière du service.')
s(['gouvernance/statuts.md'],'non','trié','HORS AGENT','Jamais servi à Kola ; vocabulaire des statuts de trace complète.')
s(['gouvernance/structure.md'],'non','lot 4 : CONTRACTS coupé ; GATE : 2 tests sauvés (non-généricité, silhouette)','HORS AGENT','Jamais servi à Kola. Garder les 2 tests sauvés par l’ancien tri avant de sortir le fichier.')
s(['gouvernance/travail.md'],'non','trié','HORS AGENT','Jamais servi à Kola ; RUN_CARD et préconditions.')
s(['gouvernance/verification.md'],'non','hors run : contrats de preuve, gate B (lu 23/12)','HORS AGENT','Jamais servi à Kola. Pépites relevées le 23/12 (reflow/zoom ; recadrage et point focal bureau ET mobile) : à récupérer, car le recadrage mobile a échoué à Kola (photo 112 px).')
schem=[f['p'] for f in D['files'] if f['p'].startswith('gouvernance/schemas/') or f['p'].startswith('gouvernance/outils/')]
s(schem,'non','hors run : schémas JSON, exemples et validateurs RUN_CARD','HORS AGENT','Machinerie RUN_CARD de la trace complète ; jamais ouverte à Kola.')
# guides
s(['guides/1-utiliser.md'],'oui (ouvert 1 fois au démarrage)','hors run : doc humaine','HORS AGENT','Doc humaine ; ouverte une fois au démarrage de Kola, sans règle propre relevée.')
s(['guides/2-comprendre.md','guides/3-maitriser.md','guides/README.md','guides/glossaire.md','guides/reference.md'],'non','hors run : doc humaine','HORS AGENT','Documentation pour les personnes ; jamais ouverte à Kola.')
# maintenance
s(['maintenance/README.md','maintenance/evolution.md','maintenance/versions.md'],'non','hors run / trié : maintenance','HORS AGENT','Entretien du système ; jamais ouvert à Kola.')
# references
s(['references/README.md'],'non','trié','HORS AGENT','Sommaire ; jamais ouvert à Kola.')
s(['references/canonical_minimum.md'],'non','hors run : aide-mémoire statuts','HORS AGENT','Seulement si les sources manquent ; jamais ouvert à Kola.')
s(['references/examples.md'],'oui (ouvert 2 fois)','hors run : exemples de traces','GARDER','SKILL §9 renvoie à l’exemple pour la forme des six lignes de trace ; ouvert 2 fois à Kola, et la trace livrée suit ce format.')
s(['references/flow.md','references/machine_projection.md'],'non','hors run','HORS AGENT','Vues de gouvernance / RUN_CARD ; jamais ouvertes à Kola.')
s(['references/recettes.md'],'oui (ouvert 3 fois ; la page livrée utilise la classe emplacement-photo)','à exploiter : 25 recettes, 8 citées par les fiches v4','MODIFIER','Ouvert 3 fois à Kola. La recette `emplacement-photo` prescrit la mention « photo à fournir » (l. 375-380), reprise telle quelle dans la page livrée (bloquant « à fournir »). Réécrire cette recette selon la règle 1 v4 ; garder les autres recettes.')
# scripts
s(['scripts/README.md'],'oui (ouvert 1 fois)','outil gardé','GARDER','Ouvert une fois à Kola pour trouver les outils.')
s(['scripts/build_core.py','scripts/package_manifest.json'],'non','hors run : compilation et validation','HORS AGENT','Fabrication du paquet ; jamais utilisé à Kola.')
s(['scripts/build_distributions.sh','scripts/preparer_livraison.py','scripts/principes.py','scripts/test_preparer_livraison.py'],'non (absents du zip LOCAL)','hors run / principes.py outil gardé','HORS AGENT','Absents du zip LOCAL utilisé à Kola ; fabrication des distributions.')
tests=[f['p'] for f in D['files'] if f['p'].startswith('scripts/test_') and f['p']!='scripts/test_preparer_livraison.py']
s(tests,'non','hors run : tests du paquet','HORS AGENT','Tests de maintenance ; jamais lancés à Kola. À garder hors du paquet agent, pas à jeter.')
vals=[f['p'] for f in D['files'] if f['p'].startswith('scripts/validate_')]
s(vals,'non','hors run : validation du paquet','HORS AGENT','Validation de maintenance ; jamais lancée à Kola.')
s(['scripts/reference.py'],'non','hors run : génère guides/reference.md','HORS AGENT','Génération de doc ; jamais utilisé à Kola.')
s(['scripts/check_render.py'],'oui (lancé 4 fois, ouvert 1 fois)','outil gardé','MODIFIER','Lancé 4 fois à Kola. Ses bloquants n’incluent ni « à fournir » ni le texte masqué sous un élément fixe à 390 px, trouvés ensuite par la garde v4. Compléter avec les contrôles de porte.py / controle.py.')
s(['scripts/journal_mobilisation.py'],'non (passif, sans DG_JOURNAL)','hors run : journal passif','HORS AGENT','Journal d’atelier, inactif sans DG_JOURNAL ; rien à Kola.')
s(['scripts/parcours.py'],'oui (36 appels : captures 13, polices 7, references 5, verifier 4, typo 2, trace 2, tirage 1, chantier 1, leviers 1 ; ouvert 5 fois)','outil gardé ; commandes triées le 23/12','MODIFIER','Outil central du run. `verifier` a conclu sans bloquant alors que 2 bloquants restaient. `chantier`/`tirage` ont fourni grille et profil STYLE (trace : GRID/HIERARCHICAL, STYLE/EDITORIAL_PRECISION) ; l’ancien tri les mettait hors run. `trace` ne contrôle que la forme. Commandes non appelées : finition, mouvement, critique, recette, identite, icones.')
s(['scripts/planche.py'],'oui (3 planches : esquisses, atelier, variante sans marqueurs ; ouvert 2 fois)','outil gardé','GARDER','Sert la divergence sur image et l’atelier, au cœur du processus V1.8.')
s(['scripts/read_route.py'],'oui (31 appels ; ouvert 1 fois)','outil gardé','GARDER','Sert le tronc, les étapes et les routes ; indispensable au chargement par morceaux.')
s(['scripts/regard.py'],'partiel (jamais appelé seul, mais lancé par verifier, qu’il importe)','outil gardé','GARDER','Dépendance de `verifier` (parcours.py l. 864) ; produit les vues sans texte regardées à Kola.')
sup=[f['p'] for f in D['files'] if f['p'].startswith('supports/')]
s(sup,'non','hors run : supports visuels de présentation','HORS AGENT','Supports de présentation pour les personnes ; jamais ouverts à Kola.')

rows=[]
miss=[]
for f in D['files']:
    p=f['p']
    if p not in P: miss.append(p); continue
    k,t,pr,ra=P[p]
    it=inv.get(p)
    rows.append([p,str(f['b']),f['a'],f['m'],k,t,pr,ra])
print('missing',miss)
with open('/workspace/dg-v18-tri/inventaire.tsv','w') as o:
    o.write('chemin\ttaille_o\tusage_a\tmoment_m\tutilise_kola\tdecision_ancien_tri\tproposition\traison\n')
    for r in rows: o.write('\t'.join(x.replace('\t',' ').replace('\n',' ') for x in r)+'\n')
from collections import Counter,defaultdict
c=Counter(r[6] for r in rows); b=defaultdict(int)
for r in rows: b[r[6]]+=int(r[1])
print(len(rows),dict(c),dict(b))
ck=Counter(r[4].split(' ')[0] for r in rows); print(ck)
for a in ['agent','humain','atelier']:
    print(a, dict(Counter(r[6] for r in rows if r[2]==a)))
