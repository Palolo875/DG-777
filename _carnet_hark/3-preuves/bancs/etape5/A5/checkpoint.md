# Checkpoint — Formulaire d'inscription Mboa Sound (3 étapes, mobile)

## Livrables (tous dans /workspace/work/a5/dg-run/livrable/)
- `inscription.html` — page unique, autonome (HTML + CSS + JS en ligne, aucune ressource externe, aucun serveur).
- `capture-390-premier-ecran.png` — étape 1, viewport 390×844 (@2x).
- `capture-390-page-entiere.png` — étape 1, page entière à 390 px.
- Captures complémentaires (même largeur, page entière) : `capture-390-erreurs.png` (envoi vide), `capture-390-chargement.png` (chargement simulé des créneaux), `capture-390-violon-complet.png`, `capture-390-etape2.png`, `capture-390-etape3.png` (erreur de téléphone en cours de correction), `capture-390-confirmation.png`.
- Script de vérification : `/workspace/work/a5/dg-run/test_shots.py` (Playwright/Chromium, 390 px, mobile).

## Ce que fait le formulaire
1. **L'élève** — « Prénom de l'élève », « Nom de l'élève », « Date de naissance » (groupe de 3 champs Jour / Mois / Année, clavier numérique, passage auto au champ suivant), « Instrument » (5 grands boutons radio). Âge contrôlé de 6 à 17 ans au 11 janvier 2027 (né entre le 12/01/2009 et le 11/01/2021) ; l'âge à la rentrée s'affiche dès que la date est valide (« Nadia aura 10 ans à la rentrée. »).
2. **Le créneau** — à chaque arrivée : 2 s de chargement simulé (spinner + squelettes, annoncé via `role="status"`), puis les créneaux de l'instrument choisi en radios « Créneau ». Violon : encart « Violon : complet » et bouton « Choisir un autre instrument » (retour à l'étape 1, focus sur l'instrument) ; pas de bouton Continuer.
3. **Vous joindre** — « Nom du parent », « Téléphone » (préfixe +237 affiché ; accepte 6 91 23 45 67, +237…, 00237… ; exige 9 chiffres commençant par 6 ou 2), « E-mail (facultatif) » (vérifié seulement s'il est rempli), récapitulatif « Votre demande » avec liens « Modifier », case « J'accepte le règlement de l'école », bouton « Envoyer l'inscription ».
- **Envoi simulé** (1,5 s, bouton verrouillé « Envoi en cours… » contre le double envoi) → **confirmation** : n° de dossier (MBS-27-xxxx, aléatoire), étapes suivantes (appel de l'école ; 15 000 FCFA payés à l'école le lundi 11 janvier 2027, rien en ligne), récapitulatif complet, « Inscrire un autre enfant ».

## Décisions prises (sans personne pour arbitrer)
- **Date de naissance en 3 champs** plutôt que `type=date` : date mémorable, sélecteur natif pénible pour remonter de 10 ans sur Android (référence GOV.UK Dates). Le libellé exact « Date de naissance » est la légende du `fieldset role="group"`, donc le nom accessible du groupe.
- **Radios plutôt que listes déroulantes** pour Instrument et Créneau : 5 et ≤2 options, tout visible, cibles ≥ 54 px.
- **Indisponibilité du violon révélée à l'étape 2**, comme dans les données (les créneaux arrivent au chargement) ; je n'ai inventé ni liste d'attente ni instrument de remplacement.
- **Validation à la soumission de chaque étape** (pas au fil de la frappe) : résumé « Il y a un problème » en tête, focalisé, avec liens vers chaque champ, message identique à côté du champ, préfixe « Erreur : » dans le `<title>`.
- **Progression** : « Étape n sur 3 », barre à 3 segments (`aria-current="step"`, textes masqués « Terminée / En cours »), titre de page « Étape n sur 3 : … », focus sur le h1 à chaque changement d'étape.
- **Bouton Retour du téléphone géré** (`history.pushState`) : il revient à l'étape précédente sans perdre la saisie ; après l'envoi, il reste sur la confirmation.
- Les infos clés (3 étapes, rentrée, 15 000 FCFA à l'école, aucun paiement en ligne) sont dites dès le premier écran.
- `prefers-reduced-motion` coupe les animations ; espaces insécables devant les deux-points.

## Vérifications faites (Chromium headless, 390 px, mobile)
- Noms accessibles retrouvés à l'identique : Prénom de l'élève, Nom de l'élève, Date de naissance (groupe), Instrument (groupe), Créneau (groupe), Nom du parent, Téléphone, E-mail (facultatif), J'accepte le règlement de l'école, Envoyer l'inscription.
- Envoi vide → 4 erreurs ; né en 2022 → erreur d'âge ; Violon → complet ; téléphone à 8 chiffres → erreur ; exemple valide (Nadia Ekwalla, 3/5/2016, Piano, samedi 9 h-10 h, Paul Ekwalla, +237 6 91 23 45 67) → confirmation correcte.
- Aucune erreur JavaScript, pas de débordement horizontal (scrollWidth = 390).

## Limites
- Pas de lecteur d'écran réel testé (vérifié via l'arbre d'accessibilité de Playwright seulement) ; pas testé sur Safari iOS.
- Rien n'est conservé si la page est rechargée (pas de stockage local, volontairement).
- Le numéro de dossier est fictif et aléatoire.

## Références utilisées
- W3C WAI, Multi-page Forms (progression dans le titre et le h1, indicateur d'étapes avec texte masqué) : https://www.w3.org/WAI/tutorials/forms/multi-page/
- GOV.UK Design System, Error summary (résumé focalisé, liens vers les champs, « Erreur : » dans le titre) : https://design-system.service.gov.uk/components/error-summary/
- GOV.UK Design System, Dates (dates mémorables en 3 champs numériques, exemple avec jour ≥ 13 et mois ≤ 9) : https://design-system.service.gov.uk/patterns/dates/
