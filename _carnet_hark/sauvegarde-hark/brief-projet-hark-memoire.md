---
id: projects/dg-777
type: project
---
# DG-777 (Design Governance)
- User's public GitHub repo: https://github.com/Palolo875/DG-777 (owner Palolo875). User stressed it has several branches, not just main.
- Branches as of 2026-12-20: main and DG-SCRATCH (V1 zip only), claude/chat-session-bfv0no (V1.8.0), carnet-hark (working notebook; resume point in _carnet_hark/REPRISE.md, decisions D0-D36).
- In the carnet, the user is called "Junior"; Junior decides on every proposal (one subject at a time, check all branches before asserting, propose with a refutation test).
- Access is read-only so far (no GitHub connection/token for pushing).
- Workflow doc "Notre workflow sur DG" (PDF, shared 2026-12-20): promise juste/désirable/prouvé; ideal before looking; map; one subject at a time; single decision register with source + refutation test; save on carnet-hark without touching DG; blind final bench (sans DG / V1.8 / DG amélioré), stop if DG amélioré doesn't beat the model alone.
- GitHub connected in Hark on 2026-12-20 (push possible).
- design-system-cible (zip shared 2026-12-20): earlier successor plan by another AI (Dec 6-15), docs only, EX-01..20, banc B1-B5; already absorbed into carnet-hark decisions.md ("Cible" column). My view: archive as source.
- Open offers (2026-12-20): update the workflow doc with mini-benches; tag each decision D0-D36 as measured fact vs hypothesis.
- 2026-12-21: Phase 0 applied (SKILL.md fixes + porte.py FINITION thousands check, D20 amended), commit 6af5770 local on carnet-hark (push blocked: GitHub connector disconnected). Critical triage written: `_carnet_hark/carte/tri-v18.md` — challenges Junior's triage, finishes triage of unopened files, finds V1.8's compiled core (`scripts/build_core.py`, `NOYAU`, `COMMON`), proposes I3 "1 geste + 1 preuve"; 5 decisions pending Junior. External leads verified at source (adamholter image-first, Taste Skill 2.6 quarter-size, AUV-Bench 24.7% exact diagnosis).
- 2026-12-22 05:05 WAT: 12/12 fiches closes (`coeur/fiches/`), index du cœur rebranché vers FICHE#section (D50), cœur 6 996 o. Banc étape 2 (2 bras, aveugle) : verdict Junior 04:00 = B > A (A témoin modèle seul, B DG amélioré) ; coût mesuré 4,6× vs plafond STANDARD 1,5×. Corrections après banc : porte.py texte masqué au premier écran bloquant, read_route FICHE#section, scipy dans preparer.sh ; C2 `controle.py`, C3 `MODE-EMPLOI.md` + `verif_mode_emploi.py`. En attente de Junior : C1 (contre-version sur signal fort), proposition STANDARD → 1,5× (`carte/proposition-standard-1-5x.md`, C1-C6 chiffrées), remesure du bras B seul sur feu vert. Source: `_carnet_hark/REPRISE.md` et `journal-projet.md` au commit 78e7455.
