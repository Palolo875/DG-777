# Revue CONVERGENCE — proposition du 22/12/2026 (échéance V1.8 : « à revoir avant 2027-01 »)
Rien de modifié : ni fiche, ni refs.py, ni V1.8. À trancher par Junior. Rappel : un marqueur sert à nommer la modale, jamais à interdire ; un marqueur gardé par décision reste valide (V1.8, D3, D35).

## Sources lues
- V1.8 R2026-11-25k, design/savoir/gout-et-tendances.md l. 56 (liste [VEILLE 2026-11]) ; scripts/regard.py (13 relevés) ; coeur/outils/refs.py (6 relevés).
- Anthropic, skills/frontend-design/SKILL.md (lu le 22/12) : 5 grappes de pages générées — crème ~#F4F1EA + serif à fort contraste + terracotta ~#D97757 ; quasi-noir + un accent vert acide ou vermillon ; mise en page journal (filets fins, rayon 0, colonnes denses) ; kit de cartes SaaS (cartes identiques, un seul rayon, même ombre grise, lavis dégradés) ; habillage de gabarit (surtitre en capitales espacées, « A · B · C », « MOT — fragment », quasi-noir #0B0B0B/#111 à la place du noir, mono pour petits libellés, « → » ajouté aux liens et boutons). Plus : un seul mot du titre accentué, fondu-glissé à chaque section.
- Clunky AI, 11/12/2026 (lu le 22/12, 303 sites) : le surtitre en capitales est sur 42 % des pages de générateurs IA, 26 % des sites WordPress/Shopify, 42 % des autres ; aucune des 5 habitudes n'est un signe fiable. → confirme l'usage V1.8 : nommer la modale, pas détecter ni interdire.
- Extraits non ouverts (pistes, à ne pas citer seuls) : Lookjar 27/11 (65 sites : Lucide 95 %, verre dépoli 78 %, cartes arrondies à ombre floue 72 %, surtitre 65 %, un mot coloré 54 %, dégradé violet 12 %) ; melon studio 03/12 (60 pages : dégradés 26, sombre à texte gris 18, un mot isolé 16, verre 14, violet 4) ; antiwebslop 29/10 (police par défaut seule 57 %) ; Design Lounge 28/11 (Lucide 66 % IA contre 8 % à la main).
- Nos runs : Run 26 (crème + terracotta + serif, 2 marqueurs, D29) ; mini-run-02 (mono + « → ») ; mini-run-01 (mono seul) ; habitude relevée au cœur (crème, terracotta, serif, prénoms Léa & Malik).

## Marqueurs actuels (V1.8) → proposition
| Marqueur V1.8 | Relevé | Appui 12-2026 | Proposition |
|---|---|---|---|
| violet (V1) | refs, regard | en recul (extraits : 12 %, 4/60) | GARDER, noter « en recul » |
| police Inter (V1) | refs, regard | Anthropic (Inter, Roboto, système) ; extraits 57 % | FUSIONNER → « police par défaut seule (Inter, Geist, Roboto, pile système) » |
| halos et gradient décoratif (V1) | regard | Anthropic (lavis dégradés) ; extraits 26/60 | GARDER |
| hero SaaS à cartes répétées (V1) | regard | Anthropic (kit de cartes) | FUSIONNER → « kit de cartes SaaS : cartes identiques, un seul rayon, même ombre » (absorbe « bento ») |
| fond beige ou crème (V2) | refs, regard | Anthropic (#F4F1EA) ; Run 26 | GARDER (le plus appuyé) |
| brun (V2), orange rouille (V2) | regard ; refs (rouille_terracotta) | Anthropic (terracotta #D97757) ; Run 26 | FUSIONNER → « accent terre : brun, rouille, terracotta » |
| serif de caractère ou italique (V2) | refs, regard | Anthropic (serif à fort contraste sur crème) | GARDER |
| bandeau défilant (V2) | regard | aucun appui lu | GARDER, « à confirmer » |
| illustration peinte, tramage (V2) | non mesurés | aucun appui lu | FUSIONNER tramage → « imperfection simulée » ; illustration peinte : à confirmer |
| dithering, logos pixel, ASCII, hachures, gravures, repères de recadrage, paysage peint (V3) | ASCII seul (regard) | aucun appui lu | FUSIONNER → « rétro-numérique et gravure » (un marqueur), à confirmer |
| bleu Klein (V3) | regard | aucun appui lu | GARDER, à confirmer |
| libellés mono en capitales (V3) | refs (mono), regard | Anthropic (mono pour petits libellés) ; mini-runs 01, 02 | GARDER |
| police d'affichage de gabarit (V4 : Fraunces, Instrument Serif, Young Serif, Playfair, Bricolage, Space Grotesk, Space Mono) | regard | extraits (Instrument Serif) | GARDER ; ajouter Geist et Geist Mono à la liste |
| Convergences à confirmer : donnée calculée en image principale ; grotesque condensée ; didone sur crème ; même objet central d'un run à l'autre | non mesurés | — | GARDER à confirmer |
| « fiche de données à filets et capitales » (à confirmer) | non mesuré | Anthropic (mise en page journal) | PROMOUVOIR → « mise en page journal : filets fins, coins carrés, colonnes denses » |
| Signal : grotesque large sur blanc + un accent vif | non mesuré | Anthropic (quasi-noir + vert acide ou vermillon) | REMPLACER → « fond quasi noir + un seul accent acide (vert acide, vermillon) » |
| Réponses devenues défauts : bento, interface presque invisible, imperfection simulée | non mesurés | — | GARDER (bento → kit de cartes) |

## Candidats nouveaux (veille 12-2026)
| Candidat | Appui | Mesurable au rendu | Lien existant |
|---|---|---|---|
| Un seul mot du titre accentué (couleur, italique, autre police) | Anthropic ; extraits 54 %, 16/60 | oui (styles d'un enfant du h1) | typo |
| Habillage de gabarit : « → » ajouté aux boutons, « A · B · C », « MOT — fragment », quasi-noir au lieu du noir | Anthropic ; mini-run-02 (« → ») | oui, sauf le quasi-noir (ambigu) | D52 couvre déjà le surtitre réflexe |
| Verre dépoli | extraits 78 %, 14/60 | oui (backdrop-filter) | techniques#optique le borne déjà |
| Icônes Lucide par défaut | extraits 95 %, 66 % contre 8 % | oui (class lucide, trait 2 sur 24) | techniques#optique (icônes) |
| Rangée de chiffres non sourcés (« 500+ clients ») | extraits 29 % | en partie | media-image#verite (déjà interdit si inventé) |
| Mode sombre à texte gris délavé | extraits 22-35 % | oui (contraste, fond) | porte (contraste) |
| Fondu-glissé à chaque section | Anthropic ; extraits 20 % | en partie | techniques#mouvement |

## À trancher
1. Les fusions et la promotion ci-dessus (13 lignes V1.8 → environ 14 marqueurs plus clairs).
2. Quels candidats entrent (je propose : mot du titre accentué, « → » et habillage de gabarit, verre dépoli, quasi-noir + accent acide ; les autres restent « à confirmer »).
3. Où vit la liste datée, puisque V1.8 ne se modifie pas : regard.py lit la liste de V1.8 ; refs.py en mesure 6. Proposition : une liste du carnet (ex. coeur/fiches/direction.md#modale ou un fichier convergence daté), lue par refs.py, et 3 relevés de plus dans refs.py (mot accentué, verre dépoli, quasi-noir + accent acide), avec fixtures.
4. Prochaine échéance : 2027-04 (même que la veille techniques de V1.8).
