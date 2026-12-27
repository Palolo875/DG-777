# Test agent neuf — fiche typo v0 (lu : fiches/typo.md + coeur/SKILL.md, rien d'autre)

## 1. voix — app budget, Inter partout « propre mais sage »
Je garde Inter comme version de convention (« Une famille fréquente n'est pas un problème en soi »), j'écris ce que la voix doit faire (« tenir des chiffres serrés » + chaleur), je compare 2 autres voix différentes par la largeur ou l'ouverture sur le vrai titre et un vrai montant, à 390 px, une phrase chacune (effet/coût). Je retiens selon l'hypothèse porteuse ; Inter perdante devient une contre-version.
**À REPRENDRE (léger).** Hésitation : « Retiens deux ou trois voix » contre « Deux voix au plus, appariées pour une seule raison » : candidats ou voix finales ? Et le Signal « grotesque large ou serif de caractère » ne couvre pas une grotesque neutre comme Inter. Correction : « Compare 2-3 candidates ; la page finale en garde 2 au plus » + ajouter « ou grotesque neutre par défaut ».

## 2. titre — atelier vélo Bafoussam
Je mesure le budget (≈ 20-24 signes/ligne à 390 px en grand corps, je teste en capture), je coupe : « Réparation de vélos à Bafoussam », puis une ligne d'appui concrète (délai, prix, quartier) marquée « exemple » tant que les vrais chiffres ne sont pas fournis. « partenaire mobilité » et « fluide » passent à la relecture : non signables par ce seul atelier → coupés.
**À REPRENDRE (léger).** « « Bienvenue » ou « Découvrez » sans objet » : ici « Bienvenue chez Vélo Plus » a un objet ; le signal s'applique-t-il ? J'ai deviné que oui (le nom seul ne dit rien de vrai). Correction : « sans objet = sans dire ce que c'est ou permet ; "Bienvenue chez [nom]" compte ». Budget : « mesure combien de caractères tient une ligne » ne dit pas comment (outil ? capture ?).

## 3. grand-texte — « 112 500 FCFA » à 56 px + titre capitales 13 px
Montant : interligne ~1,0, approche légèrement négative, essayée sur la police livrée ; séparateur U+00A0 entre 112 et 500 et avant FCFA (cœur §4) ; écart d'échelle net avec le texte suivant, plus d'espace au-dessus. Titre capitales 13 px : approche un peu ouverte.
**À REPRENDRE (léger).** « Les capitales demandent au contraire une approche un peu ouverte » est sous le Signal « dépasse environ 40 px » : vaut-il pour 13 px ? Je l'ai appliqué par devinette. « légèrement négative, réglée par taille » : aucun point de départ chiffré alors que la section dit « Points de départ ». Correction : sortir la règle capitales en phrase générale + donner un ordre de grandeur (ex. −1 à −2 % à 56 px). Chiffres tabulaires pour un montant : non dit ici.

## 4. lecture-echelle — blog clinique
Corps 14 → 16 px, interligne 1,5, mesure 45-80 signes vérifiée ; 7 tailles réduites à 4 paliers justifiés par un rôle ; paragraphe justifié en colonne étroite → aligné à gauche. Texte médical fourni par la clinique : je ne le réécris pas (fiche ecriture).
**À REPRENDRE (bloquant).** Contradiction : le cœur dit « Une alerte appelle une contre-version, jamais un refus » ; la fiche dit « Une échelle se décide en peu de paliers ». Je corrige la principale ou je livre une contre-version à 4 tailles ? Et 14 px (< « au moins 16 px ») est-il bloquant ou alerte ? Absent de la liste « Bloquant = cassé mécanique ». Doute aussi : un blog de clinique est-il un « Flux sensible (... santé ...) » ? Correction : une phrase « corps < 16 px et justifié étroit = juste, corrigé dans la principale ; le nombre de tailles = alerte → contre-version ».

## 5. ecriture — réservation salon de coiffure
« Commencer » et « Réserver » sont la même action → un seul nom partout : « Réserver un créneau » ; « En savoir plus » → « Voir les prestations et tarifs ». La ligne « Ce bloc reprend la couleur… » sort de l'écran et va au checkpoint (« va dans le checkpoint, pas à l'écran »). Puis `parcours.py typo PAGE --corriger` avant la porte.
**AUTONOME.** Seul accroc : « (paquet V1.8) » renvoie à ce que je ne dois pas ouvrir ; l'outil reste appelable.

## Jargon / mots non définis pour moi
« chiffres adaptés », « approche », « hauteur d'x », « pleins et déliés », « mesure », « réglée par taille », « paquet V1.8 », « la porte », « modale », « planche design/principes/grand-titre.png », « voix typographique ».
**Verdict :** fiche appliquable sans contexte pour titre et écriture ; voix et grand-texte demandent deux précisions, lecture-echelle bute sur la frontière juste/alerte avec le cœur.
