# Test 1, run 2 — Kola & Fils : nouvelle base V1.8 à `edddcac`, résultat (2/1/2027, heure de Douala)

**La nouvelle base (base-v18 à `edddcac`) ne gagne pas le brief Kola face au modèle seul (page A).** Les deux juges machines préfèrent A. Junior, en avis informé, partirait de la nouvelle page, en lui greffant deux idées de A. Selon la règle du protocole, le brief n'est gagné que si Junior **et** les juges préfèrent la nouvelle base : **non gagné**.

## Bras nouvelle base
- Design Governance V1.8, `_travail_v18/base-v18` à `edddcac` (153 fichiers), export Local `Design_Governance_V1_LOCAL_edddcac.zip` ; mode DIRECTION, niveau Studio. Constructeur Grok 4.7 high, agent cloud bc-72bc1bf6-7b22-5ede-8bad-c4a9c920abff.
- Même consigne, même brief et mêmes données qu'au run 1 V1.8 ; seul le zip change (ancien zip V1.8 → export Local de `edddcac`). Sans génération d'images.
- Direction retenue : « Trois lieux » (Dschang, Foumbot, Bangangté), choisie sans humain, non vérifiée ([trace](trace.md)).
- Une image : vue aérienne de Bafoussam, PENdjeng, Wikimedia Commons, CC0 ([images/bafoussam-ville.jpg](livrable/images/bafoussam-ville.jpg)).

## Verdict et levée de l'aveugle
- X = A (modèle seul, [run-1/kola/A](../../run-1/kola/A/livrable/index.html)) ; Y = nouvelle base. Clé : [cle.json](verdict/cle.json). Captures montrées à Junior : [verdict/aveugle/](verdict/aveugle/).
- Juges machines grok-4.6 (effort élevé), agents neufs, à l'aveugle, ordres opposés : juge 1 bc-56f8a3ef-98cf-5c6b-9def-56a22acf8309 → Z (= A) ; juge 2 bc-46f72ca3-ffac-59ef-a427-1f26c40d24ec → C (= A). Les deux : A nomme le café dans son titre (« Le café de l'Ouest, torréfié à Bafoussam ») et montre trois sachets dessinés reliés aux cartes produit ; Y ouvre sur trois noms de lieux et une vue de ville, le café n'apparaissant que dans le texte. [juges-resultat.txt](verdict/juges-resultat.txt), [clé des juges](verdict/juges.cle.json), [consignes et réponses](verdict/juges/). Les tranches PNG vues par les juges (environ 3,3 Mo par juge) ne sont pas publiées.
- Junior : « je partirais de la version avec la photo Y, en lui greffant deux idées de l'autre » : le titre de A et le formulaire de A qui prépare le message WhatsApp et calcule le total, à condition de pouvoir commander plusieurs cafés à la fois. Il connaissait déjà la page A : son avis est **informé, pas aveugle**, comme au run 1. [verdict-junior.md](verdict/verdict-junior.md)
- Règle du protocole : **la nouvelle base ne gagne pas**, car les juges préfèrent A.

## Comparaison run 1 V1.8 / run 2
| | Run 1 — V1.8 d'origine | Run 2 — base `edddcac` |
|---|---|---|
| Durée | 16,27 min, ~36 tours | 19,33 min (13:03:27 → 13:22:47 UTC, soit 14:03 → 14:22 heure de Douala), ~48 tours |
| Direction | « Maison FCFA » | « Trois lieux » |
| Garde (`controle.py --etape garde --mode simple`) | 2 bloquants, 6 alertes, 4 non vérifiés | **0 bloquant**, 1 alerte (meta description, og:image et favicon absents), 4 non vérifiés (noms propres des crédits) |
| Auto-contrôle du constructeur | « aucun bloquant » (2 trouvés par notre contrôle) | verifier 0 bloquant ; porte 0/0 ; fini 0/0 ; contrat conforme (confirmé) |
| Duel contre A | P = A, Q = V1.8 ; juges → A ; Junior : la plus juste des trois, non livrable | X = A, Y = nouvelle base ; juges → A ; Junior : partirait de Y avec deux idées de A |
| Résultat | V1.8 ne gagne pas | la nouvelle base ne gagne pas |

## Trois défauts vus par Junior au run 1
- Lien « Aller au contenu » mal caché : **corrigé**.
- Photo mobile réduite à 112 px : **corrigé en hauteur seulement** (220 px), mais elle montre encore surtout du ciel.
- WhatsApp absent de l'en-tête mobile : **toujours absent** ; un bouton de commande WhatsApp est toutefois dans le premier écran mobile.

Détail : [garde.md](gardes/garde.md).

## Défauts du harnais vus pendant ce run
- `porte.py` mesure 200 ms après le défilement : avec `scroll-behavior: smooth`, il rate des chevauchements ; relancé sur l'ancienne page, il n'a retrouvé qu'un de ses deux bloquants.
- `duel.py` s'arrête à 8 tranches par largeur : 2 tranches ont été ajoutées à la main pour que les juges voient le bas des pages.
- `duel.py` n'impose pas des lettres de juges distinctes d'un agent à l'autre.

Voir les n° 10 à 12 de [defauts-harnais.md](../../run-1/defauts-harnais.md).

## Leçons (n = 1 brief, rien de prouvé)
- Le titre du premier écran doit nommer ce qui est vendu : trois noms de lieux ont du caractère mais ne disent pas « café ».
- Quand les données permettent de commander, la page doit préparer la commande (choix, quantité, total, message prêt). Junior le relève pour la deuxième fois.
- Les crédits de polices et de photo restent sur la page par défaut (Junior, 2/1 à 14:56) ; le crédit photo en double est propre à cette page.
- Proposition : D168 (brouillon, non appliqué).

## Contenu du dossier
- [livrable](livrable/index.html) : livrable final, identique à celui soumis au verdict ; [trace.md](trace.md) et [journal.txt](journal.txt) : trace et durée du constructeur.
- [gardes/garde.md](gardes/garde.md) et [gardes/garde.log](gardes/garde.log) : notre contrôle. Les captures de contrôle ne sont pas publiées.
