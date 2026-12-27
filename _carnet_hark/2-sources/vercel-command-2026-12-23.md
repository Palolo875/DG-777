# vercel-labs/web-interface-guidelines, command.md — classement (D59, 23/12/2026)

Lu une seule fois (raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md, 23/12/2026 09h40). Rien ajouté aux fiches ni au cœur (gel avant l'étape 6).
Classes : **couvert** (fiche ou outil le fait déjà, vérifié par recherche dans coeur/fiches, SKILL.md, check_render.py V1.8, porte.py) ; **mesurable** (un contrôle de rendu pourrait le relever ; pas fait, gel) ; **réserve** (bon conseil, à prouver par un gain au banc) ; **écarté** (propre à React/Next, à la langue anglaise, ou hors du rôle de DG).

| Section | Point | Classe | Où / pourquoi |
|---|---|---|---|
| Accessibilité | bouton icône sans aria-label ; image sans alt ; contrôle sans label | couvert | check_render.py (nom accessible, img sans alt) ; techniques, etats-formulaire |
| Accessibilité | gestionnaires clavier, button vs div onClick, HTML sémantique avant ARIA | couvert | check_render.py (tabulation réelle) ; etats-formulaire#clavier-focus |
| Accessibilité | icônes décoratives aria-hidden | réserve | utile, non mesuré seul |
| Accessibilité | aria-live sur toasts et validation | couvert | etats-formulaire |
| Accessibilité | titres hiérarchiques | couvert | porte.py D59 (saut de titre) |
| Accessibilité | lien d'évitement ; scroll-margin-top sur ancres | mesurable | non relevé ; vitrine courte = faible enjeu |
| Accessibilité | sous-titres, contrôles média | réserve | rare dans nos livrables |
| Focus | focus visible, jamais outline:none sans remplaçant, :focus-visible | couvert | check_render.py (changement de style et contraste WCAG 1.4.11) ; etats-formulaire#clavier-focus |
| Focus | :focus-within, barre collante qui couvre l'élément focalisé | couvert en partie | porte.py collisions (I3) pour le texte ; pas pour le focus |
| Formulaires | autocomplete, name, type et inputmode | couvert en partie | etats-formulaire (autocomplete) ; inputmode absent → mesurable |
| Formulaires | ne jamais bloquer le collage | couvert | etats-formulaire |
| Formulaires | label cliquable, zone unique case + libellé | couvert | check_render.py (cibles) |
| Formulaires | erreurs à côté du champ, focus sur la 1re erreur, bouton actif jusqu'à l'envoi | couvert | etats-formulaire#saisie-erreur |
| Formulaires | spellcheck off, placeholders en « … », autocomplete="off" hors authentification, alerte avant de quitter | écarté | détail d'implémentation ; le placeholder-exemple contredit nos états (le label porte le sens) |
| Animation | prefers-reduced-motion | couvert | techniques#mouvement, etats-formulaire |
| Animation | transform/opacity seulement ; jamais transition: all ; transform-origin ; SVG fill-box ; interruptible | réserve | performance ; transition: all est mesurable (CSS calculé) |
| Animation | boucle > 5 s avec pause | couvert en partie | techniques#mouvement (mouvement réduit) ; pas la pause → réserve |
| Typographie | « … » et guillemets typographiques | couvert | typo#ecriture (français : « », espaces fines) |
| Typographie | espaces insécables (10 Mo) | couvert | porte.py milliers (D20/D32) |
| Typographie | « Chargement… » | réserve | etats-formulaire#etats couvre l'état, pas la ponctuation |
| Typographie | chiffres tabulaires ; text-wrap balance | couvert | donnees-micro ; typo |
| Contenu | textes longs, min-width:0, états vides, saisies courtes/longues | couvert | porte.py résilience (D10) ; etats-formulaire#troncature, #accueil-vide |
| Images | width et height explicites | couvert | check_render.py / porte.py (dimensions) ; media-image |
| Images | lazy sous la ligne de flottaison, fetchpriority au-dessus | mesurable | non relevé ; gain non mesuré |
| Performance | virtualisation, lectures de layout, contrôles non contrôlés, hydratation | écarté | propre à React ; nos livrables sont des pages statiques |
| Performance | preconnect, preload des polices, vidéo plutôt que GIF | réserve | chargement ; à prouver |
| Navigation | l'URL reflète l'état (filtres, onglets) ; vrais liens a | réserve | utile pour une app ; pas pour une vitrine |
| Navigation | action destructive avec confirmation ou annulation | couvert | etats-formulaire#engagement |
| Tactile | touch-action, tap-highlight, overscroll-behavior, inert pendant le glisser, autoFocus mobile | réserve | polish natif ; techniques#mobile-natif en couvre l'esprit |
| Tactile | geste seul sans alternative clic/clavier | couvert | etats-formulaire#clavier-focus |
| Mise en page | safe-area-inset | mesurable | absent des fiches ; utile en plein écran mobile |
| Mise en page | pas de barre de défilement parasite | couvert | porte.py débordements (390, 320 px) |
| Thème | color-scheme dark, meta theme-color, select natif en sombre | réserve | seulement si thème sombre |
| Langue | Intl.DateTimeFormat / NumberFormat ; translate="no" sur les marques | couvert en partie | typo (formats français, milliers) ; translate="no" → réserve |
| Langue | langue par Accept-Language, pas l'IP | écarté | hors rôle |
| Survol | hover visible ; états plus contrastés qu'au repos | couvert en partie | etats-formulaire#etats ; porte.py D59 relève le survol qui pousse le flux |
| Rédaction | voix active, libellés précis, erreur avec la marche à suivre, chiffres en chiffres | couvert | typo#ecriture, etats-formulaire#saisie-erreur |
| Rédaction | Title Case, « & » plutôt que « and », 2e personne sans 1re | écarté | convention anglaise (Chicago) ; en français, la capitale reste au premier mot |
| Anti-motifs | zoom bloqué (user-scalable=no, maximum-scale=1) | couvert | porte.py 320 px / zoom 400 % ; etats-formulaire#mobile |
| Anti-motifs | les autres (paste, transition all, outline, div cliquable, images sans dimensions…) | déjà classés plus haut | — |

Bilan : la plupart des points d'accessibilité et de contenu sont déjà couverts (check_render.py V1.8 + porte.py + etats-formulaire). Restent mesurables sans règle nouvelle : lien d'évitement, inputmode, lazy/fetchpriority, safe-area, transition: all. Gelés jusqu'au résultat de l'étape 6.
