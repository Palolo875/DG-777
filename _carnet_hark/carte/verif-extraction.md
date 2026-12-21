# Vérification de l'extraction (21/12, après les 12 fiches)
## 1. Index rebranché
- coeur/SKILL.md ## Index et coeur/index.txt renvoient vers FICHE#section (D50). couverture.py : 60 ancres, 60 couvertes, 80 règles tracées, code 0. preparer.sh vérifie chaque renvoi (OK sur /tmp/p1test).
- Cœur : 6 957 o (dégel limité à ## Index).

## 2. Phrases (Dxx)
- carte/phrases-dxx.md : 429 phrases portent une décision. 300 ne portent que D44 (sens V1.8 dit en clair) ; 129 portent une autre décision (contenu ajouté ou tranché) : relecture du sens à faire d'abord sur ces 129.

## 3. Les 80 règles de couverture-fiches.md (table B)
Méthode : recouvrement des mots de la règle avec le texte de son propriétaire (63/80 à 50 % ou plus), puis vérification à la main des scores bas. Le recouvrement ne prouve pas le sens.
Présentes après vérification à la main : MOYENS et REUSE (cœur, étape 2, test du voisin) ; champ MODAL et calibration locale (direction) ; CTA honnête (brief, bouton sans vraie destination ; etats-formulaire, conséquence simulée) ; singularité et 12 caractères (i3-studio) ; Chromium seul (techniques, pas porte) ; profils de surface (porte --mode app|site).
**Trous réels, comblés le 22/12 :**
| Règle | Propriétaire | Avant | Comblé |
|---|---|---|---|
| Test de résilience visuelle (contenu long, asset retiré, mobile) | porte | absent (trou D10) | porte.py 5.4 : texte doublé + images retirées à chaque largeur, et 320 px, en alertes ; état vide, chargement, erreur : ligne NON SIMULÉ ; fixture resilience.html |
| HON-07 | porte | absent | ligne PORTÉE en fin de sortie |
| Non-généricité (50 produits), silhouette | oeil.py | absent de la consigne | étape 1 (50 produits) et étape 2 (au flou) |
| Test de support, test de scène | oeil.py | partiel | étape 1 : décision de mise en page restante ; titre + bouton + image décorative au lieu d'un outil = échec |
| Contrôles non mesurés | etats-formulaire | **erreur de ma vérif** : saisie redondante et glisser étaient déjà là | ajouté : aide cohérente, authentification (3.2.6, 3.3.8), « non mesurés sur capture » |
| Accessibilité « en concevant » | etats-formulaire | **erreur de ma vérif** : 320 px et espacement étaient déjà là | précisé : zoom 400 % (1.4.10), 1.4.12 nommés |

## 4. Scores bruts
- 0.00 | cœur | MOYENS (l. 38) | manque: moyens
- 0.00 | direction | Calibration locale (l. 62) | manque: calibration locale
- 0.00 | direction | Champ MODAL, 1 ligne (l. 57) | manque: champ modal
- 0.00 | etats-formulaire | CTA honnête (l. 71) | manque: honnete
- 0.00 | i3-studio | Singularité, classique et expressif (l. 109) | manque: classique expressif singularite
- 0.00 | i3-studio | Table des 12 caractères (l. 139) | manque: caracteres table
- 0.00 | oeil.py | Non-généricité, silhouette (l. 148) | manque: genericite silhouette
- 0.17 | porte | Profils de surface (quels contrôles selon le mode) (lot 5) | manque: controles profils quels selon surface
- 0.29 | porte | HON-07 : une capture prouve le rendu, pas l'indépendance du jugement ni une tâche réussie (lot 5) | manque: independance jugement prouve reussie tache
- 0.33 | cœur | Prise de brief, contexte personnel sous accord (l. 75) | manque: contexte personnel prise sous
- 0.33 | cœur | REUSE, où lire l'antécédent (l. 73) | manque: antecedent reuse
- 0.33 | direction | DIVERGENCE 3 règles, sans % ni rangs (l. 53) | manque: rangs regles
- 0.33 | etats-formulaire | Accessibilité « ce qui se décide en concevant » (l. 95) | manque: concevant decide
- 0.33 | oeil.py | Test de support, test de scène (l. 129) | manque: scene support
- 0.33 | porte | Socle Chromium seul (l. 99) | manque: seul socle
- 0.33 | porte | Test de résilience visuelle (l. 67) | manque: resilience visuelle
- 0.38 | etats-formulaire | Contrôles non mesurés : saisie redondante, aide cohérente, authentification, glisser (lot 5) | manque: aide authentification coherente mesures redondante
- 0.50 | cœur | Silhouette, Élément de caractère, Partie ordinaire, Chiffres, Typo fine (l. 24) | manque: caractere element partie silhouette
- 0.50 | donnees-micro | EXD-01 données cohérentes (l. 70) | manque: coherentes
- 0.50 | porte | Liste d'états (l. 148) | manque: etats
- 0.50 | porte | Rayon, retenue du système, accent (l. 28) | manque: retenue systeme
- 0.50 | porte | Thèse : structure tenue hors contenu idéal (l. 141) | manque: ideal tenue these
- 0.60 | direction | SIGNATURE : pas de direction nouvelle sans écart nommable (l. 141) | manque: ecart signature
- 0.67 | atelier-finition | Tenue d'un marqueur gardé (l. 37) | manque: tenue
- 0.67 | brief | FIRST-OBJECT réduit (l. 69) | manque: reduit
- 0.67 | i3-studio | Substance, retenue ≠ vide (l. 10) | manque: substance
- 0.67 | media-image | Provenance d'un asset généré (l. 102) | manque: genere
- 0.67 | media-image | Texte sur image, 3 lignes (l. 16) | manque: lignes
- 0.67 | oeil.py | CFT-00 revue sur capture, 4 questions (l. 8) | manque: revue
- 0.67 | porte | Contraste calculé, jamais à l'œil (lot 5) | manque: calcule
- 0.75 | atelier-finition | Table C1-C6 réduite à défaut → geste (lot 5) | manque: reduite
- 0.75 | etats-formulaire | Preuve d'état + effet de bord (l. 66) | manque: bord
- 0.80 | etats-formulaire | Démo remplie marquée exemple / état vide conçu = accueil au premier usage (lot 5) | manque: marquee remplie
- 0.83 | donnees-micro | Garde-fou tnum, condition « colonnes et compteurs, pas en phrase » (l. 33) | manque: tnum
- 0.83 | i3-studio | POSTURE : un vrai produit d'abord, pousser le geste (l. 78) | manque: posture
- 0.86 | charpente | SUPPORT/GRID/SCENE + filtre + DERIVE + pointeurs grille-* (l. 128, 142, 145) | manque: pointeurs
- 0.86 | typo | Grand texte, équilibre d'un titre, lecture, échelle restreinte (l. 34) | manque: equilibre
- 1.00 | atelier-finition | Atelier complet en DIRECTION seulement, intensification dans le max 2 de D3 ; STANDARD : défaut dominant corrigé et recapturé (lot 5) | manque: 
- 1.00 | atelier-finition | Marques de démonstration (l. 26) | manque: 
- 1.00 | atelier-finition | Parties ordinaires : intensité suit le moment + test logo masqué (l. 137) | manque: 
- 1.00 | atelier-finition | Passe de finition : ordre des lots + « un relevé vide ne prouve pas la réussite » (lot 5) | manque: 
- 1.00 | atelier-finition | Surface (l. 25) | manque: 
- 1.00 | brief | CNT-01 contenu d'exemple (l. 76) | manque: 
- 1.00 | brief | Contextes à fort enjeu (l. 96) | manque: 
- 1.00 | brief | EXTERNAL-START (l. 74) | manque: 
- 1.00 | charpente | Signaux + Test de trame (l. 138) | manque: 
- 1.00 | direction | Boucle d'édition, 6 signaux de réouverture (l. 65) | manque: 
- 1.00 | direction | CFT-02 : « un changement de couleur seul ne teste pas la structure » (l. 14) | manque: 
- 1.00 | direction | DIRECTION : chaque esquisse tient le niveau au premier écran (lot 5) | manque: 
- 1.00 | direction | Déclaration vue / non vue (l. 63) | manque: 
- 1.00 | direction | HON-03, atteindre avant de déclarer + accord et coût d'une génération (l. 56) | manque: 
- 1.00 | direction | Variante typo : une voix qui a du caractère, pas une voix neutre facile à battre (lot 5) | manque: 
- 1.00 | direction | « À armes égales » (l. 54) | manque: 
- 1.00 | donnees-micro | MICRO (l. 134) | manque: 
- 1.00 | donnees-micro | Valeur d'abord, fonds voisins, accent (l. 20) | manque: 
- 1.00 | donnees-micro | Variable visuelle (l. 19) | manque: 
- 1.00 | etats-formulaire | Flux d'engagement (lot 5) | manque: 
- 1.00 | etats-formulaire | Premier contact (l. 18) | manque: 
- 1.00 | etats-formulaire | États pertinents + RCV-01 (l. 30) | manque: 
- 1.00 | i3-studio | Cohérence ≠ harmonie, échelle et champ calme (l. 15) | manque: 
- 1.00 | i3-studio | Inventaire + test du concurrent (l. 11) | manque: 
- 1.00 | i3-studio | Objet du métier (l. 133) | manque: 
- 1.00 | i3-studio | Vocabulaire observable (l. 107) | manque: 
- 1.00 | identite | Identité (l. 97) | manque: 
- 1.00 | media-image | ANCHOR-RESERVE, 1 phrase (l. 60) | manque: 
- 1.00 | media-image | ASSET-ROUTE, coût 3-4 générations (l. 61) | manque: 
- 1.00 | media-image | Diriger une génération (l. 103) | manque: 
- 1.00 | media-image | Matière observée, seulement si une matière est déclarée (lot 5) | manque: 
- 1.00 | media-image | Routes par rôle + calibration culturelle (l. 101) | manque: 
- 1.00 | media-image | Vérité de la scène, artefact fictif dit (l. 64) | manque: 
- 1.00 | porte | Habillage de gabarit (l. 27) | manque: 
- 1.00 | refs.py | CONVERGENCE (l. 36) | manque: 
- 1.00 | sequence-sections | SECTIONS (l. 132) | manque: 
- 1.00 | sequence-sections | SEQUENCE entière (l. 131) | manque: 
- 1.00 | techniques | Adapter, Mettre, Traduire (l. 98) | manque: 
- 1.00 | techniques | Chercher une méthode (l. 100) | manque: 
- 1.00 | techniques | Hors web : médium réel → capacité → preuve propre → repli (lot 5) | manque: 
- 1.00 | techniques | Nouvelle dépendance dans le livrable = accord (lot 5) | manque: 
- 1.00 | typo | TYPE-VOIX (l. 32) | manque: 
- 1.00 | typo | Écriture : concurrent, la page ne commente pas son design, budget de titre (l. 22) | manque: 
