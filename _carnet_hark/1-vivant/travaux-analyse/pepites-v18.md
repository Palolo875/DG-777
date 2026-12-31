# Inventaire vérifié des pépites de Design Governance V1.8 (`R2026-11-25k`)

**Source vérifiée :** V1.8 de référence = distribution **GITHUB**, `Design_Governance_V1_GITHUB_R2026-11-25k.zip`, sur la branche `claude/chat-session-bfv0no` de DG-777 (aussi sur `refs/pull/1/head`). Confirmée **V1.8.0**, révision `R2026-11-25k`, 26 novembre 2026 (`CHANGELOG.md`, `RELEASE_NOTES.md`, `scripts/package_manifest.json`), **164 fichiers**. Le zip `Design_Governance_V1_GITHUB_R2026-11-15k.zip` de `main` est une version antérieure (151 fichiers), pas celle-ci. Correction de Junior (31/12) : les versions précédentes de cet inventaire étaient faites sur le zip LOCAL (158 fichiers) ; voir l'annexe « Différences avec la version LOCAL 158 ». Base v4 relue : `origin/revue/v1-13` à `6355d21` (décisions D1–D115).
**Base de comparaison v4 :** `_carnet_hark/1-vivant/dg-v4/` (sur `origin/revue/v1-13`, relu à `6355d21` ; première passe à `34e488c`), `1-vivant/propositions/constitution-v1.13.md`, `1-vivant/decisions.md` (D1–D115), `1-vivant/trouvailles.md`, `2-sources/tri-v18.md`, `2-sources/inventaire-v18.md` et `2-sources/lectures-2026-12-27/`.

> **Note de méthode :** chaque statut ci-dessous a été vérifié directement dans les fichiers sources de V1.8 et de DG v4 (pas repris de `tri-v18.md` ni des lectures du 27/12). Les preuves d'utilité sont étiquetées : `[Banc]` (observé en essai), `[Décision Dxx]` (tranché dans `decisions.md`), ou `[Analyse]` (jugement technique sur le code/texte).

---

## Tableau récapitulatif

| # | Pépite | Catégorie | Statut v4 | Priorité |
|---|---|---|---|---|
| 1 | Inventaire du sujet (8–12 faits uniques) | Anti-convergence | DÉJÀ INTÉGRÉ | Basse (fait) |
| 2 | Classement par rang d'évidence (rang ≥ 2) | Anti-convergence | ÉCARTÉ VOLONTAIREMENT | — |
| 3 | Phrase d'idée + test du concurrent | Anti-convergence | DÉJÀ INTÉGRÉ | Basse (fait) |
| 4 | Modale au second degré & modale défendue à armes égales | Anti-convergence | DÉJÀ INTÉGRÉ | Basse (fait) |
| 5 | Une source par piste + calibration locale + « pas de costume » | Anti-convergence | DÉJÀ INTÉGRÉ | Basse (fait) |
| 6 | Test de trame & trame sur toute la page | Anti-convergence | DÉJÀ INTÉGRÉ | Basse (fait) |
| 7 | Boucle d'édition & 6 signaux de réouverture | Direction & boucle | DÉJÀ INTÉGRÉ | Basse (fait) |
| 8 | Déclaration « vue ou non vue » après capture | Direction & boucle | DÉJÀ INTÉGRÉ | Basse (fait) |
| 9 | Prise de brief (confidentialité) & HON-03 (atteindre avant déclarer) | Direction & boucle | DÉJÀ INTÉGRÉ | Basse (fait) |
| 10 | Habillage de gabarit (détecté par script) | Tics & convergence | PARTIEL | Haute |
| 11 | Marques de démonstration | Tics & convergence | DÉJÀ INTÉGRÉ | Basse (fait) |
| 12 | Vagues de marqueurs & polices « anti-slop » devenues slop | Tics & convergence | PARTIEL | Moyenne |
| 13 | « La page ne commente pas son design » & budget de titre | Tics & convergence | DÉJÀ INTÉGRÉ | Basse (fait) |
| 14 | Table symptôme → geste → réinspection (`SAVOIR/STATE`) | Savoir & produit | DÉJÀ INTÉGRÉ | Basse (fait) |
| 15 | Voix typographique comparée sur le vrai texte + micro-typo | Savoir & produit | DÉJÀ INTÉGRÉ | Basse (fait) |
| 16 | Identité de marque (signe en noir, 8 épreuves, seuils 16/24 px) | Savoir & produit | PARTIEL | Moyenne |
| 17 | EXD-01 (cohérence des données d'exemple) & CTA honnête | Savoir & produit | DÉJÀ INTÉGRÉ | Basse (fait) |
| 18 | Test de résilience visuelle (texte doublé, vide, erreur, 320 px) | Savoir & produit | DÉJÀ INTÉGRÉ | Basse (fait) |
| 19 | Chercher une méthode (source primaire → essai isolé) | Savoir & produit | DÉJÀ INTÉGRÉ | Basse (fait) |
| 20 | `SAVOIR/SYSTEM` (tokens primitifs / sémantiques / composants) | Savoir & produit | PARTIEL | Moyenne |
| 21 | 6 planches visuelles avant/après (`design/principes/*.png`) | Savoir & produit | RÉSERVÉ | Basse |
| 22 | Regard séparé sur images seules | Savoir & produit | PARTIEL | Haute |
| 23 | 12 recettes de comportement (`graphique`, `focus`, `controles`, `donnees-detail`, `mouvement-interface`, etc.) | Recettes de code | RÉSERVÉ | Haute |
| 24 | 3 recettes de moyens créatifs (`superposition`, `decoupe-masque`, `grille-rompue`) | Recettes de code | RÉSERVÉ | Moyenne |
| 25 | Recette `matiere` (couches lentes → fines + photos réelles) | Recettes de code | PARTIEL (corrigé : dépendance déclarée au paquet V1.8, pas un lien cassé) | Moyenne |
| 26 | 6 recettes de grilles (`grille-modulaire` à `grille-axiale`) | Recettes de code | PARTIEL | Moyenne |
| 27 | Recettes `details-composants` & `lumiere-verre` | Recettes de code | ÉCARTÉ VOLONTAIREMENT | — |
| 28 | Recette `emplacement-photo` (CNT-01) | Recettes de code | ÉCARTÉ VOLONTAIREMENT | — |
| 29 | `scripts/check_render.py` (recette Playwright, contraste sur image, `--baseline`, code 2) | Scripts & outils | PARTIEL | Haute |
| 30 | `scripts/parcours.py` — utilitaires actifs (`polices`, `icones`, `typo`, `references`, `mouvement`, `identite`) | Scripts & outils | PARTIEL | Haute |
| 31 | `scripts/parcours.py` — `verifier` (différentiel + compteur d'appels) & `finition` | Scripts & outils | PARTIEL | Moyenne |
| 32 | `scripts/regard.py` (carte d'attention, contraste réel, `--antecedent`) | Scripts & outils | ÉCARTÉ VOLONTAIREMENT | — |
| 33 | `scripts/planche.py` (planche de comparaison bureau/mobile) | Scripts & outils | PARTIEL (corrigé : `OUT/planche.py` est un autre outil ; la planche V1.8 arrive par le ZIP) | Moyenne |
| 34 | `scripts/read_route.py` (`--trouver`, résolution par titre sans registre) | Scripts & outils | ÉCARTÉ VOLONTAIREMENT | — |
| 35 | `scripts/journal_mobilisation.py` (journal JSONL passif `DG_JOURNAL`) | Scripts & outils | PARTIEL (corrigé : `savoir.py` journalise les routes servies, pas les appels ni leur destination) | Moyenne |
| 36 | `scripts/reference.py` (doc générée depuis `--help` + garde `DOC-03`) | Scripts & outils | ABSENT | Basse |
| 37 | Étiquettes de relation évaluateur (`B3 SAME-AUTHOR`) | Gouvernance utile | DÉJÀ INTÉGRÉ | Basse (fait) |
| 38 | Condition d'arrêt du polish & comparaison structurée (`pipeline.md`) | Gouvernance utile | PARTIEL | Basse |
| 39 | Tenue d'un marqueur gardé (dose, limite, lien, exécution exacte) | Tics & convergence | ABSENT | Basse |

**Décompte par statut v4 (39 pépites, revérifiées sur la V1.8 GITHUB 164) :**
- **DÉJÀ INTÉGRÉ :** 15
- **PARTIEL :** 13 (dont le n° 35, passé d'ABSENT à PARTIEL)
- **RÉSERVÉ :** 3 (dont 15 recettes dans `reserve-v18.md` et 6 planches PNG dans `2-sources/v18-plafond/`)
- **ABSENT :** 2 (`scripts/reference.py` ; n° 39 tenue d'un marqueur gardé)

Le passage de la version LOCAL 158 à la version GITHUB 164 ne change aucun statut : les 158 fichiers communs sont identiques octet pour octet, sauf `README.md` (installation et CI).
- **ÉCARTÉ VOLONTAIREMENT :** 6

> **Corrections après rapprochement (voir « Rapprochement avec trouvailles.md ») :** n° 25, l'expression « lien cassé » était fausse : `fiches/media-image.md:L30` renvoie explicitement au « paquet V1.8 » et L31 prévoit « Recette introuvable ». n° 33, `dg-v4/outils/planche.py` n'importe pas le `planche.py` de V1.8 : c'est la planche aveugle du banc 7. n° 35, `savoir.py` tient déjà un journal des routes servies.

---

## 1. Moteur anti-convergence & direction

### 1. Inventaire du sujet (8–12 faits propres)
- **Ce que c'est :** lister 8 à 12 faits propres au sujet et à aucun voisin (nom, rue, nombres du brief, contrainte de vie, matières, rituels, objets imprimés), sans inventer ce qui manque.
- **Emplacement V1.8 :** `design/savoir/qualite-creative.md` (L102–104, `SAVOIR/CRAFT/CFT-01`).
- **Pourquoi c'est utile :** empêche l'agent de partir d'un cliché de catégorie. `[Décision D37, D44]`
- **Vérification des lectures :** **confirmé** (`v18-savoir.md` §2.1).
- **Statut v4 :** **DÉJÀ INTÉGRÉ** — `dg-v4/fiches/i3-studio.md:L4–8`, vérifié mécaniquement par `dg-v4/outils/sujet.py`.

### 2. Classement par rang d'évidence (idée tirée d'un fait de rang ≥ 2)
- **Ce que c'est :** classer les faits de l'inventaire du plus évident au moins évident et forcer l'idée à partir du rang ≥ 2.
- **Emplacement V1.8 :** `design/savoir/qualite-creative.md` (L106).
- **Pourquoi c'est utile (théorie) :** supposé éviter que tous les agents choisissent le même fait évident. `[Analyse]`
- **Vérification des lectures :** **réfuté** — `v18-savoir.md` §2.1 en faisait le cœur du moteur anti-convergence, alors que les observations du carnet (`Convergences_observees`) ont montré que « le rang déclaré se trompe ».
- **Statut v4 :** **ÉCARTÉ VOLONTAIREMENT** — **D37** (`tri-v18.md`, `decisions.md`) : retiré au même titre que les pourcentages déclarés.

### 3. Phrase d'idée + test du concurrent
- **Ce que c'est :** formuler « Sur cette page, [élément] devient [dispositif] » puis remplacer le sujet par son voisin ; si la phrase tient encore, l'idée appartient à la catégorie.
- **Emplacement V1.8 :** `design/savoir/qualite-creative.md` (L108–110).
- **Pourquoi c'est utile :** filtre court, gratuit et vérifiable. `[Banc : test-logo 3/3]`, `[Décision D37, D78]`.
- **Vérification des lectures :** **confirmé**.
- **Statut v4 :** **DÉJÀ INTÉGRÉ** — `fiches/i3-studio.md:L7`, `constitution-v1.13.md:L24`, `outils/sujet.py:L278`, `outils/oeil.py` (« interchangeable ? »).

### 4. Modale au second degré & modale défendue à armes égales
- **Ce que c'est :** reconnaître que la première idée « astucieuse » est une modale au second degré ; défendre la modale en une ligne et l'esquisser sérieusement face aux pistes sur la même planche.
- **Emplacement V1.8 :** `design/direction/diriger.md` (L216, L224, `DIRECTION/DIVERGENCE`).
- **Pourquoi c'est utile :** meilleur garde-fou contre la nouveauté gratuite et les esquisses bâclées. `[Décision D38, D82]`.
- **Vérification des lectures :** **confirmé**.
- **Statut v4 :** **DÉJÀ INTÉGRÉ** — `fiches/direction.md:L4–30` (`## modale`, `## armes-egales`), `constitution-v1.13.md` (consigne Studio étape 3).

### 5. Une source par piste, calibration locale & « pas de costume »
- **Ce que c'est :** chercher des références hors du domaine à partir du fait choisi, calibrer un sujet local sur ses références locales (pas un « luxe » importé), et traduire la piste en marque/contenu/détail sans déguiser la page en gadget.
- **Emplacement V1.8 :** `design/direction/diriger.md` (L219–222), `design/direction/standard.md` (L25).
- **Pourquoi c'est utile :** évite les pages-costumes (faux ticket, faux journal) et l'esthétique hors-sol. `[Décision D38]`.
- **Vérification des lectures :** **confirmé**.
- **Statut v4 :** **DÉJÀ INTÉGRÉ** — `fiches/direction.md:L17–21`.

### 6. Test de trame & trame sur toute la page
- **Ce que c'est :** écrire l'ordre de sections que toute IA produirait, puis ne pas retomber dans l'empilement générique (cartes → tarifs → FAQ) en milieu/bas de page.
- **Emplacement V1.8 :** `design/formes/choisir.md` (L251–256), `design/formes/catalogue.md` (L249).
- **Pourquoi c'est utile :** combat la convergence structurelle sous la ligne de flottaison. `[Analyse]`, `[Décision D44]`.
- **Vérification des lectures :** **confirmé**.
- **Statut v4 :** **DÉJÀ INTÉGRÉ** — `SKILL.md:L52`, `fiches/charpente.md:L6–8`, `fiches/sequence-sections.md:L14`.

### 7. Boucle d'édition & 6 signaux de réouverture
- **Ce que c'est :** table de diagnostic distinguant les défauts à polir localement des 6 signaux qui obligent à rouvrir la direction (direction faible/interchangeable, etc.).
- **Emplacement V1.8 :** `design/direction/boucle.md` (L28–65).
- **Pourquoi c'est utile :** empêche de polir une mauvaise direction. `[Décision D38]`.
- **Vérification des lectures :** **confirmé**.
- **Statut v4 :** **DÉJÀ INTÉGRÉ** — `fiches/direction.md:L37` (`## reouvrir`), `declencheurs.tsv:L39`.

### 8. Déclaration « vue ou non vue » après capture
- **Ce que c'est :** après capture, chaque intention déclarée est marquée vue ou non vue ; non vue = corrigée ou retirée, jamais sauvée par une phrase.
- **Emplacement V1.8 :** `design/direction/diriger.md` (L254).
- **Pourquoi c'est utile :** coupe court aux justifications verbales qui masquent un rendu raté. `[Décision D33, D38]`.
- **Vérification des lectures :** **non mentionné** dans `v18-savoir.md` §2 (repéré dans `tri-v18.md`).
- **Statut v4 :** **DÉJÀ INTÉGRÉ** — `fiches/direction.md:L31–36` (`## vue-non-vue`).

### 9. Prise de brief (vie privée) & HON-03 (« atteindre avant de déclarer »)
- **Ce que c'est :** ce que l'agent sait de la personne n'entre dans l'artefact qu'avec son accord ; on ne déclare un plafond qu'après un vrai essai, et une génération d'image demande accord + annonce de coût.
- **Emplacement V1.8 :** `design/direction/cadrer.md` (L32), `design/direction/diriger.md` (L117–136).
- **Pourquoi c'est utile :** corrige un défaut réel de fuite de contexte privé observé au test de fumée. `[Banc : test de fumée]`, `[Décision D38, D72]`.
- **Vérification des lectures :** **non mentionné** dans §2.
- **Statut v4 :** **DÉJÀ INTÉGRÉ** — `SKILL.md:L12`, `fiches/media-image.md:L10–15`.

---

## 2. Catalogues de tics observés & convergence

### 10. Habillage de gabarit (détecté par script)
- **Ce que c'est :** capitales espacées au-dessus des titres, points médians décoratifs (`A · B · C`), flèches `→` sur les boutons, numéros `01/02/03`, mot coloré dans le titre, blocs inclinés.
- **Emplacement V1.8 :** `design/savoir/composition.md` (L68) + implémentation dans `scripts/parcours.py` (`finition`).
- **Pourquoi c'est utile :** liste concrète et objectivable par script. `[Banc : design-bench odds-ratio 25,2 sur surtitres ALL-CAPS]`, `[Décision D58]`.
- **Vérification des lectures :** **confirmé**.
- **Statut v4 :** **PARTIEL** (priorité **Haute**) — la détection existe dans `porte.py` et `declencheurs.tsv:L46`, mais `porte.py` appelle `parcours.py finition` qui vit encore **hors du dépôt** (dans le ZIP V1.8 décompressé en `/tmp/v18/scripts`). Tant que la logique n'est pas portée dans `dg-v4/outils/`, la détection dépend du ZIP.

### 11. Marques de démonstration
- **Ce que c'est :** chasse fixe décorative, kraft simulé, tampons, `N° 0412`, blocs inclinés, mentions d'exemple répétées (garder au plus une marque liée à l'idée).
- **Emplacement V1.8 :** `design/savoir/composition.md` (L69).
- **Pourquoi c'est utile :** complète l'habillage de gabarit sur le registre « faux document ». `[Décision D37]`.
- **Vérification des lectures :** **confirmé**.
- **Statut v4 :** **DÉJÀ INTÉGRÉ** — `fiches/atelier-finition.md:L18`.

### 12. Vagues de marqueurs & polices « anti-slop » devenues slop
- **Ce que c'est :** liste datée (`[VEILLE 2026-11]`) des tics d'IA (vagues 1 à 4, dont Fraunces, Instrument Serif, Playfair Display, Bricolage Grotesque, Space Grotesk/Mono).
- **Emplacement V1.8 :** `design/savoir/gout-et-tendances.md` (L49–56, `SAVOIR/TOOLS/CONVERGENCE`).
- **Pourquoi c'est utile :** rend la modale nommable sans l'interdire. `[Banc : audit groupe témoin D58]`.
- **Vérification des lectures :** **nuancé** — v4 a déjà **amélioré et remplacé** la liste V1.8 par `dg-v4/convergence.md` (`[VEILLE 2026-12]`, D35 + D58 : `verre_depoli` retiré car non significatif, `lucide_defaut` et `surtitre_capitales` ajoutés).
- **Statut v4 :** **PARTIEL** (priorité **Moyenne**) — la liste à jour est dans `dg-v4/convergence.md`, mais `dg-v4/outils/refs.py` qui la relève automatiquement a été mis en sommeil hors tribunal par **D95** (`MODE-EMPLOI.md:L14`).

### 13. « La page ne commente pas son design » & budget de titre
- **Ce que c'est :** interdire les phrases méta qui parlent du brief ou du design, et borner un titre à 2 lignes max à 390 px (« un concurrent pourrait-il signer cette phrase ? »).
- **Emplacement V1.8 :** `design/savoir/qualite-creative.md` (L325–333, `CFT-06`), `design/savoir/typographie.md` (L21–23).
- **Pourquoi c'est utile :** cible deux tics récurrents d'agents sur les héros mobiles. `[Décision D37]`.
- **Vérification des lectures :** **confirmé**.
- **Statut v4 :** **DÉJÀ INTÉGRÉ** — `fiches/typo.md:L10–15, L30`, contrôle titre > 4 lignes dans `outils/fini.py`.

---

## 3. Savoir de design, composition, identité & produit

### 14. Table symptôme → geste → réinspection (`SAVOIR/STATE`)
- **Ce que c'est :** table structurée qui relie chaque défaut visible à un geste concret, sa condition et la réinspection attendue.
- **Emplacement V1.8 :** `design/savoir/composition.md` (L48–72).
- **Pourquoi c'est utile :** permet de servir le savoir uniquement au moment du défaut, sans précharger 144 k de prose. `[Banc : run 1 Terrific — 137 routes servies / 31 suivies]`, `[Décision D88, D103]`.
- **Vérification des lectures :** **réfuté sur l'état actuel** — `v18-savoir.md` (27/12) disait qu'il manquait la décision de ne servir que ça ; c'est fait depuis le 30–31/12.
- **Statut v4 :** **DÉJÀ INTÉGRÉ** — `dg-v4/outils/declencheurs.tsv` (47 lignes) + `dg-v4/outils/savoir.py` branché dans `controle.py`.

### 15. Voix typographique comparée sur le vrai texte & micro-typo française
- **Ce que c'est :** comparer 2–3 polices sur le vrai titre à 390/1440 px selon des leviers concrets (contraste, largeur, ouverture), vérifier la police réellement chargée, et appliquer les espaces insécables françaises.
- **Emplacement V1.8 :** `design/savoir/typographie.md` (L7–11, L38–49).
- **Pourquoi c'est utile :** évite le choix de police par réflexe et les replis silencieux. `[Décision D44, D47]`.
- **Vérification des lectures :** **confirmé**.
- **Statut v4 :** **DÉJÀ INTÉGRÉ** — `fiches/typo.md:L4–33`, contrôle nombre/unité dans `outils/detecteur.py`.

### 16. Identité de marque (signe en noir, 8 épreuves, seuils 16/24 px)
- **Ce que c'est :** méthode autonome d'identité : vectoriel maître, déclinaisons dessinées (« simplifier le maître, pas réduire »), noir/inversé, 8 épreuves, seuils 24 px lisible / 16 px reconnu.
- **Emplacement V1.8 :** `design/savoir/identite.md` (L37–56) + `scripts/parcours.py identite`.
- **Pourquoi c'est utile :** seul bloc identité complet et opérationnel. `[Banc : test-logo]`, `[Décision D39, D44]`.
- **Vérification des lectures :** **confirmé** (mais la planche d'épreuve est dans `parcours.py`, pas portée en v4).
- **Statut v4 :** **PARTIEL** (priorité **Moyenne**) — la prose est dans `fiches/identite.md`, mais l'outil `parcours.py identite` (planche 16→256 px, inversé, avatar, onglet) reste dans le ZIP V1.8.

### 17. EXD-01 (données d'exemple cohérentes) & CTA honnête
- **Ce que c'est :** totaux, pourcentages, unités et dates se recoupent depuis un seul jeu de données ; aucun bouton/lien sans effet visible ni conséquence simulée.
- **Emplacement V1.8 :** `design/direction/premier-objet.md` (L18–25).
- **Pourquoi c'est utile :** corrige des montants incohérents vus au Run 26. `[Banc : Run 26]`, `[Décision D20, D32, D38]`.
- **Vérification des lectures :** **non mentionné** dans §2 (repéré dans `tri-v18.md`).
- **Statut v4 :** **DÉJÀ INTÉGRÉ** — `SKILL.md:L13`, `fiches/donnees-micro.md:L30`, `outils/verite.py`, `outils/fini.py` (« sans effet »).

### 18. Test de résilience visuelle
- **Ce que c'est :** vérifier la tenue de la page sous contenu doublé, état vide/erreur, image absente et reflow 320 px.
- **Emplacement V1.8 :** `design/direction/boucle.md` (L66–79).
- **Pourquoi c'est utile :** source directe des contrôles d'états et de débordement. `[Décision D10, D38, D83]`.
- **Vérification des lectures :** **non mentionné** dans §2.
- **Statut v4 :** **DÉJÀ INTÉGRÉ** — `fiches/etats-formulaire.md:L4–45`, `outils/etats.py`, `outils/porte.py`.

### 19. Chercher une méthode (source primaire → essai isolé)
- **Ce que c'est :** pour une technique fragile, remonter à la doc primaire datée puis valider sur une page de test isolée capturée avant d'intégrer.
- **Emplacement V1.8 :** `design/savoir/techniques.md` (L48–55).
- **Pourquoi c'est utile :** évite les recettes obsolètes mémorisées par le modèle. `[Décision D39]`.
- **Vérification des lectures :** **confirmé**.
- **Statut v4 :** **DÉJÀ INTÉGRÉ** — `fiches/techniques.md:L4–9`.

### 20. `SAVOIR/SYSTEM` (tokens primitifs / sémantiques / composants)
- **Ce que c'est :** séparation tokens primitifs / sémantiques / composants et documentation de leur comportement quand plusieurs surfaces partagent une charte.
- **Emplacement V1.8 :** `design/savoir/systeme-de-design.md` (L1–21, 2,3 k chars).
- **Pourquoi c'est utile :** utile en mode Studio multi-pages ou refonte d'un système existant. `[Analyse]`, `[Audit 28/12]`.
- **Vérification des lectures :** **non mentionné** dans §2 (signalé manquant dans `audit-2026-12-28/AUDIT.md`).
- **Statut v4 :** **PARTIEL** (priorité **Moyenne**) — `outils/contrat.py` vérifie bien l'usage des variables `:root`, mais la discipline de structuration des tokens (`primitifs → sémantiques → composants`) n'a pas de section dédiée dans `dg-v4/fiches/`.

### 21. 6 planches visuelles avant/après (`design/principes/*.png`)
- **Ce que c'est :** 6 schémas visuels neutres (accent de foyer, chiffres, fonds voisins, grand titre, masse visuelle, rayons) montrant un mécanisme en avant/après sans imposer de style.
- **Emplacement V1.8 :** `design/principes/*.png` (6 fichiers, 163 Ko), cités dans `design/savoir/composition.md:L74`.
- **Pourquoi c'est utile :** un agent multimodal comprend parfois un défaut visuel plus vite sur un schéma avant/après qu'en prose. `[Analyse]`.
- **Vérification des lectures :** **nuancé** (`v18-savoir.md` les cite sans en mesurer l'effet).
- **Statut v4 :** **RÉSERVÉ** (priorité **Basse**) — copiés dans `2-sources/v18-plafond/principes/`, non référencés par `dg-v4/fiches/` ni `declencheurs.tsv`.

### 22. Regard séparé sur images seules
- **Ce que c'est :** faire critiquer les captures seules par un agent neuf qui ne lit ni la direction ni la trace.
- **Emplacement V1.8 :** `design/produit/finition.md` (L55), `scripts/parcours.py critique`.
- **Pourquoi c'est utile :** casse le biais d'auto-confirmation du constructeur. `[Décision D40, D86, D99, D105]`.
- **Vérification des lectures :** **nuancé** — `v18-savoir.md` disait que c'était facultatif et non calibré ; v4 en a fait un vrai module (`outils/oeil.py` + `outils/duel.py`), mais le câblage autonome reste inachevé.
- **Statut v4 :** **PARTIEL** (priorité **Haute**) — `outils/oeil.py` et `outils/duel.py` existent et sont testés, mais le harnais (`preparer.sh`, `verifier-phase.sh`) ne les appelle pas encore et `duel.py`/`finition.py`/`note.py` ne sont pas encore alignés sur D105 (`PROTOCOLE.md`).

---

## 4. Recettes de code (`references/recettes.md` — 25 recettes, 51,8 k chars)

### 23. 12 recettes de comportement
- **Ce que c'est :** recettes complètes (problème, quand/pas quand, code minimal, « vérifier ») qui fixent un **comportement** fiable plutôt qu'un look : `graphique` (L7), `grand-chiffre` (L45), `moment-orchestre` (L81), `focus` (L105), `controles` (L125), `police-variable` (L203), `reponse-courriel` (L253), `agenda` (L302), `objet-en-scene` (L340), `fond-perdu` (L619), `mouvement-interface` (L710), `donnees-detail` (L757).
- **Emplacement V1.8 :** `references/recettes.md` (~26,7 k chars au total).
- **Pourquoi c'est utile :** code minimal directement exploitable + assertions « Vérifier » prêtes à brancher. `[Analyse]`, `[Décision D58]`.
- **Vérification des lectures :** **confirmé** (`v18-savoir.md` §2.4).
- **Statut v4 :** **RÉSERVÉ** (priorité **Haute**) — copiées dans `dg-v4/reserve-v18.md` (`## recettes-comportement`), **non routées** (ni `SKILL.md`, ni `index.txt`, ni `declencheurs.tsv` n'y renvoient).

### 24. 3 recettes de moyens créatifs (sortir de la boîte)
- **Ce que c'est :** `superposition` (L568), `decoupe-masque` (L595), `grille-rompue` (L646).
- **Emplacement V1.8 :** `references/recettes.md` (~3,8 k chars).
- **Pourquoi c'est utile :** donnent des gestes CSS/HTML concrets pour casser la grille plate en Studio sans casser 390 px. `[Analyse]`, `[Décision D58]`.
- **Vérification des lectures :** **confirmé**.
- **Statut v4 :** **RÉSERVÉ** (priorité **Moyenne**) — dans `dg-v4/reserve-v18.md` (`## recettes-moyens`), non routées.

### 25. Recette `matiere` (fond de matière observée)
- **Ce que c'est :** observer 2 photos réelles, noter 3 observations, coder en couches lentes → fines + fondu vers la zone de lecture.
- **Emplacement V1.8 :** `references/recettes.md` (L175–202, 2,9 k chars).
- **Pourquoi c'est utile :** évite les textures CSS artificielles. `[Analyse]`.
- **Vérification des lectures :** **confirmé** — la fiche `fiches/media-image.md:L30` reprend la question « observée ou dessinée » et renvoie à `parcours.py recette matiere` du « paquet V1.8 » ; L31 prévoit le cas « Recette introuvable ». Le texte de la recette n'est ni dans `fiches/` ni dans `reserve-v18.md` (seulement dans le ZIP V1.8 et `2-sources/v18-plafond/recettes.md`).
- **Statut v4 :** **PARTIEL** (priorité **Moyenne**, corrigé) — la fiche porte le geste et la vérification, mais la recette elle-même n'est lisible que depuis le paquet V1.8, que `preparer.sh` copie bien dans le dossier du run (`preparer.sh:L27-28`). Pas de lien cassé.

### 26. 6 recettes de grilles (`grille-modulaire` à `grille-axiale`)
- **Ce que c'est :** squelettes CSS/HTML et règles d'adaptation mobile pour 6 grilles (`modulaire`, `colonnes`, `radiale`, `hierarchique`, `ligne-de-base`, `axiale`).
- **Emplacement V1.8 :** `references/recettes.md` (L397–567, ~8,8 k chars).
- **Pourquoi c'est utile :** structure concrète réutilisable en Studio/Simple. `[Analyse]`.
- **Vérification des lectures :** **nuancé** (non listées dans les meilleures de §2.4, mais citées dans `CHANGELOG.md` V1.7).
- **Statut v4 :** **PARTIEL** (priorité **Moyenne**) — `fiches/charpente.md:L39–44` les nomme en une ligne, mais leurs squelettes de code sont restés dans le ZIP / `2-sources/v18-plafond/recettes.md` (absents de `reserve-v18.md`).

### 27. Recettes `details-composants` & `lumiere-verre`
- **Ce que c'est :** ombres en deux couches sur cartes, verre dépoli, halo derrière CTA.
- **Emplacement V1.8 :** `references/recettes.md` (L674–709 et L805–844, 5,5 k chars).
- **Vérification des lectures :** **nuancé** — `v18-savoir.md` ne les recommandait pas ; v4 les a rayées car elles reproduisent des marqueurs de convergence (`kit_cartes`, `halo_colore`).
- **Statut v4 :** **ÉCARTÉ VOLONTAIREMENT** — **D58** (`reserve-v18.md ## rayees`, seul le contrôle de repli lisible 4,5:1 de `lumiere-verre` est conservé). *Désaccord relevé : `2-sources/v18-plafond/recettes.md` les garde sans mention de D58.*

### 28. Recette `emplacement-photo` (CNT-01)
- **Ce que c'est :** cadre conçu à l'avance pour une photo manquante (ratio, cadrage).
- **Emplacement V1.8 :** `references/recettes.md` (L369–396, 2,2 k chars).
- **Vérification des lectures :** **réfuté sur l'état actuel** — `v18-savoir.md` §2.4 la listait parmi les meilleures recettes, mais v4 a changé de doctrine.
- **Statut v4 :** **ÉCARTÉ VOLONTAIREMENT** — **D72** (`constitution-v1.13.md` règle 1 : « s'il manque un avis, un prix ou une photo, compose sans cet élément et signale-le en tête de la note »).

---

## 5. Scripts, contrôles & boucle outillée (`scripts/`)

### 29. `scripts/check_render.py` (recette Playwright complète)
- **Ce que c'est :** moteur de mesure navigateur (1 399 L) : débordements, erreurs JS, chevauchement/troncature, `--assert`, contraste sur fond uni **et sur image/dégradé mesuré sur capture**, cibles 24 px, focus, CLS, `--baseline`, code de sortie **2 = NON VÉRIFIÉ** (jamais de faux PASS).
- **Emplacement V1.8 :** `scripts/check_render.py`.
- **Pourquoi c'est utile :** socle technique indispensable de tout le tribunal v4. `[Banc : tous les bancs]`, `[Décision D10, D85]`.
- **Vérification des lectures :** **confirmé** (`v18-systeme.md`).
- **Statut v4 :** **PARTIEL** (priorité **Haute**) — utilisé par `porte.py` et `horloge.py`, mais **absent du répertoire `dg-v4/outils/`** : par défaut `porte.py` le cherche à côté de lui, sinon dans `/tmp/v18/scripts` (`porte.py:L450`). Nuance vérifiée : au banc, `preparer.sh:L27-28` décompresse le ZIP V1.8 de `2-sources/` et copie ses scripts dans `outils/` du run, donc le banc l'a ; c'est l'installation hors banc (`MISE-EN-ROUTE.sh`, qui extrait le ZIP V1.0 de `main`) qui est fragile.

### 30. `scripts/parcours.py` — utilitaires de fabrication (`polices`, `icones`, `typo`, `references`, `mouvement`, `identite`)
- **Ce que c'est :** 6 sous-commandes concrètes de `parcours.py` (3 038 L, 15 sous-commandes au total) : téléchargement de polices avec licence (Fontsource/Fontshare/Google Fonts), icônes ouvertes, correction micro-typo française (`typo --corriger`), capture de références et banques d'images (Openverse, PolyHaven, Wikimedia, Unsplash, Pexels), planche de mouvement image par image, planche d'épreuve d'identité 16–256 px.
- **Emplacement V1.8 :** `scripts/parcours.py`.
- **Pourquoi c'est utile :** outils concrets que l'agent ne peut pas improviser seul (licences, captures propres, typo). `[Analyse]`, `[Décision D37]`.
- **Vérification des lectures :** **confirmé** (`v18-systeme.md`).
- **Statut v4 :** **PARTIEL** (priorité **Haute**) — `MODE-EMPLOI.md` et `fiches/media-image.md` citent encore `parcours.py typo` et `parcours.py references`, mais aucun de ces utilitaires n'est porté dans `dg-v4/outils/` (dépendance au ZIP `/tmp/v18`).

### 31. `scripts/parcours.py` — `verifier` (sortie différentielle + compteur d'appels) & `finition`
- **Ce que c'est :** enchaînement en une passe qui n'affiche que ce qui a changé depuis l'appel précédent, signale le 3e appel, et produit les signaux de finition (rayons, ombres, familles, tailles, habillage de gabarit).
- **Emplacement V1.8 :** `scripts/parcours.py`.
- **Pourquoi c'est utile :** économise des jetons et évite les boucles infinies. `[Décision D85]`.
- **Vérification des lectures :** **nuancé** — `controle.py` en v4 remplace déjà l'orchestration (`introduit/préexistant/disparu`, 3 tours), mais s'appuie encore sur `parcours.py finition` via `porte.py`.
- **Statut v4 :** **PARTIEL** (priorité **Moyenne**) — orchestrateur remplacé par `controle.py`, mais la fonction `finition` reste dans le ZIP V1.8.

### 32. `scripts/regard.py` (carte d'attention, contraste réel, `--antecedent`)
- **Ce que c'est :** carte d'attention (approximation classique ou modèle ONNX), test de support, comparaison avec rendu précédent (`--antecedent`).
- **Emplacement V1.8 :** `scripts/regard.py` (909 L).
- **Vérification des lectures :** **nuancé** — utile sur le papier, mais effet non prouvé en banc.
- **Statut v4 :** **ÉCARTÉ VOLONTAIREMENT** — **D97** (`trouvailles.md` : carte d'attention laissée car non prouvée, `porte.py` 5.6 couvre déjà le menu sur photo).

### 33. `scripts/planche.py` (planche de comparaison bureau/mobile)
- **Ce que c'est :** assemble plusieurs premiers écrans côte à côte (390/1440 px) pour choisir sur image.
- **Emplacement V1.8 :** `scripts/planche.py` (159 L).
- **Pourquoi c'est utile :** rend la divergence visuelle comparable à armes égales. `[Décision D82]`.
- **Vérification des lectures :** **confirmé**.
- **Statut v4 :** **PARTIEL** (priorité **Moyenne**) — `dg-v4/outils/planche_ecrans.py` couvre le cas des esquisses, mais `dg-v4/outils/planche.py` n'est pas la planche de V1.8 : c'est la planche aveugle du banc 7 (quasi identique à `3-preuves/bancs/etape7/planche.py`), avec un chemin codé en dur `/workspace/work/e7`. La planche V1.8, qui signale une page « nettement plus plate », n'arrive dans le run que par la copie du ZIP (`preparer.sh:L27-28`).

### 34. `scripts/read_route.py` (`--trouver`, résolution par titre sans registre)
- **Ce que c'est :** lecteur qui résout n'importe quel code `FAMILLE/SECTION` par son titre Markdown sans table centrale, + recherche `--trouver`.
- **Emplacement V1.8 :** `scripts/read_route.py` (1 279 L).
- **Vérification des lectures :** **nuancé** — malin en V1.8 (164 fichiers), mais surdimensionné pour les 12 fiches de v4.
- **Statut v4 :** **ÉCARTÉ VOLONTAIREMENT** — **D103** (`trouvailles.md` : `--trouver` laissé car peu invoqué ; remplacé par le routage direct `savoir.py` + `declencheurs.tsv` et le léger `read_route_fiches.py` de 1 Ko).

### 35. `scripts/journal_mobilisation.py` (journal JSONL passif `DG_JOURNAL`)
- **Ce que c'est :** enregistre de façon passive (uniquement si `DG_JOURNAL` est défini) chaque appel d'outil, son code de sortie et où la sortie est allée (terminal, fichier, `/dev/null`), sans jamais bloquer un run.
- **Emplacement V1.8 :** `scripts/journal_mobilisation.py` (372 L).
- **Pourquoi c'est utile :** indispensable pour mesurer ce que l'agent mobilise réellement (et détecter un `| head` qui tronque les constats). `[Analyse]`.
- **Vérification des lectures :** **confirmé** (`v18-systeme.md`).
- **Statut v4 :** **PARTIEL** (priorité **Moyenne**, corrigé d'ABSENT) — `savoir.py` écrit `rendus/savoir-journal.jsonl` (route servie ou montrée, tirage) et produit `savoir.py bilan` (servie / suivie / efficace). Il ne journalise pas les appels des autres outils ni la destination de leur sortie, ce que faisait `journal_mobilisation.py`.

### 36. `scripts/reference.py` (documentation générée + garde `DOC-03`)
- **Ce que c'est :** génère `guides/reference.md` automatiquement depuis les `--help` des scripts et vérifie en CI que la doc ne dérive jamais du code (`--verifier`).
- **Emplacement V1.8 :** `scripts/reference.py` (121 L).
- **Pourquoi c'est utile :** évite les conflits de type « `MODE-EMPLOI.md` périmé » relevés par l'audit du 28/12. `[Analyse]`.
- **Vérification des lectures :** **non mentionné** dans `v18-savoir.md`.
- **Statut v4 :** **ABSENT** (priorité **Basse**) — `verif_mode_emploi.py` (1,6 Ko) fait un contrôle partiel, sans régénération automatique.


### 39. Tenue d'un marqueur gardé
- **Ce que c'est :** un marqueur de vague gardé après l'atelier tient s'il réunit quatre conditions : une dose (une occurrence qui porte, pas une texture partout), une limite (posé sur un bord, un passage ou un objet), un lien (il dit quelque chose du produit), une exécution exacte (mesuré, aligné). S'il en manque une, il se lit comme une tendance appliquée.
- **Emplacement V1.8 (GITHUB 164) :** `design/savoir/gout-et-tendances.md` (L51, L60).
- **Origine :** `2-sources/tri-v18.md` L37, « 1 ligne hors cœur, pour juger la contre-version D35 ».
- **Statut v4 :** **ABSENT** (priorité **Basse**) — aucune trace de ces quatre conditions dans `SKILL.md`, les fiches, `convergence.md` ni les outils (revérifié sur `6355d21`). La contre-version de D35 n'est plus le cadre actuel, donc l'usage prévu par le tri a disparu ; la règle reste utile pour juger un marqueur gardé.

---

## 6. Gouvernance utile & intégrité

### 37. Étiquettes de relation évaluateur (`B3 SAME-AUTHOR`)
- **Ce que c'est :** distinguer explicitement un auto-contrôle (`SAME-AUTHOR`), un collaborateur impliqué et un évaluateur externe.
- **Emplacement V1.8 :** `gouvernance/verification.md` (L146–156).
- **Pourquoi c'est utile :** interdit de faire passer l'auto-critique du constructeur pour un regard externe. `[Décision D86]`.
- **Vérification des lectures :** **confirmé** (repris dans `trouvailles.md` §8).
- **Statut v4 :** **DÉJÀ INTÉGRÉ** — `dg-v4/outils/oeil.py:L13` (témoin `SAME-AUTHOR`) et `constitution-v1.13.md` (D105 : autre famille de modèles, sinon déclaré).

### 38. Condition d'arrêt du polish & critères de comparaison structurée
- **Ce que c'est :** règles d'arrêt du polish (défaut dominant corrigé, pas de tour inutile) et comparaison sur axes observables (silhouette, opération dominante, matière, typo, états, retenue) au lieu de « plus beau / plus premium ».
- **Emplacement V1.8 :** `gouvernance/cloture.md` (L53–57), `gouvernance/pipeline.md` (L61, L91).
- **Pourquoi c'est utile :** évite les boucles de polish sans gain et les jugements subjectifs vagues. `[Banc : run 1 Terrific]`, `[Décision D87, D102]`.
- **Vérification des lectures :** **confirmé**.
- **Statut v4 :** **PARTIEL** (priorité **Basse**) — l'arrêt du polish est repris dans `finition.py` (3 lots bornés + garde contre l'amélioration vide, D102), mais les critères de comparaison structurée de `pipeline.md:L61, L91` restent en **RÉSERVÉ** dans `reserve-v18.md ## pepites`.

---

## 7. Ce qui n'est PAS à prendre dans V1.8 (bruit & surcharge)

| Bloc V1.8 | Volume approx. | Raison du rejet |
|---|---|---|
| **Gouvernance formelle & schémas JSON** (`gouvernance/*.md`, `schemas/`, `validate_run_card.py`, `validate_contracts.py`) | ~96 k MD + ~95 k Python + 99 k JSON | Sur-administration (`RUN_CARD`, `N/A-JUSTIFIED`, `SPECCED`, `HELD`) : apprend à l'agent à ne pas affirmer au lieu de mieux concevoir. Remplacé en v4 par la note générée `note.py` et le tribunal `controle.py`. |
| **Routage & compilation lourds** (`agent/chemins.md`, `SKILL.md` 32 k, `build_core.py`, `validate_reading_map.py`, `validate_structure.py`) | ~83 k MD + ~180 k Python | Conçu pour gérer 164 fichiers et 144 k de lecture amont ; inutile avec un cœur v4 de 7 Ko + constitution 11 Ko + 12 fiches. |
| **Guides humains & cartes dérivées** (`guides/`, `supports/`, `maintenance/`) | ~173 k MD + ~590 Ko SVG/HTML | Documentation de présentation et maintenance du paquet V1 ; aucune utilité en exécution d'agent. |
| **Prose redondante de design** (généralités a11y, roue chromatique, émotion `CFT-04`, tables de formes génériques) | ~250 k MD dans `design/` | Déjà connu à ~80 % par les modèles actuels ou déjà condensé dans les 12 fiches v4 (tri D37–D39). |

---

## 8. Bilan volumétrique & désaccords notables

### Volumes comparés (caractères)
- **V1.8 total Markdown :** ~818 000 chars (dont ~391 000 dans `design/`, ~51 800 dans `references/recettes.md`, ~375 000 en gouvernance/guides/agent/maintenance) + ~1 007 000 chars de Python (dont ~559 000 en tests et validateurs).
- **Pépites utiles de V1.8 (estimation vérifiée) :**
  - Prose opératoire (direction, tics, savoir ciblé) : **~35 à 45 k chars** (ordre de grandeur de `v18-savoir.md` confirmé, mais l'essentiel est déjà extrait dans les 12 fiches v4).
  - Recettes de code réellement gardables (12 comportement + 3 moyens + `matiere` + 6 grilles) : **~42,2 k chars** (sur 51,8 k ; ~9,6 k écartés volontairement par D58/D72).
  - Scripts d'observation/fabrication utiles (`check_render.py`, utilitaires `parcours.py`, `journal_mobilisation.py`, `planche.py`) : **~150 à 200 k chars de Python** à extraire proprement hors du monolithe.
- **Ce que DG v4 porte actuellement :**
  - Actif : `SKILL.md` (6,8 k) + 12 fiches (99,9 k) + `convergence.md` (4,7 k) + `index.txt` (2,9 k) = **~115,5 k chars** (+ `constitution-v1.13.md` : 11,2 k).
  - En réserve non routée : `reserve-v18.md` (**34,7 k chars**) + `2-sources/v18-plafond/` (dont 6 PNG et `recettes.md` brut).

### Désaccords relevés avec les documents existants
1. **`lectures-2026-12-27/v18-savoir.md`** est en partie **obsolète ou réfuté** : le classement par rang ≥ 2 a été écarté (D37) ; `emplacement-photo` a été écartée (D72) ; la boucle symptôme→geste (`savoir.py` + `declencheurs.tsv`) et l'œil séparé (`oeil.py` + `duel.py`) ont été construits depuis le 27/12.
2. **`tri-v18.md` & `inventaire-v18.md`** affirment une couverture complète (« 61/61 »), mais **trois dépendances cachées au ZIP V1.8** subsistent : `porte.py` appelle `/tmp/v18/scripts/check_render.py` et `parcours.py`, `fiches/media-image.md:L30` renvoie à la recette `matiere` absente de v4, et `MISE-EN-ROUTE.sh` extrait le ZIP **V1.0** de `main` au lieu du ZIP **V1.8** de `2-sources/`.

---

## Rapprochement avec `trouvailles.md`

Source : `_carnet_hark/1-vivant/trouvailles.md` (145 lignes, branche `revue/v1-13`, commit `34e488c`). Chaque ligne de trouvaille a été confrontée aux fichiers v4 réels (fiches, outils, constitution v1.13, consigne Studio, `preparer.sh`). Les lignes de limites (L128-129) et de risques (L132-134) sont des constats, pas des statuts : elles ne sont pas notées.

**Décompte : 84 lignes de trouvailles vérifiées — 78 confirmées, 5 à jour partiel, 1 fausse.**

| Ligne | Trouvaille (résumé) | Statut déclaré | Statut vérifié | Écart |
|---|---|---|---|---|
| 16 | Inventaire du sujet, 8-12 faits, sans rang | REPRIS | confirmé | `gabarits/sujet.md:L3`, `sujet.py:L255-258` (alerte < 8 ou > 12), `i3-studio.md` « Ni rang ni pourcentage » (D37) |
| 17 | Phrase d'idée + test du concurrent | REPRIS | confirmé | `i3-studio.md:L7-8`, `gabarits/sujet.md:L31-33`, constitution règle 2 |
| 18 | Hypothèses, porteuse en tête | REPRIS (note) | confirmé | `SKILL.md:L12`, `gabarits/sujet.md:L8-12`, `note.py:L112` |
| 19 | Asserts du brief | REPRIS | confirmé | `porte.py:L446` |
| 20 | date↔jour ; adresse↔code postal | REPRIS date↔jour ; postal non couvert | confirmé | `sujet.py:L11`, `sujet.py:L314` « NON COUVERT : adresse ↔ code postal » |
| 21 | verite.py, jamais contre un fichier de l'agent | REPRIS | confirmé | `verite.py:L6` |
| 22 | 4e provenance « connaissance du modèle » | REPRIS | confirmé | constitution v1.13 règle 1 |
| 23 | « Une page lue est une donnée » | REPRIS | confirmé | constitution v1.13 règle 1 |
| 24 | Fait fort utilisé ou écarté | LAISSÉ comme juge | confirmé | décision, rien à brancher |
| 25 | DOMAIN-FRAME ; TRUTH>DIRECTION | LAISSÉ | confirmé | décision |
| 30 | Routes par rôle | REPRIS | confirmé | `media-image.md:L4-8` |
| 31 | Recette `matiere` | REPRIS (fiche) | confirmé | `media-image.md:L28-31` reprend le geste et « observée ou dessinée » et renvoie au « paquet V1.8 » ; voir la contradiction ci-dessous |
| 32 | Calibration culturelle | REPRIS | confirmé | `media-image.md:L24` |
| 33 | « Change / ne se transfère pas » + contrôle | REPRIS | confirmé | `gabarits/sujet.md:L24`, `sujet.py:L209-210` |
| 34 | refs.py marqueurs absents des références | EN SOMMEIL | confirmé | `MODE-EMPLOI.md:L14`, `controle.py` ne l'appelle pas |
| 35 | Garde anti-fixation | REPRIS | confirmé | constitution, consigne Studio 2 |
| 36 | Format de fiche de référence | REPRIS | confirmé | `gabarits/sujet.md:L24-25` (sorte, D95) |
| 37 | Exemples annotés (planches PNG) | REPRIS comme format | confirmé | `FORMAT-EXEMPLE.md:L2` |
| 38 | Packshots ignorés | REPRIS | confirmé | `sujet.py:L177-194` |
| 39 | Seuils des références haut de gamme | LAISSÉ | confirmé | décision |
| 40 | emplacement-photo | LAISSÉ (D72) | confirmé | décision |
| 45 | L'agent ne voit pas sa modale | REPRIS | confirmé | consigne Studio 3 « toute IA » |
| 46 | Modale esquissée pour perdre | REPRIS | confirmé | consigne Studio 3 ; D82 |
| 47 | Le tirage produit l'idée propre | REPRIS en partie | confirmé | consigne Studio 3 : B et C ≠ A sur ≥ 2 dimensions |
| 48 | « Un vrai produit d'abord » | REPRIS | confirmé | consigne Studio 3 : A = convention du genre |
| 49 | Armes égales | REPRIS | confirmé | `direction.md:L24-26` |
| 50 | Deux questions du choix | REPRIS (duel.py) | confirmé | `duel.py:L45-46` |
| 51 | planche.py (page plate = question) | REPRIS (OUT/planche.py) | **faux** | `dg-v4/outils/planche.py` est la planche aveugle du banc 7 (quasi identique à `3-preuves/bancs/etape7/planche.py`), sans signal de page plate. La planche V1.8 qui signale une page « nettement plus plate » (`/workspace/v18/scripts/planche.py:L15`) n'est pas dans `outils/` ; elle arrive dans le run par la copie du ZIP (`preparer.sh:L28`). `planche_ecrans.py` fait la planche des trois écrans, sans ce signal |
| 52 | amplitude.py | REPRIS | confirmé | `amplitude.py:L9-10` (`--ecrans`) |
| 53 | Carte de direction | REPRIS en 3 lignes | confirmé | `consigne-studio.md:L9` : `esquisses/carte.md` IDÉE / MATIÈRE |
| 54 | Habillage de gabarit, marques de démo | REPRIS en alerte (porte via parcours.py finition de V1.8) | confirmé | `porte.py:L609-623` ; la dépendance au ZIP est dite dans le statut |
| 55 | B7d, tirage au hasard | LAISSÉ | confirmé | décision |
| 60 | « Dirige bien, construit mal » | REPRIS (constat) | confirmé | constat |
| 61 | Contrat de style | REPRIS en alerte | confirmé | `charpente.md:L28`, `contrat.py` |
| 62 | Base de contrat.py | REPRIS | confirmé | `contrat.py:L1-8` |
| 63 | États « garde ceux qui comptent » | REPRIS | confirmé | `etats-formulaire.md:L6` |
| 64 | États atteignables par ?etat= | À REPRENDRE | confirmé | aucun `?etat=` ; `etats.py` provoque chargement, erreur, hors-ligne, sans JS, mouvement, vide (`__etat`), contenu long, mais pas d'accès par URL |
| 65 | Mouvement sous no-preference ; durées en variables | À REPRENDRE | confirmé | `techniques.md:L10-13` ne pose pas la règle « défini seulement sous no-preference » ; elle n'existe que dans `reserve-v18.md` (recettes `moment-orchestre`, `mouvement-interface`), non routée |
| 66 | Tokens W3C DTCG | LAISSÉ | confirmé | décision |
| 71 | porte.py 5.6 | REPRIS | confirmé | `porte.py:L2`, `L666` |
| 72 | portee.py | REPRIS | confirmé | `outils/portee.py` présent, appelé par `controle.py` |
| 73 | detecteur.py 3, 6, 7, 8 | REPRIS | confirmé | `detecteur.py` |
| 74 | check_render --baseline | REPRIS (controle.py) | confirmé | `controle.py:L9` introduit / préexistant / disparu |
| 75 | controle.py commande unique | REPRIS | confirmé | `controle.py` |
| 76 | `--reset` de la porte | RETIRÉ | confirmé | `porte.py:L453, L469` |
| 77 | regard.py carte d'attention | LAISSÉ (D97) | confirmé | décision |
| 78 | fini.py | REPRIS | confirmé | `fini.py:L1-16` |
| 79 | Panne sans tour ; pièce forte = question de l'œil | REPRIS (D97) | confirmé | `controle.py:L19` |
| 80 | Détecteur 1, 2, 4, 5, 9, 10 | LAISSÉ | confirmé | décision |
| 85 | oeil.py | REPRIS ; épreuve à jouer | à jour partiel | `oeil.py` existe, mais aucun script du harnais ne l'appelle et les fiches citent l'ancienne interface `scripts/oeil.py PAGE --brief … --mode app` (`i3-studio.md:L39`), alors que l'outil actuel est `oeil.py preparer PAGE --brief … --sortie …` (`oeil.py:L275`) |
| 86 | Consigne d'œil archivée | REPRIS en partie (D99) | confirmé | `oeil.py:L48` tâche « une seconde » |
| 87 | « Interchangeable ? » | REPRIS | confirmé | `oeil.py:L49, L58, L62` |
| 88 | Étiquettes B3 | REPRIS | confirmé | `oeil.py:L13, L201` |
| 89 | Carnet de goût | LAISSÉE (D98) | confirmé | décision |
| 90 | Épreuve du juge | PRÉPARÉE à sec ; à jouer | confirmé | `3-preuves/bancs/etape11-chemin-studio/epreuve-oeil/` (PROTOCOLE.md, epreuve.py) |
| 95 | Table signal → geste | REPRIS | confirmé | `declencheurs.tsv`, `savoir.py` |
| 96 | GATE-C, passe par lots | REPRIS | confirmé | `finition.py`, `atelier-finition.md` |
| 97 | Arrêt du polish | REPRIS en partie (D102) | confirmé | `finition.py:L18` |
| 98 | Passe bornée | REPRIS | confirmé | `finition.py` |
| 99 | Comparer à l'esquisse choisie | REPRIS | confirmé | `fidelite.py` |
| 100 | Note de livraison | REPRIS | confirmé | `note.py:L9` |
| 101 | Dernière version saine | REPRIS | confirmé | `controle.py:L18` `rendus/versions/` |
| 102 | Cadre vide, bouton inerte, titre 5 lignes | REPRIS | confirmé | `fini.py` |
| 107 | 61 lignes « Signal » | REPRIS, effet non prouvé | confirmé | 66 lignes « Signal » aujourd'hui ; `declencheurs.tsv` : 47 lignes de données |
| 108 | 37 déclencheurs | REPRIS | confirmé | `declencheurs.tsv` |
| 109 | 11 routes sur 96 | REPRIS | confirmé | servir au symptôme |
| 110 | Skill non invoquée 56 % | REPRIS | confirmé | texte court |
| 111 | --trouver ; « → savoir » | « → savoir » REPRIS ; --trouver LAISSÉ | à jour partiel | le routage est bien repris, mais `SKILL.md:L50` dit encore « chercher : `read_route.py --trouver TERME` », outil V1.8 absent de `dg-v4/outils/` |
| 112 | journal_mobilisation.py | REPRIS, effet non prouvé (savoir.py) | à jour partiel | `savoir.py` journalise les routes servies (`savoir-journal.jsonl`) et fait le bilan ; il ne journalise pas les appels des autres outils ni la destination de leur sortie |
| 113 | Contrat de gain réel | REPRIS | confirmé | `jurisprudence.py` |
| 114 | Squelette du registre | REPRIS | confirmé | `jurisprudence.py` |
| 119 | Coût des runs V1 | REPRIS (repère) | confirmé | repère |
| 120 | Noms déjà tirés | REPRIS | à jour partiel | `noms_interdits.txt` n'existe que dans `2-sources/claude-suivi/` ; aucun outil ni consigne v4 ne le lit |
| 121 | Carte mesurée | LAISSÉ (D104) | confirmé | décision |
| 122 | Résultats des bancs | REPRIS | confirmé | `3-preuves/RESULTATS-bancs.md:L20` |
| 123 | Protocole agent neuf | À REPRENDRE (D104) | confirmé | `REPRISE.md:L6` : toujours à faire avant le run 2 |
| 124 | Prompts A4/A5 | LAISSÉ | confirmé | décision |
| 125 | RUN_CARD, validateurs, icones, recettes qui imposent un look | LAISSÉ | confirmé | décision |
| 139 | Photos de produit examinées | REPRIS en partie | confirmé | `sujet.py` pièces fortes |
| 140 | Exemples peu communs | REPRIS | confirmé | constitution, consigne Studio 2 |
| 141 | Images générées en idéation | REPRIS | confirmé | consigne Studio 2 « jamais générées » |
| 142 | Agents copient palette et mise en page | REPRIS comme prudence | confirmé | — |
| 143 | Retouches fines sous 0,5 % | REPRIS (D87 : arrêt au bruit mesuré) | à jour partiel | `finition.py:L18` parle désormais de « garde contre l'amélioration vide » (D102) ; la mesure existe, le nom et le rôle ont changé |
| 144 | Règle de trois | REPRIS (D88) | confirmé | `jurisprudence.py` docstring |

### Contradiction sur la recette `matiere` (trouvailles L31 contre mon inventaire)

**trouvailles a raison sur le fond, et mon inventaire avait tort de parler de « lien cassé ».** `fiches/media-image.md:L30` dit « suis la recette `matiere` (`parcours.py recette matiere`, paquet V1.8) » : le renvoi au paquet V1.8 est explicite, et L31 prévoit « Recette introuvable : code d'après les deux photos ». La fiche reprend aussi la vérification « observée ou dessinée ». Au banc, `preparer.sh:L27-28` copie les scripts V1.8, dont `parcours.py`, dans le run. Ce qui reste vrai : le texte de la recette n'est ni dans les fiches ni dans `reserve-v18.md`. Statut corrigé de mon n° 25 : PARTIEL, priorité moyenne (et non haute).

### Croisement avec mes 38 pépites

| Pépite | Dans trouvailles ? | Accord des statuts |
|---|---|---|
| 1 Inventaire du sujet | L16 | oui |
| 2 Rang ≥ 2 | L16 (« sans rang ») | oui, écarté D37 |
| 3 Phrase d'idée + concurrent | L17, L87 | oui |
| 4 Modale défendue, armes égales | L46, L49 | oui |
| 5 Source par piste, calibration locale, pas de costume | non | — |
| 6 Test de trame | non | — |
| 7 Signaux de réouverture | non | — |
| 8 Vue ou non vue | non | — |
| 9 Prise de brief, HON-03 | non | — |
| 10 Habillage de gabarit | L54 | oui (dépendance V1.8 dite) |
| 11 Marques de démonstration | L54 | oui |
| 12 Vagues de marqueurs | L34 (refs.py en sommeil) | oui |
| 13 Page qui commente son design | non | — |
| 14 Symptôme → geste | L95, L107-108 | oui |
| 15 Voix typographique | non | — |
| 16 Identité | non | — |
| 17 EXD-01, CTA honnête | non | — |
| 18 Résilience visuelle | L63-64 (états) | oui, en partie |
| 19 Chercher une méthode | non | — |
| 20 SAVOIR/SYSTEM | L66 (DTCG laissé) | oui pour DTCG ; la structuration des tokens n'est pas traitée |
| 21 Planches PNG | L37 | oui (format repris) |
| 22 Regard séparé | L85-87, L90 | à jour partiel (câblage, interface) |
| 23 12 recettes de comportement | non (sauf L65 mouvement) | — |
| 24 3 recettes de moyens | non | — |
| 25 Recette `matiere` | L31 | désaccord résolu : trouvailles juste |
| 26 6 recettes de grilles | non | — |
| 27 details-composants, lumiere-verre | L125 (« recettes qui imposent un look ») | oui |
| 28 emplacement-photo | L40 | oui |
| 29 check_render.py | L74 (--baseline) | oui |
| 30 Utilitaires parcours.py | non | — |
| 31 verifier / finition | L54 | oui |
| 32 regard.py | L77 | oui |
| 33 planche.py | L51 | non : trouvailles faux |
| 34 read_route --trouver | L111 | à jour partiel (SKILL.md:L50) |
| 35 journal_mobilisation | L112 | à jour partiel |
| 36 reference.py | non | — |
| 37 SAME-AUTHOR | L88 | oui |
| 38 Arrêt du polish | L97, L143 | à jour partiel (L143) |

**Mes pépites absentes de trouvailles (14) :** 5, 6, 7, 8, 9, 13, 15, 16, 17, 19, 23, 24, 26, 30, plus 36. La plupart sont pourtant présentes dans les fiches v4 (vérifié plus haut) ; elles n'ont simplement pas été inscrites au registre.

**Lignes de trouvailles que mon inventaire ne couvrait pas :** L18 hypothèses, L19 asserts, L20 date↔jour, L21 verite.py, L22-23 provenances, L24, L33 références, L35-36, L38 packshots, L39, L45-47, L52 amplitude, L53 carte, L61-62 contrat, L64 états, L71-73, L75-76, L78-80, L86, L89-90, L96, L98-102, L113-114 jurisprudence, et toute la section Méthode (L119-125). Ce sont surtout des apports propres à v4 ou au carnet, pas des pépites V1.8.

### Tous les « À REPRENDRE »

| Ligne | Quoi | Ce qu'il faudrait pour le brancher |
|---|---|---|
| 64 | États atteignables par `?etat=` | Ajouter à `etats.py` (ou à la page) une convention d'URL `?etat=vide\|erreur\|…` que la page lit, pour atteindre un état sans `window.__etat` ; recette avec une page témoin. Hark proposait de le laisser (discussion L7), Junior n'a pas tranché dans le registre |
| 65 | Mouvement défini seulement sous `no-preference`, durées en variables | Router la recette `mouvement-interface` de `reserve-v18.md:L323` (ou deux lignes dans `techniques.md#mouvement`) ; contrôle possible dans `contrat.py` (durées en dur hors `:root`) |
| 123 | Protocole agent neuf sur la consigne Studio | Lancer 2 tests au plus avec un agent neuf, avant le run 2 ; feu vert et quota requis (`REPRISE.md:L6`) |

À côté, deux lignes ne sont pas « À REPRENDRE » mais restent à faire : L85 et L90 (épreuve du juge à jouer, ~94 appels), et le câblage du mode sans personne (`PROTOCOLE.md` : « aucun script du harnais n'appelle oeil.py ni duel.py »).

### À ajouter à `trouvailles.md`

Format : **quoi** · **où** · **preuve** · **statut**. Propositions seulement, rien n'est écrit dans le dépôt.

Section 5 · Direction
- Une source par piste, hors du domaine ; calibration locale ; pas de costume · V18:design/direction/diriger.md:219-222 · – · REPRIS (FI/direction.md:17-20)
- Test de trame et trame sur toute la page · V18:design/formes/choisir.md:251 ; catalogue.md:249 · – · REPRIS (SKILL.md:52, FI/charpente.md, FI/sequence-sections.md:14)
- Signaux de réouverture (direction faible → rouvrir avant de polir) · V18:design/direction/boucle.md:37-47 · – · REPRIS (FI/direction.md:37-44)
- Déclaration « vue ou non vue » après capture · V18:design/direction/diriger.md:254 · – · REPRIS (FI/direction.md:31-35)
- Prise de brief : ce que l'agent sait de la personne n'entre qu'avec son accord ; atteindre avant de déclarer · V18:design/direction/cadrer.md:32 ; diriger.md · test de fumée · REPRIS (SKILL.md:12, FI/direction.md:8)

Section 6 · Construction
- 12 recettes de comportement (graphique, grand-chiffre, focus, controles, donnees-detail, mouvement-interface…) · V18:references/recettes.md · – · À REPRENDRE (copiées dans dg-v4/reserve-v18.md, non routées : ni SKILL.md, ni index.txt, ni declencheurs.tsv n'y renvoient)
- 3 recettes de moyens (superposition, decoupe-masque, grille-rompue) · V18:references/recettes.md:568-673 · – · À REPRENDRE (reserve-v18.md, non routées)
- 6 recettes de grilles · V18:references/recettes.md:397-567 · – · REPRIS en partie (FI/charpente.md:41 les nomme et renvoie à `parcours.py recette`, paquet V1.8)
- Voix typographique comparée sur le vrai texte · V18:design/savoir/typographie.md · – · REPRIS (FI/typo.md:4-9)
- « La page ne commente pas son design » · V18:design/savoir/qualite-creative.md:333 · – · REPRIS (FI/typo.md:30)
- Données d'exemple cohérentes (EXD-01) et CTA honnête · V18:design/direction/premier-objet.md:18-25 · Run 26 · REPRIS (SKILL.md:13, FI/donnees-micro.md:30, fini.py)
- Chercher une méthode (source primaire, essai isolé) · V18:design/savoir/techniques.md:48-55 · – · REPRIS (FI/techniques.md:6)
- Identité : épreuves du signe · V18:design/savoir/identite.md:37-52 · test-logo · REPRIS en partie (FI/identite.md ; planche `parcours.py identite`, paquet V1.8)

Section 7 · Tribunal
- Utilitaires V1.8 (check_render, parcours : typo, references, polices, icones, mouvement, identite ; planche) · V18:scripts · – · REPRIS par dépendance (copiés dans le run par preparer.sh:27-28 ; hors banc, /tmp/v18)
- planche.py de V1.8 (page plate = question) · V18:scripts/planche.py · – · À REPRENDRE comme ligne distincte : OUT/planche.py est la planche du banc 7 (corrige L51)
- reference.py (documentation générée depuis --help) · V18:scripts/reference.py · – · LAISSÉ ou À REPRENDRE : absent de v4 ; verif_mode_emploi.py contrôle en partie

**15 lignes proposées** (5 + 7 + 3).


---

## Rapprochement avec le retri et les autres fichiers de tri, d'inventaire et de réserve (31/12/2026)

Branche lue : `revue/v1-13`, commit `34e488c`, lecture seule. V1.8 = zip LOCAL `R2026-11-25k` (158 fichiers). Décisions relues : D1 à D111.
Vocabulaire de cette passe : **fait** / **pas fait** / **partiel** / **contredit par une décision ultérieure** (avec la décision).

### 1. `1-vivant/propositions/retri-sources-archives-2026-12-27.md` (36 lignes, lu en entier)

| Élément | Statut déclaré | Statut vérifié | Écart |
|---|---|---|---|
| L3 statut général | APPLIQUÉE le 28/12, avec corrections | fait | aucun ; tags de retour `avant-retri-2026-12-27` et `avant-retri-2026-12-28` présents sur origin |
| §1 `notes-integrite.md` → 2-sources | à monter | fait : `2-sources/notes-integrite.md` | aucun |
| §1 `contre-verification-2026-12-23.md` → 2-sources | à monter | fait : `2-sources/` | aucun |
| §1 `audit-sources-2026-12-23.md` → 2-sources | à monter | fait : `2-sources/` | aucun |
| §2 `phrases-dxx.md` → 4-archives | à descendre | fait : `4-archives/v4/phrases-dxx.md` | aucun |
| §2 `couverture-fiches.md` → 4-archives | à descendre, chemin de couverture.py à mettre à jour | fait : `4-archives/v4/` ; `couverture.py` L10 lit ce chemin ; relancé : 61/61, code 0 | aucun |
| §2 `I3-studio.md` → 4-archives | proposé, puis corrigé : reste en 2-sources | fait selon la correction : `2-sources/I3-studio.md` | aucun |
| L20 fichiers jugés bien placés en 2-sources | bien placés | fait : tous encore dans `2-sources/` | aucun |
| §3 retirer les doublons de `sauvegarde-hark/` | REFUSÉE (correction L35 : 38 fichiers sur 85 identiques à 3-preuves) | fait au sens du refus : rien retiré ; 85 fichiers, dont 40 identiques à un fichier ailleurs dans le dépôt et 45 uniques | chiffres différents selon la méthode (38/85 dans le retri, 39 copies / 46 uniques dans l'audit du 28/12, 47 uniques dans `00-LIRE-ICI.md` L38) ; le refus tient |
| §4 garder les sources du comparatif ; score Rams = indice faible | à ajouter | pas fait comme fichier de sources ; jugement toujours valable | `sources-comparatif-2026-12-27.md` reste un résumé |
| §4 vivier de contrôles Impeccable et Taste, avec date et licence, à côté de vercel-command | à ajouter | pas fait : aucun fichier Impeccable ou Taste dans le dépôt (seulement des mentions) | manque toujours |
| §4 frontend-design déjà copié dans `3-preuves/bancs/etape7/bras-F` | déjà fait | fait | aucun |
| §5 procédure (tag, git mv, scripts, index) | prévue | fait : tags présents, `00-LIRE-ICI.md` L28 et L38 et `REPRISE.md` L202 à jour | aucun |
| Ajout `2-sources/references/` | ajout | partiel : seul `LISEZMOI.md` reste ; les 9 images ont été retirées le 28/12 (dépôt public, licences non vérifiées), copie hors dépôt | voulu, mais le dossier ne contient plus les images |
| Ajout `2-sources/v18-plafond/` | ajout | fait : recettes, finition, formes, images-et-sources, 6 PNG | les recettes rayées par D58 (`lumiere-verre`, `details-composants`) y sont copiées sans mention (déjà relevé par l'audit du 28/12) |

**Bilan retri : 12 fait, 1 partiel, 2 pas fait, 0 contredit.** Aucune décision D66-D111 ne revient sur ces déplacements. Le retri ne porte sur aucune pépite V1.8 précise : il range des fichiers. Il ne contredit donc pas l'inventaire, et n'y ajoute pas de pépite.

### 2. `2-sources/inventaire-reste-23-12.md` (41 lignes)

| Élément | Statut déclaré | Statut vérifié | Écart |
|---|---|---|---|
| pipeline L61 : défendre la solution la plus simple | pépite absente des fiches | pas fait : en réserve (`reserve-v18.md` L6), absente des fiches et de la constitution | toujours ouvert |
| pipeline L91 : comparer sur silhouette, matière, typo… | pépite absente | pas fait : réserve L7 | toujours ouvert |
| verification L62 : reflow, zoom, espacement | pépite | fait : rayée comme doublon (D58, `reserve-v18.md` L13) | aucun |
| verification L72 : ratio, recadrage, point focal, zone sûre | pépite absente | pas fait : réserve L8 ; pièces 9-10 n° 14 la marque PRENDRE | toujours ouvert |
| 3-maitriser L78 : premier rendu sur 8 dimensions | pépite | fait : rayée comme doublon (D58) | aucun |
| recettes.md : 17 recettes sur 25 non citées | à exploiter | partiel : 15 recettes copiées dans `reserve-v18.md`, non routées (aucun outil ni index n'y renvoie) ; `mouvement-interface` reste À REPRENDRE (trouvailles L65) | réserve toujours non servie |
| chemins L133 : ordre de composition | pépite absente | fait depuis : `fiches/charpente.md` L27 (D62) | statut du fichier périmé |
| repondre L27 : questions de critique en fin de livraison | pépite absente | pas fait : réserve L10 ; `note.py` L89 pose des « Question pour l'œil », pas les questions de critique de livraison | toujours ouvert |
| evolution L142 : licence Fontshare | pépite absente | pas fait : aucune mention de Fontshare dans v4 | toujours ouvert, basse priorité |
| `scripts/reference.py` | hors run | ABSENT de v4 (inventaire n° 36) | aucun |
| `scripts/journal_mobilisation.py` | hors run | partiel : `savoir.py` journalise les routes servies | « hors run » ne veut pas dire inutile (lecture du 29/12) |
| `scripts/preparer_livraison.py` | hors run | présent dans le paquet 164 ; outil de livraison du paquet, hors run | aucun |
| parcours `polices`, `mouvement` | garder | partiel : dépendance au zip V1.8 | aucun |
| parcours `leviers`, `icones`, `tirage`, `chantier` | hors run | fait : écartés (D58 pour icones) | aucun |

**Bilan : 14 éléments — 6 fait, 2 partiel, 5 pas fait, 1 sans objet.**

### 3. `2-sources/reserve-composition-finition.md` (86 lignes, réserve non routée du 24/12)

| Élément | Statut déclaré | Statut vérifié | Écart |
|---|---|---|---|
| Ordre de composition (L8) | intention | fait : `charpente.md` L27 | entré depuis |
| Sacrifice, tension assumée (L9-10) | intention | fait comme hypothèses : `charpente.md` L30 | entré depuis |
| Surface achevée, soin à la loupe (L11-12) | regard | partiel : cités comme hypothèses `charpente.md` L30 | — |
| Test de trame, capture sans texte (L13-14) | regard | fait : `charpente.md` L7 et L36 | aucun |
| Prompt voisin (L15) | intention | fait : `charpente.md` L29 (D62) ; pièces 5-6 propose d'en faire un contrôle de l'agent séparé | aucun |
| Foyer unique (L16) | regard | fait : essai écarté, trouvailles L80 LAISSÉ | aucun |
| 1.4.11 contraste non textuel (L25) | machine, à faire | partiel : `check_render.py` mesure l'indicateur de focus (1.4.11) ; bords de champs et icônes porteuses non mesurés ; pièces 9-10 trou 6 | toujours ouvert |
| Alignement optique, rythme plein/vide, niveaux de gris, écriture WhatsApp (L26-30) | regard | fait : `techniques.md` L28, `sequence-sections.md`, `oeil.py`, `atelier-finition.md` L37 | aucun |
| Trait parasite (L28) | regard | pas fait : absent des fiches et outils | ouvert, basse priorité |
| font-display ; licence Fontshare (L39) | absent des fiches | pas fait | toujours ouvert |
| Cibles ≥ 24 px, états complets (L40) | machine partiel | partiel : `etats.py` provoque les états (D83) ; états par `?etat=` toujours À REPRENDRE (trouvailles L64) | — |
| Demi-pixels, padding asymétrique… (L42) | réserve | pas fait | basse priorité |
| Pièges de composants : carrousel auto, placeholder comme libellé… (L43) | réserve | pas fait | basse priorité |
| Contrat de style vérifié au rendu (L50) | intention | fait : `contrat.py` (D72, D83) | entré depuis |
| Amplitude (L49) | réserve | fait : `amplitude.py` (D82, trouvailles L52) | entré depuis |
| Toasts, droite-à-gauche, mode sombre (L55) | réserve, aucun besoin prouvé | pas fait | jugement tenu |
| 15 recettes (L60) | réserve | partiel : copiées, non routées | — |
| Tableaux de bord, 10 hypothèses (L67-76) | hypothèses | partiel : anti-exemples « barre à 0 % » et « total ≠ somme » en essai dans `detecteur.py` (contrôles 9 et 10) ; les autres non reprises | — |
| Écartés (L81-86) | écartés | fait : rien réintroduit ; `lumiere-verre`, `details-composants` rayées (D58) | aucun |

**Bilan : 19 groupes — 9 fait, 5 partiel, 5 pas fait.**

### 4. `1-vivant/dg-v4/reserve-v18.md` (569 lignes)

| Élément | Statut déclaré | Statut vérifié | Écart |
|---|---|---|---|
| 6 pépites (pipeline L61, L91 ; verification L72 ; chemins L133 ; repondre L27 ; evolution L142) | réserve non routée | partiel : seule chemins L133 est entrée (`charpente.md` L27) ; 5 restent en réserve | — |
| verification L62, 3-maitriser L78 | rayées (D58) | fait | aucun |
| 12 recettes de comportement | réserve | partiel : présentes, non routées | — |
| 3 recettes de moyens | réserve | partiel : présentes, non routées | — |
| `details-composants`, `lumiere-verre` | rayées (D58) | fait | aucun |

**Bilan : 5 groupes — 2 fait, 3 partiel.**

### 5. `2-sources/inventaire-v18.md` (171 lignes, 164 fichiers)

| Élément | Statut déclaré | Statut vérifié | Écart |
|---|---|---|---|
| Total 164 fichiers | 164 | **confirmé** : la V1.8 de référence est bien le paquet GITHUB de 164 fichiers (correction de Junior, 31/12) | aucun : l'écart venait de ma référence LOCAL, pas de l'inventaire |
| `scripts/principes.py` | outil gardé | présent dans le paquet 164, mais **la raison est fausse** : ni le cœur, ni les fiches, ni `porte.py` ne l'appellent ; `scripts/README.md` L20 le décrit comme l'outil qui régénère les six planches de `design/principes/` (distribution GitHub seulement) | fichier réel, raison erronée |
| `SKILL.md` | hors run, « licence, métadonnées, CI » | raison fausse : c'est le noyau lu à chaque run | déjà relevé le 29/12 |
| 7 outils gardés | gardés | partiel : présents seulement dans le zip ; `preparer.sh` L27-28 les copie pour le banc | dépendance au zip |
| `references/recettes.md` | à exploiter | partiel : réserve non routée | — |
| 110 « hors run » | hors run | partiel : certains servent hors run (B1b, B3, EVALUATION_CASE, evolution.md), repris depuis par `jurisprudence.py` et `FORMAT-EXEMPLE.md` (D88) | statut trop grossier |

### 6. `2-sources/tri-v18.md` (191 lignes, lots 1 à 5, 119 lignes de tri)

Contrôle par sondage des destinations déclarées, plus toutes les lignes marquées « pépite ».

| Élément | Statut déclaré | Statut vérifié | Écart |
|---|---|---|---|
| CFT-01 inventaire + test du concurrent (L11) | accord | fait : `i3-studio.md` | aucun |
| Classement par rangs (L12) | TRANCHÉ | fait : écarté (D37) | aucun |
| Habillage de gabarit (L27) | FAIT (porte.py) | partiel : 2 gestes seulement branchés (`porte.py` L614) | inventaire n° 10 déjà PARTIEL |
| Déclaration « vue ou non vue » (L63) | 1 ligne | fait : `direction.md` L31-36 | aucun |
| REUSE « où lire l'antécédent » (L73) | 1 ligne | fait : `SKILL.md` L17 « ce que tes derniers rendus ont déjà fait » | aucun |
| Diriger une génération (L103) | micro-fiche | fait : `media-image.md` L12-14, mais restreint par D72 (atmosphère seulement) | contredit en partie par D72 |
| CNT-01 emplacement (L76) | micro-fiche | contredit par D72 : emplacement « à fournir » retiré | D72 |
| Vocabulaire observable (L107) | 1 ligne + table | fait : `i3-studio.md` L40 | aucun |
| « classique et expressif » (L109) | 2 lignes, fiche I3 | fait : `i3-studio.md` L15 | aucun |
| SECTIONS (L132) | micro-fiche | fait : `sequence-sections.md` L24-47 | aucun |
| Objet du métier (L133) | 1 paragraphe | fait : `i3-studio.md` L9 | aucun |
| MICRO (L134) | 3 lignes + table | fait : `donnees-micro.md` L26, L32 | aucun |
| Caractère → leviers (L139) | table à I3 | fait : `i3-studio.md` L22 | aucun |
| Test de support, test de scène (L129) ; tests de non-généricité (L148) | affiner oeil.py | fait : `oeil.py` L58 « interchangeable avec 50 autres produits » ; `charpente.md` L36 | aucun |
| Parties ordinaires (L137) | ajouter test | fait : `atelier-finition.md` L38 | aucun |
| Filtre avant catalogue (L142), DERIVE (L145) | charpente | fait : `charpente.md` L6-9 | aucun |
| GATE-C (L171), passe de finition (L170) | garde-fous-visuels | fait : `atelier-finition.md` L22-31 | nom de destination ancien |
| RECETTE-RENDU (L181) | doc d'outil | partiel : `--baseline` non relevé alors ; repris depuis par `controle.py` (D85, D91) | manque comblé plus tard |
| tenue d'un marqueur gardé (L37) | 1 ligne hors cœur | pas fait : aucune trace de « dose, limite, lien, exécution exacte » dans v4 | petit manque, basse priorité |

**Bilan du sondage : 19 lignes — 15 fait, 3 partiel, 1 pas fait ; 2 touchées par D72.** Les 100 autres lignes n'ont pas été relues une à une ; `couverture.py` donne 61/61 ancres couvertes, ce qui mesure la conservation des ancres, pas la justesse de chaque coupe.

### 7. `2-sources/revue-convergence-2026-12.md` et `2-sources/audit-sources-2026-12-23.md`

| Élément | Statut déclaré | Statut vérifié | Écart |
|---|---|---|---|
| Fusions et promotion des marqueurs (revue L14-30) | à trancher | fait : `convergence.md` (accent_terre, kit_cartes, journal, quasi_noir_acide…) | aucun |
| Candidats : mot accentué, habillage, Lucide, surtitre (L35-38) | proposés | fait, puis revu par D58 : verre dépoli retiré, police_defaut à confirmer | aucun |
| Liste datée du carnet lue par refs.py (L46) | proposé | fait, puis refs.py mis en sommeil (D95) | la liste reste, l'outil dort |
| Recettes : 12 garder, 3 moyens, 2 rayer (audit L57-71) | verdicts | fait : `reserve-v18.md` | aucun |
| donnees-detail « garder la vérité seulement » | garder | fait en réserve | la lecture du 29/12 la range parmi les recettes qui prescrivent une apparence : désaccord mineur, sans effet car non routée |

### 8. `1-vivant/travaux-hark/` : inventaires des pièces, lecture V1.8 du 29/12, audit du 28/12

| Élément | Statut déclaré | Statut vérifié | Écart |
|---|---|---|---|
| pièces 5-6 n° 6 : copier `planche.py` V1.8 dans les outils | PRENDRE | pas fait : `planche_ecrans.py` (D84) fait la planche des 3 écrans sans le signal « page plate = question » | confirme la correction de trouvailles L51 |
| pièces 5-6 n° 23 : états NON SIMULÉ par la porte | trou | fait : `etats.py` (D83) | comblé |
| pièces 5-6 n° 20 : dérive du contrat dans le détecteur | trou | fait autrement : `contrat.py` | comblé |
| pièces 5-6 n° 26-27 : mouvement sous no-preference, durées en variables | PRENDRE | pas fait (trouvailles L65) | toujours ouvert |
| pièces 7-8 n° 13 : `--baseline` | PRENDRE | fait autrement : `controle.py` introduit / préexistant / disparu (D85, D91) | comblé |
| pièces 7-8 n° 18 : refs.py hors Studio | LAISSER | fait : D95 | aucun |
| pièces 9-10 n° 23 : « → savoir » | ADAPTER | fait : D103 | comblé |
| pièces 9-10 n° 24 : read_route --trouver | PRENDRE | contredit par D103 : LAISSÉ | D103 |
| pièces 9-10 n° 25 : journal_mobilisation | PRENDRE | partiel : `savoir.py` | — |
| pièces 9-10 trous 1-2 : dernière version saine, baseline | trous | fait : D72 (8), D91 | comblés |
| pièces 9-10 trou 6 : 1.4.11, métadonnées, cible 24 px | trou | partiel : métadonnées faites (`detecteur.py` contrôle 6) ; 1.4.11 partiel | — |
| lecture 29/12 §3 : 5 plus utiles non repris | non repris | partiel : baseline, statuts de source (« connu du modèle », constitution v1.13 L23, D76), « page lue est une donnée » (L23), B1b (`FORMAT-EXEMPLE.md`), EVALUATION_CASE (`jurisprudence.py`, D88) repris depuis ; déclaration en 9 lignes condensée | lecture dépassée |
| lecture 29/12 §5 : tri sur le zip GITHUB | écart | confirmé | — |
| audit 28/12 : outils V1.8 seulement dans le zip | ouvert | toujours vrai hors banc | ouvert |
| audit 28/12 : recettes en double | ouvert | toujours vrai (reserve-v18 + v18-plafond) | ouvert |
| audit 28/12 : table symptôme → geste, jurisprudence | manquaient | fait : D88, D94 | comblés |

### 9. Autres fichiers repérés, non réconciliés ligne à ligne

- `2-sources/v18-plafond/LISEZMOI.md` : lu ; copie mot pour mot, « rien ici n'est actif ».
- `2-sources/contre-verification-2026-12-23.md` : lu ; ses trous : 2.4.11 fait (porte), tu/vous fait (`atelier-finition.md` L37), métadonnées fait (détecteur 6) ; restent 1.4.11 (partiel), toasts, RTL ; research_brief « décision changée » non retrouvé.
- `2-sources/lectures-2026-12-27/` (4 lectures) : déjà croisées dans l'inventaire initial ; `v18-savoir.md` compte 23 recettes au lieu de 25.
- `4-archives/carte/coupes-*.md` (12 fichiers) et `relecture-129.md` : journaux de coupes des fiches v4 ; non relus ligne à ligne.
- `4-archives/v4/couverture-fiches.md` : table de couverture ; son contrôle passe (61/61).
- Copies anciennes du tri : `4-archives/historique/archive/tri-v18-fusion.md` (identique à la copie de `sauvegarde-hark/dg_carnet/`), `sauvegarde-hark/dg_carnet/tri-v18.md` (différent de l'actuel), `sauvegarde-hark/tri-v18/_CONTEXTE_TRI.md`, `_tri_savoir_produit.md`, `projet-inventaire-2026-12-27/` (plan de tri du dépôt, pas de V1.8).
- `1-vivant/travaux-hark/revues/*` : revues des pièces 5 à 8 ; non relues.

### 10. Corrections de mon inventaire

- Aucune des 38 pépites ne change de statut dans cette passe. Décompte inchangé : 15 DÉJÀ INTÉGRÉ, 13 PARTIEL, 3 RÉSERVÉ, 1 ABSENT, 6 ÉCARTÉ VOLONTAIREMENT.
- Nuance sur le n° 8 : la règle « vue ou non vue » est bien intégrée, mais la déclaration V1.8 en 9 lignes (DIRECTION, VISION, REGISTRE, NIVEAU, ASSET, COMPOSANT, FINITION, MOUVEMENT, MOBILE) est condensée ; la lecture du 29/12 le signale.
- Nuance sur le n° 29 : `--baseline` est repris par `controle.py` (D85, D91), pas par `porte.py`.
- Ajout : la pépite « tenue d'un marqueur gardé » (tri L37) n'était pas dans mes 38 ; elle est absente de v4.

### 11. Liste consolidée des éléments à reprendre ou manquants

1. Recettes de comportement et de moyens (15) en réserve non routée ; en priorité `mouvement-interface` (trouvailles L65).
2. États atteignables par `?etat=` (trouvailles L64).
3. Protocole agent neuf sur la consigne Studio (trouvailles L123).
4. Pépites de réserve jamais entrées : pipeline L61, pipeline L91, verification L72 (recadrage, zone sûre), repondre L27 (questions de critique), evolution L142 (licence Fontshare).
5. `planche.py` V1.8, signal « page plate = question » : absent de `planche_ecrans.py`.
6. 1.4.11 contraste non textuel hors focus : partiel.
7. Dépendance au zip V1.8 pour check_render, parcours, planche hors banc.
8. Retri §4 : vivier Impeccable / Taste non ajouté ; sources du comparatif non gardées.
9. Basse priorité : font-display, trait parasite, demi-pixels, pièges de composants, tenue d'un marqueur gardé, `reference.py`, toasts, RTL.


---

## Révision sur la V1.8 GITHUB 164 (31/12/2026)

### Où est le paquet
- `origin/claude/chat-session-bfv0no:Design_Governance_V1_GITHUB_R2026-11-25k.zip` (même contenu sur `refs/pull/1/head`). 164 fichiers. V1.8.0, `R2026-11-25k`.
- `REPRISE.md` L274, L281 et L506 désigne ce zip comme « V1.8 de référence ».
- Le zip de `main`, `Design_Governance_V1_GITHUB_R2026-11-15k.zip`, a 151 fichiers : ce n'est pas la V1.8.
- Les branches `carnet-hark` et `revue/v1-13` ne contiennent que le zip GITHUB du 15/11 et le zip LOCAL du 25/11. `revue/v1-13` est passée de `34e488c` à `6355d21` (D112–D115, mode sans personne) ; fiches, `SKILL.md` et `trouvailles.md` inchangés.

### Différence 164 contre 158
| Fichier | Présent dans | Rôle | Pépite ? |
|---|---|---|---|
| `scripts/principes.py` (186 L) | GITHUB seulement | régénère les 6 planches `design/principes/*.png` | non : outil de fabrication ; les planches (n° 21) sont dans les deux versions |
| `scripts/preparer_livraison.py` | GITHUB seulement | compile le noyau et lance la validation | non |
| `scripts/build_distributions.sh` | GITHUB seulement | construit les distributions GitHub et Local | non |
| `scripts/test_preparer_livraison.py` | GITHUB seulement | tests de la livraison | non |
| `.github/workflows/validate.yml` | GITHUB seulement | CI | non |
| `.gitignore` | GITHUB seulement | — | non |

Les 158 fichiers communs sont identiques, sauf `README.md` : installation (`npx skills add Palolo875/DESIGN-GOVERNANCE1`), titre « dépôt », mention de la CI. Aucun effet sur une pépite. Tous les chemins et numéros de ligne cités restent valables.

### Revérification des 39 pépites
Aucune pépite ne change de statut. Les fichiers sources des 38 pépites sont tous parmi les 158 fichiers communs, identiques. Le n° 39 est ajouté (ABSENT).

### Affirmations antérieures corrigées
- « `inventaire-v18.md` porte sur un autre zip que la référence » : **faux désormais**. Il porte sur la référence, 164 fichiers. Mon reproche sur le total était une erreur de ma part.
- « `preparer_livraison.py` absent du zip de référence » (repris de la lecture du 29/12) : **faux**, il est dans le paquet 164.
- `principes.py` « outil gardé » : le fichier existe bien dans la référence, mais la raison donnée (« appelé par le cœur, les fiches ou porte.py ») reste fausse.
- `SKILL.md` « hors run, licence, métadonnées, CI » : la raison reste fausse, `SKILL.md` est le noyau de la skill (32,9 Ko).
- Nuance : le banc étape 11 (`preparer.sh` L66, `6355d21`) décompresse toujours le zip **LOCAL**. Sans effet sur les outils, puisque les scripts communs sont identiques ; `principes.py` n'est simplement pas copié.

### Rapprochements refaits seulement là où la version compte
- `trouvailles.md` : aucun changement.
- Retri : aucun changement (rangement de fichiers du carnet).
- `tri-v18.md` : aucun changement.
- `inventaire-reste-23-12.md` et lecture du 29/12 : la ligne sur `preparer_livraison.py` n'est plus un écart.
- Réserves : aucun changement.

### Annexe — différences avec la version LOCAL 158
Les notes précédentes citaient `_carnet_hark/2-sources/Design_Governance_V1_LOCAL_R2026-11-25k.zip` (158 fichiers), export dérivé du dépôt GitHub (`maintenance/README.md` L12). Il lui manque les 6 fichiers du tableau ci-dessus et son `README.md` décrit l'installation locale. Les statuts établis sur cette base restent valables, car le contenu de design et les scripts communs sont identiques. Seules les conclusions qui traitaient les 6 fichiers GITHUB comme absents sont annulées.
