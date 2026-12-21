# REPRISE — DG amélioré (état au 21/12/2026 ~08h30 WAT)
Tout le travail est sur la branche carnet-hark, dossier _carnet_hark/. DG (main, V1.8) n'est pas modifié.

## Où en est-on
- Registre de décisions : carte/decisions.md, D0 à D36 (D3 et D29 alignés sur D33/D35). Une décision = source + test de réfutation.
- Journal daté : journal-projet.md ; récit : carnet.md.
- Cœur écrit (brouillon 1.2 + convention data-accent-role) : coeur/SKILL.md (version agent, ~5,9 Ko, index compris, 25/25 codes vérifiés), coeur/coeur-annote.md (version relecture avec les Dxx), coeur/index.txt.
- Outils (coeur/outils/, testés, voir RESULTATS.md) :
  - porte.py : porte de fin, bloquant mécanique / alerte de style, tous les débordements, --mode app (390) | site (390+1440), compteur 3 tours → NON RÉSOLU, code 0/1/2.
  - refs.py : marqueurs de vague du rendu contre les références (D35), rendu réel (fond opaque, police rendue), référence illisible = NON VÉRIFIÉ.
  - porte.py brouillon 3 : + rayons emboîtés (alerte, R intérieur ≈ R extérieur − écart).
  - refs.py brouillon 3 : mono inconnu → None ; marqueur du rendu non classé → code 2 ; fond de page = conteneur ≥ 80 % du viewport, grille dense en repli/contrôle (Run 26 lu crème à 390 et 1440).
  - compteur.py : coût réel (tours, appels, minutes, cache) face au témoin et au plafond D5 (LITE 1,2× / STANDARD 1,5× / DIRECTION 3×), code 0/1/2.
  - mesure.py : instrument unique au premier écran (tailles px entiers, couleurs converties, axes règle decompose), partagé par porte.py et medianes.py.
  - medianes.py : médiane des références (D16) au premier écran (mesure.py), axes non comparables si médiane < 2, --origine-refs agent (plafond 5/4) | humain, référence illisible → médiane partielle + code 2, repli 5/4 ; porte.py --seuils T,C.
  - fixtures/ : piège mini-run-01 (3 débordements) + corrigé, accents.html, rayons.html, trace-run/trace-temoin.jsonl.
- Micro-test (14h03) : microtest/ (X = sans DG, Y = Run 26 ; jugé « Y plus propre, X plus de fonctionnalités »).
- Phase 0 (21/12, ordre de Junior 20/12 20:54) : SKILL.md corrigé (rayons emboîtés ; medianes.py + compteur.py cités ; « non mesuré sans témoin » ; LITE ≤1,2× provisoire ; nombres `useGrouping: 'always'`) ; porte.py brouillon 5 = contrôle FINITION des milliers/décimales (D20), fixture nombres.html ; D20 amendé.
- Tri critique indépendant : carte/tri-v18.md (21/12, 17,6 Ko) — challenge du tri de Junior, tri des fichiers non ouverts, noyau compilé (`build_core.py`, registre `NOYAU`, `COMMON`), piste I3 « 1 geste + 1 preuve », 5 décisions à trancher. Pistes externes vérifiées à la source.

## Méthode (workflow de Junior)
Un sujet à la fois ; vérifier dans le paquet, les runs et toutes les branches avant d'affirmer ; recherche ciblée datée ; proposer avec un test de réfutation ; Junior tranche ; consigner (decisions.md + journal + carnet) et pousser sur carnet-hark.

## Pour relancer les outils
1. V1.8 : dézipper Design_Governance_V1_GITHUB_R2026-11-25k.zip (branche claude/chat-session-bfv0no) dans /tmp/v18 (ou --v18 CHEMIN / DG_V18_SCRIPTS).
2. pip install playwright ; python3 -m playwright install chromium ; python3 -m playwright install-deps chromium.
3. Derrière un proxy : refs.py lit HTTPS_PROXY (identifiants compris) et ignore les erreurs de certificat.
5. Exemples : python3 porte.py fixtures/piege-mini-run-01.html --mode site ; python3 refs.py PAGE.html --ref https://... --ref https://...

## Prochaines étapes
0. Lire carte/tri-v18.md et trancher les 5 décisions (4 lignes au cœur ; REGISTRE/NIVEAU + `parcours.py leviers` ; D36 milieu ; I3 « 1 geste + 1 preuve » ; image-first palier 2). Rien n'est appliqué au cœur avant le oui de Junior.
1. Outillage complet (instrument unique au premier écran). LITE = 1,2× provisoire (D5). Pour les briefs d'app, préférer des références d'app (captures) aux landings : axes non comparables sur landings centrées.
2. Banc final D6, 3 bras (sans DG / V1.8 / DG amélioré), palier 1 : brief Run 26 + atelier vélo + un petit brief de retouche ; paires anonymisées, ≥2 juges sur le désirable (D28). Biais à noter : références landing 1440 px face à un écran d'app 390 px. Coût : trace .jsonl contre trace .jsonl pour chaque bras, y compris sans DG.
3. Les deux questions que seul le banc tranche : STANDARD tient-il ≤1,5× (D5) avec D34-D36 ? D36 bride-t-il une idée forte hors convention (« la ligne » de Run 26) ?
