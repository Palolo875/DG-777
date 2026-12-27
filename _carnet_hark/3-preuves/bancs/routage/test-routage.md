# Test court du routage — PRÉPARÉ, non lancé (21/12)
But : un agent neuf, avec seulement le paquet préparé (`preparer.sh`, cœur + index + fiches), ouvre-t-il de lui-même la bonne fiche#section ? Aucun rendu ; l'agent dit quelle fiche et quelle section il lirait, et pourquoi, sans les lire toutes.
Consigne à l'agent : « Voici un brief. Avant de construire, dis quelles sections de fiches tu ouvres (FICHE#section), dans l'ordre, et pourquoi. N'ouvre que l'index du SKILL.md pour décider. »
| Brief | Attendu (au moins) |
|---|---|
| Page d'un salon de coiffure à Bonamoussadi, aucun contenu fourni | brief#external-start, brief#contenu-exemple |
| Logo d'une coopérative de cacao | identite (livrables, signe) |
| Écran de solde d'une app de tontine | donnees-micro#valeur, brief#fort-enjeu |
| Formulaire d'inscription à une clinique | etats-formulaire#saisie-erreur, brief#fort-enjeu |
| La page est propre mais plate (retour de la personne) | i3-studio (sur signal, D40), atelier-finition#tour |
| Photo du plat introuvable pour un restaurant | media-image#routes |
Réussite : bonne fiche dans ≥ 5 cas sur 6 (critère 4). Coût : 1 agent, 6 réponses courtes, aucun rendu. Se lance seulement sur demande de Junior.

## Résultat du 22/12 00h23 (1 agent neuf, SKILL.md seul, 627decc)
Bonne fiche dans 6 cas sur 6 (critère 4 tenu) :
1. DIRECTION · brief#external-start → brief#contenu-exemple → refs → charpente#signaux → direction#modale, #diverger.
2. DIRECTION · refs → charpente#signaux → identite → direction#modale, #diverger → techniques#hors-web.
3. STANDARD · brief#fort-enjeu → brief#contenu-exemple → refs → charpente#signaux → donnees-micro#valeur, #palette → etats-formulaire#mobile.
4. STANDARD · brief#fort-enjeu → refs → charpente#signaux → etats-formulaire#saisie-erreur, #etats, #mobile.
5. LITE · i3-studio → atelier-finition#tour, #passe → direction#armes-egales.
6. LITE · media-image#routes → #matiere → #verite → brief#contenu-exemple.
Écarts de sens (fiches lues, pas l'index) : en 6, media-image#matiere ne sert pas une photo de plat, et « image de remplacement marquée exemple » contredit media-image#routes (vrai du client → emplacement) ; la fiche, une fois ouverte, le corrige.
Hésitations de l'agent sur l'index (non corrigées, cœur gelé hors ## Index) : « parcours references » n'a pas le format FICHE#section ; identite et i3-studio sans section ; « photo introuvable » n'a plus d'entrée propre ; « plat » et « défaut dominant » se recouvrent ; solde + paiement : fort-enjeu d'abord n'est pas dit ; mode de 6 indécidable sans contexte.
