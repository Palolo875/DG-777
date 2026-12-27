# brief — étape 1 (lire le brief)
Fiche v3, modèle validé (D42, D44, D45). Chaque section se lit seule. Une phrase absente de V1.8 porte sa décision (Dxx). Source : Design_Governance_V1_GITHUB_R2026-11-25k.

## external-start
**Signal.** Brief vague sur une surface `DIRECTION` (D22, D44).
**Geste.** À l'étape Décider (planche de 4 esquisses), arbitre dans cet ordre de priorité, puis reporte ces choix sous l'hypothèse porteuse au checkpoint (D18, D44) :
1. TRUTH — retirer, sourcer ou marquer tout claim, chiffre, logo, témoignage, disponibilité, intégration, personne, action ou résultat non observé.
2. DIRECTION — retenir la mise en page, le ton, la typographie et la version banale que tu refuses (la modale), parce qu'ils servent ce brief (D44) ; « premium », « beau » ou « moderne » ne suffisent pas.
3. FIRST-OBJECT — matérialiser la cible : promesse → objet de preuve → geste, avant les éléments génériques ou décoratifs (bénéfices, navigation, cartes, polish), sauf si la navigation, la recherche ou les cartes sont elles-mêmes l'objet de preuve.
4. FINISH — après le rendu, corriger seulement le défaut dominant (D44) ; ne pas polir une erreur de niveau supérieur.
NO-GO — faux réalisme (fausse capture, faux compte, chiffre d'usage présenté comme réel), dashboard décoratif (graphiques sans vraie donnée), cartes avant mécanisme, ou retour automatique au dernier style, asset ou rendu disponible (D44).
La modale reste sur la planche comme version refusée ; TRUTH vaut pour les 4 esquisses, les autres NO-GO pour les versions proposées (D44).
**Condition.** Pas pour une retouche (LITE) ; aucun style imposé ; pas un questionnaire : seule la règle de question du cœur s'applique (D44). Cet ordre arbitre les priorités ; ce n'est pas un ordre de construction.
Source : design/direction/cadrer.md · DIRECTION/EXTERNAL-START (l. 7-27).

## premier-objet
**Signal.** Premier écran d'une surface `DIRECTION` (vitrine, affiche, identité) à composer. (D22, D44)
**Geste.** Pars de la chaîne promesse → objet de preuve (ce qui rend la promesse visible) → geste (l'action de la personne) (D44). L'objet passe avant les listes de bénéfices et rend le mécanisme plus clair que le texte seul. Il est de préférence codé (composant, donnée, état ou interaction du produit), ou porté par une image fournie, photographiée ou trouvée quand elle rend le mécanisme plus crédible, avec ses droits et son rôle déclarés dans la réponse (D44). Une illustration seulement si elle est fournie, choisie ou générée sur une direction écrite (D44). Sur un premier contact (accueil, commerce, lancement, événement), l'action principale se voit au premier écran à chaque largeur et revient en fin de page. Preuve : `python3 scripts/check_render.py page.html --widths 390,1440 --in-frame SÉLECTEUR` (paquet V1.8, ce seul test ; porte.py reste la porte) échoue si l'action sort de l'écran (D44). Bouton sans vraie destination : visible, il déclare sa limite (D44). Examine ensemble l'objet montré, l'action voisine et la conséquence annoncée (D44).
**Condition.** Une composition qui repousse l'action se justifie par la tâche, jamais par l'originalité (D44). Un exemple ne devient jamais une preuve de client, de performance, de disponibilité, d'intégration, de sécurité ou de résultat réel.
Reprends le contenu, l'asset ou la mise en page si une hypothèse passe pour une preuve, ou si un autre contenu, une autre largeur ou un autre état casse ce qu'on voit en premier (D44).
Renvois (D44) : chiffres d'exemple cohérents → coeur/fiches/donnees-micro.md ; bouton sans vraie destination → coeur/fiches/etats-formulaire.md ; image générée → coeur/fiches/media-image.md.
Source : design/direction/premier-objet.md · DIRECTION/FIRST-OBJECT (l. 11, 14, 22, 38-39).

## contenu-exemple
**Signal.** Si la surface sert un vrai commerce, service ou personne mais que ses contenus manquent (nom, offre, prix, horaires, adresse). Aussi : produit fictif ou démo (D44).
**Geste.** Remplis-la d'un contenu plausible marqué comme exemple plutôt que d'emplacements vides : elle doit se lire comme une page, pas comme un gabarit. Une mention discrète, en pied de page, dit ce qui est exemple. Une photo manquante devient un emplacement conçu pour elle (ratio, cadrage voulu, légende, ton attendu, « photo à fournir » ; `python3 scripts/parcours.py recette emplacement-photo`), jamais un objet codé qui la remplace (D44). Le marquage est discret dans l'interface (« exemple », « à confirmer ») et explicite dans la réponse, qui liste ce qu'il faut fournir. Valeurs cohérentes avec le métier (unités, ordres de grandeur) (D44).
**Frontière.** Offre (les produits courants du métier), prix et horaires : exemple plausible marqué (D44). Lieu réel : adresse et téléphone jamais inventés, affichés « à fournir » (D44). Histoire, spécialité propre à ce lieu, avis, logos, chiffres de preuve et tout ce qui signe le caractère réel du lieu : inconnu, demandé, jamais inventé (D44).
**Condition.** L'action principale (commander, écrire, appeler, venir) reste visible, sans lien, avec sa valeur « à fournir » ; une valeur inconnue ne la retire pas (D44). Produit fictif ou démo : numéro, courriel ou lien visiblement factices, marqués « exemple », sans tel:, mailto: ni paiement actif ; photos : emplacement, ou image générée marquée (media-image) (D44). Pour un produit fictif ou non encore construit, les fonctions, intégrations et conformités affirmées sont aussi des contenus d'exemple, marqués comme le nom et le prix. Un signe de preuve inventé (logo client, avis, chiffre, mention officielle) n'est jamais un décor.
Source : design/direction/cadrer.md · CNT-01 (l. 41-46) ; savoir/qualite-creative.md · CFT-01 (l. 104) ; references/recettes.md · emplacement-photo.

## fort-enjeu
**Signal.** Le brief touche une catégorie du tableau (santé, paiement, sécurité, data dense, temps réel). (D22)
**Geste.**
| Catégorie | Exemples | Priorité |
|---|---|---|
| Réglementé ou sécurité critique | Santé, paiement, commande machine, sécurité. | Convention, confirmation, traçabilité, prévention et récupération. |
| Décision intensive | Supervision, finance professionnelle, data dense. | Hiérarchie, densité utile, vitesse de lecture et précision. |
| Réactivité ou gameplay | Jeu, contrôle temps réel, action à latence sensible. | Lisibilité, feedback et réponse immédiate. |
Résous la direction par hiérarchie, contenu, confirmation et robustesse, non par un effet spectaculaire.
**Condition.** Cette liste est indicative et non exhaustive. La singularité d'un contexte critique peut être la clarté, la robustesse et la convention fiable. Lorsque expression et sécurité, clarté, conformité ou récupération entrent en tension, la protection critique prévaut (D12). Un flux sensible (paiement, santé, consentement, accès) n'est jamais traité en LITE (D12). Demande de spectaculaire sur un flux critique : le dire au checkpoint, et mettre l'audace dans la hiérarchie et la typographie ; un mouvement court qui confirme un état est permis, un effet qui retarde ou masque le statut ne l'est pas (D44). Statut réel inconnu : l'état le plus prudent, non confirmé (« en traitement », « en attente »), jamais un succès confirmé (D45).
Source : design/savoir/contexte.md · Contextes à fort enjeu (l. 24-36).
