# etats-formulaire — étapes 4 et 5 (états, saisie, clavier, engagement)
Fiche v2 (D10, D42, D44, D45, D49), sur le modèle de brief.md. Ce qu'un écran montre hors de l'état nominal, et ce qu'un formulaire ou un contrôle doit tenir. Chaque section se lit seule. Une phrase absente de V1.8 porte sa décision (Dxx). Source : Design_Governance_V1_GITHUB_R2026-11-25k.

## etats
**Signal.** Une liste, un formulaire, une action ou une donnée qui peut manquer, échouer ou attendre (D44).
**Geste.** Un composant ne possède pas tous les états imaginables, mais aucun état nécessaire ne peut être implicite (D44). Passe en revue huit états et garde ceux qui comptent ici : chargement, vide, erreur, indisponible, désactivé, succès, contenu long, données sensibles (D10). Chacun dit l'événement, la conséquence et l'action suivante, jamais par la couleur seule (D44). Un texte calculé ou une conséquence affichée se prouve à l'état où il compte, pas à l'état initial : `check_render.py --click … --wait-after-ms … --assert …`, l'outil de rendu que `porte.py` appelle (paquet V1.8) (D44).
**Condition.** Avant de conclure, choisis une transformation qui peut révéler une faiblesse réelle : contenu long, état vide ou erreur, image retirée, zoom, recadrage mobile ; ce n'est pas un quota (D44). Flux sensible au statut réel inconnu : l'état le plus prudent, non confirmé (« en traitement »), jamais un succès ; l'action suivante n'est jamais de repayer : vérifier le statut, avec un délai annoncé (D45).
Source : design/savoir/composition.md · États pertinents (l. 79-83) ; design/direction/boucle.md · Preuve d'état (l. 25), Test de résilience visuelle (l. 66-70).

## accueil-vide
**Signal.** Premier usage d'un produit, liste sans données, ou écran d'accueil à présenter (D44).
**Geste.** Pour présenter la proposition, l'état qui ouvre la page est rempli, avec des valeurs marquées comme exemple si besoin ; l'état vide se conçoit pour l'usage réel. Lorsque la première utilisation réelle commence sans données, l'état vide conçu est l'accueil du produit : il dit ce qui apparaîtra ici et propose le premier geste ; l'état rempli de démonstration se montre à côté dans la livraison, marqué comme tel, sans le remplacer dans le produit (D44). Premier contact : mets au premier plan un objet concret quand la personne doit comprendre tout de suite un mécanisme ; un geste ou une promesse quand le contexte demande d'abord de la retenue ou de la confiance (D44).
**Condition.** Entre objet concret et promesse, aucun ne gagne par défaut (D44). Une personne, une histoire ou une donnée sensible ne sert pas d'argument avant que le contexte l'autorise (D44).
Source : design/produit/interface.md · UI-UX-REALITY (l. 7) ; design/savoir/qualite-creative.md · CFT-04a (l. 244-250).

## troncature
**Signal.** Un texte peut dépasser sa place : nom long, montant, adresse, libellé de bouton, autre langue (D49).
**Geste.** Une information critique (montant, date, statut, nom d'une personne (client, patient, payeur), conséquence d'une action) ne se tronque jamais : elle passe à la ligne, ou son conteneur s'agrandit (D49). Le libellé d'une transaction ou d'un élément est secondaire, sauf s'il est seul à l'identifier (D49). Une troncature (`text-overflow: ellipsis`, `line-clamp`) se réserve au texte secondaire, et le texte entier reste atteignable (titre de l'élément, détail, page suivante) (D49). Essaie le contenu long : le nom le plus long plausible, un montant à 7 chiffres, la langue la plus longue du produit (D44).
**Condition.** `check_render.py` relève les textes tronqués et coupés par un conteneur qui rogne ; ils sont une alerte à juger : critique → corrige, secondaire → garde (D33). Les textes qui se recouvrent sont bloquants (D33).
Source : design/produit/plancher.md · RECETTE-RENDU, Texte (l. 113).

## saisie-erreur
**Signal.** Un formulaire, un champ, une recherche ou une étape d'identification (D44).
**Geste.** Une étiquette visible accompagne chaque champ, liée par `<label for>` ; un texte d'exemple n'est pas une étiquette (D49). Une information déjà donnée ne se redemande pas ; `autocomplete` renseigné (D49). Accepte les formats courants (espaces, virgule, « k » pour un montant) et montre la valeur comprise ; refuse l'ambigu et l'incomplet, vérifiés à la sortie du champ ; un format externe (numéro national, code postal) reste NON VÉRIFIÉ sans source (D49). Un message d'erreur dit ce qui s'est passé, pourquoi si c'est utile, et comment reprendre ; il apparaît près de l'élément concerné, relié par `aria-describedby` (D49). La saisie de la personne est conservée et une action de reprise est proposée : corriger, réessayer ou revenir. Après une soumission bloquée, le focus va à l'erreur ou au résumé ; pendant la saisie, l'erreur s'annonce aux lecteurs d'écran (`aria-live`) sans déplacer le focus (D44).
**Condition.** Une capture montre le message ; seule une interaction montre la reprise : parcours l'erreur, la correction, jusqu'au succès ou à une issue claire (D44). Glisser : une alternative existe si le geste n'est pas essentiel (D44).
Source : design/savoir/composition.md · RCV-01 (l. 85-86) ; design/savoir/contexte.md · Accessibilité, Formulaires (l. 19) ; plancher.md · CONTROLES (l. 65).

## clavier-focus
**Signal.** Une boîte de dialogue, un menu, des onglets, une bascule de vues, ou une action révélée au survol (D49).
**Geste.** L'ordre de lecture et de tabulation suit l'ordre visuel (D44). Le focus se dessine comme les autres états, contraste d'au moins 3:1, jamais recouvert par un en-tête collant (D44). Boîte de dialogue : `aria-modal="true"`, focus piégé dedans (Tab et Maj+Tab), focus initial sur l'action sûre (Annuler) si elle détruit, fermeture par Échap, focus rendu à l'élément d'origine, sans attendre la fin d'une animation sous `prefers-reduced-motion` (D49). Bascule de 2 à 6 vues aux flèches : `tablist` si elle change le contenu affiché, `radiogroup` si c'est un filtre ; graisse constante entre l'état actif et inactif (D49). Menu : `aria-expanded` sur son bouton, flèches entre les items, Échap ferme et rend le focus au bouton (D49). Aucun `<div onClick>` : un bouton ou un lien (D49). Une action révélée au survol l'est aussi au focus (`:focus-within`) et visible d'office sur mobile (D49).
**Condition.** `check_render.py` mesure le clavier et le focus ; il ne juge pas l'ordre de lecture, qui se regarde sur capture (D44).
Source : design/savoir/contexte.md · Accessibilité (l. 11-21).

## engagement
**Signal.** Inscription, abonnement, paiement, consentement, résiliation, ou action irréversible (D44).
**Geste.** Refuser, annuler ou se désabonner reste aussi visible et aussi court qu'accepter (D44). Exclus : formule culpabilisante sur le refus (« Non merci, je préfère payer plus »), option présélectionnée en faveur de l'offre, prix ou frais révélés à la fin, résiliation par un parcours plus long que l'inscription (D44). Un bouton déclenche une action réellement en place, mène à une action réellement disponible, ou dit sa limite (D44). Action irréversible : une confirmation qui nomme la conséquence, ou une annulation possible juste après (D49). Essai gratuit : date de fin et passage payant dits avant l'accord (D49). Chaque bouton se nomme par son effet (« Garder le rendez-vous », « Annuler et payer 5 000 FCFA »), jamais « Annuler » seul quand annuler coûte (D49).
**Condition.** Une exception demandée par la personne est déclarée dans la réponse. Une démo ne simule pas une conséquence externe (paiement, envoi) comme réelle (D44).
Source : design/produit/interface.md · Flux d'engagement (l. 27) ; design/direction/premier-objet.md · CTA (l. 24).

## mobile
**Signal.** Écran à 390 px, tableau, ou contenu qui charge (D44).
**Geste.** Cibles tactiles de 44 px pour l'action principale, 24 px au moins ailleurs, ou l'espacement équivalent (D49). Chargement sans saut : place réservée aux images et aux données (dimensions, squelette à la taille finale) (D49). Sous 720 px, un tableau devient des cartes, sauf comparaison directe : première colonne figée, ou défilement horizontal du seul tableau, annoncé (D49). La page elle-même tient à 320 px de large sans défilement horizontal, et quand l'espacement du texte est agrandi (interligne 1,5 ; paragraphes 2 fois la taille ; lettres 0,12 em ; mots 0,16 em) (D44).
**Condition.** Pas de hauteur fixe sur un bloc de texte, pas de texte rendu en image (D44).
Source : design/savoir/contexte.md · Accessibilité, Texte, Cibles (l. 15, 18) ; plancher.md · CONTROLES (l. 53-66).
