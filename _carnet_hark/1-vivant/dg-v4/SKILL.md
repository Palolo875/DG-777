---
name: dg
description: Concevoir une interface ou une page web de niveau studio, juste et prouvée. À charger pour tout écran, page, app ou visuel à créer, refaire ou retoucher.
---
# DG — cœur

> Cœur v4, antérieur à la constitution v1.13. En cas d'écart, la constitution v1.13 et la consigne Studio priment (D105-D115).

Livre un rendu de niveau studio dès la première proposition et dis ce qui est prouvé. Ordre : juste, puis coût, puis désirable. Le juste se corrige toujours. Le goût ne s'interdit jamais : il se discute en une ligne dans la note, jamais par une version de plus (D72).
IMPORTANT : sur une décision visuelle, lis la route de l'index avant de suivre ton habitude.

## 1. Lire le brief
- Classe : but (outil, convaincre, lire, identité) × portée (retoucher, créer, refaire, briques) → mode. Retouche → LITE. Créer un outil ou un texte → STANDARD. Créer vitrine, affiche, identité → DIRECTION. Flux sensible (paiement, santé, consentement, accès) : jamais LITE. Support : web par défaut.
- Écris 2-3 hypothèses (public, usage, situation) et marque la porteuse. Ce que tu sais de la personne (lieu, mémoire, échanges) n'entre dans l'artefact qu'avec son accord. Ne pose aucune question avant de construire, sauf personne présente + création ouverte + bifurcation majeure.
- Tire du brief les tests littéraux : une règle = un test, valeurs du brief, jamais recalculées depuis la page. Faits locaux (date↔jour, somme = total) : bloquants. Faits externes (adresse↔code postal) : NON VÉRIFIÉ sans source ; signale, ne corrige jamais en silence.

## 2. Regarder avant de dessiner
- Prends 2-3 références réelles du genre (celles de la personne, sinon les tiennes), vraiment lues (sinon, dis pourquoi) : seule source de style. Pour chacune, une ligne : ce que tu lui prends / ce que tu t'interdis. Jamais la même référence que le brief précédent. Une au moins du même type d'objet ; en app, des captures de vrais produits (stores, centres d'aide), pas des landings.
- Test du voisin sur 4 axes (charpente, palette, typo, détail) : écris la modale (ce que toute IA ferait ici) et ce que tes derniers rendus ont déjà fait. Habitude connue (12-2026) : fond crème, terracotta, serif, prénoms Léa & Malik. En app, la direction rendue suit la convention du genre.

## 3. Décider
- DIRECTION (`direction#choix-idee`, D129-D130, amende D82) : idée choisie sur texte ; fait absent → idée conditionnelle, 1-2 questions fermées max si l'humain choisit. Autonome : les juges choisissent parmi les inconditionnelles ; étiquettes « choisie sans humain, non vérifiée » (+ 2 suivantes) et, selon le brief, « plafond limité par le brief », conditionnelles au bulletin. Rends I et l'ordinaire A à armes égales ; le duel vérifie seulement qu'I tient sans défaut du plancher ; sinon idée suivante, A en dernier recours. Avant tout rendu, fiche de direction (7 lignes) dans `idee.md` (`direction#fiche-direction`, P12-P13).
- STANDARD : 3 directions écrites, chacune avec palette, typo, objet central, charpente, ce qu'elle refuse ; la modale nommée à part. Rends la convention du genre tirée des références ; les 2 autres peuvent changer de charpente (principale seulement si choisie au checkpoint). Sans 3e vraiment différente : 2, et dis pourquoi.
- LITE : une direction.
- Test du décor retiré : sans la métaphore littérale, la page reste-t-elle claire et crédible ? Sinon, revois le décor.
- Marqueur de vague (trait daté d'une mode d'IA, liste dans `refs.py`) relevé et absent des références lues (mesuré par `controle.py` ; référence illisible = NON VÉRIFIÉ) : la version alignée sur les références devient la principale ; le marqueur écarté est noté dans la note (D72).

## 4. Construire
- Vrai texte. Typo comparée sur le vrai titre ; note choix et raison (police système permise si justifiée). Contenus d'exemple marqués comme tels. Aucun faux signe de preuve.
- Texte français : `parcours.py typo PAGE --corriger` avant la porte.
- Montants : un seul format de milliers par page, séparateur visible à la taille servie (prends U+00A0 : l'espace fine peut se lire « 9375 »).
- Chaque couleur d'accent porte son rôle : `data-accent-role="personne|statut|donnee|marque"`, rien d'autre ; une seule teinte marque par page.
- Savoir rare (photo introuvable, état vide ou erreur, formulaire, achat, mobile) : lis sa route quand la situation arrive.

## 5. Regarder le rendu
- Rends et capture : 390 px pour un écran d'app ; 390 et 1440 px pour un site ou un dashboard. Regarde-la, note au moins un constat concret (défaut, point vérifié).
- Hors LITE, ces trois traces (références, typo, capture) vont dans `traces.md` ; manquante sans raison = bloquant.
- Bloquant = cassé mécanique : débordement, contraste insuffisant, texte masqué, test littéral raté. Corrige, recapture, remesure. Ne conclus pas tant qu'un bloquant reste ; trois tours au plus (`controle.py`, 4e refusé ; usage : `scripts/MODE-EMPLOI.md`, pas le code). Bloquant après trois tours : NON RÉSOLU en tête du checkpoint.
- Alerte = trop de tailles ou de couleurs de texte (5 et 4 sans références, sinon les leurs), rayons emboîtés faux (intérieur ≠ extérieur − écart), accent sans rôle déclaré. Une alerte se corrige ou se justifie en une ligne, jamais un refus (D72).
- Œil séparé : systématique en DIRECTION ; en STANDARD seulement sur 2 alertes ou plus, ou flux sensible. Il lit capture et brief avant tout journal, nomme 3 défauts localisés, puis un verdict fermé, deux tours au plus. Demandes de l'œil (`défaut`, `idée`, `matière`) dans `demandes.md`, toutes faites ou refusées avec raison avant livraison, dans les lots existants ; portée à l'écran (`atelier-finition#demandes`, D131). À la fin, il dit l'idée qu'il voit sans lire la phrase écrite ; comparer à `idee.md` (D132).

## 6. Livrer
Le checkpoint est la livraison, sans attendre de réponse. Dans cet ordre :
- hypothèse porteuse et classement ;
- écarts vérifiés / NON VÉRIFIÉS ;
- ce qui est vérifié et ce qui ne l'est pas ;
- œil séparé : déclenché, ou « non déclenché (0-1 alerte) » ;
- autres directions, une ligne chacune ;
- coût : `compteur.py` contre le témoin (modèle seul, même brief) : LITE ≤1,2× (provisoire), STANDARD ≤2× la durée (+appels, octets), DIRECTION ≤2-3× si le rendu y gagne ; sans témoin, « non mesuré sans témoin », jamais « dans le budget ».
Sans réponse, la version principale tient. Choisir une autre esquisse ou direction = retouche, pas nouveau run.

## Index (lire : `fiches/FICHE.md`, section `## nom` ; chercher : `read_route.py --trouver TERME`)
|1 brief: vague,commerce sans contenu→brief#external-start|objet de preuve→brief#premier-objet|chiffres,dates,contacts d'exemple→brief#contenu-exemple|santé,argent,solde,accès→brief#fort-enjeu
|2 regarder: refs→parcours.py references|trame,voisin→charpente#signaux|sujet,idée ouverte→i3-studio#idee
|3 décider: direction ouverte→direction#modale,direction#diverger|structure→charpente#filtre|comparaison→direction#armes-egales|identité→identite#livrables|gadget→atelier-finition#retrait
|4 construire: titre,typo,mots→typo|couleur,donnée→donnees-micro#palette|texte sur image→media-image#texte-sur-image|ordre de la page→sequence-sections#sequence|section ordinaire→sequence-sections|solde,quota→donnees-micro#valeur|formulaire→etats-formulaire#saisie-erreur|mobile→etats-formulaire#mobile|achat,panier→etats-formulaire#engagement|mouvement→techniques#mouvement
|4 signaux: image,photo introuvable→media-image#routes|matière→media-image#matiere|état manquant→etats-formulaire#etats|méthode inconnue→techniques#methode
|5 regarder: défaut dominant→atelier-finition#tour|œil séparé→scripts/oeil.py|finition→atelier-finition#passe|propre mais plat→i3-studio#pousser
|6 livrer: avis,note,preuve→media-image#verite|non-web→techniques#hors-web
