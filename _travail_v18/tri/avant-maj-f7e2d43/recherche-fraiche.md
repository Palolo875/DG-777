# Trous du tri V1.8 et recherche fraîche

1/1/2027 (heure de Douala). Lecture seule, rien poussé, aucun run. Méthode : d'abord ce que le dépôt tranche (`savoirs-depot.md`), puis recherche web seulement sur ce qu'il ne tranche pas.

## A. Ce que le dépôt tranche déjà (pas de recherche refaite)

| Question du tri | Réponse du dépôt | Où |
|---|---|---|
| Photo manquante : emplacement marqué ou composer sans ? | Composer sans, noter à part (défaut retenu, révisable). | D72 ; trouvailles l. 40 ; pepites #28 ; étape 6 ; banc 7 lot 2 ; J001 |
| Rangs et probabilités | Retirés (D37) ; rang déclaré faux ; rang auto-déclaré non calibré. | D37 ; claude-suivi/Convergences_observees.md ; travaux-analyse/recherche-web.md #2 |
| Gouvernance dans le run | Rien pour un agent seul. | lectures-2026-12-27/v18-systeme.md §4 ; pepites §7 |
| Contrôle final | La porte est la seule pièce prouvée ; fini.py attrape « à fournir ». | étape 4, étape 6 ; jurisprudence J001 ; tribunal Kola V1.8 |
| Seuils de sobriété | Réfutés. | microtest/seuils-references ; D95 |
| Taille du cœur | Cœur court, savoir à la demande. | 2-sources/recherche-2026.md #1 |
| Repli sur la dernière version saine | Soutenu par la recherche déjà faite. | recherche-web.md (Self-Refine, Huang) ; constitution règle 5 |

## B. Trous : questions utiles au tri que le dépôt ne tranche pas

1. **Lien d'évitement qui dépasse de 2 px** : peut-on le détecter par un contrôle simple, et quelle technique de masquage évite le défaut ?
2. **Photo réduite à une bande de 112 px sur mobile** : existe-t-il un contrôle ou une règle établie pour le recadrage mobile d'une photo principale ?
3. **WhatsApp absent de l'en-tête mobile** : aucun contrôle du dépôt ne compare la présence d'une action entre bureau et mobile. Rien trouvé dans le dépôt.
4. **Tirage** : le dépôt a des preuves mêlées et aucun banc isolé.
5. **Profils STYLE, CFT-02, planches de principes, standard.md** : aucun effet mesuré dans le dépôt.
6. **Effet d'une V1.8 allégée** : le bras G (étape 8) a été préparé, jamais lancé.

## C. Recherche fraîche (seulement sur les trous 1 et 2)

### Trou 1 — lien d'évitement
Constat sur la page Kola V1.8 (`3-preuves/bancs/test1-studio-autonome/run-1/kola-v18/livrable/styles.css` l. 33-42) : `.skip { position: absolute; top: -40px; padding: 8px 12px; }`, `.skip:focus { top: 12px; }`. Le lien est décalé de 40 px vers le haut ; s'il est plus haut que 40 px, son bas reste visible. C'est cohérent avec les 2 px vus par Junior (la hauteur exacte rendue n'a pas été remesurée ici).

- WebAIM, « Skip Navigation Links » (page non datée) : méthode recommandée = cacher le lien hors écran, le rendre visible au focus ; `display:none` ou `hidden` le retirent du clavier. https://webaim.org/techniques/skipnav/
- TestParty, « Skip to Content Links », mis à jour le 29/11/2026 : masquer par position et découpe, jamais `display: none` ni `visibility: hidden`. https://testparty.ai/blog/skip-to-content-link
- Vispero, « The anatomy of visually-hidden », 10/11/2022, mis à jour le 04/12/2026 : le masquage fiable passe par `clip: rect(0 0 0 0)`, `clip-path: inset(50%)`, taille 1 px, `overflow: hidden` (taille rendue nulle). https://vispero.com/resources/the-anatomy-of-visually-hidden/
- WebAIM, « Hiding content for screen readers », 06/03/2009 : un décalage hors écran mal réglé peut laisser du contenu visible ; préférence pour un décalage latéral avec taille 1 px. https://webaim.org/blog/hiding-content-for-screen-readers/

Ce que ça apporte au tri : le défaut vient d'un masquage par décalage fixe (`top: -40px`) plus petit que le lien. Un contrôle mécanique est possible sans jugement : au repos, la boîte du lien d'évitement ne doit pas couper le bord de la fenêtre. Aucun outil du dépôt ne le fait (vercel-command, 23/12 : « lien d'évitement … mesurable ; non relevé »). Proposition : candidat de contrôle au lot 2, non testé.

### Trou 2 — photo en bande de 112 px sur mobile
Constat sur la page : `styles.css` l. 119 `.hero-photo img { height: 720px; object-fit: cover; object-position: center 58%; }` ; l. 249, sous media mobile : `height: 112px; object-position: center 62%;`. La bande est donc écrite dans le CSS, et le point de recadrage change à peine.

- MDN, `object-position` (disponible depuis janvier 2020) : règle quelle partie de l'image reste visible dans sa boîte quand `object-fit: cover` la recadre. https://developer.mozilla.org/en-US/docs/Web/CSS/object-position

Ce que ça apporte : la recherche fraîche ne donne pas de seuil ni de contrôle établi pour « photo trop basse sur mobile ». Le dépôt a déjà un seuil voisin : D80, photo affichée ≥ 120 px à 390 px (sujet.py --page), pensé pour les photos fournies. La bande de 112 px est sous ce seuil, mais sujet.py n'a pas été lancé sur la page Kola V1.8 : à vérifier, pas acquis. Le contenu du recadrage (« presque toute en ciel ») reste un jugement de l'œil.

## D. Trous laissés ouverts (pas de recherche fraîche utile sans run)

- Trou 3 (WhatsApp mobile) : question de contrôle de présence, pas de source externe nécessaire ; aucun outil du dépôt ne le fait.
- Trous 4 à 6 : ils demandent un essai (papier ou banc), pas une source. Le dépôt dit déjà ce qu'il sait (leviers L3 pour le tirage ; pepites #21 pour les planches).
