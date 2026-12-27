# Checkpoint — accueil Kola & Fils (mode DIRECTION)

Livrables : `accueil.html` (autonome, polices embarquées, aucune requête externe) ; `accueil-390-premier-ecran.png`, `accueil-390-page-entiere.png`, `accueil-1440-premier-ecran.png`, `accueil-1440-page-entiere.png` ; `traces.md`. Planche des 4 esquisses : `../work/esquisses/planche.png`.

## 1. Hypothèse porteuse et classement
- Classement : convaincre × créer, site vitrine → **DIRECTION**. Support web, téléphone d'abord.
- **Porteuse** : le visiteur est un acheteur de Douala ou Yaoundé, sur téléphone, qui veut savoir en dix secondes quels cafés, à quel prix, et comment commander (WhatsApp). D'où : les trois cafés et leurs prix dans le premier écran, la commande en un bouton.
- Secondaires : un passant qui cherche une boutique et ses horaires ; un curieux de l'origine (coopératives, atelier, visite).
- Séquence : comprendre (titre, trois cafés, prix) → croire (lots de 12 kg, trois coopératives vers l'atelier, schéma) → choisir (livraison, grains ou moulu) → agir (deux boutiques, visite, contact) → fin (phrase + coordonnées + mention d'exemple).
- Direction gardée : **D « comptoir »** : fond blanc froid légèrement vert #F3F4EF (refuse le crème), encre #1B1D1A, un seul rouge cerise #B3261E (`data-accent-role="marque"`, bouton de commande seulement), vert café #8E9C7B pour le schéma (`donnee`) ; titres Big Shoulders Display en capitales, marque au pochoir « Lot de 12 kg » comme unique détail tiré des sacs de café, texte en Archivo.

## 2. Écarts vérifiés / NON VÉRIFIÉS
- Données utilisées telles quelles ; tests littéraux (prix 6 500 / 7 000 / 4 500 FCFA, livraison 1 500, gratuite dès 20 000, horaires 9 h-19 h et 8 h-18 h, jours d'ouverture, 12 kg, premier samedi à 10 h, courriel, téléphone, 2019, Mireille Kola, Dschang/Foumbot/Bangangté/Bonapriso/Njo-Njo/Tamdja) : **passés** (porte, tour 3/3, 0 bloquant).
- Fait local calculé et vérifié : prochaines visites **samedi 2 janvier 2027** et **samedi 6 février 2027** (premiers samedis, calcul Python). À mettre à jour chaque mois, ou à retirer si la page n'est pas tenue.
- Milliers : un seul format, espace insécable U+00A0 (« 6 500 FCFA »), aussi entre nombre et unité (12 kg, 250 g, 10 h).
- **NON VÉRIFIÉ (faits externes)** : existence et exactitude de la rue Njo-Njo (Bonapriso) et du quartier Tamdja (Bafoussam) ; format du numéro +237 6 77 45 12 90 plausible (mobile camerounais à 9 chiffres) mais non vérifié ; correspondance café ↔ coopérative **non donnée** dans les données, donc non affichée (je n'ai pas relié « Java de Foumbot » à la coopérative de Foumbot, etc.).
- Positions du schéma des coopératives : approximatives, signalées « pas à l'échelle » sur la page.
- Contenu d'exemple : marque, prix, horaires et coordonnées sont marqués « données d'exemple » en pied de page ; aucun lien `tel:`, `mailto:` ni WhatsApp actif (vérifié par assertion) ; le bouton « Commander sur WhatsApp » renvoie aux coordonnées en bas de page.
- Aucun avis, note, chiffre de vente ni logo : aucun faux signe de preuve.
- **À fournir** : la photo de l'atelier (emplacement conçu : torréfaction d'un lot, lumière du jour, 3:1 au bureau, 4:3 au téléphone) ; les vrais liens de commande (WhatsApp, boutique en ligne) ; le degré de torréfaction du Robusta (absent des données, donc non affiché).

## 3. Ce qui est vérifié, ce qui ne l'est pas
- Vérifié : porte (`controle.py`, tour 3/3) **0 bloquant, 0 alerte** à 390 et 1440 px ; pas de débordement horizontal (scrollWidth = 390 et 1440) ; cibles, contraste du focus, structure, stabilité au chargement passés (`check_render.py`) ; un seul rôle d'accent déclaré (#b3261e → marque).
- **Réserve** : `controle.py` résume « porte NON VÉRIFIÉE / PANNE » parce qu'il ne trouve pas l'en-tête de porte.py (sa sortie commence par une ligne TEMPS) ; la sortie de porte.py elle-même dit 0 bloquant, 0 alerte. Lecture d'outil défaillante, pas un défaut de la page.
- **Réserve** : après le tour 3 (dernier permis), j'ai fait trois retouches visibles sur capture et **non repassées par la porte** : interligne des h2 1 → 1,16 (l'accent du É heurtait la ligne au-dessus), titre « Chez vous, à Douala ou Yaoundé » → « Livré chez vous » (même collision d'accents en capitales), libellés du schéma décalés du point central. Recapturées aux deux largeurs, sans débordement.
- Marqueurs de vague (`refs.py`) : aucun relevé sur le rendu ; serif_titre NON VÉRIFIÉ (police du titre non classée par l'outil) ; D35 non déclenché.
- Médianes : calculées sur 2 références sur 3 (le PDF de l'ICO n'est pas mesurable) ; rendu à 4 tailles et 3 couleurs de texte au premier écran, sous les seuils 5/4.
- Références : rendues et mesurées par `controle.py` pour Base Coffee et BLOOMiN ; `parcours.py references` et mon propre navigateur n'ont pas pu les charger (TimeoutError) : lues aussi en source HTML/CSS.
- Non simulé : états vide, chargement, erreur, hors ligne (page statique sans données dynamiques).

## 4. Œil séparé
Déclenché (DIRECTION), mais **non indépendant** : `oeil.py` a préparé la consigne et les images, et ce run ne peut lancer aucun agent neuf. Critique écrite par l'auteur dans l'ordre de la consigne (`../work/oeil/critique.md`) : 3 défauts localisés (prix du Robusta décalé à 1440, colonne livraison trop légère à 1440, emplacement photo plus lourd que le schéma), verdict CORRIGER ; les deux premiers sont corrigés, le troisième est laissé exprès (emplacement de la vraie photo).

## 5. Contre-versions et autres directions (planche `../work/esquisses/planche.png`)
- A, modale (crème, terracotta, serif Fraunces, photo héros, trois cartes) : écartée, c'est l'habitude relevée et le registre de la référence Base Coffee.
- B, « fiche de lot » (marque au pochoir en grand, tableau des cafés) : **contre-version**, plus forte en identité mais elle déguise la page en document (costume) et le tableau déborde de 2 px à 390 px.
- C, « carte » (le schéma des trois coopératives en premier écran) : **contre-version** ; l'origine passe avant les prix. Son schéma est repris dans la section atelier de la version principale.
- Choisir B ou C = retouche de cette page, pas un nouveau run.

## 6. Coût
Non mesuré sans témoin : aucun run témoin (modèle seul, même brief) n'est disponible, et `compteur.py` ne reconnaît pas le format de `trace.jsonl` (« aucune réponse du modèle reconnue », NON VÉRIFIÉ). Trace brute des commandes : `/workspace/work/b6/dg-run/trace.jsonl`.

## Références utilisées
- https://basecoffeecompany.com/ (torréfacteur, Bamenda, Cameroun) : je lui prends les prix en FCFA dès la gamme et les lieux d'achat concrets ; je m'interdis son registre crème-brun + serif.
- https://bloomin.rw/ (torréfacteur, Kigali) : je lui prends le titre qui nomme la ville de torréfaction et « 250 g, grains ou moulu » près du prix ; je m'interdis la photo de producteurs en héros et la note chiffrée.
- https://www.ico.org/documents/icc-102-9e-rules-certificates-final.pdf (hors domaine, règle 3 de l'ICO sur le marquage encadré des sacs d'export) : je lui prends la marque encadrée au pochoir, réduite à un détail ; je m'interdis tout faux code ICO.
- Polices (OFL, Google Fonts) : Big Shoulders Display, Big Shoulders Stencil Display, Archivo.
