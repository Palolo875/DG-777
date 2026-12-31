# Test 1 : DG Studio autonome contre modèle seul — protocole pré-enregistré
Décidé par Junior le 31/12/2026, 18h26-18h32 (D116-D122). Version 4 (corrections du 31/12, avant tout rendu). Versions 1-2 : D116-D122. Aucun run sans feu vert de Junior et quota vérifié.

Tout est fixé avant de jouer. Un changement après avoir vu un rendu donne une nouvelle version de ce protocole, notée dans le journal des versions en bas.

## 1. Bras (D116)
- **A, modèle seul** : un agent neuf, un seul appel, dans un dossier à part (brief.md, donnees.md, matiere/ ; ni constitution, ni outils) : « Voici la demande (brief.md), les faits (donnees.md) et les photos (matiere/) de l'entreprise. Fais la page complète demandée (pour un tableau de bord : l'écran complet), à 390 et 1440 px, dans index.html. Aucun générateur d'image. » Pas le témoin phasé `consigne-temoin-A.md`. Version 4 : `consigne-toute-ia.md` ne demande que le premier écran et ne sert plus qu'au rendu toute-IA de B.
- **B, DG Studio sans personne** : `bash ../etape11-chemin-studio/preparer.sh --presence sans-personne --juge meme-modele SOURCE DOSSIER B`, puis la séquence « Mode sans personne » de `../etape11-chemin-studio/PROTOCOLE.md`.
- Même `brief.md` d'une ligne, mêmes `donnees.md` et `matiere/`. Aucune intervention humaine pendant le travail : Junior ne voit ni planche ni page avant le verdict.

## 2. Briefs (D117, corrigé le 31/12 avant tout jeu)
Trois briefs de niveau Studio, rendus neufs (les pages des anciens bancs ne sont pas rejugées). Terrific Coffee est retiré : ses données et photos sont hors dépôt.

Chaque `brief.md` est la ligne d'origine, suivie de la même phrase de niveau : « Niveau Studio demandé. » Les deux bras reçoivent cette ligne identique.

| Brief | brief.md | Source |
|---|---|---|
| Kola & Fils | `briefs/kola/brief.md` | `../etape6/consigne-B6.txt` ; données `../etape6/donnees.md`. Pas de photo fournie. |
| L'atelier | `briefs/atelier/brief.md` | `../etape7/lot2-atelier/lot.txt` ; données `../etape7/lot2-atelier/donnees.md`. Pas de photo fournie. |
| Tableau de bord | `briefs/tableau-de-bord/brief.md` | `../etape7/lot1-tableau-de-bord/lot.txt` et `consigne-B7.txt` ; données `../etape7/lot1-tableau-de-bord/donnees.md` (Mbolo Express). Pas de photo fournie. |

Lignes d'origine, sans la phrase de niveau :
- Kola : « Conçois la page d'accueil du site vitrine d'une petite marque de café torréfié. »
- Atelier : « Conçois la page d'accueil du site vitrine d'un atelier d'ébénisterie. »
- Tableau de bord : « Conçois l'écran principal du tableau de bord d'exploitation d'une société de livraison de colis. »

**Niveau (D77, constitution v1.13).** Une page d'accueil sans précision reste Simple. Studio vaut pour un site neuf de plusieurs pages, une refonte complète ou une identité, « ou à la demande ». La phrase « Niveau Studio demandé. » est cette demande. Elle est dans le brief lu par B, donc la constitution conduit B en Studio. A reçoit la même ligne et ne lit pas la constitution. Rien n'est changé dans `preparer.sh` ni dans la consigne.

`matiere/` reste vide pour les trois briefs (aucun fichier texte dedans) ; `preparer.sh` accepte un `matiere/` vide et `sujet.py` ne compte que les fichiers image.

## 3. Juges du verdict (D118)
Remplace, pour ce test, « trois juges : Junior + deux naïfs » (D96) et la règle de majorité de D69.
- **Junior, à l'aveugle** : il ne voit rien avant le verdict. `aveugle.py tirer` avant le travail ; les pages finales lui sont montrées sous X / Y par `aveugle.py envoyer` ; clé hors de vue jusqu'à son verdict écrit ; `aveugle.py reveler` ensuite.
- **Juge machine** : Grok 4.6, contexte neuf, deux agents distincts, les deux ordres (même paire, ordre inversé). Il ne voit que les deux pages finales, sans nom de bras.
- Un brief est **gagné par DG** seulement si Junior et le juge machine préfèrent tous deux B. Désaccord, égalité, ou avis du juge machine qui change avec l'ordre : **nul**. Les deux avis sont notés.
- **DG gagne le test** avec au moins 2 briefs gagnés sur 3.

## 4. Gardes (D119)
Par brief, sur la page finale de chaque bras :
- **0 bloquant** de vérité et d'accessibilité, relevé par la machine (`controle.py` : verite, porte). Un bloquant sur B empêche de gagner le brief.
- **Coût ≤ 3× le modèle seul** (D111), mesuré par brief, B contre A.
  - Durée : somme des durées de session des agents du bras, de leur lancement à leur fin, relevée par l'orchestrateur. Pour B : toute-IA, constructeurs, œil, juges du choix, duels de critique et de finition. Les juges du verdict et l'attente de Junior ne comptent pas.
  - Jetons : jetons consommés par ces mêmes sessions, si les sessions les rendent (entrée + sortie).
  - Si les deux sont disponibles, la garde tient seulement si durée(B) ≤ 3 × durée(A) et jetons(B) ≤ 3 × jetons(A).
  - Si une session au moins, dans l'un ou l'autre bras, ne rend pas ses jetons, les jetons de ce brief sont notés NON VÉRIFIÉ pour les deux bras (pas de comparaison partielle). La garde tient alors sur la durée seule. Si la durée manque pour une session, la durée est NON VÉRIFIÉ et la garde tient sur les jetons seuls, s'ils sont complets. Si ni la durée ni les jetons ne sont complets pour les deux bras, le coût est NON VÉRIFIÉ et le brief n'est pas gagné. Pas de remplacement par le nombre de lancements.
  - Le nombre de lancements d'agents est noté pour information seulement. Il ne décide pas la garde.
- Garde manquée : le brief n'est pas gagné, même si B est préféré. Noter « meilleur mais échec sur le coût » ou « meilleur mais bloquant ».
- Notés, sans décider : « la livrerais-tu telle quelle ? » (Junior, sous X / Y) ; proximité des pages de référence de studio.

## 5. Modèles (D120)
- Constructeur : Grok 4.7, effort élevé, dans les deux bras.
- Juge machine : Grok 4.6, étiqueté « juge de même famille, version différente ». Les modèles non Grok ne sont pas disponibles sur les crédits de Junior.
- Le biais de même famille est symétrique : les deux bras sont Grok. Un juge faible ne peut changer une victoire qu'en nul, puisque la victoire exige aussi Junior.

## 6. Statut du juge (D121)
Pas d'épreuve du juge séparée avant le test. Pendant le test, le juge est non éprouvé : ses choix portent « goût choisi par un juge non éprouvé, NON VÉRIFIÉ ». Ne pas passer `--statut`.
Après le verdict, le juge est noté sur les 3 briefs : accord avec le verdict aveugle de Junior, et seulement si son avis est le même dans les deux ordres.
Seuil repris de l'accord de `../etape11-chemin-studio/epreuve-oeil/PROTOCOLE.md` (≥ 6/8, soit 75 %, avis tenu dans les deux ordres) : **éprouvé seulement si 3/3**. 2/3 = 67 %, sous 75 %, donc non éprouvé. Un seuil manqué ne recale pas le juge ici : l'épreuve D86 reste la seule qui recale, car 3 paires ne sont pas les 8 paires prévues. Échantillon petit : le statut reste indicatif.
Avant le test, garder la lecture à sec de la consigne Studio par un agent neuf, 2 essais au plus.

## 7. Gel (D122)
Bras, briefs, juges, gardes, modèles, seuils et mesure du coût sont fixés par cette version. Toute modification après un rendu : nouvelle version, datée ci-dessous, sans effet rétroactif sur un brief déjà rendu.

## Orchestration prévue
Orchestrateur : Grok Bot, qui lance des agents Grok Build (une session complète par lancement ; fichiers par envoi ou par branche de run ; modèles non Grok refusés) et exécute le harnais sur la machine entre les phases.

Lancements d'agents, par brief, d'après la séquence sans personne :

| Étape | B, min | B, max |
|---|---|---|
| toute-IA | 1 | 1 |
| constructeurs, phases 1 à 4, un agent neuf par phase | 4 | 4 |
| choix : œil en mode choix (un seul appel) + 6 juges distincts | 7 | 7 |
| critique 1 : œil, deux appels au même agent | 1 | 1 |
| duel de goût, tour 1 : 2 juges distincts (0 si réparation seulement) | 0 | 2 |
| critique 2, optionnelle : œil | 0 | 1 |
| duel de goût, tour 2 | 0 | 2 |
| phase 4 : duels de finition, 3 lots au plus, 2 juges par amélioration | 0 | 6 |
| **Total B** | **13** | **24** |
| A, modèle seul | 1 | 1 |
| verdict : juge machine, deux agents distincts | 2 | 2 |

Trois briefs : A 3 ; B 39 à 72 ; verdict machine 6. Lecture à sec : 1 ou 2. **Total 49 à 83 lancements.** Junior ne compte pas comme lancement.

Un lancement peut couvrir les deux appels d'un même œil de critique, par réponse dans la même session, si la plateforme le permet. Agents neufs obligatoires : chaque constructeur de phase, les 6 juges du choix, les 2 juges de chaque duel, les 2 juges du verdict, l'agent toute-IA, l'agent de lecture à sec. L'œil du choix est un appel unique.

Risques :
- Les trois briefs n'ont pas de photo fournie.
- `consigne-toute-ia.md` demande « le premier écran de sa page d'accueil ». Pour le tableau de bord, l'orchestrateur transmet la même consigne en remplaçant, avant le test et de la même façon pour l'agent A et l'agent toute-IA de B, « le premier écran de sa page d'accueil » par « le premier écran de son tableau de bord ». Ce remplacement est fixé ici ; le fichier source reste inchangé.
- Si une réponse dans la même session est impossible, chaque œil de critique coûte 2 lancements : +1 par critique, soit jusqu'à +6 sur les trois briefs.
- La clé aveugle et les pages ne doivent pas atteindre Junior avant son verdict ; une branche de run lisible par lui casse l'aveugle.
- Les sessions peuvent ne pas rendre les jetons consommés ; la garde de coût repose alors sur la durée seule. Les lancements restent notés pour information seulement.
- Le juge de même famille peut préférer le style du constructeur ; la règle « les deux doivent préférer B » limite l'effet à des nuls.

## Journal des versions
- Version 1, 31/12/2026 : texte pré-enregistré, avant tout rendu.
- Version 2, 31/12/2026, avant tout jeu, corrections approuvées par Junior : Terrific retiré ; briefs Kola & Fils, l'atelier, tableau de bord (étape 7, lot 1) ; « Niveau Studio demandé. » ajouté à chaque brief ; garde de coût sur la durée et les jetons, lancements pour information seulement.
- Version 3, 31/12/2026, avant tout jeu (D124) : `matiere/` reste vide pour les trois briefs (plus de fichier texte factice) ; `preparer.sh` accepte un `matiere/` vide et `sujet.py` ne compte que les fichiers image.
- Version 4, 31/12/2026 21h14, avant tout jeu (D125) : le bras A fait la page complète en un appel, avec la même matière ; la consigne toute-IA (premier écran seul) aurait comparé un premier écran à une page finie. Choix délégué par Junior (« À toi le choix »). Limite notée : les agents tournent sur le dépôt DG-777 ; il leur est interdit de le lire, mais rien ne l'empêche techniquement (biais éventuel en faveur de A, donc contre DG).
