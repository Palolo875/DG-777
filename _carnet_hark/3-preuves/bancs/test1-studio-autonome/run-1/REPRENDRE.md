# Test 1, run 1 : où on en est et comment reprendre (31/12/2026, 23h20 heure de Douala)

## État
- Seul le brief **Kola & Fils** a été joué jusqu'au bout. Arrêt décidé par Junior après Kola (D126) : coût jugé conséquent.
- Atelier et tableau de bord : wave 1 (A et toute-IA) et phase 1 de B faites ; étape du choix préparée, jamais lancée. Aucun autre lancement.
- Kola : bras B fini (phases 1 à 4, bulletin.md, 0 bloquant, 0 alerte au contrôle final). Bras A : 4 bloquants d'accessibilité (`controle.py --mode simple`).
- Coût Kola (durée, span des outils par session, même mesure pour les deux bras) : A 14,64 min ; B 45,97 min (19 agents, toute-IA 15,07 compris). Ratio 3,14 > 3 : **garde de coût manquée**, Kola ne peut pas être gagné par DG (D119).
- Quota : 19,8 % (21h13) → 40,2 % (22h27). Kola ≈ 12 points pour le bras B après la phase 1.
- Verdict : juges machine Grok 4.6 rendus (deux ordres) ; verdict aveugle de Junior en attente au moment de cette sauvegarde. Les pages, la clé et les avis sont publiés ici après son verdict seulement (l'aveugle l'exige).
- **Kola tranché** (1/1/2027) : aveugle levé, Junior et les deux juges machines préfèrent Y (A, modèle seul) ; DG perd, test 1 clos à 0/1 brief (D127). Voir [kola/RESULTAT.md](kola/RESULTAT.md).
- **Bras V1.8 sur Kola** (1/1/2027, D128) : mode DIRECTION, sans génération d'images ; aveugle levé, les deux juges machines préfèrent P (A, modèle seul) à Q (V18) ; Junior, en avis informé, trouve V18 la plus juste des trois mais non livrable ; 2 bloquants, V18 ne gagne pas. Voir [kola-v18/RESULTAT.md](kola-v18/RESULTAT.md).

## Où sont les travaux
- Machine de l'agent Review : `/workspace/test1/` (un dossier par brief : source/, A/, toute-ia/, B/ ; clé aveugle `secret/cle.json` ; verdict `verdict/kola/`).
- Copie de secours : stockage permanent du bot Review, `sauvegardes/` (`t1.part.aa` + `t1.part.ab`, voir LISEZ-MOI.txt ; `cat t1.part.* > t1.tgz && tar xzf t1.tgz -C /workspace`).
- Coûts ligne à ligne : `couts.tsv` (identifiants des agents Grok Build), quota : `quota.log`.
- Défauts trouvés : `defauts-harnais.md`.

## Pour reprendre un brief (atelier ou tableau de bord)
1. `source /workspace/audit-dg/venv/bin/activate` ; harnais : `_carnet_hark/3-preuves/bancs/etape11-chemin-studio/`.
2. Choix : un agent neuf par dossier de `B/oeil/choix/libre` et `B/duels-choix/*/agent-*`, puis `sans-personne.py clore-choix B`.
3. Phase 2 (constructeur neuf, archive du dossier B), `verifier-phase.sh B 2`.
4. Critique 1 : `preparer-critique B 1`, œil appel 1, `oeil.py figer`, même agent appel 2, `clore-critique B 1`.
5. Phase 3, puis `poser-duel B 1 --nature reparation|gout` et `trancher-duel ...` AVANT `verifier-phase.sh B 3`.
6. Phase 4 : à chaque duel de finition, deux juges neufs puis `finition.py . trancher` (lien `/tmp/run` si besoin), puis `verifier-phase.sh B 4`.
7. Gardes : `controle.py` sur copies de A et B ; coût via `CloudAgent dump` + `duree.py`.
8. Verdict : `aveugle.py envoyer`, deux juges Grok 4.6 via `duel.py poser --brief "<texte>"`, Junior à l'aveugle, `aveugle.py reveler` après.
