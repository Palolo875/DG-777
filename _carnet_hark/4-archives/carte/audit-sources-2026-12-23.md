# Audit des sources et du reste V1.8 — 2026-12-23 (Hark, vérifié par lecture directe)

Règle suivie : rien accepté sur parole. Chaque chiffre ci-dessous a été lu sur la page de la source (recherche du 2026-12-23) ; chaque ligne V1.8 a été relue dans R2026-11-25k (/tmp/v18z). Aucune modification de convergence.md ni de refs.py : décisions à Junior.

## 1. Sources de tendance : ce qui tient, ce qui tombe

Critère de rigueur : un signe ne vaut que s'il est **plus fréquent sur les sites IA que sur des sites faits à la main** (groupe témoin). Une fréquence seule (sans témoin) reste une piste.

| Source (date) | Corpus | Témoin ? | Lu |
|---|---|---|---|
| Lookjar, lookjar.com/blog/website-looks-ai-generated (2026-11-27) | 65 sites Lovable + v0 | non (sauf « mot coloré » : 11 % sur 254 vraies pages) ; liste des sites non publiée | Lucide 95 %, verre dépoli 78 %, cartes arrondies à ombre floue 72 %, petites capitales espacées 65 %, mot coloré 54 %, violet 12 % |
| melon studio, melon.studio/insights/why-startup-websites-look-the-same (2026-12-04, maj 12-14) | 60 pages YC 2026 | non | page médiane : 2 signes ; 4 sur 60 en ont ≥ 5 |
| antiwebslop, antiwebslop.com/en/blog/what-gives-away-ai-generated-websites (2026-10-29) | 509 sites soumis + 197 étiquetés | partiel | police habituelle 57 %, violet 9 %, Lucide 19 % (30 des 63 pires contre 11 des 167 meilleurs) |
| Design Lounge, designlounge.live/review (mesuré 2026-11-30) | 44 IA / 60 main | oui | marque d'outil 80/0 ; page vide sans JS 70/2 ; Lucide 66/8 ; kit par défaut 45/5 ; dégradés 23/62 (pas un signe) |
| design-bench, github.com/ombhojane/design-bench REPORT-phase0 | IA / ordinaire / sites primés | oui, avec rapport de cotes | capitales espacées OR 25,2 ; pastille au-dessus du H1 14,2 ; halos colorés 8,6 ; mot en serif italique 7,9 ; grille de cartes à icône 6,7 ; dégradés 4,6 ; violet non significatif ; **verre dépoli non significatif** (5 % / 4,5 % / 15,4 % primés) |
| host0.ai (2026-12-10) | 2 830 pages rendues | oui | verre (backdrop-blur) : IA 38 % contre autres 47 % ; Lucide 21 % (Show HN IA) contre 81 % (hébergeurs de générateurs) |
| plagio.dev (2026-11-06) | 122 IA / 125 main | oui | Lucide 68/4 ; police par défaut 51/30 (signe faible) |
| AUV-Bench, arxiv.org/abs/2609.34854 (2026-09-28) | 1 395 interfaces, 12 modèles | designers pros | diagnostic exact ≤ 24,7 % ; un modèle juge mal ses défauts |

### Verdicts proposés (Junior tranche)
- `verre_depoli` : **retirer** de la liste (2 études avec témoin : pas un signe ; plus fréquent sur les sites primés). Garder seulement la règle d'accessibilité (texte lisible quand le flou manque).
- **Lucide par défaut** : **entrer, actif** (4 études avec témoin : 66/8, 68/4, 61 sur 72 contre 1 sur 20). C'est une trace de kit ; la commande `icones` de V1.8 télécharge justement Lucide → garde-fou confirmé.
- **Surtitre en capitales espacées / pastille au-dessus du H1** : **entrer, actif** (le plus fort : OR 25,2 et 14,2 ; déjà « surtitre réflexe » dans atelier-finition, D52).
- `mot_accentue` : **confirmé** (54 % contre 11 % ; OR 7,9).
- `violet` : **confirmé en recul** (non significatif).
- `halo_degrade` : **préciser** : halo coloré oui (OR 8,6) ; dégradé seul non (62 % des sites faits main chez Design Lounge).
- `police_defaut` : **rétrograder en « à confirmer »** (écart faible : 51/30).
- `kit_cartes` : **confirmé** (OR 6,7 ; 72 %).
- `fond_creme`, `mono`, `habillage_gabarit` : appui qualitatif seulement (Lookjar cite la 2e liste « habitudes élégantes » : crème chaud, libellés mono, métadonnées à point médian ; aucun pourcentage). Garder ; le point médian y est nommé, ce qui justifie le marqueur.
- `quasi_noir_acide` : aucune donnée externe ; seul appui = nos runs. Garder, noter « sans source externe ».
- **Nouveau, malin, pour porte.py (socle)** : page vide tant que JavaScript ne tourne pas (70 % IA contre 2 % main). Contrôle bon marché et objectif. À proposer.
- **Pour le banc étape 6** : AUV-Bench montre qu'un modèle juge mal ; garder un juge humain (Junior) et ajouter la question binaire « livrerais-tu ça ? » (protocole Critlabs, paires aveugles).

### Affirmations à corriger
- « AI Act art. 50 » : **vrai, garder**. Sources officielles lues (digital-strategy.ec.europa.eu, FAQ article 50 ; EUR-Lex 2026/1744) : l'article 50 s'applique depuis le 2 août 2026, non reporté ; seul le marquage machine (50(2)) des systèmes déjà sur le marché avait jusqu'au 2 décembre 2026. La phrase de media-image#…(l. 13) est juste et bien marquée (D44). Seule l'idée qu'elle viendrait de V1.8 images-et-sources l. 108 est fausse : cette ligne parle de provenance d'asset, pas de l'AI Act.
- AUV-Bench : **vérifié** (arXiv 2609.34854, données Hugging Face, code github.com/yuu250/AUV_Bench).

## 2. Pépites V1.8 relues mot à mot

| Ligne | Contenu (vérifié) | Déjà dans le carnet ? | Verdict |
|---|---|---|---|
| pipeline l. 61 | la solution la plus simple à coder doit être défendue (tâche, risque, droits, perf, contrainte) | non | **Garder** → direction (anti-défaut) |
| pipeline l. 91 | comparer sur silhouette, opération dominante, matière, typo, objet de preuve, états, retenue ; « plus beau » n'est pas une observation | non | **Garder** → grille 5 axes / consigne des juges |
| verification l. 62 | reflow, zoom, espacement utilisateur | oui (typo, etats-formulaire 400 %/1.4.12, verif_etape5 #11) | **Rayer** (doublon) |
| verification l. 72 | par image : ratio, recadrage, point focal, zone sûre, bureau ET mobile | non | **Garder** → media-image |
| 3-maitriser l. 78 | 8 dimensions du premier rendu | recouvre la grille 5 axes | **Rayer** (une seule grille) |
| chemins l. 133 | ordre intention → tension → foyer → masse → rythme → matière et type → contenu réel → états → résolution → retenue | non | **Garder** (1 ligne, charpente) |
| repondre l. 27 | finir par 1-2 questions de critique précises | non | **Garder** (coût nul) |
| evolution l. 142 | Fontshare sous licence FFL : ni sous-ensemble, ni conversion, ni redistribution | non | **Garder** → typo (si `polices` reste) |

## 3. references/recettes.md : 17 recettes non citées

Critère : une recette garde un **comportement** (bug, clavier, 390 px, mouvement réduit, honnêteté) ; elle sort si elle **prescrit une apparence** (D2, convergence).

| Recette | Verdict | Raison |
|---|---|---|
| graphique | Garder | texte HTML à taille fixe, étiquettes à 390 px : cohérent avec 320 px bloquant |
| grand-chiffre | Garder | chiffres tabulaires, largeur en `ch`, pas de saut |
| focus | Garder | double contour : focus visible sur tout fond |
| controles | Garder | éléments natifs, clavier, nom accessible, erreur annoncée |
| reponse-courriel | Garder | pas de « c'est envoyé » mensonger (honnêteté) |
| agenda | Garder | .ics correct (fuseau, \r, échappements) |
| police-variable | Garder | seulement si la graisse est l'idée ; mouvement réduit |
| moment-orchestre | Garder | un seul moment ; contre le « tout apparaît en fondu » (20 % chez antiwebslop) |
| mouvement-interface | Garder la partie absente de techniques#mouvement | durées, cible stable, mouvement réduit |
| objet-en-scene | Garder la partie comportement | dimensions d'image, recadrage à 390 px |
| fond-perdu | Garder la partie comportement | pas de défilement horizontal |
| donnees-detail | Garder la vérité seulement | totaux qui se recoupent, raison du pic ; pas la mise en scène « grand chiffre » |
| superposition, decoupe-masque, grille-rompue | Moyen d'exécution seulement | utiles une fois la direction choisie ; jamais proposées d'office |
| details-composants | **Rayer** | prescrit l'ombre de carte = signe à 72 % (kit_cartes) |
| lumiere-verre | **Rayer**, sauf le repli lisible | prescrit lumière + verre ; halos colorés = signe (OR 8,6) |

## 4. Ce qui reste non ouvert
Gamma et Design Arena (recherche C6) : non ouverts ; sans effet sur la liste de convergence.
