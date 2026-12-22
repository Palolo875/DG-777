# Inventaire du reste V1.8 — tri pour le DG amélioré (23/12/2026)

Base de comparaison : `DG-777/_carnet_hark/coeur/SKILL.md` + 12 fiches (grep fait avant chaque pépite). Aucun fichier V1.8 modifié ; essais d'outils écrits dans /tmp.

## 1. Fichiers

| Fichier | Taille (l. / octets) | Statut | Raison (≤12 mots) | Pépites absentes des fiches (n° de ligne) |
|---|---|---|---|---|
| gouvernance/integrite.md | 106 / 8 755 | hors run | Contrôle d'intégrité, délégation, statuts ; faux asset déjà dans media-image#verite | — |
| gouvernance/cloture.md | 93 / 11 770 | hors run | Paquet de clôture, réserves, test de sortie : machinerie RUN_CARD | — |
| gouvernance/pipeline.md | 95 / 13 547 | hors run | Pipeline DIRECTION ; émotion→levier déjà dans direction#vue-non-vue (l. 34) | l. 61 : solution la plus simple à coder = à défendre (tâche, risque, contrainte), sinon suspecte. l. 91 : comparer sur silhouette, opération dominante, matière, typo, objet de preuve, états ; « plus beau » n'est pas une observation |
| gouvernance/verification.md | 223 / 19 091 | hors run | Contrats de preuve, gates B, regard externe, FAIL-ASSUMED | l. 62 : vérifier reflow, zoom et espacement utilisateur : aucun rôle typo critique tronqué ou recouvert. l. 72 : par asset, ratio, recadrage, point focal et zone sûre décidés pour bureau ET mobile |
| guides/1-utiliser.md | 29 / 4 417 | hors run | Doc humaine : quoi demander, quoi fournir | — |
| guides/2-comprendre.md | 131 / 27 966 | hors run | Carte de navigation vers routes V1.8 ; aucune règle propre | — |
| guides/3-maitriser.md | 176 / 19 689 | hors run | Pilotage de run, ligne RUN, one-shot | l. 78 : premier rendu jugeable sur 8 dimensions : présence, foyer, signature, intégration, résolution, désirabilité située, vérité de scène, résilience |
| guides/glossaire.md | 125 / 25 916 | hors run | Définitions ; pistes/épreuves déjà dans direction, identite, i3-studio | — |
| guides/reference.md | 535 / 22 932 | hors run | Page générée (--help des outils + liste des routes) | — |
| references/canonical_minimum.md | 25 / 1 823 | hors run | Aide-mémoire des statuts et modes V1 | — |
| references/examples.md | 112 / 12 499 | hors run | Exemples de traces ; « traitement hors contrôles » déjà dans atelier-finition#parties-ordinaires | — |
| references/machine_projection.md | 130 / 7 631 | hors run | Projection YAML/JSON de RUN_CARD | — |
| references/recettes.md | 844 / 52 703 | à exploiter | 25 recettes de code ; fiches n'en citent que 8 (emplacement-photo, matiere, 6 grilles) | l. 13 : graphique : marques SVG à l'échelle, texte en HTML à taille fixe ; étiquettes allégées sous une largeur, valeur clé et extrêmes gardées. l. 51 : grand chiffre vivant : chiffres tabulaires, largeur réservée en `ch`, taille bornée au conteneur. l. 111 : focus sur fonds mêlés : double contour (clair contre l'élément, sombre au-delà) |
| references/flow.md | 13 / 2 231 | hors run | Vue de lecture du flux de gouvernance | — |
| agent/chemins.md | 293 / 43 189 | hors run | Arbre de classification, tronc, routes d'exécution | l. 133 : ordre de composition : intention → tension → foyer → masse → rythme → matière et type → contenu réel → états → résolution → retenue |
| agent/repondre.md | 72 / 8 687 | déjà couvert | Réponse visible et trace = SKILL §6 « Livrer » | l. 27 : finir la livraison par 1-2 questions de critique précises sur le rendu (point faible nommé, alternative écartée) |
| maintenance/evolution.md | 162 / 31 639 | hors run | Cycle de vie des routes, recette documentaire | l. 142 : polices Fontshare sous licence ITF FFL : ni sous-ensemble, ni conversion, ni redistribution |
| scripts/reference.py | 121 / 5 368 | hors run | Génère guides/reference.md | — |
| scripts/journal_mobilisation.py | 372 / 19 318 | hors run | Journal passif DG_JOURNAL des outils servis | — |
| scripts/preparer_livraison.py | 110 / 6 327 | hors run | Compilation + validation + archives zip du paquet | — |

Bilan : 1 fichier « à exploiter » (recettes.md, 17 recettes sur 25 non citées ; certaines déjà couvertes sur le fond : mouvement-interface par techniques#mouvement, ombres de details-composants/objet-en-scene par techniques#optique). Attention D2 : lumiere-verre (l. 811) et details-composants (l. 680) prescrivent un aspect (lumière radiale, verre, halo), malgré la règle des l. 3 et 5. Les recettes restent des procédés, à appeler seulement quand les références portent déjà l'effet.

## 2. Commandes de scripts/parcours.py (3 038 l.)

| Commande | Ce qu'elle fait | Coût mesuré ou probable | Risque face à D2 | Verdict |
|---|---|---|---|---|
| polices (l. 312, 2992-3014) | Télécharge la famille donnée : Fontsource (archive npm entière), sinon Google, sinon Fontshare ; écrit fonts/ + polices.css, licence notée ; `--catalogue` liste Fontshare | Réseau : 1 à 3 sources, délai 30 s par requête ; archive npm entière (@fontsource/inter 5.3.2 : 4,3 Mo décompressés) ; Google sert des TTF complets, plus lourds | Faible : aucune police par défaut ; elle télécharge le choix de l'agent. `--catalogue` pousse vers Fontshare « hors des plus vues » | Garder telle quelle (l'entrée vient des références et de typo#voix) ; licence Google « à relire » ; FFL : pas de sous-ensemble |
| leviers (l. 2318, 2931) | Affiche les leviers et pièges des pôles choisis, l'ordre de composition et « Classique et expressif », lus dans BIBLIOTHEQUE/READ et SAVOIR/FRAME | Local, 0,17 s, sans réseau | Moyen : valeurs génériques (ex. Intensité : couleur saturée en surface étendue) hors références | Hors run : doublon d'i3-studio#caractere ; reporter seulement l'ordre de composition (chemins l. 133) dans une fiche |
| icones (l. 2212, 2904) | Télécharge des SVG Lucide et leur licence ISC dans icones/ | Réseau lourd : toute l'archive lucide-static 1.95.0 (60,7 Mo décompressés, 6 966 fichiers) à chaque appel, délai 30 s | Réel : impose une famille et un trait (Lucide) que les références n'ont peut-être pas | Garder avec garde-fou : seulement si les références montrent des icônes au trait compatibles ; sinon dessiner l'icône ou s'en passer |
| mouvement (l. 873-1032 avec planche et signaux, 3015) | Planche Playwright : entrée image par image, défilement, survol, mouvement réduit ; signaux sous forme de questions | Local, Chromium lancé avec 2 contextes : 3,7 s sur supports/boucle.html (page statique) ; plus long si la page anime | Faible : il mesure sans juger. Mais si rien ne bouge en vitrine, il demande si « un seul moment orchestré » servirait (l. 1011) | Garder avec garde-fou : n'ajouter du mouvement que si le brief ou les références le portent (techniques#mouvement) |
| tirage (l. 2272-2311, 2911) | Tire au sort 2 pistes du sujet, une dimension de registre, une grille (6 GRID) et un profil STYLE (8 dans design/savoir/styles.md) ; demande qu'une esquisse en parte | Local, 0,23 s | Direct : un profil de style tiré au hasard (essai : STYLE/RAW_BRUTALISM) devient la source d'une esquisse, hors des références | Hors run : les pistes du sujet viennent déjà d'i3-studio#idee et de direction#diverger |
| chantier (l. 2685-2735, 2927) | Crée travail/, livrable/, references/ + travail/trace.md et chantier.md ; enchaîne tirage (grille et profil compris) et leviers | Local, 0,28 s ; écrit dans le dossier courant par défaut | Direct : hérite du profil tiré ; son gabarit de trace exige « profil STYLE/… », qui concurrence aussi traces.md du cœur | Hors run |
