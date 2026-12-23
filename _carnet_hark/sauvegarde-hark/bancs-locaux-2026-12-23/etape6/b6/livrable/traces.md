# Traces

Références : https://basecoffeecompany.com/ ; https://bloomin.rw/ ; https://www.ico.org/documents/icc-102-9e-rules-certificates-final.pdf

- Base Coffee (Bamenda, même type d'objet, même marché, prix en FCFA) — lue en source HTML/CSS (curl) : je lui prends les prix affichés dès la gamme, les lieux d'achat concrets, la livraison chiffrée ; je m'interdis son registre crème-brun + serif Fraunces (#5c4a3a, #2b1b12, #D9A869), qui est la modale.
- BLOOMiN (Kigali) — lue en source HTML : je lui prends le titre qui nomme le lieu de torréfaction (« roasted in Kigali ») et le format 250 g / grains ou moulu près du prix ; je m'interdis la photo de producteurs en héros et la note « 92 Cup score » (preuve chiffrée que Kola & Fils n'a pas).
- ICO, règle 3 (hors domaine : marquage des sacs d'export) — lue (PDF) : je lui prends la marque imprimée « dans un cadre » au pochoir, réduite à un détail (« Lot de 12 kg ») ; je m'interdis tout faux numéro ICO ou code d'exportateur.
- Rendu des références : NON VÉRIFIÉ. Le navigateur de la skill (parcours.py references) et mon propre Playwright n'ont pas pu charger ces pages dans ce bac à sable (TimeoutError, document jamais chargé au-delà de « commit ») ; elles ont été lues en texte et en CSS seulement.

Typo : Big Shoulders Display 800 en capitales pour les titres, Big Shoulders Stencil pour la seule marque « Lot de 12 kg », Archivo pour le texte — comparée sur le vrai titre « Torréfié à Bafoussam » contre Fraunces (modale, serif), Bricolage Grotesque (ligature « fi » qui heurte l'accent du é) et Archivo : la grotesque étroite tient le titre en deux lignes à 390 px sans réduire le corps, ses accents capitales restent nets, et sa parenté avec le pochoir des sacs relie titre et marque. Polices OFL embarquées en base64 (page autonome, aucune requête externe).

Capture : capture-390px.png — premier tour : libellés du schéma à ~10 px réels à 390 px (SVG réduit) et h2 « Chez vous, à Douala ou Yaoundé » dont l'accent du É heurtait la ligne au-dessus (interligne 0,92) ; corrigés (libellés 21/18 px dans le SVG mobile, interligne 1 sur h2). Premier écran 390 : titre en 2 lignes, ligne d'appui et premier café avec son prix visibles.
Capture : capture-1440px.png — premier tour : moitié droite du premier écran vide (titre limité à 9 ch) et emplacement photo de 16:7 qui faisait un grand bloc noir vide ; corrigés (ligne d'appui calée à droite du titre, emplacement ramené à 3:1).

Après le tour 3 (non repassé par la porte, recapturé) : interligne h2 1 → 1,16 et titre « Chez vous, à Douala ou Yaoundé » → « Livré chez vous » (accent du É en capitales heurtant la ligne au-dessus, vu sur capture à 390 et 1440 px) ; libellés du schéma décalés du point de Bafoussam.
