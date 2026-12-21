# sequence-sections — étape 4 (construire la suite de la page)
Fiche v3 (D41, D42, D44, D46), sur le modèle de brief.md. Après le premier écran : l'ordre des sections, puis chaque section ordinaire. Une surface d'un seul écran n'en a pas besoin. Chaque section se lit seule. Une phrase absente de V1.8 porte sa décision (Dxx). Source : Design_Governance_V1_GITHUB_R2026-11-25k.

## sequence
**Signal.** Page de plusieurs sections, direction gardée, avant de construire la suite (D44).
**Geste.** Que fait avancer chaque section : comprendre, croire, choisir ou agir ? Une section qui ne fait rien avancer se fond dans une autre ou disparaît. Écris la séquence en une ligne avant le build, puis vérifie-la sur l'image réduite de la page entière (`python3 scripts/parcours.py verifier PAGE`, paquet V1.8) (D44). Le produit = ce que la page vend ou rend (un cours, un plat, un service) (D44). Opérations possibles (D44) :
| Opération | Choisir lorsque | Éviter lorsque |
|---|---|---|
| Arc : entrée, développement, moment fort, fin | la page porte une décision d'une section à l'autre | la surface sert une tâche unique et répétée (outil, tableau de bord) |
| Série : repères constants, une variable déclarée (position, échelle, côté de l'objet) (D44) | plusieurs sections de même nature se suivent | la variation ferait perdre un repère nécessaire à la comparaison |
| Moment fort : une section en grand, une seule idée (D44) | la thèse gagne à être vue en grand une fois dans la page | contexte critique ou tâche urgente |
| Fil : un objet du produit revient et change d'état (D44) | un objet du produit peut changer d'état d'une section à l'autre | le motif n'a aucun lien avec le produit |
| Fin : une phrase de clôture et l'action, puis marque, navigation, mentions (D44) | la page a plusieurs sections | la surface est une vue d'application sans fin de lecture |
**Condition.** Le test de trame (l'ordre de sections que toute IA produirait, rompu ou gardé pour une raison) vaut aussi au milieu et en bas de la page : rompre en haut puis empiler des sections de même poids, des cartes, des tarifs et des questions y retombe (D44). Fil et transition sont facultatifs : sans objet ou forme tirés du produit, n'en mets pas (D44). L'image réduite passe si chaque section a un point d'attention et un moment domine (D44).
Source : design/formes/catalogue.md · SEQUENCE (l. 234-249).

## cartes-mobile
**Signal.** Choisir des cartes, ou recomposer la page à 390 px (D44).
**Geste.** Une carte marque un objet séparable : à comparer, choisir ou collectionner. Pour des fonctionnalités ou des arguments, préfère une liste, un texte, un objet unique ou des onglets qui montrent une fonctionnalité à la fois avec sa vraie vue produit et ses états.
Sur petit écran, la séquence se recompose au lieu de se comprimer. Décide, selon ce que la personne cherche d'abord, ce qui arrive en premier, ce qui suit et ce qui disparaît, puis garde l'idée : change d'axe (des colonnes deviennent des bandes), recadre sur le détail qui porte la preuve (prix, date, ce qui rend l'offre unique), déplace l'objet de preuve plutôt que de tout réduire (D44). Les repères qui portent la preuve restent (une échelle, une date, une unité), les ornements partent (D44). Parcours guidé (inscription, paiement, réglage pas à pas) : une décision par écran, l'action principale dans la zone du pouce (D44).
**Condition.** Une section garde sa propre composition, deux colonnes ou une asymétrie comprises, si le contenu s'y prête ; une seule colonne pour toute la page aplatit le rythme. Des bandes successives pour une collection restent permises ; une bande qui ne porte ni contenu ni idée est un trou (D44). Sur une page longue, l'action principale reste atteignable sans remonter (bouton fixe, ou répété après les grandes sections) (D44). Bouton fixe : un dégagement bas laisse défiler la dernière ligne sans la couper, et la barre fixe reste d'un seul étage à 390 px (D47). Un texte posé sur une image ou un élément qui chevauche deux sections se vérifie sur capture mobile : ni texte ni objet coupé (D44).
Source : design/formes/catalogue.md · SEQUENCE, Cartes, Structure mobile (l. 251-259).

## sections-montrer
**Signal.** Section Fonctionnalités, ou section de preuve (avis, chiffres, logos) (D44).
**Geste.**
Fonctionnalités — la personne cherche ce que le produit fait pour elle, et comment (D44). Réflexe : trois ou six cartes égales, chacune avec une icône, un titre et deux lignes. Leviers : une fonctionnalité à la fois, avec sa vraie vue et ses états ; une liste dense quand il y en a beaucoup ; un ordre qui suit la tâche de la personne, pas l'inventaire du produit ; une seule mise en avant : celle qui porte la thèse (D44). Sur capture : sans les icônes, rien ne se perd ; deux fonctionnalités voisines ne se confondent pas (D44).
Preuve — la personne cherche si d'autres, comme elle, y ont trouvé leur compte (D44). Réflexe : trois citations en cartes avec portrait rond et cinq étoiles, et une bande de logos grisés. Leviers : la preuve la plus vérifiable d'abord (un chiffre daté avec sa source, une réalisation montrée, une citation avec nom, fonction et contexte) ; chaque preuve se place près de l'affirmation qu'elle soutient, pas regroupée en fin de page (D44). Sur capture : chaque preuve dit qui, quoi et quand.
**Condition.** Sans preuve fournie, la section montre la chose elle-même (une réalisation, une vue du produit) ; un avis, un logo ou une note ne s'invente pas. Sans capture fournie, la vraie vue est construite en code et marquée exemple (D44). Une forme réflexe se garde si elle sert mieux la tâche, décidée par comparaison, pas par une phrase (D44). En `STANDARD`, une ligne au checkpoint suffit : garder une forme réflexe n'oblige pas à rendre une contre-version (D36).
Source : design/formes/catalogue.md · SECTIONS (l. 261-297).

## sections-choisir
**Signal.** Section Tarifs, ou Questions fréquentes (D44).
**Geste.**
Tarifs — la personne cherche combien, pour quoi, et ce qui change d'une offre à l'autre (D44). Réflexe : trois colonnes, celle du milieu surélevée « la plus populaire », et des listes de coches. Leviers : la différence entre les offres dite en une ligne, puis le détail ; les coches seulement là où les offres diffèrent ; le prix réel avec sa période, ses taxes et ce qui n'est pas compris (HT ou TTC inconnu : « à confirmer ») (D44) ; pour un commerce ou un artisan qui vend à la pièce ou à la prestation, une carte ou une grille de prestations ; pour un abonnement (salle de sport, logiciel), des formules (D44). Sur capture à 390 px : les offres se comparent sans défilement horizontal (D44).
Questions — la personne cherche la réponse à sa question, vite (D44). Réflexe : un accordéon de huit questions génériques en bas de page. Leviers : les vraies questions du sujet (délai, annulation, accès, ce qui est inclus), dans les mots de la personne ; les trois plus fréquentes ouvertes d'emblée ; une réponse qui commence par oui, par non ou par le chiffre (D44). Sur capture : la réponse se lit sans ouvrir trois panneaux, et l'accordéon s'ouvre au clavier (D44).
**Condition.** Aucun frais révélé plus tard, aucune option présélectionnée, et une résiliation aussi courte que l'inscription. Prix inconnu : exemple plausible marqué (coeur/fiches/brief.md, contenu-exemple) ; frais annexes inconnus : « à fournir », jamais omis ; chiffre de réponse inconnu : « à confirmer » (D44).
Source : design/formes/catalogue.md · SECTIONS (l. 299-318).

## sections-agir
**Signal.** Section Contact et accès, Inscription ou demande, ou pied de page (D44).
**Geste.**
Contact — pour un lieu : l'adresse, les horaires du jour et l'accès écrits en texte (lisibles sans carte), un lien d'itinéraire, un numéro qui s'appelle d'un geste ; pour un service : le délai de réponse annoncé, et le canal le plus direct d'abord (D44). Réflexe : un formulaire « Contactez-nous » et une carte intégrée en pleine largeur. Sur capture à 390 px : l'adresse, les horaires et le numéro tiennent dans un écran (D44).
Inscription — ce qui se passe ensuite (ce qu'on reçoit, quand, à quel prix), dit à côté du bouton ; le moins de champs possible ; l'action nommée par son objet (« Recevoir le devis ») (D44). Réflexe : un bloc coloré « Prêt à commencer ? » avec un champ e-mail et un bouton. Sur capture : une erreur s'affiche à côté de son champ.
Pied de page — la fin de la page : marque, phrase de clôture, coordonnées réelles ; les liens dont la personne a besoin, pas un plan du site ; les mentions légales attendues pour le lieu et l'activité (D44). Sur capture : aucun lien mort, aucun réseau qui n'existe pas.
**Condition.** Refuser reste aussi visible qu'accepter, et aucun consentement n'est précoché. Adresse ou numéro inconnus d'un lieu réel : « à fournir », jamais inventés, et pas de lien d'itinéraire ; délai inconnu : « à confirmer » ; offre, prix et horaires inconnus : exemple plausible marqué ; un lieu qui prend des commandes suit les deux lignes de Contact ; mentions légales : celles que la personne fournit, sinon « à fournir » (coeur/fiches/brief.md, contenu-exemple) (D44). Formulaire : étiquettes et erreurs → coeur/fiches/etats-formulaire.md (D44).
Source : design/formes/catalogue.md · SECTIONS (l. 320-341).
