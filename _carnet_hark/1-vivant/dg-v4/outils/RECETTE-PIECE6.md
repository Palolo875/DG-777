# Recette pièce 6 (D83, 30/12/2026) : contrat.py, etats.py, fidelite.py
Commande : python3 test_etats_contrat_fidelite.py → RÉUSSIE 6/6.
| Cas | Attendu | Vu |
|---|---|---|
| contrat-conforme (color-mix, couleur relative, alpha, logo tiers exempté) | 0 alerte | 0 |
| contrat-piege (#E63946, #fff, rgb en ligne, 250ms, DgPoliceAbsenteZz non chargée) | tout signalé | 11 alertes, dont « repli au lieu de DgPoliceAbsenteZz » |
| etats-bon | 0 échec | 7 RÉUSSI |
| etats-casse | chargement, erreur, sans-JS, mouvement, contenu long en échec | 5 ÉCHEC ; hors-ligne RÉUSSI (contenu resté lisible : conforme au critère) ; vide NON VÉRIFIÉ (ne lit pas __etat) |
| fid-livre-fidele (+ sections, image 400 px, titre réécrit essayé à part) | 0 alerte | charpente 0,002-0,011 |
| fid-livre-retreci (image forte en vignette) | alerte | charpente 0,31 / 0,41 ; image 2 % au lieu de 35 % |
Porte sur A6 et B6 (états branchés à la place de « NON SIMULÉ », jamais bloquants) : aucun bloquant ajouté. B6 garde son bloquant « menu absent », antérieur et réel. Contenu long : A6 déborde à 390 (p.prix, div.mouture) ; B6 passe.
Réglages tirés de la recette : contenu long = titres, paragraphes et listes doublés, hors nav, en-tête, pied, boutons et liens ; le mot très long ajouté d'abord faisait échouer A6 et B6 sur un cas artificiel, retiré. Seuils SEUIL_CHARPENTE 0,20 et image 60 % : tirés de 3 fixtures, non prouvés ailleurs.
Limites : contrat.py ne voit ni survol, ni focus, ni pseudo-éléments, ni dégradés ; etats.py juge « un repère », « un message », « une action » par des marques (aria-busy, role=alert, aria-live, bouton), pas par le sens ; l'état vide n'est vérifié que si la page lit __etat. Navigateur : Chromium (getPlatformFontsForNode est propre à Chromium).

## Réparations (D84, 30/12/2026 08h)
Réparations de Junior (vérité sur le rendu, planche_ecrans.py + cle.txt + choisi.html, alertes.md lu en phase 3 puis bulletin, noms de photos, consigne règles 6-8 et couts.md), plus trois corrections de Hark : vérité compte une fois un chiffre lu dans le HTML et le rendu (par largeur) et lit aussi le rendu de --avant ; le test de fidélité exige le code 0 (il passait quand l'outil plantait) ; test_reparations.py trouve le harnais dans 3-preuves. Recettes : test_reparations.py 16/16, test_etats_contrat_fidelite.py 6/6.
Vérité ancienne/nouvelle sur l'étape 6 : B6 identique (1 bloquant 2027, 4 mineurs, 25 passés) ; A6 0 → 1 bloquant : 2027 de la date calculée par JavaScript (premierSamedi), absente de donnees.md. Porte non touchée.
Restent ouverts : duel du juge non scripté ; chiffre affiché après un clic ou après 1,2 s non vu. Dépendances : playwright, chromium, numpy, pillow (le bac à sable peut être remis à zéro).
