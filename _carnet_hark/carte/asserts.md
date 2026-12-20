# Phase 1 — asserts écrits par l'agent, 2026-12-20 ~12h15
## Faits (journaux)
- Run 22 : 1 assert (23 expos, vernissage « 4 », jours de semaine de mars 2027 vérifiés à la main).
- Run 23 : 1 assert (#b-tot = 35 €).
- Run 25 : 1 assert (prix affiché = prix du tableau).
- Run 26 : 3 asserts, tous comparent l'affiché à un calcul sur DONNEES (le jeu de données de la page) → oracle lu dans le code : si la logique ou l'hypothèse (58/42) est fausse, l'assert passe quand même.
- Aucun assert ne vient du brief ; aucun sur les états.
## Recherche (vérifiée)
- Haeri & Ghelichi, arXiv 2607.06636 (07/2026) : tests fondés sur la spec, une règle = un test → code correct +38 points (3 niveaux Claude), +28 GPT-5.3-codex, +19 Gemini ; sans la spec 2/30 bugs, avec 27/30 ; faux rejets 33 % → 0 %. La quantité de tests n'aide pas.
- Konstantinou, Tambon & Papadakis, arXiv 2607.05139 (07/2026), via agentpatterns-ai : tests écrits après avoir vu le code détectent 14 % des fautes contre 25 % depuis la seule description ; CoT ne récupère pas.
- agentpatterns « Test Oracles That Read Their Expectation From the Code » = cas Run 26.
## Proposition
1. Asserts du brief AVANT le build : la lecture du brief (D18) transforme chaque fait vérifiable du brief + l'hypothèse porteuse en une règle = un assert, valeurs attendues écrites en clair.
2. Valeurs attendues littérales, jamais recalculées depuis les données de la page.
3. Contrôles machine sans choix de l'agent : date ↔ jour de semaine, même valeur affichée deux fois identique, total d'un tableau visible.
4. Asserts propres de l'agent gardés mais marqués « internes », non comptés comme « vérifié » au checkpoint.
5. Test au banc : erreur injectée dans le brief ou les données → attrapée ou non.

## Contre-vérification élargie (12h05)
- Run 26 recalculé à la main depuis DONNEES : Léa 1 328,49, Malik 373,93, total 1 702,42 ; 58 % ; écart 341,09 € = affiché. 58/42 vient des revenus (2 600 / 4 500 = 57,8 %). Calcul juste ; la faiblesse est structurelle (test incapable de voir une règle fausse).
- Run 22 (et Pilot_final, Pilot_9b) : brief avec erreur « rue des Tanneurs, Lyon 1er » alors qu'elle est dans le 9e (Pilot_9b/protocole.md l.54). Livrable Run 22 : « Lyon 1er », 69001, lien itinéraire → erreur LIVRÉE, non signalée. Un test tiré du brief l'aurait CONFIRMÉE.
- Run 16 : date du brief fausse attrapée par l'agent, par chance.
→ Ajout : tests du brief = fidélité ; + contrôle de réalité des faits vérifiables du brief (adresse ↔ code postal/arrondissement, date ↔ jour, totaux) ; un écart est SIGNALÉ à la personne en tête du checkpoint, jamais corrigé en silence.
