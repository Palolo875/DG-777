# Contre-vérification du tri, des pépites et des sources (2026-12-23 16h, lecture seule, gel respecté)
Demande de Junior (16h01) : s'assurer que rien de V1.8, des références et des recherches n'a été négligé. Rien n'est appliqué.

## 1. V1.8 (R2026-11-25k) contre l'inventaire, par script
- 164 fichiers dans le zip, 164 dans carte/inventaire-v18.md : 0 absent, 0 en trop.
- Statuts : trié 45, outil gardé 7, déjà couvert 1, à exploiter 1 (recettes), hors run 110.
- Hors run relu par famille : 36 schémas/exemples/validateurs RUN_CARD, 29 supports de présentation (SVG, HTML, polices), 16 tests et validateurs du paquet, 11 licence/CI/README, 18 fichiers lus un à un le 23/12 avec raison. Noms des tests de régression parcourus : ils gardent la machinerie (routes, ancres, manifestes, glossaire), pas de règle de design absente.
- Seul reste utile repéré dans le hors run : research_brief (observé / retenu / rejeté / transformé / décision changée / limite). Le cœur garde « ce que tu prends / ce que tu t'interdis » ; « décision changée » n'y est pas. Piste, pas règle.

## 2. Pépites et recettes
- 8 pépites relues mot à mot (audit-sources §2) : 6 gardées en réserve, 2 rayées pour doublon. 17 recettes : 15 gardées (comportement), 2 rayées (prescrivent un signe de convergence). Tout est en coeur/reserve-v18.md, non routé (cap du 22/12).

## 3. Sources de convergence
- 8 sources lues avec date ; seules celles avec groupe témoin font foi (4). Verdicts appliqués en D58. Non ouverts : Gamma et Design Arena (sans effet sur la liste).

## 4. Croisement avec les thèmes du métier (grep cœur + fiches + porte, puis V1.8)
Couverts : focus, clavier, mouvement réduit, cible tactile, états vides, squelette, reflow, zoom, espacement 1.4.12, contraste non textuel (fiches), couleur seule, consentement, graphiques, impression, aria.
Trous, absents de V1.8 ET de DG (pas un oubli de tri) :
- **WCAG 2.2 2.4.11 « Focus non masqué » (AA)** : un élément qui reçoit le focus ne doit pas être entièrement caché par un contenu de l'auteur (barre collante, bandeau cookies) ; échec type F110, remède C43 (scroll-padding). Source lue : w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html. C'est la même famille que le bug « bouton flottant » de l'étape 2 : porte.py teste le texte masqué, pas le focus masqué. Candidat malin pour le socle (contrôle mécanique, bon marché), après le gel.
- Contraste non textuel 3:1 (1.4.11) : dans les fiches, non mesuré par porte.py.
- Registre d'adresse (tu / vous) et microcopie : rejoint le manque « écriture d'interface » déjà noté.
- Notifications / toasts, droite-à-gauche, métadonnées de page (titre, description, og:image, favicon) pour un site livré : absents partout.
- Mode sombre : une seule mention.
