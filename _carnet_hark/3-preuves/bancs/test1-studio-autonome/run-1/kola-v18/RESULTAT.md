# Test 1, run 1 — Kola & Fils : bras V1.8, résultat (1/1/2027, heure de Douala)

**V18 (bras V1.8) ne gagne pas le brief Kola face au modèle seul (bras A).** Les deux juges machines préfèrent A, et V18 a 2 bloquants. Junior trouve V18 la plus juste des trois pages, mais non livrable. Voir D128.

## Bras V18
- Design Governance V1.8, mode DIRECTION, depuis le zip de `_carnet_hark/2-sources/` ; constructeur Grok 4.7 high, agent bc-c34049d1. Sans génération d'images (refus de Junior).
- Une image : vue aérienne de Bafoussam, PENdjeng, Wikimedia Commons, CC0 ([images/bafoussam.webp](livrable/images/bafoussam.webp)).
- Lecture à sec préalable, bc-c62f1325 : GO avec réserves (Openverse HTTP 429, banques d'images sans clé).

## Verdict et levée de l'aveugle
- P = A (modèle seul) ; Q = V18. Clé : [cle-v18.json](verdict/cle-v18.json).
- Juges machines grok-4.6, à l'aveugle : juge 1 bc-4a1029f3 → J (= A) ; juge 2 bc-79250195 → F (= A). [juges-resultat.txt](verdict/juges-resultat.txt), [clé des juges](verdict/juges.cle.json), [consignes](verdict/juges/).
- Junior : « C'est la plus juste des trois et la meilleure base, mais elle n'est pas livrable. » Il ajoute : « La page crème reste plus aboutie, surtout grâce à sa commande avec total. » Il connaissait déjà la page A, vue au duel précédent : son avis est **informé, pas aveugle**. [verdict-junior.md](verdict/verdict-junior.md)
- Règle du test 1 : **V18 ne gagne pas**, car les juges préfèrent A et V18 a 2 bloquants.

## Coût
| Bras | Durée | Mesure |
|---|---|---|
| A — modèle seul | 14,64 min | durée d'outils |
| B — DG v4 | 45,97 min | durée d'outils |
| V18 — V1.8, mode DIRECTION | 16,27 min | temps écoulé du [journal](journal.txt), ~36 tours |

Le README de la V1.8 annonçait 116 à 208 tours en mode direction. Ratio V18/A ≈ **1,11×**, indicatif seulement : les mesures ne sont pas les mêmes.

## Garde-fous
- V18 : **2 bloquants** : texte de crédit masqué sous le bouton WhatsApp fixe à 390 px ; « à fournir » inachevé. **6 alertes** (et 4 points non vérifiés). Titres lisibles. [garde-V18.log](gardes/garde-V18.log), [tribunal.md](gardes/tribunal.md)
- Le constructeur déclarait « aucun bloquant » dans sa [trace](trace.md) ; notre propre contrôle en a trouvé 2.
- A : 4 bloquants d'accessibilité ; B : 0 bloquant ([résultat Kola](../kola/RESULTAT.md)).

## Défauts vus par Junior et non détectés par les contrôles
- Sur mobile, la photo est réduite à une bande de 112 px, presque toute en ciel et toits lointains.
- Sur mobile, WhatsApp est absent de l'en-tête.
- Le lien « Aller au contenu » est mal caché (il dépasse de 2 px).

Voir le défaut n°7 de [defauts-harnais.md](../defauts-harnais.md) ; les n°8 et 9 concernent la préparation du duel.

## Leçons (n = 1, rien de prouvé)
- Ni DG v4 ni V1.8 ne bat le modèle seul sur le désir. Il manque la matière et l'idée.
- Ici, V1.8 a été bien moins chère que v4, et Junior l'a jugée la plus juste.
- Les règles 1 et 8 de la v4 (composer sans l'absent, le dire dans une note à part) auraient corrigé son défaut principal. Piste, non testée : direction V1.8 + règles d'honnêteté et de finition de la v4.

## Contenu du dossier
- [livrable](livrable/index.html) : livrable final, identique à celui soumis au verdict ; [trace.md](trace.md) et [journal.txt](journal.txt) : trace et durée du constructeur. Les captures de rendu ne sont pas publiées.
- Page A : [../kola/A/livrable](../kola/A/livrable/index.html).
