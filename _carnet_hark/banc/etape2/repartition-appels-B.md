# Répartition des appels du bras B (DG amélioré), banc étape 2 — sans nouveau run
Source : banc/etape2/B/trace.jsonl (25 appels shell tracés) ; 32 appels déclarés → 7 non tracés (lectures de fichiers par l'outil de lecture, hors traceur).

| Poste | Appels tracés (n°) | Dont gaspillage corrigé le 22/12 |
|---|---|---|
| Orientation (SKILL.md, dossier, données) | 1 (1) | |
| Routage et fiches | 4 (2-5) | 2 : n° 2 = read_route.py ×5 sur FICHE#section (code 1, un seul appel shell) ; n° 3 = rattrapage --help/--trouver → greffon read_route FICHE#section |
| Découverte des outils | 4 (6, 13-15) | 3 : n° 13-15 = grep pour trouver le format de --assert → aide de porte.py --assert écrite |
| Références (téléchargement + refs.py) | 2 (7, 18) | |
| Typo (polices, comparaison sur le vrai titre) | 3 (8-10) | |
| Construction et retouches (dont parcours typo) | 4 (11, 12, 16, 17) | |
| Mesure (medianes.py, porte.py) | 2 (19, 20) | |
| Œil séparé | 3 (21-23) | 2 : n° 22-23 = diagnostic de l'échec (scipy absent pour regard.py) → preparer.sh installe scipy |
| Contre-version | 1 (24) | |
| Livraison (checkpoint) | 1 (25) | |
| **Total** | **25** | **7** |

Estimation après purge : ≈ 18 tracés (≈ 25 déclarés), soit ≈ 3,6× le témoin (7) au lieu de 4,6×. Le reste n'est pas du bruit : références (2), comparaison typo (3), contre-version (1), mesures (2) — c'est le plancher STANDARD à mesurer au prochain run avant de toucher D5.
