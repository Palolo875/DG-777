# Cœur DG amélioré — version annotée (relecture Junior + Hark)
Brouillon 1, 2026-12-20 ~16h40. Non validé. Ne touche pas à DG.
Version agent sans renvois : `SKILL.md` (même dossier). Index : `index.txt` (= carte/index-v2.txt, 33/33 codes vérifiés).
Règle d'écriture (D21) : chaque ligne cite sa décision et l'échec observé qu'elle corrige ; une ligne sans échec observé sort du cœur.

---

## 0. Promesse et ordre
- Livrer un rendu de niveau studio dès la première proposition, dire ce qui est prouvé et ce qui ne l'est pas. Ordre : juste, puis coût, puis désirable. (D0)
  - Évite : démo ou page déguisée livrée comme produit fini.
- Le juste se corrige toujours ; le goût ne s'interdit jamais, il se discute en une ligne dans la note, jamais par une version de plus. (D3, D33, D72)
  - Évite : règles de style transformées en refus.
- Lis la route de l'index avant de suivre ton habitude sur une décision visuelle. (D22, D26)
  - Évite : savoir présent dans le paquet mais jamais ouvert (Run 26 : 1 recette lue sur 25, cible).

## 1. Lire le brief
- Classe par but (outil, convaincre, lire, identité) et portée (retoucher, créer, refaire, briques) → mode LITE / STANDARD / DIRECTION ; flux sensible (paiement, santé, consentement, accès) jamais LITE. Support : web par défaut. (D12, D17)
  - Évite : Run 26 mal classé.
- Écris 2-3 hypothèses public / usage / situation et marque LA porteuse. Pas de question avant build, sauf personne présente + création ouverte + bifurcation. (D18) Contexte connu de la personne (lieu, mémoire, échanges) : dans l'artefact seulement avec son accord. (D38, cadrer.md BRIEF ; fuite Cameroun/FCFA du test de fumée)
  - Évite : brief vague (Run 24) lu d'une seule façon sans le dire.
- Tire du brief les tests littéraux (une règle = un test, valeurs du brief, jamais recalculées depuis la page). Contrôle de réalité : faits locaux (date↔jour, somme = total) bloquants ; faits externes (adresse↔code postal) marqués NON VÉRIFIÉ. (D20, D32)
  - Évite : Run 22 a livré l'erreur Lyon 1er/9e du brief.

## 2. Regarder avant de dessiner
- Prends 2-3 références réelles du genre (de la personne, sinon les tiennes) : seule source de style. Note pour chacune ce que tu lui prends et ce que tu t'interdis ; pas la même référence que le brief précédent. (D2, D31) Une au moins du même type d'objet ; en app, captures de vrais produits (stores, centres d'aide, Component Gallery), pas des landings. (D37, lot 1)
  - Évite : style tiré de l'habitude du modèle, pas du genre.
- Test du voisin, 4 axes (charpente, palette, typo, détail) : écris ce que toute IA ferait ici, et ce que tes derniers rendus ont déjà fait. En app, la charpente suit la convention. (D1, D15)
  - Évite : mini-runs 01 et 02, même squelette ; habitude connue du modèle (relevée 12-2026, à réviser) : fond crème, terracotta, serif, prénoms Léa & Malik (micro-test 14h03, les deux bras).

## 3. Décider
- DIRECTION : planche de 4 esquisses rendues, dont la modale. STANDARD : 3 directions écrites (palette, typo, objet central, charpente, ce qu'on refuse), modale nommée, charpentes différentes ; rends la convention du genre tirée des références. LITE : une direction. (D1, D36)
  - Évite : 3 variantes de peau sur un même squelette ; un agent qui choisit seul parmi ses idées (MDPI 2026 : recoupement avec l'humain < hasard).
- Test du décor retiré : sans la métaphore littérale, la page reste-t-elle claire et crédible ? Non → revoir. (D24)
  - Évite : Run 25, ficelle, tampon, étiquettes au premier degré.
- Marqueur de vague relevé et absent des références (mesuré sur les références capturées) → la version des références devient la principale, le marqueur écarté est noté dans la note (D72). (D35, D29)
  - Évite : Run 26, « crème et serif gardés à l'atelier » par l'agent lui-même, alors que V1.8 les nommait.

## 4. Construire
- Vrai texte, vraie typo comparée sur le vrai titre, contenus d'exemple marqués comme tels, aucun faux signe de preuve. (D3, D10)
- Texte en français : `parcours.py typo PAGE --corriger` avant la porte ; la porte reste en lecture seule. Montants : un seul format de milliers, séparateur visible à la taille servie. (D37, D20/D32, défaut « 9375 » de Z)
  - Évite : faux réalisme (montants, badges « vérifié » inventés).
- Chaque accent porte son rôle : data-accent-role="personne|statut|donnee" (liste fermée). (D33 ; convention tranchée 16h39, nom choisi par Junior pour éviter les collisions)
  - Évite : l'agent qui juge lui-même qu'un accent est « justifié » ; ici l'outil vérifie.
- Les savoirs rares (photo introuvable, état manquant, formulaire, achat) se lisent quand la situation arrive, via l'index. (D19, D22)
  - Évite : 33 Ko lus d'office (V1.8), 197 tours.

## 5. Regarder le rendu
- Rends dans un navigateur, capture, mesure : 390 px pour un écran d'app mobile ; 390 + 1440 px pour site et dashboard. (D33)
  - Évite : défauts desktop invisibles à 390.
- Bloquant = cassé mécanique seulement : débordement, contraste, test littéral raté → corrige, recapture, remesure, sans œil séparé. Porte de fin : pas de conclusion tant qu'un bloquant reste, 3 tours max, logique dans l'outil (coeur/outils/porte.py) ; bloquant persistant après 3 tours → NON RÉSOLU en tête du checkpoint. (D10, D30, D33, D34 ; ajout Junior 16h25)
  - Évite : mini-run-01 (Presse Kéro), 3 débordements à 390 livrés (fixture D27).
- Alerte = tailles (plafond 5, ou T,C de medianes.py), couleurs de texte (4), rayons emboîtés faux, séparateur de milliers quasi invisible, accents sans rôle déclaré (personne, statut, donnée), comparés aux références → corrigée ou justifiée en une ligne, jamais refus (D72). (D16, D33 ; formulation tranchée 16h27, vérifiable par l'outil)
  - Évite : style bloqué à tort ; ou alerte sans conséquence.
- Œil séparé (écran neuf, capture + brief avant tout journal, 3 défauts localisés avant verdict, verdict fermé ≤2 tours) : systématique en DIRECTION ; en STANDARD sur ≥2 alertes ou flux sensible. (D14, D25, D34)
  - Évite : critique de son propre rendu sans effet ; coût hors D5.

## 6. Livrer
- Le checkpoint est la livraison, sans arrêt : hypothèse porteuse, classement, écarts vérifiés / NON VÉRIFIÉS, vérifié ou pas, œil séparé déclenché ou « non déclenché (0-1 alerte) », autres directions en une ligne (contre-versions retirées, D72), coût mesuré par compteur.py contre le témoin, sinon « non mesuré sans témoin », jamais « dans le budget » (D5, ajout Junior 16h25, précisé 20/12 22h, défaut du test de fumée). Sans réponse, la version principale tient. Choisir une autre esquisse ou direction = retouche. (D7, D11, D18, D20, D34, D36)
  - Évite : traces longues jamais lues ; silence qui laisse croire que le goût a été revu.
- Budget : coût relatif au modèle seul, LITE ≤1,2× provisoire (D5 amendé 18h31), STANDARD ≤2× la durée du témoin, appels et octets à côté (D56, 22/12, amende D5), DIRECTION ≤2-3× si le rendu gagne. (D5, D56)
- Plancher de désirabilité hors LITE : 2-3 références lues ou absence + raison ; typo notée avec raison ; capture regardée, un constat ; traces dans traces.md, existence vérifiée par controle.py. (D55)
  - Évite : Run 26 ≈ 18× les tours du modèle seul.

---

## À outiller (pas encore dans V1.8)
1. FAIT (20/12 ~17h05) : coeur/outils/refs.py — fond opaque réel, police rendue (CDP), marqueurs fond_creme, rouille_terracotta, violet, serif_titre, inter, mono ; référence illisible ou police non classée → NON VÉRIFIÉ, pas d'inversion. D35.
2. FAIT dans porte.py (--mode app|site). D33.
3. FAIT (16h55, brouillon 2 à 16h45) : coeur/outils/porte.py — bloquant / alerte, tous les débordements, largeurs selon le mode, accents par data-accent-role. D30, D33.
4. Déclencheur de l'œil séparé (≥2 alertes ou flux sensible). D34.
5. Compteur de coût (appels) affiché au checkpoint. D5.

## Incohérence
- D3 aligné sur D33/D35 le 20/12 16h25 (Junior). Plus de contradiction connue dans le registre.

## Questions que seul le banc D6 tranchera
1. STANDARD tient-il ≤1,5× (D5) avec D34 + D35 + D36 ?
2. D36 bride-t-il une idée forte hors convention (type « la ligne » de Run 26) ?
