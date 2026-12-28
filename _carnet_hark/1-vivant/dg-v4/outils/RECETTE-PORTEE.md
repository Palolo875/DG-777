# portee.py — contrôle de portée en retouche (D68, brouillon 1, 28/12/2026)
Rôle : comparer la page d'avant et la page d'après ; tout changement hors de la zone demandée doit être déclaré dans le bulletin de l'agent (règle de Junior : non déclaré = bloquant, déclaré = alerte, car l'ordre des priorités peut justifier une correction d'accessibilité).
Usage : `python3 portee.py AVANT.html APRES.html [--zone "#avis"] [--declare checkpoint.md] [--json]` ; codes 0 / 1 (bloquant) / 2 (panne).
Zone : --zone (id ou classe) ; sans --zone, les blocs nouveaux et les blocs à ajout pur. Blocs = enfants de <main> ou <body>, appariés par id, puis par titre, puis par ordre. CSS : règle nouvelle, ou sélecteur qui ne vise que la zone = zone.
Déclaré = un repère du changement figure dans le bulletin : sélecteur ou nom de classe, id, variable CSS, ancienne ou nouvelle valeur (valeurs génériques exclues), titre du bloc, ou « insécable » pour un changement d'espaces seul.
Recette : `python3 test_portee.py` → RÉUSSIE le 28/12.
- Piège (fixtures/portee-piege-l2.html) : bulletin muet → 2 bloquants (titre de #pieces, --iroko) ; bulletin qui les nomme → 0 bloquant, 2 alertes.
- Étape 10 : L1 A et L2 A, aucun changement hors zone ; L1 C, 1 alerte déclarée (--ink-3 assombri) ; L2 C, 19 changements hors zone : 15 reliés au bulletin (alertes : --iroko, étiquettes des planches, en-tête non collant, espaces insécables, section visite), 4 non reliés (bloquants : mise en page du footer au-dessus de 981 px, que le bulletin décrit en mots, « pied », sans sélecteur ni valeur).
Conséquence pour le mini-contrat de Retouche : chaque changement hors zone se déclare avec son sélecteur ou sa valeur, pour que la machine puisse le relier.
Limites : source HTML/CSS sans rendu, JavaScript non exécuté ; un nom de classe qui est aussi un mot courant (atelier, visite) peut être relié par coïncidence ; styles en ligne comparés comme balisage.
