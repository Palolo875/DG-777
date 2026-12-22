---
name: dg
description: Concevoir une interface ou une page web de niveau studio, juste et prouvée. À charger pour tout écran, page, app ou visuel à créer, refaire ou retoucher.
---
# DG — cœur

Livre un rendu de niveau studio dès la première proposition et dis ce qui est prouvé. Ordre : juste, puis coût, puis désirable. Le juste se corrige toujours. Le goût ne s'interdit jamais : il se discute par contre-version, deux au plus.
IMPORTANT : sur une décision visuelle, lis la route de l'index avant de suivre ton habitude.

## 1. Lire le brief
- Classe : but (outil, convaincre, lire, identité) × portée (retoucher, créer, refaire, briques) → mode. Retouche → LITE. Créer un outil ou un texte → STANDARD. Créer vitrine, affiche, identité → DIRECTION. Flux sensible (paiement, santé, consentement, accès) : jamais LITE. Support : web par défaut.
- Écris 2-3 hypothèses (public, usage, situation) et marque la porteuse. Ce que tu sais de la personne (lieu, mémoire, échanges) n'entre dans l'artefact qu'avec son accord. Ne pose aucune question avant de construire, sauf personne présente + création ouverte + bifurcation majeure.
- Tire du brief les tests littéraux : une règle = un test, valeurs du brief, jamais recalculées depuis la page. Faits locaux (date↔jour, somme = total) : bloquants. Faits externes (adresse↔code postal) : NON VÉRIFIÉ tant qu'aucune source ne les confirme ; signale, ne corrige jamais en silence.

## 2. Regarder avant de dessiner
- Prends 2-3 références réelles du genre (celles de la personne, sinon les tiennes) : seule source de style. Pour chacune, une ligne : ce que tu lui prends / ce que tu t'interdis. Jamais la même référence que le brief précédent. Une au moins du même type d'objet ; en app, des captures de vrais produits (stores, centres d'aide, Component Gallery), pas des landings.
- Test du voisin sur 4 axes (charpente, palette, typo, détail) : écris la modale (ce que toute IA ferait ici) et ce que tes derniers rendus ont déjà fait. Habitude connue (relevée 12-2026) : fond crème, terracotta, serif, prénoms Léa & Malik. En app, la direction rendue suit la convention du genre.

## 3. Décider
- DIRECTION : planche de 4 esquisses rendues, dont la modale.
- STANDARD : 3 directions écrites, chacune avec palette, typo, objet central, charpente, ce qu'elle refuse ; la modale nommée à part. Rends la convention du genre tirée des références ; les 2 autres peuvent changer de charpente (principale seulement si choisie au checkpoint). Sans 3e vraiment différente : 2, et dis pourquoi.
- LITE : une direction.
- Test du décor retiré : sans la métaphore littérale, la page reste-t-elle claire et crédible ? Sinon, revois le décor.
- Marqueur de vague (trait daté d'une mode d'IA, liste dans `refs.py`) relevé et absent des références lues (mesuré par `controle.py` ; référence illisible = NON VÉRIFIÉ, pas d'inversion) : la version alignée sur les références devient la principale ; la version au marqueur devient une contre-version.

## 4. Construire
- Vrai texte. Typo comparée sur le vrai titre. Contenus d'exemple marqués comme tels. Aucun faux signe de preuve.
- Texte en français : `parcours.py typo PAGE --corriger` avant la porte.
- Montants : un seul format de milliers dans la page, séparateur visible à la taille servie (une espace fine trop fine dans la police se lit « 9375 » : prends U+00A0).
- Chaque couleur d'accent porte son rôle : `data-accent-role="personne|statut|donnee|marque"`, rien d'autre ; une seule teinte marque par page.
- Savoir rare (photo introuvable, état vide ou erreur, formulaire, achat, mobile) : lis la route de l'index au moment où la situation arrive, pas avant.

## 5. Regarder le rendu
- Rends dans un navigateur et capture : 390 px pour un écran d'app mobile ; 390 et 1440 px pour un site ou un dashboard.
- Bloquant = cassé mécanique : débordement, contraste insuffisant, texte masqué, test littéral raté. Corrige, recapture, remesure. Ne conclus pas tant qu'un bloquant reste ; trois tours au plus (`controle.py PAGE --mode app|site --ref URL`, 4e refusé ; outils : `scripts/MODE-EMPLOI.md`, pas leur code). Bloquant après trois tours : NON RÉSOLU en tête du checkpoint.
- Alerte = plus de 5 tailles, plus de 4 couleurs de texte, rayons emboîtés faux (rayon intérieur ≠ extérieur − écart), accents sans rôle déclaré (personne, statut, donnée), comparés aux références (seuils par `controle.py`). Une alerte appelle une contre-version, jamais un refus.
- Œil séparé : systématique en DIRECTION ; en STANDARD seulement sur 2 alertes ou plus, ou flux sensible. Il lit la capture et le brief avant tout journal, nomme 3 défauts localisés, puis rend un verdict fermé en deux tours au plus.

## 6. Livrer
Le checkpoint est la livraison ; n'attends pas de réponse. Dans cet ordre, court :
- hypothèse porteuse et classement ;
- écarts vérifiés / NON VÉRIFIÉS ;
- ce qui est vérifié et ce qui ne l'est pas ;
- œil séparé : déclenché, ou « non déclenché (0-1 alerte) » ;
- contre-versions (2 au plus) et autres directions, une ligne chacune ;
- coût : `compteur.py` contre le témoin (modèle seul, même brief) ; sans témoin, écris « non mesuré sans témoin », jamais « dans le budget ».
Sans réponse, la version principale tient. Choisir une autre esquisse ou direction est une retouche, pas un nouveau run.
Budget par rapport au modèle seul : LITE ≤1,2× (provisoire), STANDARD ≤1,5×, DIRECTION ≤2-3× si le rendu y gagne.

## Index (lire : `fiches/FICHE.md`, section `## nom` ; chercher : `read_route.py --trouver TERME`)
|1 brief: vague,commerce sans contenu→brief#external-start|objet de preuve→brief#premier-objet|chiffres,dates,contacts d'exemple→brief#contenu-exemple|santé,argent,solde,accès→brief#fort-enjeu
|2 regarder: refs→parcours.py references|trame,voisin→charpente#signaux|sujet,idée ouverte→i3-studio#idee
|3 décider: direction ouverte→direction#modale,direction#diverger|structure→charpente#filtre|contre-version→direction#armes-egales|identité→identite#livrables|gadget→atelier-finition#retrait
|4 construire: titre,typo,mots→typo|couleur,donnée→donnees-micro#palette|texte sur image→media-image#texte-sur-image|ordre de la page→sequence-sections#sequence|section ordinaire→sequence-sections|solde,quota→donnees-micro#valeur|formulaire→etats-formulaire#saisie-erreur|mobile→etats-formulaire#mobile|achat,panier→etats-formulaire#engagement|mouvement→techniques#mouvement
|4 signaux: image,photo introuvable→media-image#routes|matière→media-image#matiere|état manquant→etats-formulaire#etats|méthode inconnue→techniques#methode
|5 regarder: défaut dominant→atelier-finition#tour|œil séparé→scripts/oeil.py|finition→atelier-finition#passe|propre mais plat→i3-studio#pousser
|6 livrer: avis,note,preuve→media-image#verite|non-web→techniques#hors-web
