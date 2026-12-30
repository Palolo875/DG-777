# Recette pièce 8 · œil neuf (D86, 30/12/2026)
Zéro run d'agent ; navigateur local (Playwright, Chromium).

- test_oeil.py 15/15 : le dossier de l'agent ne contient que des images et consigne-libre.md ; gros plans (ALERTE et QUESTION, pas BLOQUANT) et consigne-questions.md attendent hors du dossier ; la raison d'une ALERTE est tue, la QUESTION est posée ; tranches 8 au plus par largeur, page longue signalée ; figer sans libre.json = code 2 ; second gel refusé (4) ; libre.json réécrit après le gel = critique refusée (4) ; libre et questions comptés à part ; témoin SAME-AUTHOR ; page absente = panne (2).
- test_duel.py 19/19 : deux dossiers d'agents, lettres différentes, agent 1 ancienne d'abord, agent 2 nouvelle d'abord, clé hors des dossiers ; juge éprouvé : gagne deux fois = gardée, avis qui change ou égalité = ancienne ; juge non éprouvé : goût = ancienne ; réparation gardée si défaut cité + rien hors zone (même déclaré) + aucun bloquant introduit, sinon ancienne ; juge éprouvé qui préfère l'ancienne deux fois = ancienne ; choix D82 : B gardé, juge recalé = A, B et C non départagés = A.
- epreuve.py preparer : 8 paires (16 dossiers), 12 pages plantées, 6 réelles (36 dossiers critique + témoin), 0 panne, 8 min 35 s, 63 Mo hors dépôt. Mutations vues sur capture (deux foyers, hiérarchie plate, rythme cassé sur A6).
- epreuve.py noter sur réponses simulées : accord 6/8 → OUI ; rappel 10/18 = 56 % → NON ; statut recale ; un bloquant introduit à l'effet → recale. Compte du rappel vérifié à la main.
- Recettes déjà en place rejouées, toutes vertes : controle, fini, reparations, etats_contrat_fidelite, verite, portee, amplitude, sujet.

Limites : le juge n'a jamais été lancé (épreuve à jouer, feu vert et quota) ; pages plantées par CSS, défauts grossiers ; pas de gros plans sur l'épreuve (préparée sans tribunal).
Sandbox remis à zéro : Chromium demande libatk et sept autres bibliothèques, récupérées sans root par `apt-get -o Dir::State=/tmp/apt/state -o Dir::Cache=/tmp/apt/cache download …`, `dpkg-deb -x` vers /tmp/libs, puis LD_LIBRARY_PATH.
