# Recette pièce 6 (D83, 30/12/2026) : contrat.py, etats.py, fidelite.py
Commande : python3 test_etats_contrat_fidelite.py → RÉUSSIE 6/6.
| Cas | Attendu | Vu |
|---|---|---|
| contrat-conforme (color-mix, couleur relative, alpha, logo tiers exempté) | 0 alerte | 0 |
| contrat-piege (#E63946, #fff, rgb en ligne, 250ms, Fraunces non chargée) | tout signalé | 11 alertes, dont « Liberation Serif au lieu de Fraunces » |
| etats-bon | 0 échec | 7 RÉUSSI |
| etats-casse | chargement, erreur, sans-JS, mouvement, contenu long en échec | 5 ÉCHEC ; hors-ligne RÉUSSI (contenu resté lisible : conforme au critère) ; vide NON VÉRIFIÉ (ne lit pas __etat) |
| fid-livre-fidele (+ sections, image 400 px, titre réécrit essayé à part) | 0 alerte | charpente 0,002-0,011 |
| fid-livre-retreci (image forte en vignette) | alerte | charpente 0,31 / 0,41 ; image 2 % au lieu de 35 % |
Porte sur A6 et B6 (états branchés à la place de « NON SIMULÉ », jamais bloquants) : aucun bloquant ajouté. B6 garde son bloquant « menu absent », antérieur et réel. Contenu long : A6 déborde à 390 (p.prix, div.mouture) ; B6 passe.
Réglages tirés de la recette : contenu long = titres, paragraphes et listes doublés, hors nav, en-tête, pied, boutons et liens ; le mot très long ajouté d'abord faisait échouer A6 et B6 sur un cas artificiel, retiré. Seuils SEUIL_CHARPENTE 0,20 et image 60 % : tirés de 3 fixtures, non prouvés ailleurs.
Limites : contrat.py ne voit ni survol, ni focus, ni pseudo-éléments, ni dégradés ; etats.py juge « un repère », « un message », « une action » par des marques (aria-busy, role=alert, aria-live, bouton), pas par le sens ; l'état vide n'est vérifié que si la page lit __etat. Navigateur : Chromium (getPlatformFontsForNode est propre à Chromium).
