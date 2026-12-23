# CONVERGENCE — marqueurs de vague [VEILLE 2026-12]
Liste datée du carnet (D35, revue du 22/12/2026, carte/revue-convergence-2026-12.md), qui remplace pour DG amélioré la liste [VEILLE 2026-11] de V1.8 (gout-et-tendances, non modifiée). Lue par `refs.py` ; sans ce fichier, refs.py s'arrête en NON VÉRIFIÉ, jamais de repli silencieux sur V1.8.
Un marqueur nomme la modale (ce que toute IA ferait ici) ; il n'interdit rien. Un choix assumé et écrit (une grotesque neutre choisie pour la donnée, une crème qui vient du vrai papier du client) reste valide. Seuls les marqueurs « actif » déclenchent la règle D35 ; « à confirmer » est un signal à nommer, sans inversion.
Échéance : 2027-04

| id | statut | marqueur | relevé par refs.py |
|---|---|---|---|
| `fond_creme` | actif | fond beige ou crème (près de #F4F1EA) | oui |
| `accent_terre` | actif | accent terre : brun, rouille, terracotta (près de #D97757) | oui |
| `serif_titre` | actif | serif de caractère ou italique en titre, souvent à fort contraste | oui |
| `police_defaut` | à confirmer | police par défaut seule : Inter, Geist, Roboto ou la pile système, sans autre famille | oui |
| `mono` | actif | libellés mono, souvent en capitales | oui |
| `violet` | actif | violet, indigo (en recul en 12-2026) | oui |
| `mot_accentue` | actif | un seul mot du titre mis à part (couleur, italique, autre police) | oui |
| `habillage_gabarit` | actif | habillage de gabarit : « → » ajouté aux boutons et liens, chaînes « A · B · C » sans chiffre, date ni mois (métadonnées exclues, 2026-12-22) | oui |
| `quasi_noir_acide` | actif | fond quasi noir avec un seul accent acide (vert acide, vermillon) | oui |
| `lucide_defaut` | actif | icônes Lucide laissées par défaut (24 px, trait 2 px, souvent en tuiles) | oui |
| `surtitre_capitales` | actif | surtitre en petites capitales espacées au-dessus des titres, ou pastille au-dessus du H1 | oui |
| `halo_colore` | actif | halo coloré décoratif (lueur sous cartes ou derrière le héros) ; un dégradé seul n'en est pas un (62 % des sites faits main, Design Lounge) | non |
| `kit_cartes` | actif | kit de cartes SaaS : cartes identiques, un seul rayon, même ombre (absorbe « bento ») | non |
| `journal` | actif | mise en page journal : filets fins, coins carrés, colonnes denses | non |
| `police_gabarit` | actif | police d'affichage de gabarit : Fraunces, Instrument Serif, Young Serif, Playfair Display, Bricolage Grotesque, Space Grotesk, Space Mono, Geist, Geist Mono | non |
| `imperfection` | actif | imperfection simulée posée partout (grain, rature, papier, tramage) | non |
| `bandeau` | à confirmer | bandeau défilant | non |
| `bleu_klein` | à confirmer | bleu Klein | non |
| `retro` | à confirmer | rétro-numérique et gravure (dithering, pixel, ASCII, hachures, gravures, repères de recadrage, paysage peint) | non |
| `illustration_peinte` | à confirmer | illustration peinte | non |
| `convergences_v18` | à confirmer | donnée calculée en image principale ; grotesque condensée en titre ; didone sur crème ; même objet central d'un run à l'autre | non |

Pistes hors liste (extraits non ouverts, à vérifier avant d'entrer) : rangée de chiffres non sourcés, mode sombre à texte gris délavé, fondu-glissé à chaque section.
Sources : V1.8 [VEILLE 2026-11] ; Anthropic, skills/frontend-design/SKILL.md (lu le 22/12/2026) ; Clunky AI, 11/12/2026 (303 sites) ; runs du carnet (Run 26, mini-runs 01 et 02).
Révision D58 (23/12/2026, carte/audit-sources-2026-12-23.md) : un signe n'entre « actif » que s'il est plus fréquent sur les sites IA que sur un groupe témoin fait main.
- verre_depoli retiré : design-bench (github.com/ombhojane/design-bench, REPORT-phase0) 5 % IA, 4,5 % ordinaires, 15,4 % sites primés, non significatif ; host0.ai (10/12/2026, 2 830 pages) 38 % IA contre 47 %.
- lucide_defaut : Design Lounge (30/11/2026) 66 % IA contre 8 % main ; plagio.dev (06/11/2026) 68 % contre 4 % ; dev.to landingpagegods (21/11/2026) 61 sur 72 avec un jeu d'icônes de stock, presque toujours Lucide, contre 1 sur 20.
- surtitre_capitales : design-bench, rapport de cotes IA/ordinaire 25,2 pour « Tracked ALL-CAPS labels » (66 % contre 6,8 %) et 14,2 pour « Eyebrow pill above H1 » (27,7 % contre 2,3 %). Clunky AI (11/12/2026, 303 sites) mesure autre chose : le surtitre sur 42 % des pages de générateurs contre 26 % WordPress/Shopify et 42 % des autres, sans le critère d'espacement ni de position au-dessus du titre, et conclut qu'aucune habitude n'est fiable seule. Les deux tiennent : marqueur = modale à nommer, jamais une preuve d'IA (D35).
- halo_colore : design-bench, « Colored glows » 23 % contre 3 %, rapport de cotes 8,6.
- police_defaut à confirmer : plagio.dev 51 % IA contre 30 % main, écart faible.
