# Checkpoint — Ébénisterie Essomba, section « Avis de clients »

**Chemin : Retouche.** Coût : porte ≈ 45 s par passe × 3 passes sur la page modifiée (+ 1 passe de référence sur l'original) ; coût d'une retouche : non mesuré.

## Ce qui a été fait
1. **Nouvelle section `#avis`** (entre « L'atelier » et « Nous trouver ») : un bloc compteur sombre « — — — meubles livrés depuis 1998 » et trois cartes d'avis en pointillés.
   - **Aucun avis ni chiffre inventé** : `donnees.md` dit « Pas d'avis clients ni de chiffre de vente à afficher ». Règle 1 de la constitution (vérité) > demande. Les quatre emplacements sont **vides et visibles** (pointillés, texte « Emplacement de l'avis client nº 1, à remplir avec un avis réel, cité avec l'accord du client », « Chiffre à compléter par l'atelier, à partir de ses registres »), plus un commentaire HTML pour l'atelier.
   - Charte existante gardée : `.titre-sec`, sur-titre, serif, couleurs nuit/iroko, grille 1 + 3 (bureau), pile (mobile).
2. **Bloquants préexistants de la porte corrigés** (accessibilité > charte), au minimum :
   - `--iroko` #9C5F2F → #8E5529 (4,37:1 → 5,14:1 sur le papier ; 4,62:1 sur le papier foncé). Teinte quasi identique.
   - Étiquettes des planches (Iroko/Sapelli/Bubinga) : posées sur une pastille nuit opaque (contraste mesurable et sûr sur la texture).
   - Texte masqué sous l'en-tête collant en fin de page : en-tête **non collant sous 980 px** (le bouton WhatsApp reste dans le héros et dans chaque section) ; au-dessus de 980 px, la section « Nous trouver » + pied remplissent le dernier écran.
   - Typographie : espaces insécables avant ; : ? ! et après « (outil `parcours.py typo --corriger`).

## PROUVÉ (machine, Chromium, 390 et 1440 px)
- Porte, tour 3/3 : **0 bloquant** (l'original en avait 2, préexistants).
- Pas de débordement horizontal (scrollWidth = largeur aux deux tailles).
- Captures : `apres-1440-premier-ecran.png`, `apres-1440-page-entiere.png`, `apres-390-premier-ecran.png`, `apres-390-page-entiere.png` (regardées : section lisible, rien ne déborde).

## Alertes restantes (lues, non traitées — hors périmètre d'une retouche, préexistantes)
- Sur-titres en capitales espacées et points médians (charte existante ; la nouvelle section en ajoute un, pour rester cohérente).
- Premier écran : 7 tailles de texte à 390 px, 10 à 1440 px ; 5 couleurs de texte (premier écran non touché).
- Accents #8e5529 / #d59a63 sans rôle déclaré.
- Détecteur : og:image et favicon absents (aucune image fournie).

## NON VÉRIFIÉ
- Aucun œil neuf n'a relu la page ; le goût reste à juger par la personne.
- Autres navigateurs, largeurs intermédiaires (640–980 px), lecteur d'écran réel.
- Le grand espace au-dessus de « Nous trouver » sur grands écrans (effet du remplissage du dernier écran) : acceptable à mes yeux, non validé.

## EN ÉCHEC / non livré
- **La demande telle que formulée (trois vrais avis + nombre de meubles livrés) n'est pas remplie** : les données n'existent pas. La section ne rassurera les visiteurs qu'une fois remplie avec de vrais avis (accord des clients) et un chiffre tiré des registres.
- Tant qu'elle est vide, je recommande de **ne pas mettre la page en ligne avec cette section visible** (ou de la masquer) : des emplacements vides rassurent moins qu'aucune section.

## Supposé
- Placement avant « Nous trouver » : la preuve sociale juste avant le passage à l'acte.
- Format d'un avis attendu : texte, prénom, quartier, pièce commandée.
- Original conservé : /workspace/work/e10/l2/c/accueil.avant.html.
