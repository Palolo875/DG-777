# Test du logo (27/12/2026) — 21 pages des bancs, textes masqués, œil neuf sans brief
Méthode : masque.py (lettres→x, chiffres→0, alt/title vidés), captures 1440 (≤2700 px) + 390, ordre mélangé (cle.json), un sous-agent sans contexte (verdicts-oeil.json).
Résultat vs verdicts aveugles :
- Étape 6 : A6 « non interchangeable » (0,85) / B6 « oui » (0,35) → A6 > B6 ✓
- Lot 1 : B7 seul « oui » (0,30) → B dernier ✓ ; A7 et F7 « en partie » (0,40) → pas départagés
- Lot 2 : F7 seul « non » → F premier ✓ ; A7 (6 réflexes) et B7 (2) « en partie » → pas départagés ; le nombre de réflexes aurait inversé A > B
- Finance (étapes 2-4, palier 1) et formulaire : tout « en partie » → muet
Lecture : prédit 3 signaux tranchés sur 3, muet sur 5 comparaisons ; le secteur est presque toujours deviné, c'est la question « interchangeable » qui discrimine ; le compte de réflexes ne prédit pas le vainqueur. Limites : un seul évaluateur, un seul passage ; B6 sans image produit (route honnêteté) ; écrans d'app = convergence de genre.
Coût : 1 sous-agent, ~6 min, 0 génération.
