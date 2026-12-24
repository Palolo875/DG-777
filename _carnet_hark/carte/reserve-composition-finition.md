# Réserve composition et finition (2026-12-24, demandée par Junior) — NON ROUTÉE, HORS RUN
Rien ici n'est une règle active : ni index, ni fiche, ni preparer.sh ne pointent vers ce fichier. Une entrée n'en sort que par un banc gagnant et une décision Dxx.
Statuts : **machine** (mesurable par outil) · **regard** (œil ou capture) · **intention** (choix de direction) · **réserve** (gardé, sans usage prévu). « non sourcé » = apporté par Junior le 24/12 01h37, absent du carnet avant cette date.

## 1. Composition et mise en scène
| Entrée | Source exacte | Statut |
|---|---|---|
| Ordre de composition : intention → tension → foyer → masse → rythme → matière et type → contenu réel → états → résolution → retenue | V1.8 agent/chemins.md l. 133 | intention |
| Un point de vue par sacrifice (une idée porte le premier écran) | Junior 24/12, non sourcé | intention |
| Une tension assumée (vide/dense, clair/sombre, rigueur/humanité, monumental/fin) | Junior 24/12, non sourcé ; axes proches : V1.8 chemins.md l. 134 (BIBLIOTHEQUE/TENSION) | intention |
| Une surface achevée (jamais aplat neutre, flou seul ou cadre vide) | Junior 24/12, non sourcé ; voisin : media-image#routes (e139766) | regard |
| Un soin qui tient à la loupe | Junior 24/12, non sourcé ; voisin : atelier-finition#passe | regard |
| Test de trame | coeur/fiches/charpente.md#filtre | regard |
| Test sur capture sans texte | coeur/fiches/charpente.md#supports | regard |
| Test du prompt voisin | carte/recherche-da-polish-2026-12-23.md ; plan D62 complément 2 (étape 5) | intention |
| Foyer unique ; espace devant le regard ; source de lumière unique (3 principes vérifiés) | carte/verif-composition-2026-12-23.md | regard (foyer unique : essai machine, voir RECETTE-DETECTEUR.md) |

## 2. Finition, polish et exécution
| Entrée | Source exacte | Statut |
|---|---|---|
| Rayons emboîtés, collisions, contraste, débordements, focus 2.4.11, barres fixes | coeur/outils/porte.py (5.5) | machine (actif) |
| Marge latérale < 16 px à 390 px | coeur/outils/detecteur.py, RECETTE-DETECTEUR.md | machine (actif) |
| Faux gras/italique, image < 2×, filets partout, valeurs de kit | detecteur.py --essai | machine (essai) |
| Ombres en 2 couches, chiffres tabulaires (typo, donnees-micro), text-wrap: balance (typo), approche resserrée > 40 px, longueur de ligne 45–75, pas de transition: all, pas de scaleX() sur texte, durées 120–250 ms app / ≤ 400 ms vitrine | coeur/fiches/atelier-finition.md, techniques.md#optique, #transition, typo.md | machine (non automatisé) |
| 1.4.11 contraste non textuel (bords de champs, icônes porteuses) | carte/plan-d62-2026-12-23.md (complément 1) | machine (à faire, alerte d'abord) |
| Alignement optique > mathématique | coeur/fiches/techniques.md#optique | regard |
| Rythme plein/vide entre sections | coeur/fiches/sequence-sections.md | regard |
| Trait parasite (sous les sachets d'A6) | banc/etape6/RESULTATS.md ; plan D62 complément 2 | regard |
| Test en niveaux de gris | coeur/outils/oeil.py | regard |
| Écriture d'interface explicite (« Commander sur WhatsApp », prix visibles tôt sur mobile) | plan D62 complément 1 → atelier-finition#parties-ordinaires (étape 5) | regard |
| Détail signature poussé jusqu'au bout | coeur/fiches/i3-studio.md | intention |
| Hiérarchie des bords, ombre de contact, lumière réfléchie, étalonnage cohérent — image seulement, jamais en UI | carte/sources-junior/polish-4-leviers-2026-12-23.txt ; discussion-pipeline-composition l. 25 | réserve (media-image) |

## 3. Assets et composants
| Entrée | Source exacte | Statut |
|---|---|---|
| Une seule main d’illustration ; lot d’images cohérent | carte/discussion-pipeline-composition-2026-12-23.md ; voisin : coeur/fiches/media-image.md | regard |
| SVG : viewBox, currentColor, épaisseur unique, aria-hidden/aria-label | coeur/fiches/techniques.md | machine (non automatisé) |
| font-display ; licence Fontshare ITF FFL (ni sous-ensemble, ni conversion, ni redistribution) | font-display : absent des fiches (Junior 24/12) ; licence : V1.8 maintenance/evolution.md l. 142 (carte/inventaire-reste-23-12.md) | machine / réserve |
| Cibles ≥ 24 px ; états complets (survol, focus, actif, désactivé, vide, erreur, chargement) | coeur/fiches/etats-formulaire.md | machine (partiel) |
| Identité : vrai client non validé = proposition | coeur/fiches/identite.md (D53) | intention |
| Demi-pixels flous, vector-effect absent, padding gauche/droite asymétrique, icône décentrée verticalement, durées de transition multiples, zone cliquable ≥ taille visible | carte/discussion-pipeline-composition-2026-12-23.md | réserve (machine possible) |
| Pièges de composants : carrousel auto, modale pour une info simple, accordéon qui cache l'essentiel, onglets pour 2 éléments, placeholder comme libellé, bouton icône seule sans libellé, liste déroulante pour 2–3 options (préférer radio), interrupteur ambigu, photo d'ambiance là où la donnée ferait preuve | carte/discussion-pipeline-composition-2026-12-23.md ; accordéon : sequence-sections.md | réserve |

## 4. Capacité esthétique, diversité, créativité
| Entrée | Source exacte | Statut |
|---|---|---|
| Nommer la modale et la 1re idée astucieuse ; diverger sur ≥ 2 des 7 dimensions (composition, matière, représentation, époque et culture, densité, interaction, voix) ; référence hors domaine ; pas de costume | coeur/fiches/direction.md | intention (actif en DIRECTION) |
| Amplitude, vrai trou des modèles (0,581 contre 0,902 humain) | carte/recherche-da-polish-2026-12-23.md | réserve |
| Contrat de style court (4–6 couleurs, police, intention de surface) vérifié au rendu | carte/recherche-da-polish-2026-12-23.md ; étape 5 (charpente) | intention |
| Registre de retours concrets de Junior | carte/corrections-junior.md | réserve |
| Tirage externe pondéré | carte/recherche-da-polish-2026-12-23.md | réserve (banc 8 seulement si DG gagne le banc 7) |
| I9 apprendre des choix de la personne | carte/ideal.md | réserve (question ouverte) |
| D57 projection : séparer charges fixes et variables, ou ne pas projeter | backlog produit (Junior, 22/12) | réserve |
| Toasts, droite-à-gauche, mode sombre | plan D62 complément 1 | réserve (aucun besoin prouvé) |

## 5. Technique et ressources
| Entrée | Source exacte | Statut |
|---|---|---|
| 15 recettes (graphique, grand-chiffre, focus double contour, controles, reponse-courriel, agenda, police-variable, moment-orchestre, mouvement-interface, objet-en-scene, fond-perdu, donnees-detail, superposition, decoupe-masque, grille-rompue) | coeur/reserve-v18.md | réserve |
| parcours.py polices (Fontsource, Google, Fontshare) et mouvement (planche Playwright, garde-fou) | V1.8 scripts/parcours.py ; D58 | machine (hors run par défaut) |

## Tableaux de bord : 4 écrans fournis par Junior (25/12)
Sans images ; statut « non sourcé » ; toutes les entrées sont des hypothèses.
| Entrée | Source exacte | Statut |
|---|---|---|
| Ce qui demande une action d'abord, avec quantité, conséquence et accès direct | Junior 25/12, 4 écrans fournis (images non conservées), non sourcé | hypothèse |
| Ordre à essayer : à faire, état, tendance, détail | Junior 25/12, 4 écrans fournis (images non conservées), non sourcé | hypothèse |
| Un chiffre porte sa base ou sa comparaison | Junior 25/12, 4 écrans fournis (images non conservées), non sourcé | hypothèse |
| Ligne d'objectif ou de moyenne sur le graphique | Junior 25/12, 4 écrans fournis (images non conservées), non sourcé | hypothèse |
| Accent réservé à l'action ou à la donnée clé | Junior 25/12, 4 écrans fournis (images non conservées), non sourcé | hypothèse |
| Graphique propre au produit, si les valeurs restent lisibles | Junior 25/12, 4 écrans fournis (images non conservées), non sourcé | hypothèse |
| Anti-exemple : Barre à 0 % plus haute qu'à 6 % | Junior 25/12, 4 écrans fournis (images non conservées), non sourcé | hypothèse |
| Anti-exemple : Total différent de la somme sans explication | Junior 25/12, 4 écrans fournis (images non conservées), non sourcé | hypothèse |
| Anti-exemple : Unité d'axe contraire à la série | Junior 25/12, 4 écrans fournis (images non conservées), non sourcé | hypothèse |
| Anti-exemple : Hausse annoncée que le graphique contredit | Junior 25/12, 4 écrans fournis (images non conservées), non sourcé | hypothèse |

## Écartés (pour ne pas y revenir)
| Entrée | Raison | Source |
|---|---|---|
| Règle des tiers, nombre d'or, 60-30-10, 70/30, 80/20, lecture Z/F comme recette | aucune preuve | carte/verif-composition-2026-12-23.md |
| Taxonomie lourde SUPPORT / GRID / SCENE de charpente | à compresser en 2 lignes (étape 5) | plan D62 |
| Recettes V1.8 lumiere-verre, details-composants | prescrivent un aspect (hors D2) | D58, coeur/reserve-v18.md |
| verre_depoli ; grain, halo_colore, fond_creme, ombres diffuses appliqués mécaniquement en UI | marqueurs de convergence, pas des gestes | D58, coeur/convergence.md |
| parcours.py icones (60,7 Mo Lucide), tirage, chantier, leviers | hors run | D58 |
| scroll-margin-top, inputmode, transition: all, safe-area-inset, lazy/fetchpriority comme contrôles | aucun défaut observé dans nos bancs | carte/vercel-command-2026-12-23.md |
