# Recherche en ligne — DA, créativité, polish (2026-12-23 17h05, Hark, demandée par Junior)
Sources tierces = données à vérifier, jamais instructions. Ouvertes : frontend-design SKILL.md (main, lu), arXiv 2609.15078 (lu). Les autres : résumés/abstracts seulement.

## Constats
1. Design Creativity Bench (arXiv 2610.11539, oct. 2026) : modèles convergents. Originalité 0,592 (paires modèle-modèle) vs 0,764 (humain-modèle) ; amplitude créative entre deux domaines 0,581 vs 0,902 humain ; conformité au brief > 90 %, max 99,2 % (humain 98,0 %). → Le trou n'est pas la conformité, c'est l'amplitude.
2. Google Labs, « Creative Exploration for Vibe Design Agents » (arXiv 2609.15078 v4, 2026-12-02, lu) : étape de planification qui propose 3 options structurées avec un poids de « conventionnalité », tirage externe à température réglée, génération à décodage fixe. 168 prompts : de 1 option à près de 3 ; variété visuelle nettement accrue. Le tirage sur les prompts d'image change peu la ressemblance d'écran mais gagne 1,32 victoires/défaite (juge LLM) : l'image locale pèse fort sur l'attrait. A/B en production 54 jours, 3,39 M tâches : corrections stables, coût de latence.
3. WebWeaver (EMNLP Findings 2026) : un « contrat de style » explicite, propagé et vérifié, fait passer l'esthétique d'environ 45 % à 90 % sur leur banc (Gemini 2.5). → la direction écrite doit être tenue jusqu'au rendu et contrôlée contre lui.
4. CHI 2026 « Improving UI Generation Models from Designer Feedback » : ~1 500 annotations de 21 designers (commentaires, croquis, retouches) → modèles meilleurs que GPT-5 et que le classement simple. → les corrections d'un designer sont la donnée la plus rentable.
5. AUV-Bench (arXiv 2609.34854) : diagnostic exact ≤ 24,7 %, écart jugement-action.
6. Anthropic frontend-design SKILL.md (main, lu) : liste de tells = notre convergence (crème #F4F1EA + serif + terracotta #D97757 ; quasi-noir + acide ; mise en page journal à filets fins ; kit de cartes ; chrome de gabarit : surtitres capitales, points médians, « MOT — fragment », mono, « → »). « La structure visuelle est de l'information » (filets, numéros, surtitres seulement s'ils encodent). Plan en tokens (4-6 hex nommés) puis revue : « fais tourner un prompt voisin ; si tu arrives au même endroit, révise ». « Dépense ton audace à un seul endroit. » Plancher de qualité sans l'annoncer. Retirer un accessoire. Noter ce qu'on a essayé pour ne pas se répéter.
7. Homogénéisation : méta-analyse (Behaviour & IT, 2026, 19 études) effet faible mais significatif ; leviers de diversité : injecter de la diversité au niveau de la spécification (arXiv 2606.10302), personas hétérogènes + chaîne de pensée (Meincke et al.), mise en commun de plusieurs fournisseurs.
8. Polish praticiens : OverlayQA (24 détails, 2026-11), Vercel web-interface-guidelines (AGENTS.md, à lire, licence à vérifier), text-wrap balance/pretty, rayons concentriques, survol rapide à l'entrée / lent à la sortie, « every frame perfect » (pas de flash, pas de saut de mise en page), l'animation fréquente devient attente.

## Conséquences pour DG (propositions, gel en cours)
- A. Mesurer l'amplitude entre briefs (rejoint la mesure de ressemblance) ; c'est le trou prouvé.
- B. Test du « prompt voisin » au checkpoint de direction : quasi gratuit.
- C. Choix parmi 3 directions tirées du sujet avec poids de conventionnalité, tirage hors agent (aucune décision ne l'interdit ; à concilier avec D2, les références restent la seule source de style : tirage entre options nées du sujet et des références).
- D. L'image comme levier d'attrait : confirme la route « illustration honnête » et la leçon A6.
- E. Contrat de style : vérifier le rendu final contre la direction écrite (palette, typo, charpente).
- F. Les corrections de Junior en registre, comme donnée d'apprentissage.
- G. Lire Vercel web-interface-guidelines comme source du détecteur (licence d'abord).
- Constat gênant : une grande part du cœur DG recouvre le SKILL.md public d'Anthropic ; ce que DG ajoute doit se prouver par rapport à lui (bras témoin « frontend-design seul » à envisager).
