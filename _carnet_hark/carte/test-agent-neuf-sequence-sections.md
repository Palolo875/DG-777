# Test de l'agent neuf — sequence-sections.md (2026-12-21, D42 garde-fou 7, D45)
Situations : 1 école de musique (sequence) ; 2 agence de voyages 3 colonnes → 390 (cartes-mobile) ; 3 rendez-vous coiffeurs sans avis (sections-montrer) ; 4 salle de sport, 3 formules sans prix (sections-choisir) ; 5 boulangerie réelle à Douala sans adresse, commande de gâteaux (sections-agir).
## Test v0 (14h54) : sections-montrer AUTONOME ; 4 À REPRENDRE (léger)
Corrigé en v1 : « produit » défini ; test de trame défini en clair ; image réduite = parcours.py verifier ; une section garde sa composition (colonnes vs bandes) ; preuve sur photo ; commerce à la pièce vs abonnement ; frais inconnus ; itinéraire sans adresse, délai et prix « à confirmer », mentions « à fournir ».
## Test v1 (14h55, section extraite seule) : 5 À REPRENDRE (léger)
Corrigé en v2 (sans retest, D45) : fil et transition facultatifs ; critère de l'image réduite ; bandes d'une collection permises ; action atteignable (fixe ou répétée) ; ordre mobile selon ce que la personne cherche ; vraie vue sans capture = construite en code et marquée ; prix inconnu = exemple marqué, frais annexes « à fournir », chiffre de réponse « à confirmer » ; horaires inconnus ; lieu + service.
Constat : le test v1 lit la section vraiment seule (extraction) et trouve plus de cas limites ; aucune devinette ne bloque le geste.
