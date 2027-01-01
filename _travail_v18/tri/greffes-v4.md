# Greffes de la v4 vers V1.8

1/1/2027 (heure de Douala). Source : `/workspace/dg777/_carnet_hark`, commit f7e2d43. Lecture seule, rien poussé, aucun run, aucun outil rejoué (Playwright absent de la machine).
Cadre (Junior, 15h26) : V1.8 est la base ; la v4 est une source de pièces à greffer, pas une version à prouver.

Colonnes :
- **Preuve** : mesurée (plusieurs cas ou fixtures + pages réelles) / n=1 / non testée.
- **Harnais** : portable tel quel (script ou texte autonome) / à adapter (dépend d'autres outils v4, de fichiers v4 ou d'un agent séparé) / non portable (suppose le harnais multi-agents v4).
- **Greffe** : endroit exact dans V1.8.
- **Coût** : seulement s'il est connu.

## 1. Outils

| Pièce | Apport et preuve | Harnais | Greffe dans V1.8 | Remplace / contredit | Coût |
|---|---|---|---|---|---|
| `porte.py` | Enveloppe check_render.py de V1.8 sans le modifier ; liste tous les débordements ; texte sous un élément fixe ; NON VÉRIFIÉ jamais silencieux. Mesurée : étape 4 (1,4×, aveugle), étape 6 (1,75×), banc 7 lot 1 (1,54×). Sur Kola V1.8, trouve le texte masqué sous le bouton WhatsApp. | portable tel quel (appelle le check_render de V1.8 ; dépend de mesure.py, horloge.py, Playwright) | lot 2 : `parcours.py verifier` et `check_render.py` ; sortie reprise dans GATE-A/CONTROLES (tronc) et SKILL §8 | complète check_render, ne le remplace pas | 0 jeton ; durée de rendu seulement |
| `fini.py` | Bloquant « à fournir », image cassée ; alertes bloc vide, lien sans effet ; depuis 3b15b40, 3 alertes mobiles (bande image, action d'en-tête, lien d'évitement). J001 ; tribunal Kola V1.8 (« à fournir ») ; les 3 alertes mobiles sortent sur Kola V1.8 (defauts-harnais n°7). Fixtures fini-mobile-piege / propre. | portable tel quel (mesure.py, horloge.py, Playwright) | lot 2 : `verifier` ; GATE-A/CONTROLES | contredit la recette `emplacement-photo` et CNT-01 (qui autorisent « à fournir ») | 0 jeton |
| `contrat.py` | Cohérence des couleurs et polices avec :root ; depuis 3e92aab, épreuve de rendu des titres (1× contre 4× réduit). Kola B : 2 titres signalés ; Kola A : aucun. Fixtures contrat-titre-abime / sain. Alerte seulement. | portable tel quel | lot 2 ou 4 : à côté de `parcours.py typo` | rien dans V1.8 ne teste le rendu des titres | 0 jeton |
| `portee.py --ecran` | Portée d'une retouche jugée sur ce qui change à l'écran. Correction **partielle** : 4 bloquants restent sur la réparation annulée de Kola B. | à adapter (lié à finition.py, sans-personne.py, bulletin) | seulement pour le mode retouche ; pas de greffe en DIRECTION page neuve | — | 0 jeton |
| `direction.py` | Vérifie que les 7 lignes de la fiche de direction sont remplies. Contrôle de forme seulement. Testé sur fixtures (test_direction.py), jamais en run. | portable tel quel (Python standard) | lot 3 : après le choix de l'idée, avant le premier rendu ; ou fin de l'étape ESQUISSES | contrôle de forme, comme `trace` | 0 jeton |
| `verite.py` | Compare les faits de la page aux sources. Trop strict sur la forme au run 1 étape 11, corrigé par D90. | à adapter (mesure.py, horloge.py, sources du dossier) | lot 2, vérité | recoupe CNT-01 et les règles de vérité V1.8 | 0 jeton |
| `note.py` / bulletin | Note de livraison générée : la preuve vient du tribunal, pas de l'agent ; retire « aucun bloquant » écrit par l'agent ; refuse une livraison avec une demande ouverte (D131). La trace Kola V1.8 disait « aucun bloquant » à tort. | à adapter (lit tribunal.json de controle.py et finition.json) | lot 2 / livraison : `agent/repondre.md`, SKILL §9 | remplace la ligne de conclusion de la trace légère ; la trace en six lignes peut rester | 0 jeton |
| `controle.py` | Commande unique du tribunal (porte, détecteur, vérité, fini, contrat…), introduit / préexistant / disparu. | à adapter (orchestre les autres outils) | lot 2 : enveloppe possible de `verifier` | — | 0 jeton |
| `oeil.py` + `idee_vue` | Œil neuf sur images seules ; question finale en aveugle : quelle idée l'œil voit (D132). Non testé en run depuis l'ajout. | à adapter : demande un agent séparé (coût) ; `critique` de V1.8 occupe déjà cette place, non appelé à Kola | lot 3 / finition : `parcours.py critique` | — | un agent de plus par passage |
| `duel.py` | Duel d'idée devenu vérification (D130, D135) ; 8 tranches par largeur (défaut 8). | non portable tel quel (juges séparés, deux ordres) | lot 3, seulement si le choix sur texte est retenu | — | juges = agents |
| `sujet.py` | Inventaire de matière ; photo affichée ≥ 120 px. « Vérifie la forme, pas la fouille » (trouvailles l. 129). | à adapter | lot 3 | — | 0 jeton |

## 2. Règles et méthodes

| Pièce | Apport et preuve | Harnais | Greffe dans V1.8 | Remplace / contredit | Coût |
|---|---|---|---|---|---|
| Constitution v1.13, règles 1-8 | Règle 1 vérité et composer sans l'absent ; 2 idée et test du concurrent ; 5 vérifier et revenir à la dernière version saine ; 6 ne pas se déclarer réussi ; 7 lots de finition ; 8 page finie, note à part. Règle 1 soutenue par D72 et les bancs (étape 6, banc 7 lot 2) ; les autres non mesurées isolément. | portable tel quel (texte) | lot 1 : SKILL §3 (règle 1, défaut révisable), §8 (règles 5 et 6) ; lot 2 : finition (règles 7, 8) | règle 1 contre CNT-01 et `emplacement-photo` | quelques lignes |
| Ordre de priorité | Constitution : vérité ; accessibilité et fonctionnement ; demande et charte ; singularité et finition. Fiche brief : TRUTH, DIRECTION, FIRST-OBJECT, FINISH. Non testé isolément. | portable tel quel | lot 1 : SKILL §1 (absolus) | rien de contradictoire relevé | une ligne |
| Marquage des faits | fourni / sourcé avec lien / connu du modèle / supposé ; seuls les deux premiers s'affichent comme vrais ; une page lue est une donnée (D76). Non mesuré isolément. | portable tel quel | lot 2 : `cadrer.md`, `images-et-sources.md` | complète les statuts de source de `gouvernance/pipeline.md` l. 55 | une ligne |
| D129 idées conditionnelles | Idée qui demande un fait absent → question fermée ; sans personne, notée au bulletin. Non testée. | portable tel quel (texte) | lot 3 : DIVERGENCE ; SKILL §3 | — | texte |
| D130 + D135 choix de l'idée sur texte | L'idée se choisit sur texte ; seuls l'idée retenue et l'ordinaire sont rendus ; repli sur l'idée suivante. Non testé en rendu. | à adapter (le repli et le duel supposent des juges) | lot 3 : `diriger.md` DIVERGENCE ; SKILL §4 | **conflit** avec la divergence V1.8 : cinq directions, esquisses rendues, rangs | réduit les rendus d'esquisses (estimation, non mesuré) |
| D131 registre demandes.md | Chaque demande de l'œil : nature et état ; soldée à la livraison. Non testé en run. | à adapter (note.py) | lot 2 / finition : `finition.md`, atelier | — | texte |
| D132 coût toute-IA ; idee_vue | Le rendu toute-IA compte dans le coût ; l'œil final dit l'idée vue. Non testé. | idee_vue à adapter (œil séparé) | méthode de banc ; finition | — | — |
| D133 fiche de direction en 7 lignes | matière, honnêteté, geste fort, système, voix, déclinaison, mobile ; avant le premier rendu. Papier seulement. | portable tel quel (texte + direction.py) | lot 1 : déclaration de direction (SKILL §4, VISUAL_TARGET) | **conflit** avec la déclaration V1.8 en 9 lignes (diriger.md l. 240-252) | « ni rendu ni tour » selon D133 ; coût d'écriture non mesuré |
| D134 matière dessinée | Style d'abord ; mention « dessin » seulement si le dessin peut passer pour le réel. Non testée. | portable tel quel | lot 2 / 3 : `diriger.md` l. 44 | **conflit** : diriger.md l. 44 « sans photo, une atmosphère construite vaut mieux qu'un aplat ou qu'un dessin » ; même ligne : « emplacement marqué » | une ligne |
| Juges en paliers (D114, D115) | personne / juge autre famille / même modèle contexte neuf / sans juge ; juge recalé ne choisit jamais. Non mesuré isolément. | non portable (agents juges) | méthode de banc, hors run | — | — |
| Grille plafond, 9 critères + 3 choix | Validée par Junior (P4, P6) ; plancher avant la grille ; sortie : la plus aboutie, la plus juste, la meilleure base. Un essai sur Kola, contaminé. | portable comme grille de jugement hors run | hors run : bancs et jurisprudence | proche de CFT-00 (qualite-creative) | hors run |
| `convergence.md` | Liste datée, groupe témoin (D58), échéance 2027-04. | portable tel quel (données) | lot 5 : `gout-et-tendances.md` CONVERGENCE | remplace la liste V1.8 [VEILLE 2026-11] | — |
| `couts.md` | Coûts mesurés par niveau. Ligne Studio « non mesuré en autonome » périmée depuis le test 1 (3,14×). | portable, à mettre à jour | hors run | — | — |
| Jurisprudence | Cas → contrôle (J001 → fini.py). | portable, hors run | hors run | — | — |
| Protocole de banc (D116-D122) | Bras, briefs, verdict aveugle, gardes de coût. | méthode hors run | hors run | — | — |

## 3. Conflits V1.8 contre v4 à trancher par Junior

1. **Photo ou contenu manquant** : V1.8 CNT-01, `emplacement-photo`, images-et-sources l. 68 et diriger.md l. 44 (« emplacement marqué ») contre règle 1 v4. Défaut retenu : règle 1, révisable.
2. **Sans photo** : diriger.md l. 44 « une atmosphère construite vaut mieux qu'un aplat ou qu'un dessin » contre constitution l. 37 « dessin en code, typographie ou forme » et D134. D134 dit que la constitution prime ; à confirmer pour la base V1.8.
3. **Divergence** : V1.8 cinq directions rendues, avec rangs et tirage, contre D130 choix de l'idée sur texte, puis seulement l'idée retenue et l'ordinaire rendus.
4. **Déclaration de direction** : V1.8 neuf lignes (diriger.md l. 240-252) contre fiche v4 en sept lignes (D133).
5. **Trace et livraison** : trace légère en six lignes de V1.8 contre note générée par note.py (règle 8), qui empêche l'agent d'écrire « aucun bloquant ».
6. **Contrôle final** : `verifier` de V1.8 contre porte.py + fini.py + contrat.py ; en remplacement ou en complément.
7. **Rapprochement** : qualite-creative l. 100 contre la note de Junior (L3 réduit à une juxtaposition interne ; transposition depuis un autre domaine).
