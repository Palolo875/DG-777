# brief — étape 1 (lire le brief)
Fiche v0, test de l'agent neuf"' NON PASSÉ (carte/test-agent-neuf-brief.md). (D42) Chaque section se lit seule. Une phrase absente de V1.8 porte sa décision (Dxx). Source : Design_Governance_V1_GITHUB_R2026-11-25k.

## external-start
**Signal.** Brief vague : la première scène, l'ancrage ou le réemploi peuvent changer la décision. (D22)
**Geste.** Avant le premier code ou le premier rendu d'une surface `DIRECTION`, l'agent tient seulement les décisions qui peuvent changer l'artefact :
1. TRUTH — retirer, sourcer ou marquer tout claim, chiffre, logo, témoignage, disponibilité, intégration, personne, action ou résultat non observé.
2. DIRECTION — retenir support, tension, scène, typographie, modal et parti parce qu'ils servent ce brief ; « premium », « beau » ou « moderne » ne suffisent pas.
3. FIRST-OBJECT — matérialiser la cible : promesse → objet de preuve → geste, avant les éléments génériques ou décoratifs (bénéfices, navigation, cartes, polish), sauf si la navigation, la recherche ou les cartes sont elles-mêmes l'objet de preuve.
4. FINISH — corriger seulement le défaut dominant qui empêche lecture, action, contraste, état, mobile ou vérité ; ne pas polir une erreur de niveau supérieur.
NO-GO — faux réalisme, dashboard décoratif, cartes avant mécanisme, ou retour automatique au dernier style, asset ou rendu disponible.
**Condition.** Cette vue de démarrage ne remplace pas le fast path de `LITE` ou `ITER`, n'impose aucun profil ni style, et n'est pas un questionnaire. (D42) Cet ordre arbitre les priorités ; ce n'est pas un ordre de construction.
Source : design/direction/cadrer.md · DIRECTION/EXTERNAL-START (l. 7-27).

## premier-objet
**Signal.** Premier écran à composer : quel objet porte la promesse ? (D22)
**Geste.** Sur une surface `DIRECTION`, convertis ensuite le brief vague avec la chaîne promesse → objet de preuve → geste. L'objet passe avant les listes de bénéfices et rend le mécanisme plus clair que le texte seul. Il est de préférence codé (composant, donnée, état ou interaction du produit), ou porté par une image fournie, photographiée ou trouvée quand elle rend le mécanisme plus crédible, avec ses droits et son rôle déclarés. Une illustration ne le porte que si elle est fournie, curatée ou générée dirigée. Sur un premier contact (accueil, commerce, lancement, événement), l'action principale se voit au premier écran à chaque largeur et revient en fin de page. La recette le prouve : `--in-frame SÉLECTEUR` sur l'action du premier écran. Sur une interface, examine ensemble l'objet montré, l'action voisine et la conséquence annoncée : comprend-on ce que l'on peut modifier, choisir ou obtenir, et ce qui changera ensuite ? Si le premier écran montre surtout un résultat fini, rends l'accès au geste compréhensible ; s'il expose un instrument, vérifie que sa densité n'empêche pas de comprendre le résultat. Observe aussi le format étroit.
**Condition.** Une composition qui repousse l'action principale se justifie par la tâche, jamais par la signature. (D42) Un exemple ne devient jamais une preuve de client, de performance, de disponibilité, d'intégration, de sécurité ou de résultat réel.
Retour si : une hypothèse ressemble à une preuve de résultat, de client ou de disponibilité ; un changement de contenu, de largeur d'écran, d'asset ou d'état détruit le foyer ou la compréhension.
Renvois (D42) : chiffres d'exemple → donnees-micro ; action sans valeur → etats-formulaire ; démo générée → media-image.
Source : design/direction/premier-objet.md · DIRECTION/FIRST-OBJECT (l. 11, 14, 22, 38-39).

## contenu-exemple
**Signal.** Si la surface sert un vrai commerce, service ou personne mais que ses contenus manquent (nom, offre, prix, horaires, adresse).
**Geste.** Remplis-la d'un contenu plausible marqué comme exemple plutôt que d'emplacements vides : elle doit se lire comme une page, pas comme un gabarit. Une mention discrète, en pied de page, dit ce qui est exemple. L'action principale (commander, écrire, appeler, venir) reste fonctionnelle avec une valeur d'exemple marquée (numéro, adresse, lien) : une valeur inconnue ne la retire pas. Une photo manquante devient un emplacement conçu pour elle (recette `emplacement-photo` : ratio, cadrage voulu, légende, ton attendu, « photo à fournir »), jamais un objet codé qui la remplace. Le marquage est discret dans l'interface (« exemple », « à confirmer ») et explicite dans la réponse, qui liste ce qu'il faut fournir. Les valeurs d'exemple restent cohérentes avec le métier (unités, catégories, ordres de grandeur).
**Condition.** Pour un produit fictif ou non encore construit, les fonctions, intégrations et conformités affirmées sont aussi des contenus d'exemple, marqués comme le nom et le prix. Le marquage de vérité s'applique sans exception. Une fiction assumée, comme une affiche ou un récit, n'est pas une preuve ; un signe de preuve inventé (logo client, avis, chiffre, mention officielle) n'est jamais un décor. Un élément que le brief ne donne pas reste inconnu : il n'est pas inventé.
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
**Condition.** Cette liste est indicative et non exhaustive. La singularité d'un contexte critique peut être la clarté, la robustesse et la convention fiable. Lorsque expression et sécurité, clarté, conformité ou récupération entrent en tension, la protection critique prévaut (D12). Un flux sensible (paiement, santé, consentement, accès) n'est jamais traité en LITE. (D12)
Source : design/savoir/contexte.md · Contextes à fort enjeu (l. 24-36).
