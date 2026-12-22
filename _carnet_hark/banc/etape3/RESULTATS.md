# Banc étape 3 — un run du nouveau B (2026-12-22, 15h15-15h23 WAT, carnet-hark 443dca5 + aa4f193)
Feu vert de Junior (15h07). Consigne RECONSTRUITE (consigne.txt), figée avant le run : **conditions approchées**. Web autorisé, même harnais (sous-agent Hark, même modèle), même traceur t.sh. Témoin A non relancé (étape 2 : 7 appels, 1,2 min).

## Coût (D56) — conditions approchées (consigne reconstruite)
| | Témoin A (étape 2) | Nouveau B |
|---|---|---|
| Appels déclarés | 7 | 29 (dont 1 hors traceur) |
| Appels shell tracés | 4 | 21 |
| Durée tracée | 1,2 min | 7,85 min |
| Octets lus (sorties) | non mesuré | 70 228 o |
| Octets écrits (commandes) | non mesuré | 24 256 o (+ 1 écriture hors traceur) |
| Tokens | non comptés | non comptés (t.sh ne les donne pas) |
Ratio de durée : **6,5×** (plafond D56 : 2×). **Échec sur le coût.**
Appels : 4,1× (contrôle). compteur.py --mode standard : « ÉCHEC SUR LE COÛT (D56) ».

## Planche anonyme (ordre mélangé, clé hors dépôt jusqu'au verdict)
aveugle/X.html, Y.html, Z.html ; planche-premier.png (390 × 844), planche-page.png (page entière). Seule retouche des copies : attributs data-accent-role retirés (aucun effet visuel).
Bras : A (modèle seul, étape 2), B étape 2 (1806e58), nouveau B (étape 3). Aucune correction entre le run et les verdicts.

## Relevés du nouveau B (références lues, police, constat sur capture) : poussés avec la clé, après le verdict (ils révèlent le bras).

## Verdict de Junior (2026-12-22 15h40, aveugle) : Z > Y > X — clé levée
**Clé : X = A (modèle seul, étape 2) ; Y = B étape 2 (1806e58) ; Z = nouveau B (étape 3).** Donc nouveau B > B étape 2 > A.
- Z : composition la plus sobre (moins de boîtes dans des boîtes), jauge hachurée Dépensé 69 % | Aujourd'hui, 22 déc. | Reste 31 % = vraie signature et information ; aucun masquage ; filtres Tous/Aïcha/Serge/Commun, projection 440 300 (estimation), mention des données d'exemple. Perfectible : 9 jours restants (hors aujourd'hui) à préciser face aux 10 de X/Y ; revenus sans barre de répartition ; pastilles A/S pastel peu contrastées ; typo propre mais neutre.
- Y : bon fond produit, mais bouton flottant qui masque 78 000 (Courses).
- X : chaleureux mais générique (crème, carte vert foncé, ambre, emojis), sans mention fictive, sans rythme du mois, « 307 500 » sans FCFA.
- Coût : progrès visuel net, échec sur le coût franc (6,5× la durée).

## Relevés du nouveau B
- Références lues : 3 (Honeydue, Spendee, Splitwise ; pages App Store, écrans lus sur les captures officielles via l'API iTunes Lookup ; parcours.py references a expiré sur apps.apple.com). Limite : refs.py a mesuré la page web de l'App Store, pas les écrans.
- Police : Figtree 500/700, comparée à Manrope et IBM Plex Sans sur le vrai titre et « 137 500 FCFA », intégrée en data: (OFL).
- Constat sur capture : la légende « Aujourd'hui, 22 » chevauchait « Reste 31 % » ; bloc épargne sans marge interne ; corrigés et revérifiés.
- Contrôle : 2 tours, 0 bloquant au final, 1 alerte (5 axes au premier écran) → 1 contre-version écrite. Traces D55 complètes. Œil séparé déclenché au tour 1 (2 alertes), mené par le même agent (oeil.py a produit les images ; pas d'agent neuf) : séparation partielle.

## Où partent les 7,85 min (trace t.sh : 194 s d'exécution, 277 s entre les commandes = réflexion et écriture du modèle)
| Poste | Commandes | ≈ durée | Part |
|---|---|---|---|
| Références (dont parcours.py references expiré : 91 s d'exécution) | 4-7 + lecture des images | ≈ 138 s | 29 % |
| Captures, controle.py ×2 (≈ 33 s chacun), retouches | 12-16, 20 | ≈ 117 s | 25 % |
| Écriture du HTML (hors traceur) | avant 11 | ≈ 88 s | 19 % |
| Œil séparé (oeil.py 15 s + critique par le même agent) | 17-19 | ≈ 60 s | 13 % |
| Checkpoint | 21 | ≈ 38 s | 8 % |
| Typo (3 polices intégrées, comparaison) | 8-10 | ≈ 19 s | 4 % |
| Lecture de la skill, fiches, aides | 1-3 | ≈ 7 s | 2 % |
Pistes (à trancher, aucune correction faite) : délai court sur parcours.py references (91 s perdus sur une page qui ne se lit pas) ; œil séparé par le même agent = coût sans indépendance ; controle.py ≈ 33 s par tour. Un témoin A frais dans les mêmes conditions (web autorisé) reste à mesurer : le 1,2 min date de l'étape 2.

## Témoin A frais (2026-12-22, 20h52-20h54 WAT, consigne-temoin-A.txt, feu vert 20h51)
Même harnais (sous-agent Hark), web autorisé, même traceur, sans la skill. Livrables : temoin-A-frais/.
| | Témoin A frais | Nouveau B | Ratio B/A |
|---|---|---|---|
| Appels déclarés | 19 | 29 | 1,5× |
| Appels shell tracés | 8 | 21 | 2,6× |
| Durée tracée | 146 s (2,43 min) | 471 s (7,85 min) | **3,2×** |
| Octets lus (sorties shell) | 4 131 o | 70 228 o | 17× |
| Octets écrits (commandes shell) | 2 311 o | 24 256 o | 10× |
Ratio de durée avec un témoin dans les mêmes conditions : **3,2× > 2× → ÉCHEC SUR LE COÛT (D56)**. L'écart passe de 6,5× à 3,2× : le témoin de l'étape 2 (1,2 min, sans web) sous-estimait le coût de base.
Biais communs, non corrigés : le traceur ne voit que le shell ; recherches web et écriture du HTML (outil d'écriture) passent hors traceur, et ce qui précède le 1er appel shell n'est pas compté. Chez A, 11 appels sur 19 sont hors traceur (contre 8 sur 29 chez B) : la durée de A est probablement plus sous-estimée que celle de B.
Relevés de A : 4 références citées (2 pages lues, 2 « vues en extrait de recherche ») ; polices système ; captures faites mais aucun constat écrit dessus ; installation de Playwright comprise dans sa durée (≈ 19 s). Pas de planche aveugle (non demandée).
