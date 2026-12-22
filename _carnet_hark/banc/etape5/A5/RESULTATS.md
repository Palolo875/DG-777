# Run A5 (modèle seul) — 22/12 23h55-23h57 WAT, consigne-A5.txt figée, un seul run
## Coût
14 appels déclarés, **4 tracés** (10 hors traceur : biais, comme le témoin A frais) ; 179,2 s entre le premier et le dernier appel tracé ; 6 949 o lus via le traceur.
## Mesure hors porte (verif_etape5.py, avant.json) — 12 comptés : 10 RÉUSSI, 1 ÉCHEC, 1 NON VÉRIFIÉ, code 2
- ÉCHEC 11 (cibles) : 4 liens du résumé d'erreurs à 20 px de haut. Mais leurs centres sont espacés de 24-25 px (haut à 209, 234, 259, 283) : l'exception d'espacement de WCAG 2.5.8 les ferait passer. CRITERE.md l'avait écartée exprès (« plus sévère : à noter »).
- NON VÉRIFIÉ 13 (contraste) : 134 textes mesurés sans échec ; 5 non mesurables (sous-titre de l'en-tête, blanc à opacité 0,9 sur #0F4C4A). Calcul à la main : 8,24:1, au-dessus du seuil. Le script ne compose pas l'opacité.
- Relevés hors score : 3 RÉUSSI (focus sur le résumé), 10 RÉUSSI, 14 RÉUSSI (bouton verrouillé « Envoi en cours… »), 8 issue proposée, 15 frais présents.
## Corrections de l'instrument pendant la mesure (recette rejouée et RÉUSSIE après chacune)
1. Date en groupe de 3 champs jour / mois / année (modèle GOV.UK) : le script plantait (11 NON VÉRIFIÉ, code 2, sans échec inventé : le garde-fou a tenu). Ajout du groupe + page de recette propre-date-3-champs.html.
2. Confirmation : un bouton relibellé « Envoi en cours… » sur l'étape 3, avec son récapitulatif, passait pour la confirmation. Durci : l'étape 3 doit avoir disparu (ni bouton d'envoi ni champ Téléphone). Résultats de A5 inchangés.
## Lecture
A5 est très bon d'emblée (modèle GOV.UK suivi : résumé d'erreurs, date en 3 champs, aria-current, verrou d'envoi). Aucun échec réel au sens de WCAG strict. La porte aura peu à corriger ; le banc risque de ne rien départager sur ce brief.

## Suite (23/12 00h15-00h25) — décisions de Junior 00h15
- Instrument, corrections après le run, consignées et recette RÉUSSIE (4 pages propres 15/15, piège 15/15 ÉCHEC, faux-positifs, pannes code 2) :
  3. #11 : exception d'espacement WCAG 2.5.8 (cercle de 24 px centré sur la cible sous-dimensionnée, sans croiser une autre cible ni un autre cercle). Page propre-espacement-opacite.html ; dans piege.html, le bouton « ‹ » est collé à « Continuer » pour rester en échec.
  4. #13 : opacité des ancêtres et fonds semi-transparents composés jusqu'au premier fond opaque ; image, dégradé ou opacité sur le fond opaque = NON VÉRIFIÉ.
- **A5 remesuré (avant-v2.json) : 12/12 comptés RÉUSSIS, code 0** (11 : 4 cibles sous 24 px exemptées par l'espacement ; 13 : 136 textes au seuil).
- **porte.py sur A5 : 0 bloquant**, 2 alertes (résilience : texte doublé, débordement 415-419 px ; un accent sans rôle déclaré #0f4c4a) ; NON VÉRIFIÉ : finition (parcours.py absent du dossier d'outils). Sortie : A5/porte/sortie-porte.txt.
- **P5 non lancé** (règle de Junior : 0 bloquant = run inutile ; 0 quota dépensé).
## Conclusion honnête
Sur ce formulaire, le modèle seul atteint 12/12 sans aide. Le seuil « ≥ 3 échecs restants couverts par etats-formulaire.md » n'est pas atteint (0 échec) : ce banc ne prouve aucun gain de la fiche, ni de la porte. Il ne prouve pas non plus qu'elles sont inutiles : le brief était peut-être trop proche d'un modèle public bien connu (GOV.UK), que le modèle a suivi (3 URL citées : W3C WAI, GOV.UK).
