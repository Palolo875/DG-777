# Pièce 6 · Construction

Version du 30 décembre 2026 · proposition, à prouver

## Rôle

Bâtir la piste choisie sans perdre l’idée : une charte qui ne dérive pas, des états réellement vus, une idée qui tient jusqu’en bas de page.

## Texte lu par l’agent (remplace l’étape 5 de la consigne Studio)

- Avant de coder, écris dans `sujet.md` une ligne par section : son rôle, et comment l’idée s’y poursuit.
- Écris la charte dans `:root` : couleurs par rôle, polices avec leur raison, tailles, espaces, rayons, durées. Aucune couleur, police ou durée en dur ailleurs. Une charte existante prime ; sur une page neuve, vise 4 à 6 couleurs.
- Construis les états qui s’appliquent. Pour l’état vide, lis `window.__etat`, posé par le harnais ; la page marche sans lui.
- La page sans animation montre tout à sa place.

## Contrôles du harnais (jamais lus par l’agent)

### Charte : `contrat.py`, en alerte seulement

- Signale les valeurs en dur hors de `:root`.
- Au rendu, à 390 et 1440, chaque couleur calculée est une valeur déclarée, la même avec un autre alpha, ou un `color-mix()` de valeurs déclarées (ΔE < 2, format `color(srgb …)` compris). Les logos tiers sont exemptés.
- Lit la police réellement affichée avec `CSS.getPlatformFontsForNode`. Le style calculé et `document.fonts.check` ne voient pas une police qui n’a pas chargé.
- Ne couvre pas le survol, le focus, les pseudo-éléments ni les dégradés.

### États : la porte

| État | S’applique si | Provoqué par | Réussi si |
| --- | --- | --- | --- |
| Chargement | Formulaire ou appel `fetch` | Réseau ralenti, puis envoi | Un repère est visible, pas d’écran vide |
| Erreur | Formulaire ou appel `fetch` | Réseau coupé, puis envoi | Un message et une issue sont visibles |
| Hors-ligne | Formulaire ou appel `fetch` | Réseau coupé | Le contenu reste lisible, ou un message l’explique |
| Sans JavaScript | Toujours | Script désactivé | Tout le contenu est lisible |
| Mouvement réduit | Page animée | Préférence activée | Ni déplacement ni changement d’échelle ; un fondu court est permis |
| Vide | La page lit `__etat`, sinon NON VÉRIFIÉ | `window.__etat`, posé avant tout script | Un texte dit quoi faire |
| Contenu long | Toujours | Le harnais allonge les textes | Rien ne déborde à 390 |

Une image chargée au défilement ne compte pas comme un appel. Un état capturé sans critère vérifié est NON VÉRIFIÉ.

### Fidélité à l’écran choisi

La charpente d’`amplitude.py` compare le premier écran livré à l’écran choisi, à 390 et 1440, et signale en alerte ce qui s’en éloigne trop. Le seuil se fixe par recette.

### Où vont les alertes

Chaque alerte revient une fois à l’agent pour reprise. Ce qui reste est écrit dans la note de livraison.

## Finie quand

1. Charte et fidélité : aucune alerte sur la page conforme, tous les pièges signalés (police absente, image forte rétrécie).
2. États : chaque état cassé échoue, chaque état correct passe.
3. Aucun faux bloquant de la porte sur A6 et B6.
4. La consigne ne grossit pas : autant de texte coupé qu’ajouté.

La préférence à l’aveugle se mesure à l’étape 11. La pièce ne sera dite excellente qu’après.

## Écarté

- Les jetons au format W3C : un fichier de plus.
- L’état choisi par l’adresse (`?etat=`) : visible par tout visiteur.
- Un contrôle de charte bloquant : sans preuve, il pousse à l’uniformité.

## Réserves

- Le plan par section est une hypothèse, à tester avec et sans.
- `amplitude.py` n’a pas été conçu pour mesurer la fidélité : à essayer sur une page rétrécie et une page fidèle.
- Une page peut respecter sa charte et rester plate.
