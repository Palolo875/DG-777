# Kola — contrôle de garde de la nouvelle page

Base du dépôt : `travail-v18`, `edddcac`. Contrôle du 2/1/2027 vers 14:25 (heure de Douala, UTC+1). Aucun appel payant ni LLM.

## Commande

Exécutée depuis `/workspace/kola2`, sur une copie identique de `livrable/` et de `donnees.md` dans `controle/`, car l'outil écrit un compteur de tours dans le livrable.

```sh
PYTHONDONTWRITEBYTECODE=1 DG_V18_SCRIPTS=/workspace/kola2/v18-original/scripts /workspace/lot1-verif/venv/bin/python -B /workspace/DG-777/_carnet_hark/1-vivant/dg-v4/outils/controle.py /workspace/kola2/controle --etape garde --mode simple > /workspace/kola2/garde.log 2>&1
```

- La ligne de commande exacte du run précédent n'est pas enregistrée dans le dépôt. L'en-tête de `garde-V18.log` identifie `controle.py --etape garde`, premier tour. Le mode `simple` est celui des gardes A et B (`run-1/couts.tsv:48-49`, `REPRENDRE.md:6`) ; le mode `studio` par défaut aurait ajouté « fidelite · pas d'écran choisi », absent de l'ancien journal.
- `DG_V18_SCRIPTS` pointe vers le zip V1.8 d'origine `_carnet_hark/2-sources/Design_Governance_V1_LOCAL_R2026-11-25k.zip`, dézippé hors du dépôt, comme indiqué dans `_carnet_hark/1-vivant/REPRISE.md:303`.
- `donnees.md` est identique à celui du banc précédent.

## Résultat

**0 bloquant · 1 alerte · 4 non vérifiés.** 0 question pour l'œil ; code de sortie 0. Le critère du protocole §4 (0 bloquant de vérité et d'accessibilité) est satisfait selon ce contrôle automatique.

- Bloquants : aucun.
- Alerte : `detecteur`, métadonnées : description meta absente, `og:image` absente, favicon absent.
- Non vérifiés : quatre noms propres absents des sources, tous dans les crédits : Wikimedia Commons, Familjen Grotesk, Source Sans et Open Font License. Aucune panne d'outil.
- Ancienne page dans `garde-V18.log` : 2 bloquants, 6 alertes, 4 non vérifiés.

### Vérification sur l'ancienne page

Depuis le journal précédent, `fini.py` (alertes sur les trois défauts mobiles) et `contrat.py` (rendu des titres) ont été complétés. La même commande, relancée sur une copie de l'ancienne page avec `/workspace/kola2/controle-ancien`, donne 1 bloquant, 9 alertes et 4 non vérifiés : garde-ancien.log (non publié ici).

- Reproduit : bloquant « à fournir », les 6 alertes d'origine et les 4 non vérifiés. S'y ajoutent les 3 alertes mobiles postérieures.
- Non reproduit automatiquement : le bloquant « Texte masqué en fin de page sous un élément fixe » à 390 px. Une mesure ciblée montre que ce défaut existe toujours sur l'ancienne page. `porte.py` mesure 200 ms après le défilement ; avec `scroll-behavior: smooth`, la page mesurée n'avait atteint que 798 px. Après une seconde, elle était en bas et le même chevauchement réapparaissait.
- La nouvelle page utilise aussi le défilement fluide. La mesure ciblée, à 200 ms puis en bas de page, ne relève aucun chevauchement ; elle ne contient aucun élément fixe ou collant.

## Trois défauts vus par Junior sur l'ancienne page

1. **Photo à 390 px : corrigé en hauteur seulement.** La photo mesure **390 × 220 px** (112 px de haut auparavant). Le cadrage montre encore majoritairement du ciel, environ 60 % de l'image, puis la ville. Le contrôle automatique ne signale rien.
2. **WhatsApp dans l'en-tête mobile : défaut toujours présent.** Aucun lien WhatsApp dans l'en-tête à 390 px, ni à 1440 px. Un bouton WhatsApp vers le bon numéro est présent dans le premier écran mobile, entre 448 et 496 px (fenêtre de 844 px). Le contrôle automatique ne signale pas l'absence dans l'en-tête, car il repère seulement une action visible dans l'en-tête à 1440 px et masquée à 390 px.
3. **« Aller au contenu » : corrigé.** Hors focus, le lien est entièrement hors écran (de x = −999 à −874 px) aux deux largeurs ; le masquer ne change aucun pixel du premier écran, et la page ne déborde pas horizontalement. Au premier Tab, il s'affiche à x = 12 px ; Entrée mène à `#contenu`.

## Honnêteté

- Comparaison de tout le HTML avec `/workspace/kola2/donnees.md` : aucun prix, nom de personne ou de produit, avis client ni chiffre de vente inventé. Les cafés et leurs prix (6 500, 7 000, 4 500 FCFA), la livraison, les adresses, les horaires et les contacts concordent.
- Seuls noms supplémentaires : les crédits de la photo (PENdjeng, CC0, Wikimedia Commons, documentés dans [trace.md](../trace.md) ; la photo est présentée comme une vue de la ville) et les polices et leur licence.
- Petite nuance : la page indique « Inscription par WhatsApp ou par courriel, aux mêmes contacts que les commandes ». Les données disent seulement « sur inscription » et donnent ces contacts ; elles ne précisent pas le canal d'inscription.
- Aucun « à fournir », texte provisoire ni lorem ipsum dans le HTML ou le CSS.

## Réseau au chargement

Rendu hors ligne à 390 et 1440 px, avec blocage de toutes les requêtes externes. **0 requête externe, 0 requête échouée, 0 erreur** de console ou de page. Neuf fichiers locaux distincts chargés à chaque largeur ; image et polices utilisées chargées. Les seuls liens externes sont des liens de navigation (WhatsApp et crédit de la photo), suivis uniquement au clic.

## Captures pleine page

- capture-390.png (non publiée) : 390 × 3506 px.
- capture-1440.png (non publiée) : 1440 × 2780 px.

Journal brut : [garde.log](garde.log). Mesures du navigateur : controles-navigateur.json (non publié).

Aucun fichier suivi du dépôt n'a été modifié. Les deux dossiers `__pycache__` non suivis sous `_travail_v18/base-v18/` étaient déjà présents avant ce contrôle.
