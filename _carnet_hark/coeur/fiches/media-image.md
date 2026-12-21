# media-image — étapes 3 et 4 (routes d'image, génération, texte sur image, lot, matière, vérité)
Fiche v2 (D40, D42, D44, D45), sur le modèle de brief.md. Trouver, produire et intégrer une image ou une matière qui porte la promesse. Chaque section se lit seule. Une phrase absente de V1.8 porte sa décision (Dxx). Source : Design_Governance_V1_GITHUB_R2026-11-25k.

## routes
**Signal.** Une image manque ou se cherche : photo du client, lieu, objet, personne, ambiance, texture, illustration (D44).
**Geste.** Pars de la relation qui manque à la promesse, à la preuve ou à l'action, pas de la question « quelle image produire » (D44). Ce que l'image montre (le vrai du client, le monde du sujet, une personne, une donnée) décide des routes et de leur ordre (D44). Le vrai du client (produit, lieu, plat, équipe) : fourni par la personne, sinon construit en code s'il est numérique, sinon emplacement marqué ; jamais une image trouvée ou générée à sa place, même étiquetée (D44). Le monde du sujet : fourni, puis image libre de droits recadrée sur un détail, puis générée avec accord, sans personne reconnaissable (D44). Une personne : fournie avec son consentement, puis image créditée, puis un geste, des mains, une silhouette ; jamais en faire un patient, un acheteur ou un témoignage du commanditaire (D44). Donnée, état, identité : en code, jamais une image (D44).
**Condition.** Passe à la route suivante quand rien de juste ne sort après deux ou trois recherches, quand l'image attendue du genre revient, quand la définition reste sous 2× la taille affichée, quand les droits manquent ou qu'une personne ou un logo réel est reconnaissable, ou quand l'accord manque (D44). Photo du client manquante : emplacement marqué, conçu à la taille de la future photo, avec ce qu'elle montrera (« photo du plat à venir ») (D44).
Source : design/savoir/images-et-sources.md · Routes par rôle (l. 70-94), Curer (l. 100).

## generation
**Signal.** La route « générée » est retenue, ou une image doit précéder le code (D40).
**Geste.** Toute génération attend l'accord de la personne, même pour une démonstration : demande-le au brief si elle est présente ; personne absente ou accord refusé : pas de génération, prends la route précédente (photo libre de droits), sinon du code ou un emplacement marqué (D45) ; l'accord dit le coût : trois ou quatre générations par image retenue (D44). Le prompt part de la direction déclarée : ce qui doit se voir (objet de preuve concret), cadrage avec une zone calme réservée au texte et le recadrage mobile, lumière et matière, lieu et gestes justes, à éviter (la modale, les clichés, tout texte dans l'image), format au double de la largeur d'affichage (D44). Choisis sur une planche ; écarte une image aux défauts de génération (mains, texte, objets impossibles, culture approximative), même séduisante (D44). Partir d'une image générée avant le code (image d'abord) : en DIRECTION seulement, comme une esquisse de plus à comparer aux autres sur la planche ; le code n'en recopie ni la palette ni la charpente sans raison écrite (D40).
**Condition.** L'image retenue est marquée générée dans la page et dans la trace, avec outil et date ; jamais présentée comme exclusive ou propriété du client (D44). Destination publique : signale qu'un étiquetage des contenus générés peut être exigé (AI Act, article 50, depuis le 2 août 2026 ; ce n'est pas un avis juridique) (D44). Aucune variante à la hauteur : code, sans image, ou emplacement marqué (D44).
Source : design/direction/diriger.md · ASSET-ROUTE (l. 119) ; design/savoir/images-et-sources.md · Provenance (l. 108), Diriger une génération (l. 120-131).

## texte-sur-image
**Signal.** Un texte posé sur une photo, une illustration ou une texture (D44).
**Geste.** Place-le dans la zone calme de l'image (une zone peu détaillée, d'une valeur proche) ou recadre pour en créer une ; sinon, ajoute un voile ou un dégradé localisé, ou sors le texte de l'image (D45). Mesure le contraste aux points les plus défavorables, à chaque largeur où le recadrage change : 4,5:1 au moins, 3:1 pour un texte de 24 px et plus ; échantillonne sous la boîte du texte et garde le pire (D45).
**Condition.** Une image sans zone calme demande un autre recadrage, un voile localisé ou un autre placement (D44). Le mot peut aussi partager le plan de l'image, si le contraste tient (D44).
Source : design/savoir/qualite-creative.md · TXI-01 (l. 198-200).

## lot
**Signal.** Plusieurs images sur une même page, ou des images moyennes (photos de téléphone, banque d'images) (D44).
**Geste.** Plusieurs images d'une même page forment un lot : elles partagent un traitement (recadrage, étalonnage, grain, bichromie ou trait) qui les fait tenir ensemble. Chaque image dit quelque chose du produit, de son usage ou de son public ; une image qui échoue à ce test est retirée, pas compensée (D44). Une image moyenne reçoit le traitement que justifie l'hypothèse porteuse du brief, plutôt que d'être posée brute ou remplacée par un dessin (D44). Une culture se calibre par des références nommées et locales (un lettrage, une archive, un lieu), jamais par un registre régional générique ; un motif n'est employé que si son sens est connu (D44).
**Condition.** Le traitement ne masque ni un droit inconnu, ni une image hors sujet (D44), et garde fidèle ce que le client vend : couleur et matière d'un tissu, d'un plat, d'un produit (D45). Un registre d'illustration se choisit pour la personne qui décide, souvent un adulte (D44).
Source : design/savoir/images-et-sources.md · Lot d'assets (l. 21-23), Calibration culturelle (l. 96), Traitement des assets moyens (l. 115).

## matiere
**Signal.** Seulement si la direction déclare une matière du sujet : émail, papier, bois, tissu, verre, métal (D44).
**Geste.** Avant de la coder, regarde deux photos réelles de cette matière (`parcours.py references --polyhaven "texture: …"` ou `--commons`, paquet V1.8) et suis la recette `matiere` (`parcours.py recette matiere`) (D44). Au moment de finir, pose la photo et un carré de la matière codée côte à côte, à la même échelle, et demande-toi si elle paraît observée ou dessinée (D44). Dessinée, elle se reprend d'après la photo, ou part au test du décor retiré (D44).
**Condition.** Pas de matière déclarée : cette section ne s'applique pas (D44). Sans accès aux photos (pas de réseau) : recette seule, matière marquée NON VÉRIFIÉE au checkpoint, ou retirée (test du décor retiré, cœur étape 3) (D45). Recette introuvable : code d'après les deux photos, « recette absente » dit au checkpoint (D45). Un grain posé partout sans rôle n'est pas une matière (D44).
Source : design/produit/finition.md · Matière observée (l. 49).

## verite
**Signal.** Une image, une donnée ou une marque fictive figure le produit, un lieu, une personne ou un résultat (D44).
**Geste.** Un artefact fictif le dit visiblement, en langage produit (« données d'exemple », « image générée », « marque fictive »), près de l'objet, sans baisser son niveau visuel (D44). En produit réel, un asset manquant devient du code, l'absence d'image ou un emplacement marqué, jamais un faux asset (D44).
**Condition.** Une note, un nombre d'avis, de clients ou un logo de client ne se fabrique pas, même étiqueté : emplacement marqué (cœur, étape 4 : aucun faux signe de preuve) (D45). Direction calibrée seulement sur des images générées, sans référence observée ni contrainte réelle : le checkpoint le dit comme une limite (D44).
Source : design/direction/diriger.md · ASSET-ROUTE (l. 121-123), ANCHOR-RESERVE (l. 140), vérité de la scène (l. 177, 192).
