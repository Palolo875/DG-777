# Pièce 6 · Construction, en revue (30/12/2026)

## Rôle
Bien bâtir la piste choisie : une charte qui ne dérive pas, et des états réellement montrés, pas seulement déclarés.

## 1. Contrat de style dans :root
- L'agent écrit d'abord dans :root les couleurs par rôle (4 à 6), les familles avec leur raison en commentaire, l'échelle des tailles, les espaces, les rayons et les durées.
- Hors de :root, aucune couleur, police ou durée écrite en dur. Restent permis : transparent, currentColor, inherit, none.
- contrat.py PAGE, en alerte, jamais bloquant, 0 jeton :
  1. lecture statique : les valeurs en dur hors de :root ;
  2. au rendu, à 390 et 1440 : chaque couleur calculée (texte, fond, bordure, SVG) doit appartenir aux valeurs de :root (ΔE < 2, transparence ignorée), et les polices rendues aux familles déclarées. On réutilise la conversion de mesure.py.
- Il mesure la cohérence, pas le fini.

## 2. États réellement capturés
- Aujourd'hui, la porte affiche « NON SIMULÉ » pour l'état vide, le chargement, l'erreur et le hors-ligne, alors qu'on a décidé le 19/12 qu'elle les vérifierait.
- Je partage le travail en deux, pour ne pas charger l'agent :
  - le harnais simule seul le chargement (réseau ralenti), l'erreur et le hors-ligne (requêtes coupées), le sans-JS et le mouvement réduit (animation de plus de 10 ms = alerte) ;
  - l'agent ouvre par ?etat= seulement ce qu'aucune simulation ne peut produire : l'état vide et le contenu long.
- États applicables seulement, jamais « tous les états ».
- Le mouvement est défini sous prefers-reduced-motion: no-preference : sans préférence, tout est visible et à sa place.

## Pourquoi
- « Vérifier la dérive est mécanique et peu coûteux » : sa place est dans la boucle, pas dans le texte lu.
- Le plan D62 disait le contrat versé au détecteur, et c'est faux : il n'existe aucun contrôle.
- Un état jamais capturé est une promesse que personne ne voit.

## Livrable et fin
- contrat.py, avec une recette sur deux fixtures (une qui dérive, une conforme), en visant 0 faux bloquant et une précision à tenir sur les pages A6 et B6.
- La porte qui capture les états, et la fin du NON SIMULÉ.
- La consigne Studio, étape 4, raccourcie : je coupe plus que j'ajoute, puisqu'elle dépasse déjà son budget.

## Écarté
- Les tokens W3C DTCG : un fichier de plus pour rien.
- ?etat= pour tous les états : trop de travail pour l'agent, alors que le harnais en simule la plupart.
- Un contrat bloquant : sans preuve, il pousserait à l'uniformité.

## Avis franc
- Le chiffre de WebWeaver (45 → 90 %) vient d'une source que je n'ai pas ouverte : je ne m'appuie pas dessus.
- Le risque du contrat, c'est une page cohérente mais plate. D'où l'alerte seule, et l'épreuve avec et sans à l'étape 11.
- ?etat= ajoute un peu de code à la page livrée : il doit rester inerte sans paramètre, et la porte le vérifie.
