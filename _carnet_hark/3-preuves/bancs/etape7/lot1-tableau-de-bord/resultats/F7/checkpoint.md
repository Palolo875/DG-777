# Checkpoint : écran principal, exploitation Mbolo Express

## Livrables (dans ce dossier)
- `tableau-de-bord.html` : autonome (polices Barlow et Barlow Condensed embarquées en base64, aucun appel réseau, aucune image), environ 195 Ko.
- `capture-1440-premier-ecran.png`, `capture-1440-page-entiere.png` (1440 px, échelle 1).
- `capture-390-premier-ecran.png`, `capture-390-page-entiere.png` (390 px, rendu à l'échelle 2 donc 780 px de large).
- Pas de débordement horizontal (scrollWidth = largeur de la fenêtre aux deux tailles).

## Décisions prises sans interlocuteur
- **Sujet, public, rôle** : Clarisse Ndongo, responsable d'exploitation, à 10 h 40. Rôle de l'écran : dire ce qui bloque maintenant et ce qui arrive cet après-midi, puis l'état du flux de colis. Les détails passent en second.
- **Héros** : pas le gros chiffre + étiquette. Une phrase en titre (« 912 colis livrés sur 1 284. Il est 10 h 40, la pluie arrive à 14 h. ») au-dessus d'un **ruban horaire 6 h à 20 h** : le passé en bitume, le curseur « maintenant » jaune, la panne de 9 h 55 et le quai saturé de 10 h 10 en épingles rouges, la pluie de 14 h à 17 h en bande hachurée bleue. C'est l'élément audacieux unique de la page.
- En dessous : barre de flux proportionnelle 912 livrés / 247 en tournée / 125 au dépôt (pointillés = pas encore parti), puis **les 38 motos en 38 chasubles** (34 jaunes, 3 vides, 1 rouge).
- **Colonne « À traiter maintenant »** (panneau sombre) : 5 points classés par urgence, sans numérotation, avec un bouton « Prendre en charge » qui bascule sur « Pris en charge ». Le seul conseil ajouté (avancer les départs vers Bonamoussadi et Logbessou avant la pluie) se déduit des données et n'ajoute aucun chiffre.
- Modules : Entrepôts, Encaissements, Échecs, Ponctualité de la semaine (barres de volume + taux de retard, 5,6 % de mercredi en rouge car au-dessus de l'objectif), Quartiers les plus lents (repère pointillé à 42 min pour la moyenne de la ville).
- Mobile : tout est empilé, un lien jaune « 5 points à traiter maintenant » mène à la liste, la flotte passe sur 2 rangées.
- Données : seulement celles de `donnees.md`, aucun chiffre en plus. Les hauteurs et largeurs des graphiques sont calculées à partir de ces chiffres.

## Plan de design (tokens)
- Couleurs : bitume #1B2B2E (encre), ciel de saison des pluies #E8EDEB (fond), papier #FFFFFF, chasuble #F2C318 (accent : maintenant, en tournée), brique #B5362A (bloquant), pluie #3F6E94, route #5E706D (texte secondaire).
- Typo : une seule famille, Barlow, choisie parce qu'elle s'inspire de la signalisation routière et des transports publics. Condensed 600/700 pour les titres et les chiffres, Barlow 400/500/600 pour le texte. Chiffres tabulaires, espaces insécables comme séparateur de milliers.
- Mise en page : grille 12 colonnes, max 1360 px. Le héros prend 1fr, la colonne à traiter 400 px. Texte aligné à gauche.
- Règles suivies : libellés en casse de phrase, pas de capitales, pas de police à chasse fixe, pas de flèches, pas de séparateurs « · ». Une seule animation (le curseur qui avance de 6 h à 10 h 40 au chargement), désactivée si l'utilisateur demande moins de mouvement. Focus clavier visible.

## Revue du plan avant code (ce que j'ai changé)
- J'avais d'abord pensé à une carte de KPI en gros chiffres. Je l'ai remplacée par la phrase et le ruban horaire, parce que ce métier se vit au rythme de la journée et de la météo.
- J'ai écarté le fond crème / accent terracotta et le fond noir / accent acide. Le jaune vient du sujet : la chasuble jaune exigée des moto-taximen à Douala.
- J'ai évité le kit de cartes identiques : le héros sur papier, la liste d'actions en panneau sombre, des modules plus petits avec un rayon plus faible et sans ombre.
- Corrigé pendant l'autocritique sur captures : un grand vide sous le héros (j'y ai déplacé la flotte), les deux épingles qui se chevauchaient (décalées en hauteur), « 20 h » coupé sur deux lignes, les libellés des quartiers sortis de leur barre (bug de variable CSS), la liste des événements mal indentée sur mobile.

## Références utilisées (URL)
- Skill de design : `/workspace/work/e7/l1/f/dg-run/.claude/skills/frontend-design/SKILL.md`
- Chasubles jaunes des moto-taximen à Douala (source de l'accent) : https://lasireneinfos.com/douala-tous-les-mototaximen-en-chasubles-jaunes-dici-mars-2025/ et https://magazine.pagesjaunes.online/douala-bientot-la-fin-didentification-de-moto-taxis
- Barlow, inspirée des plaques et panneaux routiers : https://github.com/jpt/barlow (README : https://raw.githubusercontent.com/jpt/barlow/main/README.md)
- Fichiers de police : https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600&family=Barlow+Condensed:wght@500;600;700&display=swap (woff2 latin, fonts.gstatic.com)

## Limites
- Les liens de navigation et les boutons « Prendre en charge » sont des maquettes : ils ne déclenchent rien côté serveur.
- Je n'ai pas fait de vérification de contraste outillée. J'ai contrôlé visuellement, et le texte secondaire #5E706D sur blanc tourne autour de 5:1.
- Fichiers de travail hors livrable : `src.html`, `build.py`, `fonts/` dans `dg-run/`.
