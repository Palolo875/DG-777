# Projet : Dépôt GitHub DG-777

## But
Aider Palolo sur son dépôt public https://github.com/Palolo875/DG-777 (système "Design Governance"). Langue de travail : français.

## Branches connues (vu le 2026-12-20)
- main et DG-SCRATCH : identiques (README + Design_Governance_V1_GITHUB_R2026-11-15k.zip).
- carnet-hark : ajoute _carnet_hark (carnet de travail, hors DG).
- claude/chat-session-bfv0no : la plus riche (zip R2026-11-25k + claude/suivi avec Run9–Run26, archives, V1.8.0).
Toujours considérer toutes les branches, pas seulement main (demande explicite de l'utilisateur).

## Règles
- Lecture : git clone public (l'API GitHub non authentifiée est souvent rate-limitée).
- Écriture (commits/push) : seulement si GitHub est connecté, et après validation de l'utilisateur.

## Carnet Hark
- Branche carnet-hark, _carnet_hark/carnet.md : carnet de décisions sur l'amélioration de DG (tenu par Hark, hors DG). L'utilisateur y est appelé « Junior ». Lire ce fichier pour reprendre le fil.
- Point de reprise qui fait foi : _carnet_hark/REPRISE.md et carte/decisions.md sur la branche carnet-hark (copie locale : carnet-hark/). Le dossier carte/ local est périmé (D0-D23).

## Fils ouverts (2026-12-21 08h45)
- Décisions D0-D41 (D41 = lot 4 clos, tri V1.8 terminé, index formulaire corrigé). Cœur 6,87 Ko.
- D42 (oui de Junior 08h44) : extraction des micro-fiches avec 8 garde-fous (couverture scriptée, fidélité Dxx, condition gardée, un seul propriétaire, curation, solidité, contre-relecture + test agent neuf, fiche pilote brief.md). ~11 fiches regroupées par moment d'appel dans coeur/fiches/.
- En cours : table de couverture (ancre → fiche → source V1.8) + script de contrôle.
- File : CONVERGENCE avant 2027-01 ; trou D10 (liste d'états prête) ; banc sur demande.

## Méthode (résumé)
Un sujet à la fois ; vérifier dans le paquet avant d'affirmer ; recherche ciblée datée ; proposer avec test de réfutation ; Junior tranche ; consigner (decisions.md + journal-projet.md + tri) puis pousser sur carnet-hark (git, user Palolo875, credentials github). Contre-relectures externes transmises par Junior : tout vérifier dans le paquet avant d'intégrer ; un seul rédacteur par fichier.
- Historique détaillé des séances : memory/historique.md.
- 09h00 D42 consigné, couverture poussée. Trou : design/produit/, agent/, supports/ non triés. Question à Junior : lot 5 produit d'abord ou fiche pilote.
- 09h15 Lot 5 produit/ proposé (poussé). 5 points à trancher (atelier DIRECTION seul vs D3/D5 ; C1-C6 ; démo/premier usage + flux d'engagement ; matière observée ; renommage atelier-finition).
- 09h20 D43 lot 5 clos, couverture au vert, poussé. Suite : fiche pilote brief.md.
- 09h15 brief.md v0 poussé ; test agent neuf non passé (jargon V1.8). Proposé D44 + 3 questions (frontière exemple/inventé, numéro d'exemple, réécriture contrôlée).
- 09h25 D44 consigné ; brief.md v2 poussé (test v1 : 1 autonome, 3 corrigées). Attente contre-relecture Junior.
- 09h40 brief.md v3 poussé ; D45 proposé ; règle d'arrêt des tests proposée à Junior.
- 09h45 D45 + règle d'arrêt ; brief.md v3 = modèle (poussé). Suivant : direction.md (2 tests max).
- 2026-12-22 03h25 : ÉTAT QUI FAIT FOI = dépôt carnet-hark f3d038e (REPRISE 22/12 03h20) : D0-D54, 12/12 fiches closes, cœur 6 969 o, couverture 60/60, routage 6/6, porte.py 5.4, refs.py br. 4, convergence.md (échéance 2027-04). Toujours re-cloner le dépôt avant de répondre : la copie locale peut être périmée. Ouvert : 3 ancres à rediriger, 6 hésitations d'index, banc étape 2 sur feu vert.
- 2026-12-22 03h45 : 3 anciens codes redirigés (table R couverture, contrôlée) + 6 hésitations d'index traitées, cœur 6 993 o, poussé 1806e58. Banc NON lancé (Junior : pas de banc direct). Proposé : re-test de routage 6 cas.
- 2026-12-22 03h45 : banc étape 2 lancé (feu vert Junior) : 1 brief Run 26 + donnees.md, 2 bras. Clé /workspace/work/b2/.cle-aveugle.json (ne pas révéler avant verdict). Dossiers par bras dans /workspace/work/b2/a-pousser-apres-verdict/ à pousser après verdict. Planche + RESULTATS poussés 331df1d. Coût ≈4,6-4,8× (STANDARD plafond 1,5×). Faux positif habillage_gabarit probable.
- 2026-12-22 04h10 : verdict B>A, clé levée (A témoin, B DG), poussé. Ouvert : coût 4,6x, masquage FAB bloquant ?, read_route FICHE#section, oeil.py.
- 2026-12-22 04h25 : points 2/3/4 corrigés (porte masquage bloquant, greffon read_route FICHE#section, scipy), répartition B (≈3,6× après purge). D5 non touché.
- 2026-12-22 04h35 : REPRISE à jour ; proposition STANDARD 1,5x (C1-C6) poussée, attente choix Junior.
- 2026-12-22 05h05 : porte exemption barres pleine largeur, C2 controle.py, C3 MODE-EMPLOI + verif ; C1 en attente ; aucun run.
- 2026-12-22 09h50 : bugs porte (bande opaque) + controle (pannes) corrigés 3339b69 ; remesure B : 9 appels / 2,4 min (A 7 / 1,2) mais 0 référence ouverte (consigne harnais) → biais ; tokens estimés seulement.
- 2026-12-23 15h55 : état lu sur le dépôt (88505d5) : étape 6 jugée A6 > B6, B6 4,76×, A6+porte 1,75× ; attente choix de Junior (gel, coût : couper B ou A+porte par défaut). Recommandé : A+porte par défaut.
- 2026-12-23 16h15 : contre-vérification poussée (carte/contre-verification-2026-12-23.md) : V1.8 164/164 ; trous hors V1.8 : WCAG 2.4.11 focus masqué (candidat porte après gel), 1.4.11 non mesuré, tu/vous, toasts, RTL, méta de page.
- 2026-12-23 16h45 : discussions pipeline + composition ; textes composition de Junior vérifiés (bec037f, carte/verif-composition-2026-12-23.md) : garder foyer unique, espace devant le regard, source de lumière unique ; écarter ratios (tiers, φ, 60-30-10) et Z/F. Proposé : contrôle « foyer unique » sur vignette, 1er chantier après gel (avec focus non masqué 2.4.11).
- 2026-12-23 16h45 : discussion détail/filets/exécution consignée ; file après gel dans REPRISE (focus 2.4.11, détecteur « personne n'a choisi » + foyer unique, détail signature, mini-passe STANDARD, choix A/B).
- 2026-12-23 16h55 : discussions polish (position : zéro défaut puis 1-2 plus), texte polish de Junior (4 marqueurs relevés), assets/composants (emplacement vide de media-image#routes = cause défaite B6 ; route « illustration honnête » proposée en tête). Tout consigné jusqu'à 2db4375, rien appliqué (gel).
- 2026-12-23 16h57 : critères qualité/exécution/choix des assets et composants consignés (6c3451a, 3ddbf27, 35bdf66) ; pièges de choix à sourcer avant règle ; proposé à Junior : liste récapitulative des 5 défauts les plus visibles pour trier le détecteur à la levée du gel.
- 2026-12-23 17h00 : DA/créativité discutée (8a01559) : aucun gain de DA stable prouvé ; proposé banc DA 3 briefs (A, A+porte, B) + mesure de ressemblance inter-briefs ; feu vert de Junior demandé.
- 2026-12-23 17h05 : recherche en ligne DA/polish poussée (4ea8e71, carte/recherche-da-polish-2026-12-23.md) : trou prouvé = amplitude entre briefs (DCB 0,581 vs 0,902) ; pistes : test du prompt voisin, tirage hors agent parmi 3 directions, contrat de style vérifié, registre des corrections de Junior ; proposé bras témoin « frontend-design seul » (SKILL Anthropic recouvre une bonne part du cœur).
- 2026-12-23 17h05 : Junior « à toi le choix » → bras F (frontend-design) ajouté ; banc/etape7/PROPOSITION.md (A, A+P, F, B × 3 briefs, 12 runs) ; rien lancé, feu vert requis.
- 2026-12-23 17h08 : avis sur la promesse D0 donné (fc410c9) : juste + dit prouvé tenus ; désirable + coût non tenus ; amendement proposé « singulier d'un sujet à l'autre, mieux que le modèle seul à coût permis » + règle sans banc gagnant → réserve ; attente Junior. Correction faite : D2 ≠ interdiction du tirage (D2 = références).
- 2026-12-23 17h15 : règle de non-régression proposée ; résumé depuis le run café poussé (a82c442, carte/resume-depuis-etape6-2026-12-23.md) = point de reprise des discussions du 23/12 après-midi.
- 2026-12-23 17h20 : D62 poussé (décisions déléguées par Junior). Prochain : routes media-image → porte 2.4.11 + backlog → détecteur v0 → banc 7 (prévenir Junior au lancement).
- 2026-12-23 17h25 : plan D62 poussé (carte/plan-d62-2026-12-23.md), tag avant-d62 = 515f8e5. Attente du « go » de Junior pour l'étape 1.
- 2026-12-23 17h30 : D62b (oublis relevés par Junior intégrés au plan : coupes bras DG, D5(b), écriture d'interface, releves vendus, 1.4.11, métadonnées).
- 2026-12-23 17h35 : balayage complet fait (plan D62 complément 2) ; D62(9) corrigé (Design Theater défini par Junior en D61) ; registre carte/corrections-junior.md ouvert.
- 2026-12-23 17h35 : D62 étape 1 faite (media-image#routes). V1.8 dézippé /tmp/v18z, symlink /tmp/v18. Suivant : étape 2 porte 2.4.11.
