# À faire au lot 2 — outils du contrôle final (§8)

Le lot 1 écrit l’instruction dans §8, sans copier de code dans `scripts/`. Rien n’a été exécuté : Playwright n’est pas installé sur la machine.

## À copier

Sources : `/workspace/dg777/_carnet_hark/1-vivant/dg-v4/outils/` (dépôt `carnet-hark`, f7e2d43).

| Fichier | Taille | Rôle dans §8 | Dépend de |
|---|---|---|---|
| `porte.py` | 49 880 o | après `verifier` : trie les bloquants (tout RETURN de `check_render`, débordements, focus masqué) et les alertes de style ; code 0 sans bloquant, 1 avec bloquant, 2 si `check_render` n’a pas tourné | `check_render.py` de V1.8 (cherché à côté de lui, sinon `--v18 CHEMIN` ou `DG_V18_SCRIPTS`, sinon `/tmp/v18/scripts`), `mesure.py`, `horloge.py`, Playwright, numpy, PIL |
| `fini.py` | 10 770 o | inachevé : bloquant « à fournir », image cassée ; alertes, dont les 3 alertes mobiles (D128) : image principale en bande à 390 px, action d’en-tête visible à 1440 et masquée à 390, lien d’évitement qui dépasse hors focus | `horloge.py`, Playwright |
| `contrat.py` | 10 577 o | contrat de style ; épreuve de rendu des titres (1× contre 4× réduit, D127) ; alerte seulement | `horloge.py`, Playwright, numpy, PIL |
| `mesure.py` | 2 722 o | instrument partagé, importé par `porte.py` | — |
| `horloge.py` | 1 290 o | heure figée des rendus (D93), importé par les trois | Playwright |

Tests présents à côté : `test_fini.py`, `test_controle.py`, `test_etats_contrat_fidelite.py`.

## À adapter

- `porte.py` : placé dans `scripts/`, il trouve `check_render.py` à côté de lui ; vérifier que le repli `/tmp/v18/scripts` ne sert jamais.
- `--seuils` vient de `medianes.py` (médianes des références), absent de V1.8 : sans lui, `porte.py` prend 5 tailles et 4 couleurs par défaut. Décider si `medianes.py` suit.
- `check_render.py --baseline` existe déjà dans V1.8 (`--json` d’abord, puis `--baseline avant.json`) : rien à copier pour le retour à la dernière version saine ; il compare, il ne restaure pas le fichier.
- `references/recettes.md`, recette `emplacement-photo`, cite `fini.py` : ce renvoi ne vaut qu’une fois `fini.py` copié.
- Installer Playwright (et numpy, PIL) avant tout essai des trois outils.
- `scripts/validate_structure.py` : la garde CORE-01 a été alignée au lot 1 sur « tirées d’un fait propre au sujet » (D37). La relire si §4 change avec les conflits 3 et 4.
