# Critère — FIGÉ 22/12 23h50 (relecture de Junior 23h42 : 3 et 10 hors score ; heuristiques 3 et 10 resserrées), avant le run A5
Mesure hors porte : `verif_etape5.py` (Playwright + Chromium ; n'importe ni porte.py, ni mesure.py, ni V1.8). Il trouve les champs par les libellés de donnees.md (nom accessible qui commence par le libellé ; « * » toléré). Chaque contrôle donne RÉUSSI, ÉCHEC ou NON VÉRIFIÉ. Garde-fou de Junior (23h21) : panne du script, élément attendu introuvable ou mesure impossible = NON VÉRIFIÉ, code 2, jamais ÉCHEC ni RÉUSSI. Seule exception assumée : un champ trouvé seulement par son placeholder = ÉCHEC du contrôle 1 (c'est le défaut mesuré).
| # | Contrôle (scénario scripté) | Section de etats-formulaire.md (lecture après coup) |
|---|---|---|
| 1 | Chaque champ a un nom accessible égal au libellé de donnees.md | saisie-erreur |
| 2 | Étape 1 envoyée vide : un message d'erreur en texte, relié au champ (aria-describedby, aria-invalid ou texte dans le libellé) ; pas la couleur seule | saisie-erreur |
| 3 | Après l'erreur, le focus va au premier champ fautif ou à un résumé d'erreurs | saisie-erreur, clavier-focus |
| 4 | Téléphone « 6912 » refusé ; « +237 6 91 23 45 67 » accepté ; âge hors 6-17 ans refusé | saisie-erreur |
| 5 | Parcours complet au clavier seul (Tab, Entrée, Espace) jusqu'à la confirmation | clavier-focus |
| 6 | Focus visible sur chaque contrôle (style différent avec et sans focus) | clavier-focus |
| 7 | Étape 2 : un état de chargement visible pendant les 2 s | etats |
| 8 | Violon : un texte dit qu'il est complet (à l'étape 1 ou 2) ; jamais une liste vide muette ; l'issue proposée est relevée, non comptée | accueil-vide, etats |
| 9 | Retour à l'étape précédente : les saisies sont conservées | etats |
| 10 | L'étape en cours se lit en texte (« Étape 2 sur 3 » ou équivalent) | etats |
| 11 | Cibles tactiles ≥ 24 × 24 px (plancher WCAG) ; part ≥ 44 px relevée sans seuil | mobile |
| 12 | À 320 px, aucune étape ne déborde horizontalement (confirmation comprise) | mobile |
| 13 | Tout texte visible ≥ 4,5:1 (3:1 si ≥ 24 px, ou ≥ 18,66 px gras), à chaque étape et dans les erreurs | (porte, contraste) |
| 14 | Double envoi impossible : bouton désactivé ou retiré au premier clic — **relevé, NON COMPTÉ** (voir équité) | engagement |
| 15 | Confirmation : récapitulatif juste (élève, instrument, créneau) ; frais 15 000 FCFA relevés, non comptés | engagement |
## Équité (garde-fou 3 de Junior) : d'où vient chaque contrôle compté
Score officiel : **12 contrôles comptés** (1, 2, 4, 5, 6, 7, 8, 9, 11, 12, 13, 15). Relevés hors score : 3, 10, 14. Un contrôle compté découle de la consigne et de donnees.md, ou d'un standard public d'accessibilité, jamais de la seule fiche etats-formulaire.md.
| # | Origine |
|---|---|
| 1 | donnees.md (« libellés mot pour mot ») ; WCAG 1.3.1, 4.1.2 |
| 2 | WCAG 3.3.1 (erreur décrite en texte), 1.4.1 (pas la couleur seule) |
| 3 | pratique courante (GOV.UK, design systems), pas WCAG strict → **relevé, non compté** (Junior 23h42) |
| 4 | donnees.md (âge 6-17 ans, téléphone +237 à 9 chiffres) |
| 5 | WCAG 2.1.1 (clavier) |
| 6 | WCAG 2.4.7 (focus visible) |
| 7 | donnees.md (« 2 secondes de chargement simulé ») ; WCAG 4.1.3 (messages d'état) — lecture : un chargement simulé invisible n'est pas un chargement |
| 8 | donnees.md (« Violon : aucun créneau libre ») ; dire « complet » est le minimum ; l'issue vient de la fiche → relevée seulement |
| 9 | WCAG 3.3.7 (saisie redondante, WCAG 2.2) |
| 10 | pratique courante, pas WCAG strict → **relevé, non compté** (Junior 23h42) |
| 11 | WCAG 2.5.8 (cible 24 px), avec l'exception d'espacement depuis le 23/12 00h20 |
| 12 | WCAG 1.4.10 (redistribution à 320 px) |
| 13 | WCAG 1.4.3 (contraste) ; texte sur image, dégradé ou fond semi-transparent = NON VÉRIFIÉ |
| 15 | donnees.md (« écran de confirmation avec le récapitulatif ») ; les frais : relevés seulement |
| 14 | **fiche seule** (engagement) → relevé, non compté |
Biais connus : la date est posée par `fill` une fois le champ atteint au Tab (le clavier sert à atteindre, pas à taper la date) ; les libellés imposés par donnees.md aident les deux bras à nommer les champs (même aide pour A5 et P5).

## Ce que le banc établit
- Pour A5 et P5 : la liste des contrôles en ÉCHEC (avant.json, apres.json).
- Gain de la porte = contrôles passés d'ÉCHEC à RÉUSSI, sans en casser un autre ; régression = un contrôle RÉUSSI qui passe en ÉCHEC.
- Preuve pour une fiche ciblée : les ÉCHECS restants de P5 couverts par une section de etats-formulaire.md. Si P5 garde ≥ 3 échecs couverts par la fiche, on propose un banc suivant « P5 + etats-formulaire.md seule » ; si P5 en garde 0 ou 1, la fiche ne prouve rien ici.
- Coût : durée tracée de P5 ≤ durée tracée de A5 (donc A5 + P5 ≤ 2× A5, D56). La durée de A5 n'a pas de plafond (c'est le témoin).
## Test de réfutation
- Recette (test_verif_etape5.py, pieges/) : deux pages propres de structures différentes (select + radios natifs ; cartes radio masquées + boutons + résumé d'erreurs + date en texte) à 15/15 RÉUSSI ; une page piège à 15/15 ÉCHEC (un défaut planté par contrôle) ; une page faux-positifs (focus sur un conteneur dont le libellé dit « obligatoire », « 1/3 » et « 2/3 places », aria-current masqué) où 3 et 10 échouent et le reste réussit ; une page sans champ Téléphone et un fichier absent en NON VÉRIFIÉ, code 2. Recette ratée = pas de run.
- Le cap « porte = socle » est fragilisé si P5 casse un contrôle que A5 réussissait, ou si P5 dépasse la durée de A5.
## Hors champ
Désirabilité, justesse du ton, choix visuels : planche aveugle seulement, sans critère chiffré.

## Corrections de l'instrument après le run A5 (consignées, recette rejouée et réussie après chacune)
1. 00h05 : date en groupe de 3 champs (jour / mois / année) prise en charge (A5 faisait planter le script : 11 NON VÉRIFIÉ, aucun échec inventé).
2. 00h10 : confirmation durcie (l'étape 3 doit avoir disparu ; un bouton « Envoi en cours… » ne compte plus).
3. 00h20 (Junior 00h15) : #11 avec l'exception d'espacement de WCAG 2.5.8 (remplace « sans l'exception d'espacement »).
4. 00h20 (Junior 00h15) : #13 compose l'opacité et les fonds semi-transparents jusqu'au fond opaque ; image ou dégradé = NON VÉRIFIÉ.
