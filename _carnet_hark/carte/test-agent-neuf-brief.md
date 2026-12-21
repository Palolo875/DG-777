# Test de l'agent neuf — brief.md v0 (2026-12-21 09h10, garde-fou 7 de D42)
Sous-agent sans contexte, une section seule par situation. Situations : 1 accueil covoiturage étudiant (external-start) ; 2 premier écran 390 (premier-objet) ; 3 boulangerie « Chez Tonton », Bafoussam, sans prix ni photos (contenu-exemple) ; 4 confirmation de virement « audacieuse et spectaculaire » (fort-enjeu).

## Résultat
- Gestes : appliqués juste dans les 4 cas (TRUTH sans chiffres inventés ; objet de preuve codé + action visible à 390 ; contenu d'exemple marqué, emplacement-photo, action gardée ; écran bancaire conventionnel, montant, référence, recours).
- Verdicts : external-start À REPRENDRE ; premier-objet À REPRENDRE ; contenu-exemple À REPRENDRE (léger) ; fort-enjeu AUTONOME avec réserve.

## Défauts relevés (cœur relu : définit LITE, STANDARD, DIRECTION, modale ; pas le reste)
1. Jargon V1.8 importé avec les mots exacts : ITER (mode qui n'existe plus chez nous), fast path, support, tension, scène, parti, ancrage, réemploi, foyer, signature.
2. « tient les décisions » : écrire, annoncer ou garder en tête ?
3. FINISH lu comme « avant le premier rendu » (l'ordre est un ordre de priorité, pas de construction ; le texte ne le rend pas évident).
4. `--in-frame SÉLECTEUR` sans outil ni commande ; « convertis ensuite » sans « avant » ; « Retour si » sans destination ; renvois vers des fiches non résumées.
5. Frontière floue entre « contenu plausible marqué » (CNT-01) et « un élément que le brief ne donne pas reste inconnu » (CFT-01).
6. Un lien tel: fonctionnel vers un numéro d'exemple peut appeler un inconnu.
7. fort-enjeu : part d'expression permise ; quoi dire à la personne qui demande du spectaculaire.

## Test v1 (09h21, cœur + section)
Verdicts : external-start À REPRENDRE ; premier-objet À REPRENDRE ; contenu-exemple À REPRENDRE (léger) ; fort-enjeu AUTONOME. Le jargon n'est plus relevé.
Défauts restants → corrigés en v2 : place de l'arbitrage (étape Décider + checkpoint, plus « avant le premier code ») ; faux réalisme et dashboard décoratif définis ; renvois avec chemin de fichier ; check_render.py avec --widths 390,1440 ; droits et rôle d'image déclarés dans la réponse ; adresse et téléphone d'un lieu réel jamais inventés, « à fournir » ; offre = produits courants du métier ; effet permis/interdit en fort-enjeu.
Non corrigés (hors fiche) : récapitulatif avant envoi vs reçu (bifurcation : la règle de question du cœur s'applique) ; champs obligatoires d'un reçu bancaire (relève d'etats-formulaire).

## Test v2 (09h33, cœur + section, + cas 3b démo fictive « Gombo »)
Verdicts : external-start AUTONOME ; premier-objet À REPRENDRE (léger) ; contenu-exemple À REPRENDRE ; fort-enjeu AUTONOME.
Corrigé en v3 : règle de question du cœur nommée ; check_render limité au test --in-frame, porte.py reste la porte ; bouton sans destination déclare sa limite ; Signal élargi au produit fictif ou démo ; action « à fournir » visible sans lien ; statut de virement inconnu → état le plus prudent (D45 à valider).
Non corrigé (hors fiche ou jugement) : image générée pour un produit fictif (media-image) ; accroche d'ambiance (« pain chaud chaque matin ») exemple ou trait réel ; canal WhatsApp ; devise et ordres de prix locaux.
Constat : chaque test trouve de nouvelles questions, de moins en moins bloquantes (v0 : 3 à reprendre ; v1 : 3 ; v2 : 2 légères). Proposé : arrêter quand un test ne relève plus rien qui change l'artefact dans le périmètre de la fiche.

## Test v3 (09h42, règle d'arrêt D45 donnée à l'agent ; cas 4 remplacé par un accès à un dossier médical)
Verdicts : premier-objet AUTONOME ; fort-enjeu AUTONOME (D45 généralisé bien appliqué hors banque) ; external-start et contenu-exemple : une devinette chacune dans le périmètre.
Corrigé (dernière passe, sans retest, règle d'arrêt D45) : la modale reste sur la planche comme version refusée, TRUTH vaut pour les 4 esquisses ; démo fictive : photos en emplacement, ou image générée marquée (media-image).
**brief.md validée comme modèle des 11 fiches.** contenu-exemple à 2 044 o : au plafond, rien de plus.
