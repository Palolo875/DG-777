# Checkpoint : écran d’accueil, suivi de dépenses d’un jeune couple

**Hypothèse porteuse :** le couple ouvre l’app pour répondre à une seule question : « Combien peut-on encore dépenser ce mois-ci, et est-ce qu’on tient le rythme ? » Le reste (postes, qui a payé, épargne, revenus) vient ensuite. Autres hypothèses : deux personnes, chacune sur son téléphone, qui veulent savoir qui a payé quoi sans se le reprocher ; usage rapide, souvent juste après une dépense.
**Classement :** outil × créer → STANDARD. Le sujet touche à l’argent (enjeu fort) : la priorité va à la hiérarchie, à des chiffres justes et à des états écrits, pas aux effets. Support : web mobile, 390 px.

## Livrables
- ecran-accueil.html : autonome, Figtree intégrée en data: (OFL-1.1), aucune requête externe.
- capture-390-premier-ecran.png (390 × 844) et capture-390-page-entiere.png (390 × 2161).
- traces.md : références, typo et capture.

## Écarts vérifiés / NON VÉRIFIÉS
- Vérifiés (tests littéraux, porte au tour 2/3, 0 bloquant) : les postes font bien 312 500 au total (150 000 + 78 000 + 32 500 + 24 000 + 18 000 + 10 000) ; 450 000 − 312 500 = 137 500 ; revenus 340 000 + 280 000 = 620 000. Les 22, 21, 20, 19 et 18/12/2026 tombent bien un mardi, lundi, dimanche, samedi et vendredi. Les montants 312 500, 450 000, 137 500, 620 000, 410 000 et 1 000 000 sont présents dans la page. Les milliers sont séparés par U+00A0 partout, et « FCFA » ne se sépare jamais de son nombre.
- Calculs que j’ai ajoutés, marqués « estimation » ou « calcul » dans l’écran : 69 % dépensé contre 71 % du mois écoulé (22/31) ; 9 jours restants, soit environ 15 300 FCFA par jour (15 277,8) ; projection en fin de mois vers 440 300 FCFA (312 500 × 31/22 = 440 341) ; épargne : il reste 590 000, soit environ 98 300 par mois **en supposant 6 versements, de janvier à juin 2027** (hypothèse de ma part).
- Règle « Dans le rythme » : part dépensée ≤ part du mois écoulée. C’est mon hypothèse, le brief ne fixe aucun seuil d’alerte.
- NON VÉRIFIÉ : Marché Sandaga, ENEO et Douala sont repris tels quels des données d’exemple, sans vérification externe. Aucun fait n’a été corrigé.
- Contenu d’exemple : signalé en pied d’écran (« Données d’exemple : Aïcha et Serge, Douala, au 22 décembre 2026 »). Aucune note, aucun logo, aucun faux signe de preuve.

## Ce qui est vérifié et ce qui ne l’est pas
- Vérifié (controle.py, Chromium, 390 px) : aucun débordement, contrastes conformes, aucun texte masqué ; 5 tailles et 3 couleurs de texte, sous les seuils 5/4 ; rôles d’accent déclarés (vert #1F7A57 = donnée : restant et épargne ; jaune #F6DC93 = Aïcha ; bleu #8DB3DB = Serge) ; aucun marqueur de vague mesuré (pas de crème, pas de terracotta, pas de serif, pas de violet, pas de mono). La police chargée est bien Figtree. Cibles tactiles : 44 px pour l’action principale, 40 à 48 px pour le reste.
- Alerte restante (1) : 5 axes d’alignement au premier écran, pour un plafond de 2 (retrait de 4 px des titres, 16 px des listes). La contre-version ci-dessous y répond.
- Non vérifié / non simulé : états vide, chargement, erreur et hors ligne ; filtres Tous/Aïcha/Serge/Commun et onglets non branchés (maquette statique) ; mode sombre ; rendu sur un vrai iPhone ou Android.
- Captures : sur la page entière, la barre d’onglets fixe apparaît à la hauteur du premier écran (844 px), au milieu des postes. Cela vient de la capture d’une barre fixe, pas de la mise en page ; sur téléphone, elle reste en bas.
- Références : les 3 pages App Store passent la mesure de controle.py, mais refs.py mesure la page web de l’App Store, pas les écrans des apps. J’ai lu les écrans à la main, sur les captures officielles obtenues par l’API iTunes Lookup (parcours.py references a expiré sur apps.apple.com).

## Références utilisées (captures de vrais produits)
- Honeydue (https://apps.apple.com/us/app/honeydue-couples-finance/id1157633945). Je lui prends le filtre segmenté par personne (Individual/All/Joint devient Tous/Aïcha/Serge/Commun) et le « reste » par ligne. Je m’interdis le rouge de marque partout et l’anneau multicolore.
- Spendee (https://apps.apple.com/us/app/spendee-budget-expenses/id635861140). Je lui prends le poste avec son montant comme ligne de lecture. Je m’interdis le donut arc-en-ciel et les pastilles d’icônes colorées.
- Splitwise (https://apps.apple.com/us/app/splitwise/id458023433). Je lui prends « qui a payé » posé sous chaque montant. Je m’interdis la bannière décorative et l’orange d’alerte sur ce qu’on doit.

## Modale (ce que toute IA ferait ici)
Une carte héros en dégradé violet-bleu avec le solde, un donut multicolore, une grille de cartes blanches identiques en Inter, une barre de 5 onglets avec un « + » central. S’y ajoute mon habitude relevée : fond crème, terracotta, titre serif, prénoms Léa et Malik. Tout cela est absent ici : le fond est gris froid, il n’y a pas de dégradé, et les prénoms sont ceux des données.

## Directions
- **Principale (rendue), dans la convention du genre :** listes groupées sur fond gris froid #F2F4F3, encre #17201C, une seule teinte verte (donnée et marque). Typo Figtree, choisie face à Manrope et IBM Plex Sans sur le vrai titre et sur « 137 500 FCFA ». Objet central : la barre restant/dépensé, avec un repère « Aujourd’hui, 22 déc. ». Elle refuse le donut et la carte héros.
- **B, « Le mois en 31 jours » (écrite) :** une bande de 31 colonnes, une par jour, avec le plafond quotidien en ligne de repère. IBM Plex Sans, blanc pur, encre et vert. Charpente calendrier. Elle refuse la liste des postes au premier écran.
- **C, « Qui a payé » (écrite) :** charpente en trois colonnes, Aïcha | Commun | Serge. Objet central : la contribution de chacun face à son revenu (340 000 / 280 000). Manrope, avec les deux couleurs des personnes en surfaces. Elle refuse la jauge globale.
- B et C changent de charpente et ne deviennent principales que si l’une d’elles est choisie ici (ce serait une retouche, pas un nouveau run).

## Œil séparé
Déclenché au tour 1, avec 2 alertes (points médians et axes). Je l’ai mené moi-même sur les images et le brief, sans pouvoir lancer un agent neuf : la séparation n’est donc que partielle. Ses 3 défauts : le bouton pleine largeur écrasait le montant ; les pastilles A et S se confondaient en gris ; la ligne méta coupait le nom du payeur. Verdict : CORRIGER. Les trois sont corrigés au tour 2 : bouton compact, pastille bleue plus foncée, payeur sous le montant. Après correction, il ne reste qu’une alerte, et l’œil n’est plus requis.

## Contre-versions
- CV1 (alerte axes) : ramener le premier écran à 2 axes, avec une marge unique de 16 px pour les titres, la barre et les listes, et sans retrait de 4 px. C’est plus rigide, mais l’écran gagne en calme.

## Coût
Non mesuré sans témoin. Pour information, ce run : 29 appels d’outils environ, 2 tours de porte sur 3. Un appel shell (l’écriture du gabarit HTML) n’est pas passé par t.sh.
