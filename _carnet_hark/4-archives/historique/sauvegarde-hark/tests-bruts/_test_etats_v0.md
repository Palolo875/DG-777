# Test agent neuf — fiche etats-formulaire v0 (lu : la fiche + SKILL.md, rien d'autre)

1. etats — « Mes transferts » : états gardés : chargement (squelette), vide, erreur réseau, contenu long, données sensibles (montant, n° masqué). Envoi non confirmé = badge « En traitement » + texte « L'opérateur n'a pas encore confirmé » + action « Actualiser / Contacter le support », jamais vert. Preuve au clic sur l'envoi, pas à l'état initial.
AUTONOME — « l'état le plus prudent, non confirmé (« en traitement »), jamais un succès ». Réserve : `check_render.py` « (paquet V1.8) » introuvable sans ouvrir V1.8 → dire où est l'outil.

2. accueil-vide — budget couple : premier lancement = état vide conçu (« Vos dépenses communes apparaîtront ici » + bouton « Ajouter une dépense »). Pour le client, à côté, un état rempli marqué « Exemple ». Prénoms neutres, pas Léa & Malik.
À REPRENDRE (léger) — « Aucun des deux ne gagne par défaut » : deux = vide/rempli ou objet/promesse ? Les deux paires précèdent. Correction : « Entre objet concret et promesse, aucun ne gagne par défaut. »

3. troncature — carte 390 px : montant « 1 245 750 FCFA » (U+00A0) jamais coupé, passe à la ligne ; payeur « Marie-Christelle Ngo Bassong » à la ligne. Libellé marchand en `line-clamp: 2`, texte entier dans le détail.
À REPRENDRE (léger) — « nom de la personne » : le libellé du marchand (« Supermarché Mahima… ») est-il critique ? J'ai deviné secondaire. Correction : ajouter « le libellé d'une transaction est secondaire, sauf s'il est seul à l'identifier ».

4. saisie-erreur — 4 champs étiquetés `<label for>`, `inputmode="decimal"`, « Payé par » prérempli (« ne se redemande pas »). « 12,5k » : j'interprète 12 500 FCFA et l'affiche sous le champ, sinon message près du champ + saisie conservée.
À REPRENDRE (léger) — la fiche ne dit rien de la tolérance de format ; « l'erreur s'annonce » (aria-live ?) non défini. Correction : « Accepte les formats courants (espaces, virgule, k) et montre la valeur comprise ; refuse seulement l'ambigu. »

5. clavier-focus — modale : `aria-modal`, focus piégé, Échap, retour au bouton d'origine ; + engagement : confirmation qui nomme la conséquence (« les dépenses des deux comptes seront effacées »). Bascule Mois/Semaine/Année : `tablist` aux flèches, graisse constante.
À REPRENDRE (léger) — « radiogroup ou tablist » sans critère ; focus initial d'une modale destructive non dit ; « sans délai sous prefers-reduced-motion » : délai de quoi ? Correction : « tablist si la vue change le contenu, radiogroup si c'est un filtre ; focus initial sur Annuler. »

6. engagement — « 2 000 FCFA/mois » affiché dès l'offre et date de fin d'essai visible ; « Plus tard » aussi visible que « Essayer » ; aucune case précochée ; « Résilier » en 1-2 écrans, pas plus long que l'inscription. Démo : paiement marqué simulé. Mode STANDARD + œil séparé (flux sensible).
AUTONOME — « résiliation par un parcours plus long que l'inscription » couvre. Manque léger : rien sur l'essai (date de fin, renouvellement auto, rappel) → ajouter « Essai : date de fin et passage payant dits avant l'accord. »

7. mobile — comparaison directe : tableau gardé, première colonne figée, 3 formules en colonnes à 390 px ; défilement interne annoncé si nécessaire. Graphique : squelette à la hauteur finale pendant 2 s. Cibles 44 px sur « Choisir ».
À REPRENDRE (léger) — « défilement horizontal annoncé » contre « tient à 320 px de large sans défilement horizontal » : page ou bloc ? Correction : « la page ne défile pas ; seul le tableau peut défiler, annoncé. »

## Bloquant de renvoi (hors situations)
L'index du cœur ne mène pas à cette fiche : « état manquant→SAVOIR/STATE/États,SAVOIR/CONTEXT/Accessibilité » et « formulaire→SAVOIR/CONTEXT/Accessibilité » renvoient à des codes, pas à `fiches/etats-formulaire.md`. Un agent neuf ne la trouve pas → À REPRENDRE (bloquant) : ajouter la fiche dans l'index (`etats, saisie, clavier, engagement, mobile→fiches/etats-formulaire`).

## Jargon / mots non définis
« check_render.py », « paquet V1.8 », « porte », « réserve », « transformation », « s'annonce », « issue claire », « l'espacement équivalent », « read_route.py CODE », « SAVOIR/STATE/États ». Homonyme piège : « la modale » = réponse que toute IA ferait (cœur) vs boîte de dialogue (fiche).

Verdict : fiche applicable seule sur 7/7 cas avec 5 réserves légères ; seul bloquant, l'index du cœur n'y renvoie pas.
