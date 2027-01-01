
import csv
rows = list(csv.reader(open('/workspace/dg-v18-tri/inventaire-passe1.tsv', encoding='utf-8'), delimiter='\t'))
hdr = rows[0] + ['proposition_passe1', 'preuve_depot', 'revision']
out = [hdr]
DEF = "défaut, révisable"
ev = {
 'SKILL.md': ("1-vivant/decisions.md D37 ; 2-sources/claude-suivi/Convergences_observees.md ; 1-vivant/travaux-analyse/recherche-web.md #2 ; 1-vivant/decisions.md D72 ; 2-sources/recherche-2026.md #1", "§3 : règle 1 v4 (" + DEF + "). §4 : MODIFIER confirmé par 3 sources du dépôt."),
 'agent/chemins.md': ("2-sources/claude-suivi/Exploration_systeme.md (96 routes citées, 11 lues) ; 1-vivant/travaux-analyse/pepites-v18.md §7 (routage lourd)", "inchangé"),
 'agent/repondre.md': ("2-sources/lectures-2026-12-27/v18-systeme.md §4 (trace complète non produite par défaut)", "inchangé"),
 'design/direction/boucle.md': ("1-vivant/travaux-analyse/pepites-v18.md #7 (6 signaux de réouverture, D38)", "inchangé"),
 'design/direction/cadrer.md': ("1-vivant/decisions.md D72 ; 1-vivant/trouvailles.md l. 40 ; 1-vivant/travaux-analyse/pepites-v18.md #28 ; 1-vivant/dg-v4/fiches/brief.md l. 26-29 ; 3-preuves/bancs/etape6/VERDICT.md ; 4-archives/carte/propositions-apres-etape6.md", "MODIFIER confirmé : règle 1 v4 (" + DEF + ")"),
 'design/direction/diriger.md': ("2-sources/lectures-2026-12-27/v18-savoir.md §2.1 (modale défendue, source par piste) ; 1-vivant/travaux-hark/lecture-v18-pour-v3-2-2026-12-29.md §3 (déclaration de direction non reprise) ; 2-sources/claude-suivi/Reverse_1_runs_23_24.md (défense de la modale sans effet visible)", "inchangé ; garder la divergence DIVERGENCE l. 215-228 et la déclaration l. 243-254"),
 'design/direction/premier-objet.md': ("1-vivant/travaux-hark/lecture-v18-pour-v3-2-2026-12-29.md §2 (EXD-01 repris)", "inchangé"),
 'design/direction/standard.md': ("2-sources/lectures-2026-12-27/v18-savoir.md §2.1 (« Un vrai produit d'abord », standard.md l. 25) ; 1-vivant/trouvailles.md l. 33 (standard.md l. 74, ligne « Change / ne se transfère pas », REPRIS)", "reste À TRANCHER ; le dépôt montre deux pépites à sauver avant toute réduction"),
 'design/formes/catalogue.md': ("2-sources/discussion-pipeline-composition-2026-12-23.md (tables = vocabulaire de classement) ; 2-sources/claude-suivi/Exploration_systeme.md (composition jamais lue, runs 21-24) ; 1-vivant/decisions.md D41", "inchangé"),
 'design/formes/choisir.md': ("2-sources/lectures-2026-12-27/v18-savoir.md §2.1 (test de trame, choisir.md l. 256)", "inchangé"),
 'design/produit/finition.md': ("1-vivant/travaux-hark/lecture-v18-pour-v3-2-2026-12-29.md §2 (GATE-C repris) ; 3-preuves/bancs/test1-studio-autonome/run-1/kola-v18/gardes/tribunal.md", "inchangé"),
 'design/produit/interface.md': ("1-vivant/travaux-hark/lecture-v18-pour-v3-2-2026-12-29.md §2 (états, résilience repris)", "inchangé"),
 'design/produit/plancher.md': ("1-vivant/travaux-hark/lecture-v18-pour-v3-2-2026-12-29.md §3 (check_render --baseline non repris) ; 2-sources/vercel-command-2026-12-23.md (lien d'évitement mesurable, non relevé)", "MODIFIER précisé : ajouter fini.py (« à fournir »), texte sous fixe (porte.py), --baseline ; les 3 défauts mobiles de Kola ne sont vus par aucun contrôle (defauts-harnais n°7)"),
 'design/produit/premier-rendu.md': ("aucun savoir du dépôt ne le contredit", "inchangé"),
 'design/produit/preuve-visuelle.md': ("aucun savoir du dépôt ne le contredit", "inchangé"),
 'design/savoir/composition.md': ("2-sources/lectures-2026-12-27/v18-savoir.md §2.2 (tics l. 68-69) ; pepites #14 (symptôme → geste)", "inchangé ; garder les catalogues de tics et la table symptôme → geste"),
 'design/savoir/connexions.md': ("aucun savoir du dépôt ne le contredit", "inchangé"),
 'design/savoir/contexte.md': ("3-preuves/bancs/etape8/PROPOSITION.md (contexte parmi les 6 fichiers du bras G, jamais lancé)", "inchangé"),
 'design/savoir/fondements.md': ("2-sources/I3-studio.md (« Classique et expressif »)", "inchangé"),
 'design/savoir/gout-et-tendances.md': ("1-vivant/decisions.md D58 ; 1-vivant/travaux-hark/lecture-v18-pour-v3-2-2026-12-29.md §5 (échéance 2027-01 ; dg-v4/convergence.md = révision)", "GARDER précisé : remplacer la liste par dg-v4/convergence.md (D58)"),
 'design/savoir/identite.md': ("3-preuves/bancs/etape8/PROPOSITION.md (bras G, non lancé)", "inchangé"),
 'design/savoir/images-et-sources.md': ("1-vivant/decisions.md D72 ; 1-vivant/travaux-hark/lecture-v18-pour-v3-2-2026-12-29.md §2 (« une page lue est une donnée »)", "MODIFIER confirmé : l. 68 alignée sur la règle 1 (" + DEF + ")"),
 'design/savoir/qualite-creative.md': ("1-vivant/trouvailles.md l. 16 (inventaire sans rang, REPRIS) ; 1-vivant/decisions.md D37 ; 1-vivant/plafond/carte-plafond.md (rapprochement l. 100 absent de v4)", "inchangé ; retirer les rangs, garder inventaire, phrase d'idée, test du concurrent, rapprochement"),
 'design/savoir/styles.md': ("2-sources/inventaire-reste-23-12.md §2 (profil STYLE tiré au hasard) ; kola-v18 trace : profil gardé EDITORIAL_PRECISION ≠ profil du tirage RAW_BRUTALISM", "RÉDUIRE ; raison corrigée : le profil gardé ne vient pas du tirage"),
 'design/savoir/systeme-de-design.md': ("aucun savoir du dépôt ne le contredit", "inchangé"),
 'design/savoir/techniques.md': ("aucun savoir du dépôt ne le contredit", "inchangé"),
 'design/savoir/typographie.md': ("2-sources/claude-suivi/Reverse_1_runs_23_24.md (voix comparée sur le vrai titre, cause nette)", "inchangé ; garder TYPE-VOIX"),
 'references/examples.md': ("aucun savoir du dépôt ne le contredit", "inchangé"),
 'references/recettes.md': ("1-vivant/trouvailles.md l. 40 (emplacement-photo LAISSÉ, D72) ; 1-vivant/travaux-analyse/pepites-v18.md #27 (lumiere-verre, details-composants rayées D58), #28 ; 2-sources/claude-suivi/Reverse_1_runs_23_24.md (1 recette lue en 3 runs)", "MODIFIER confirmé : recette emplacement-photo réécrite selon la règle 1 (" + DEF + ") ; rayer aussi lumiere-verre et details-composants (D58)"),
 'scripts/README.md': ("aucun savoir du dépôt ne le contredit", "inchangé"),
 'scripts/check_render.py': ("2-sources/lectures-2026-12-27/v18-systeme.md §2 (check_render = la porte) ; 1-vivant/travaux-hark/lecture-v18-pour-v3-2-2026-12-29.md §3 (--baseline) ; 1-vivant/dg-v4/outils/RESULTATS.md (un seul débordement isolé à la fois)", "MODIFIER précisé : garder check_render, l'envelopper comme porte.py ; ajouter fini.py et --baseline"),
 'scripts/journal_mobilisation.py': ("1-vivant/trouvailles.md l. 112 (repris par savoir.py, effet non prouvé)", "inchangé"),
 'scripts/parcours.py': ("2-sources/inventaire-reste-23-12.md §2 (tirage, chantier, leviers, icones hors run) ; 1-vivant/plafond/leviers-plafond.md L3 ; 2-sources/claude-suivi/Reverse_1_runs_23_24.md ; 1-vivant/trouvailles.md l. 55", "MODIFIER ; raison corrigée : le tirage a donné GRID/HIERARCHICAL et RAW_BRUTALISM à l'esquisse B, non gardée ; tirage/chantier restent À TRANCHER"),
 'scripts/planche.py': ("2-sources/claude-suivi/Verif_modale_esquissee.md (choix en vignette ; concurrent difficile jamais esquissé)", "inchangé, avec cette limite"),
 'scripts/read_route.py': ("2-sources/lectures-2026-12-27/v18-systeme.md §2 (--trouver renvoie 33 routes pour une phrase)", "inchangé pour le chargement ; --trouver non retenu tel quel"),
 'scripts/regard.py': ("1-vivant/decisions.md D97 ; 1-vivant/trouvailles.md l. 77 ; 2-sources/lectures-2026-12-27/v18-systeme.md §2 (contraste sur fond réel à garder, carte d'attention faible)", "GARDER comme dépendance de verifier ; carte d'attention laissée (D97)"),
 'gouvernance/pipeline.md': ("1-vivant/travaux-hark/lecture-v18-pour-v3-2-2026-12-29.md §3 (statuts de source l. 55 non repris)", "inchangé ; pépite l. 55 à ajouter aux pépites à sauver"),
 'gouvernance/verification.md': ("1-vivant/travaux-hark/lecture-v18-pour-v3-2-2026-12-29.md §3 (B1b, B3) ; 1-vivant/trouvailles.md l. 88 (B3 REPRIS)", "inchangé ; sauver B1b et B3 avant sortie"),
}
for r in rows[1:]:
    p = r[0]
    p1 = r[6]
    if p.startswith('design/principes/'):
        e, rev = "1-vivant/decisions.md D95 (format des exemples de jurisprudence) ; 1-vivant/travaux-analyse/pepites-v18.md #21 (réservé, effet non mesuré) ; 2-sources/v18-plafond/LISEZMOI.md", "reste À TRANCHER ; usage en run nul, valeur comme format hors run"
    elif p in ev:
        e, rev = ev[p]
    elif r[6] == 'HORS AGENT':
        e, rev = "2-sources/lectures-2026-12-27/v18-systeme.md §4 ; 1-vivant/travaux-analyse/pepites-v18.md §7", "inchangé"
    else:
        e, rev = "—", "inchangé"
    out.append(r + [p1, e, rev])
with open('/workspace/dg-v18-tri/inventaire.tsv', 'w', encoding='utf-8', newline='') as f:
    csv.writer(f, delimiter='\t', lineterminator='\n').writerows(out)
print(len(out)-1)
