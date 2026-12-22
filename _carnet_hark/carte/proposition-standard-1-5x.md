# Ramener STANDARD vers 1,5× — proposition sans run (2026-12-22 04h35)
Base : bras B du banc étape 2 = 32 appels déclarés (25 tracés) ; témoin = 7 ; 1,5× = 10,5 appels. Après les 3 corrections de 04h25 : ≈ 25 déclarés (≈ 3,6×). Chiffres = estimation sur une seule trace (repartition-appels-B.md), à remesurer.

| Coupe | Ce qu'elle change | Retire (appels déclarés) | Risque |
|---|---|---|---|
| C1 Contre-version sur signal fort | STANDARD : plus de contre-version par défaut. Signal fort = marqueur D35 relevé par refs.py, œil séparé qui nomme un défaut de goût, ou demande de la personne. Une alerte simple se corrige dans la principale ou se note au checkpoint. DIRECTION inchangé. Cœur §5 : « Une alerte appelle une contre-version » → « Un signal fort… ». | 1 à 2 (n° 24 + sa passe de porte) | Moyen-faible. On perd la discussion du goût par défaut (D3, D36). Au banc, la contre-version était le seul endroit où le bouton flottant était corrigé ; ce cas est désormais bloquant, donc corrigé dans la principale. |
| C2 Commande unique de contrôle | `controle.py PAGE --mode app\|site [--ref URL]… [--assert E]…` enchaîne porte + refs + medianes (seuils passés à la porte) et dit si l'œil séparé doit tourner. Sortie en blocs, un statut par outil (NON VÉRIFIÉ si l'un échoue). refs seulement au tour 1 ou si les --ref changent. Compte 1 tour sur 3. | 2 au tour 1 (n° 18-20 → 1) ; 2 de plus par tour de recapture. Total 2 à 4 | Faible si chaque sous-outil garde son verdict. Sinon un échec en masque un autre. Sortie plus longue (~40 lignes). |
| C3 Mode d'emploi des outils | `--help` complet pour chaque outil + `scripts/MODE-EMPLOI.md` ≤ 1 Ko (commande, entrée, sortie, codes 0/1/2), lu une fois. Le cœur remplace ses mentions de commandes par un pointeur (octets neutres ou en baisse). Contrôle : chaque option du mode d'emploi existe dans --help. | 1 au banc (n° 6 ; les 3 grep de --assert sont déjà corrigés) ; 1 à 3 selon l'agent | Faible : désynchronisation doc/outil, couverte par le contrôle. |
| **Total C1-C3** | | **4 à 9** → 16 à 21 appels ≈ **2,3× à 3,0×** | |

## Hors demande, pour approcher 1,5× (à trancher)
| Coupe | Retire | Risque |
|---|---|---|
| C4 Typo comparée en STANDARD sur 2 polices déjà dans le paquet (supports/fonts), une seule capture | 2 (n° 8-10 → 1) | Moyen : retour de la police par défaut (marqueur police_defaut du témoin). |
| C5 Références lues par refs.py directement, sans téléchargement séparé | 1 (n° 7) | Faible. |
| C6 Page écrite d'un bloc (pas source + build) | 1 | Faible. |
| **Total C1-C6** | **8 à 13** → 12 à 17 ≈ **1,7× à 2,4×** | |

## Lecture
1,5× (10,5 appels) n'est pas tenable sans couper la vérification elle-même : le témoin ne vérifie rien (0 référence, 1 bloquant laissé). Or porte + refs sont ce qui fait gagner B. Après C1-C3 (voire C4-C6) et une remesure du bras B seul, deux options pour D5 STANDARD : (a) plafond relevé sur le chiffre mesuré (≈ 2 à 2,5×) ; (b) témoin redéfini = modèle seul + la même porte, pour comparer à contrôles égaux. À trancher par Junior après la remesure.
