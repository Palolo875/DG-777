# Discussion de trouvailles.md, section par section (31/12/2026, à reprendre)
Junior (31/12 03h22-03h34) : discuter la liste utile à DG en détail ; « on vise le meilleur possible ». Ordre : sections 3 → 10, puis Méthode.

## Tri du 31/12 03h25 (Hark)
- Environ 15 lignes « À REPRENDRE » faites par les pièces 6 à 10 : statuts corrigés le 31/12 dans trouvailles.md (marque « 31/12 »).
- Vraiment ouvert (ordre proposé) : 1 témoins A4/A5 + protocole agent neuf (bras A du verdict D69) ; 2 « un vrai produit d'abord » ; 3 carte de direction 5 lignes ; 4 modale esquissée pour perdre, leçon du tirage ; 5 format de fiche de référence ; 6 exemples annotés ; 7 seuils des références haut de gamme ; 8 read_route --trouver ; 9 habillage de gabarit (à vérifier) ; 10 adresse ↔ code postal (non couvert, voulu : D32).
- À laisser selon Hark : regard.py, carte mesurée, états via ?etat=.
- Conflit à trancher par Junior : la ligne « Carnet de goût comme corpus » contredit la règle de ne jamais ouvrir Carnet_de_gout.md.

## Section 3 · Sujet + contrat (faite)
- 8 lignes sur 9 reprises et tenues. Avis : fusionner le test du concurrent avec « interchangeable ? » de l'œil (une question, posée sur capture masquée par celui qui n'a pas construit).
- Question ouverte : juger la fouille (sujet.py vérifie la forme, pas la fouille).
  - a compteur de faits sourcés : trichable ;
  - b fait fort utilisé ou écarté avec raison : **réfuté à sec** (3-preuves/microtest/fait-utilise/ : 6/6 faits sur A7, B7, F7, P7, B7 dernier quand même ; la différence est la forme donnée au fait, pas sa présence) ;
  - c l'œil nomme le fait le plus fort qui n'a pas pris forme : **proposée**, coûte des appels d'agent → test à préparer à sec, lancé seulement avec feu vert.

## Section 4 · Matière + références (en cours, 31/12 04h)
- Reprises et tenues : routes par rôle, recette matière, calibration culturelle, ligne « change / ne se transfère pas », packshots (D79-D80), garde anti-fixation (D80-D81, statut corrigé).
- Seuils des références haut de gamme : **testés à sec et réfutés à l'envers** (microtest/seuils-references : B7, dernière, est la plus sobre). LAISSÉ.
- Ouverts : format de fiche de référence (deux formats coexistent : LISEZMOI de Junior « sorte / ce qui marche / ce qui se transpose » et ligne de sujet.md « change / ne se transfère pas ») ; exemples annotés (principes PNG) comme format des « exemples » de la jurisprudence ; refs.py hors du tribunal (controle.py ne l'appelle pas).

Décision (Junior 03h59 « Ça me va ») : D95.

## Section 5 · Direction (31/12 04h05)
- Lignes ouvertes déjà couvertes par D82 : écran A = ordinaire bien fait ; toute IA rendue par le harnais ; carte IDÉE / MATIÈRE / REFUSE ; B et C ≠ A ; habillage de gabarit en alerte. Statuts corrigés.
- Seule vraie inconnue : le juge du choix (duel.py) n'est pas éprouvé ; c'est l'épreuve de l'œil (feu vert, ~94 appels).

## Méthode, point 1 · loyauté du témoin A (31/12 04h10, à trancher par Junior)
Lu : consigne-temoin-A.md, PROTOCOLE.md (étape 11), preparer.sh, prompts A4/A5/A6 (4-archives/historique/sauvegarde-hark/bancs-locaux-*).
- Le texte du témoin A n'est pas affaibli : même dossier (donnees.md, matiere/, 2 références), mêmes phases, mêmes arrêts, même nombre de remarques ; aucun des deux bras ne reçoit de phrase de brief ni d'Internet. Les prompts A4/A5 (autonomes, « personne n'est là », Internet, compte des appels par l'agent) sont dépassés : rien à reprendre, sauf l'idée d'un brief écrit identique pour les deux bras.
- Biais trouvés :
  1. **B construit contre A** : le rendu « toute IA » que B doit éviter est le premier rendu de A (D82, pas de doublon). B est différent de A par construction. Proposition : un rendu « toute IA » indépendant (un appel modèle seul de plus par projet), jamais celui de A.
  2. **Remarques et choix non aveugles** : Junior sait quel bras il corrige. Proposition : le harnais nomme les bras X / Y au hasard par projet, clé gardée hors de vue jusqu'au verdict (comme au banc 7).
  3. **« 2 juges sur 3 » avec deux juges nommés** (Junior + une personne naïve). Proposition : trois juges (Junior + deux naïfs), ou règle « victoire si les deux juges sont d'accord, sinon nul ».
  4. **Junior a vu les pages en les corrigeant** : il peut les reconnaître au jugement. Proposition : à désaccord, la voix des naïfs l'emporte ; Junior départage seulement entre naïfs partagés.
  5. **Brief** : ni A ni B ne reçoivent la phrase de demande. Proposition : un brief.md d'une ligne, identique, donné aux deux.

Décision (Junior 04h09 « Oui » aux cinq, après le coût) : D96.

## Section 7 · Tribunal (31/12 04h40)
Lignes faites ; deux trous trouvés dans le code (panne qui mange un tour ; pièce forte au premier écran perdue) et compteur.py à retirer : D97 (Junior « Oui »).

## Section 8 · Critique de DA (31/12 09h15, proposition en attente)
- Repris : oeil.py (D86), témoin même auteur, « interchangeable ? » (choix) et « propre à ce sujet ? » (critique) : le test du concurrent y est absorbé ; épreuve du juge préparée, à jouer avec feu vert.
- Conflit Carnet de goût : proposition de Hark = ligne LAISSÉE ; le corpus pour juger le juge = verdicts de Junior déjà dans le dépôt (banc 7 lots 1-2, essai 1 Terrific remarques, test du logo), jamais Carnet_de_gout.md. Tranché : LAISSÉE (D98, Junior « Oui » 09h28).
- Consigne d'œil archivée (ARC/…/b4/oeil/consigne.md) : non relue contre oeil.py (D86) ; à comparer si Junior le veut.

Décision : D99 (tâche « une seconde », Junior « Oui » 09h33).

## Hors section · masque sans-texte (31/12 11h32)
Texte des SVG en ligne non masqué : D100 (Junior « Oui » 11h33).

## Section 9 · Finition (31/12 12h16)
Preuves du run 1 ; arrêt du polish sans effet prouvé (bruit 0) : D101. Pas de plancher, garde contre l'amélioration vide : D102.

## Section 10 · Savoir servi (31/12 12h37)
« → savoir » repris, --trouver laissé, effet non prouvé : D103.

## Méthode, points 2-4 (31/12 12h39)
Carte et A4/A5 laissés ; agent neuf avant le run 2 ; étape 11 dans RESULTATS-bancs : D104.

## Fin de la revue (31/12 12h45)
Sections 3 à 10 et Méthode revues (D95-D104). Textes des revues du jour : revues/revues-31-12-D99-D104.md.
Prochaine étape (feu vert et quota requis) : test de l'agent neuf sur la consigne studio (≈ 2 appels), puis épreuve du juge (≈ 94), puis run 2.
