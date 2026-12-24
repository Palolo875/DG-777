# Projet : Dépôt GitHub DG-777

Goal: help Helios (« Junior » in the carnet; GitHub login Palolo875) improve Design Governance (DG) on https://github.com/Palolo875/DG-777. Conversation in French.

Access: GitHub connector; Hark App installed on Palolo875 (all repos), read + write. Load _system/github-cli.
Branches: main (DG V1.8, never touch), DG-SCRATCH, carnet-hark (all our work, under _carnet_hark/), claude/chat-session-bfv0no (V1.8 zip: Design_Governance_V1_GITHUB_R2026-11-25k.zip).

## How to resume (ALWAYS first)
- Work also happens in other sessions. Before any status answer: clone/pull carnet-hark and read _carnet_hark/REPRISE.md (top « Point du … ») and the tail of _carnet_hark/journal-projet.md.
- Registre: _carnet_hark/carte/decisions.md (D0-D46 as of 21/12 14h). Cœur: _carnet_hark/coeur/SKILL.md (≤ 7 Ko). Fiches: _carnet_hark/coeur/fiches/. Outils: _carnet_hark/coeur/outils/ (porte.py, refs.py, oeil.py, mesure.py, medianes.py, compteur.py, fiches.py, couverture.py). Tag sauvegarde-2026-12-21.
- V1.8 for tools: unzip the zip to /tmp/v18. Playwright+Chromium: pip install playwright; playwright install chromium; install-deps.

## Method (Junior's workflow)
- One subject/fiche at a time; verify in the package before claiming (workflow step 4); Junior decides; writes/pushes only on explicit request.
- After each decision: decisions.md + journal-projet.md (+ carnet.md) on carnet-hark, with time, then push.
- Fiches: model brief.md — Signal/Geste/Condition/Source, ≤ 2048 o per section, fiches.py exit 0, jargon V1.8 clarified (D44), sentences absent from V1.8 marked (Dxx), coupes in carte/coupes-<fiche>.md, test agent neuf (sub-agent, cœur + one section) max 2 tests, last pass without retest (D45), log in carte/test-agent-neuf-<fiche>.md.

## State / next (21/12 ~14h)
- Done fiches: brief.md (model), direction.md v2 (D46), i3-studio.md v2 (c370de2, 21/12 14h). Cœur gap noted twice: « modale », « marqueur de vague » undefined for a fresh agent.
- 21/12 15h00 charpente v3 + sequence-sections v2 done; next donnees-micro. 14h45 charpente v2. 14h40 D47: Z + I3 verdict B > A (key revealed), porte 4e tour refusé, cœur defs done (6952 o). Next: 9 fiches, charpente first; keep pépites clavier/mouvement/optique for etats-formulaire, techniques, atelier-finition; CONVERGENCE review before 2027-01.

Detailed history of past sessions: memory/journal-hark-dg.md.
- 22/12 15h10 (7dc7432): D55 plancher désirabilité (traces.md Références/Typo/Capture, controle.py --niveau/--traces, test_controle_traces.py 15/15) + D56 (STANDARD ≤ 2× durée, compteur.py). Cœur 6 998 o. Waiting Junior contre-relecture + feu vert for étape 2 (one B run, web allowed, blind planche A/B2/B3, key after verdicts).
- 22/12 15h25 (6e2aa3a): contre-relecture D55/D56 integrated (constat concret, --niveau default standard, tokens control); traces 18/18; still waiting feu vert étape 2; open: typo absence refusée?
- 22/12 15h25 (271543c): étape 3 run done, consigne reconstruite banc/etape3/consigne.txt; new B 29 calls/7.85 min = 6.5x durée → échec sur le coût. Planche X/Y/Z pushed; KEY in /workspace/work/b4/cle-etape3.txt (not pushed until verdict); new B relevés (refs Honeydue/Spendee/Splitwise App Store, Figtree, constat) to push with key.
- 22/12 15h50 (7d5d7dc): étape 3 verdict Z>Y>X = nouveau B > B2 > A; key pushed; cost breakdown in banc/etape3/RESULTATS.md (refs 29% incl 91s parcours.py references timeout; œil same agent 13%). Next: Junior decides cost levers / fresh témoin A with web.
- 22/12 20h56: témoin A frais 19 appels/2,43 min; B3/A = 3,2× durée → échec coût; backlog projection rythme (fixes vs variables). Next: Junior decides.
- 22/12 22h05: planche M/N (B3 vs A frais) pushed banc/etape3/aveugle-A-frais/; KEY /workspace/work/c4/cle-planche-A-frais-B3.txt not pushed until Junior's verdict.
- 22/12 22h10: Hark's non-blind opinion sent M > N (key M=A_frais, N=B3, not revealed); waiting Junior's blind verdict on M/N, then push key /workspace/work/c4/cle-planche-A-frais-B3.txt.
- 22/12 22h27 (e911dc7): Junior verdict M > N non aveugle (M = A frais); key pushed. Proposed bras « modèle seul + porte » (M.html, porte.py bloquants only, no cœur/fiches/web, consigne to freeze in banc/etape4/consigne-porte.txt); asked Junior which 2 accessibility defects of M. No run until feu vert.
- 22/12 22h45: étape 4 bras porte réussi (59.7 s, 10 appels, 1.4× with A frais); planche P/Q, KEY /workspace/work/d4/cle-planche-etape4.txt not pushed.
- 22/12 23h15 (8faafef): sauvegarde à jour (sauvegarde-hark/bancs-locaux-2026-12-22, brief+journal Hark), tag sauvegarde-2026-12-22-soir; REPRISE point 23h15 with exact resume steps. P/Q key still local only.
- 23/12 23h58: repo read (public clone, GitHub connector disconnected → reconnect before push). Head b4938ba: D62 plan (carte/plan-d62-2026-12-23.md), étape 1 done (e139766), next étape 2 porte.py focus 2.4.11; banc 7 not launched. Étape 6: A6 > B6, B6 4.76×.
- 24/12 00h20 (44757fd): D62 étape 2 done (porte.py focus 2.4.11 bloquant, fixtures focus-masque/visible, 33 fixtures unchanged, +54 ms). Next étape 3 backlog porte. 1.4.11 (plan table) not yet done. Test harness: /tmp/banc_fix.sh runs porte on all fixtures (--mode site).
- 24/12 00h37: D62 étape 3 pushed (backlog porte + releves vendus). Next étape 4 détecteur v0.
- 24/12 00h55: D62 étape 4 pushed (detecteur.py; marge default, 4 en --essai; RECETTE-DETECTEUR.md). Next étape 5 texte. Open for Junior: kit values on A frais = défaut?
- 24/12 02h20: dc1141f réserve composition-finition; 2nd commit clôture étape 4 (meta --mode site; 1 500 + foyer unique écartés). Next étape 5 (charpente, écriture, contrat de style).
- 24/12 02h45: D62 étape 5 pushed (charpente v4, écriture, promesse). Next: banc 7 only after Junior OK + daily limit check.
- 24/12 02h50: banc 7 prepared dry (banc/etape7/GRILLE.md; lots: 1 dashboard Mbolo, 2 ébénisterie, 3 finance; F=frontend-design 719bc4d Apache). Lot1 dirs ready /workspace/work/e7/l1; keys hors dépôt /workspace/work/e7/hors-depot. Waiting Junior: validate briefs + Coupes D62b, feu vert lot 1.
