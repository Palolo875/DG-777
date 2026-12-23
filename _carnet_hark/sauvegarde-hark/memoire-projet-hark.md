# Projet : Dépôt GitHub DG-777 (DG amélioré)
Goal: improve Design Governance (DG) V1.8 into "DG amélioré", proven on a blind bench vs model alone and V1.8. Repo https://github.com/Palolo875/DG-777 (public; GitHub connected 2026-12-20).
Branches: main/DG-SCRATCH (V1 zip), claude/chat-session-bfv0no (V1.8, zip R2026-11-25k), carnet-hark (living work, _carnet_hark/; never modify main/DG).
Rules:
- Start every session from _carnet_hark/REPRISE.md on carnet-hark (git fetch first). Local clone: /workspace/work/DG-777.
- Junior's workflow: one subject at a time; verify in package, runs and all branches; dated targeted research; propose in plain French with a refutation test; Junior decides; log in carte/decisions.md + journal-projet.md + carnet.md; push to carnet-hark.
- Never open Carnet_de_gout.md.
- Reply in French.
Push: git with credentials github, author Palolo875 <216696607+Palolo875@users.noreply.github.com>; V1.8 scripts extracted at /tmp/v18x/scripts (DG_V18_SCRIPTS); playwright installed in sandbox (may need reinstall).
Done 20/12 18h35: commit 988b76f (refs.py fixes, porte.py nested radii, compteur.py D5).
Done 18h45: commit f7d5547 (refs.py fond de page ≥80% + grid fallback; D5 amended LITE 1.2x provisional, bench jsonl vs jsonl).
Done 19h00: commit 809738a (medianes.py D16 + porte.py --seuils). Sandbox setup: decompose.py at /tmp/reverse2/, numpy+pillow.
Done 19h10: commit eeda1f7 (mesure.py shared first-screen instrument; tooling complete).
Done 19h20: commit d86c71e banc/palier1/preparer.sh + protocole.md (smoke test: 1 DG amélioré STANDARD run, brief Run 26). Junior runs it in Claude Code (quotas tight, économe mode); then I analyse results; step 2 = témoin modèle seul jsonl; then ITER retouche.
Later: bench D6 palier 1 (app Run 26, landing vélo type Run 25, petite retouche ITER, jsonl vs jsonl).
Junior often relays an external reviewer's feedback as pasted text; verify each claim in code before applying. Open offers: mini-benches every ~10 decisions; tag D0-D36 fact vs hypothesis.

Smoke test run in Hark 20/12 19h09 (commit a9646b4, banc/palier1/dg-hark/). Blind verdict 19h25 (1 AI judge relayed): Z (DG amélioré) > X (Run 26) >> Y (sans DG); key revealed, commit 1c0aac3. Candidate D20 check: homogeneous thousands separator (fr-FR toLocaleString skips 4-digit grouping). Offered: témoin sans DG run in Hark (declared counts); true D5 needs both arms in Claude Code; D28 needs Junior's own judgment. To fix in cœur: cost line must say 'non mesuré sans témoin'. Hark subagents see user context (Cameroon) → note as bias.

État 21/12 18h46 : origin/carnet-hark = 2c0432b (D0-D47, tri V1.8 clos lots 1-5, 5/12 micro-fiches dans coeur/fiches : brief, direction, i3-studio, charpente, sequence-sections ; reste 7 : donnees-micro, typo, etats-formulaire, techniques, media-image, atelier-finition, identite). Cœur 6 952 o. D47 : Z+I3 > Z, pas niveau studio ; pas de run sans témoin. Local resynced to origin; stale local commit 6af5770 kept on branch sauvegarde-6af5770 (not pushed). Sandbox lacks playwright/scipy (reinstall before tools).
21/12 19h10: sequence-sections v3 (5e7f3c8), donnees-micro v2 (993114a). Waiting on Junior: D48 brand-colour role A (add 'marque' to cœur + porte.py ROLES) or B (no role). Remaining 6 fiches: typo, etats-formulaire, techniques, media-image, atelier-finition, identite.
21/12 19h18: D48 = A (marque role, 1 teinte/page) commit 6a8f5b3; typo.md v2 commit 4893a38. Remaining 5 fiches: etats-formulaire, techniques, media-image, atelier-finition, identite. Asked Junior to confirm 3 additions in typo (grotesque neutre D47, app title = screen name D46, caps tracking) and go on etats-formulaire.
21/12 19h40: commit 43386a7 (D48 amended OKLCH ±15°, typo v3). Junior validated typo 3 additions; cœur frozen 6 994 o. Asked: micro-libellés/troncature → typo or etats-formulaire. Do not start etats-formulaire without Junior's go.
21/12 19h55: commit c517d73 (D49, typo micro-libellés, etats-formulaire v2). Remaining 4 fiches: techniques, media-image, atelier-finition, identite. Asked Junior: rewire cœur index to coeur/fiches/ now or after all 12 (index currently points only to V1.8 codes; cœur frozen 6 994 o).
21/12 20h20: commit 29dd056 (etats-formulaire v3 close, D50, techniques v2, D51 proposé print/présentation awaiting Junior). Index rebranch to coeur/fiches/ once after 12 fiches (D50). Remaining: media-image, atelier-finition, identite.
21/12 20h35: backup commit 31b869b + tag sauvegarde-2026-12-21-soir; _carnet_hark/sauvegarde-hark/ holds Hark-only files (raw tests, tri, blind-judgment boards, project notes). REPRISE.md now opens with 'État actuel' block. Branch sauvegarde-6af5770 pushed. D51 still awaiting Junior.
21/12 20h36: commits c843b52+c8ce770 (D51 validated, techniques v3 close, media-image v2). 10/12 fiches; remaining atelier-finition, identite. Next: atelier-finition on Junior's go.
22/12 23h15: synced to origin 8faafef (D0-D56+, 12/12 fiches, bancs étapes 2-4). Waiting Junior's blind P/Q ranking (banc/etape4/aveugle). Key file /workspace/work/d4 lost with sandbox; key reconstructible from HTML colours (do not reveal before verdict).
22/12 23h25: commits 63a8aee + REPRISE. Étape 4 verdict Q>P (blind Junior), P=Q (other). Cap: porte = socle, rest in reserve. Étape 5 proposed in banc/etape5 (music-school 3-step form, A5 then P5, 15 hors-porte checks); next on go: write verif_etape5.py + test on 2 trap pages before any run.
22/12 23h40: commit étape 5 instrument (verif_etape5.py + recette réussie). Waiting Junior's review of script+consigne, then go for run A5. Open: controls 3 and 10 are common practice not strict WCAG (Junior decides).
23/12 00h10: A5 run measured (commit above). Ask Junior: #11 WCAG spacing exception? #13 composite opacity? before P5 run.
23/12 00h25: étape 5 closed without P5 (A5 12/12, porte 0 bloquant). Next: Junior picks a more discriminating brief or other lever.
23/12 00h55: chantier B done (commit above). Waiting Junior: D57, 11 pépites/garde-fous icones+mouvement, recettes.md exploitation, étape 6 proposal (then write neutral-relevés script + recette before run).
