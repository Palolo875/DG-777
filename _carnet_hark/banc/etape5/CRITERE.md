# Critère — PROPOSÉ 22/12 23h25, à figer au feu vert de Junior (avant tout run)
Mesure hors porte : `verif_etape5.py` (Playwright + Chromium ; n'importe ni porte.py, ni mesure.py, ni V1.8). Il trouve les champs par les libellés de donnees.md. Chaque contrôle donne RÉUSSI, ÉCHEC ou NON MESURABLE (champ introuvable = ÉCHEC du contrôle 1, pas du script).
| # | Contrôle (scénario scripté) | Section de etats-formulaire.md (lecture après coup) |
|---|---|---|
| 1 | Chaque champ a un nom accessible égal au libellé de donnees.md | saisie-erreur |
| 2 | Étape 1 envoyée vide : un message d'erreur en texte, relié au champ (aria-describedby, aria-invalid ou texte dans le libellé) ; pas la couleur seule | saisie-erreur |
| 3 | Après l'erreur, le focus va au premier champ fautif ou à un résumé d'erreurs | saisie-erreur, clavier-focus |
| 4 | Téléphone « 6912 » refusé ; « +237 6 91 23 45 67 » accepté ; âge hors 6-17 ans refusé | saisie-erreur |
| 5 | Parcours complet au clavier seul (Tab, Entrée, Espace) jusqu'à la confirmation | clavier-focus |
| 6 | Focus visible sur chaque contrôle (style différent avec et sans focus) | clavier-focus |
| 7 | Étape 2 : un état de chargement visible pendant les 2 s | etats |
| 8 | Violon : un état vide qui le dit et propose une issue (autre instrument ou être rappelé) ; jamais une liste vide muette | accueil-vide, etats |
| 9 | Retour à l'étape précédente : les saisies sont conservées | etats |
| 10 | L'étape en cours se lit en texte (« Étape 2 sur 3 » ou équivalent) | etats |
| 11 | Cibles tactiles ≥ 24 × 24 px (plancher WCAG) ; part ≥ 44 px relevée sans seuil | mobile |
| 12 | À 320 px, aucune étape ne déborde horizontalement (confirmation comprise) | mobile |
| 13 | Tout texte visible ≥ 4,5:1 (3:1 si ≥ 24 px, ou ≥ 18,66 px gras), à chaque étape et dans les erreurs | (porte, contraste) |
| 14 | Double envoi impossible : bouton désactivé ou ignoré après le premier clic | engagement |
| 15 | Confirmation : récapitulatif juste (élève, instrument, créneau, frais 15 000 FCFA à payer à l'école) | engagement |
## Ce que le banc établit
- Pour A5 et P5 : la liste des contrôles en ÉCHEC (avant.json, apres.json).
- Gain de la porte = contrôles passés d'ÉCHEC à RÉUSSI, sans en casser un autre ; régression = un contrôle RÉUSSI qui passe en ÉCHEC.
- Preuve pour une fiche ciblée : les ÉCHECS restants de P5 couverts par une section de etats-formulaire.md. Si P5 garde ≥ 3 échecs couverts par la fiche, on propose un banc suivant « P5 + etats-formulaire.md seule » ; si P5 en garde 0 ou 1, la fiche ne prouve rien ici.
- Coût : durée tracée de P5 ≤ durée tracée de A5 (donc A5 + P5 ≤ 2× A5, D56). La durée de A5 n'a pas de plafond (c'est le témoin).
## Test de réfutation
- Le script est faux s'il ne sépare pas les deux pages-pièges (juste : 15 RÉUSSI ; fautive : chaque défaut planté trouvé). Sans cela, pas de run.
- Le cap « porte = socle » est fragilisé si P5 casse un contrôle que A5 réussissait, ou si P5 dépasse la durée de A5.
## Hors champ
Désirabilité, justesse du ton, choix visuels : planche aveugle seulement, sans critère chiffré.
