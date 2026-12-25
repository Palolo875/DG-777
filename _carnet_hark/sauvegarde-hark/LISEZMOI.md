# Sauvegarde Hark (21/12/2026 20h35 WAT)
Copie de ce qui vivait seulement dans l'espace de travail de Hark, pour ne rien perdre si cet espace disparaît. Rien ici n'est une règle : les règles sont dans `coeur/`, `carte/decisions.md` et `REPRISE.md`.
- `tests-bruts/` : rapports complets des tests d'agent neuf (typo, donnees-micro, etats-formulaire, techniques) ; leur résumé et les corrections sont dans `carte/test-agent-neuf-*.md`.
- `tri-v18/` : contexte du tri V1.8 et tri savoir/produit d'un sous-agent ; la synthèse validée est `carte/tri-v18.md`.
- `jugement-aveugle/` : planches du verdict aveugle du 20/12 (X = Run 26, Y = sans DG, Z = DG amélioré ; clé dans cle.txt).
- `memoire-projet-hark.md` : notes de travail de Hark sur le projet (chronologie des commits et décisions).
Pour reprendre : lire `REPRISE.md` (bloc « État actuel » en tête).

## Mise à jour du 22/12/2026 23h15 WAT
- `bancs-locaux-2026-12-22/` : harnais, traces et scripts des bancs étapes 3 et 4 (voir son LISEZMOI).
- `brief-projet-hark-2026-12-22.md` et `journal-hark-dg.md` : brief et journal de travail de Hark, copiés tels quels.
- Tag `sauvegarde-2026-12-22-soir` sur ce commit.

## Mise à jour du 24/12/2026 03h00 WAT
- `brief-projet-hark.md` (remplace brief-projet-hark-2026-12-22.md) et `journal-hark-dg.md` : brief et journal de Hark, à jour.
- `banc_fixtures_porte.sh` : passe porte.py sur toutes les fixtures (non-régression avant/après une modification de la porte).
- Les dossiers de run du banc 7 (/workspace/work/e7) ne sont pas copiés : `banc/etape7/preparer.sh` les refait à l'identique. Aucune clé aveugle n'existe encore.
- Tag `sauvegarde-2026-12-24-nuit`.

## Mise à jour du 25/12/2026 22h00 WAT
- `brief-projet-hark.md` et `journal-hark-dg.md` à jour.
- Banc 7 : pages, captures, traces et relevés du lot 2 (A7, F7, B7, P7) et du rejeu B7d sont maintenant dans banc/etape7/lot2-atelier/ (resultats/ et resultats-B7d/). Seule la clé de la planche lot 2d reste hors dépôt jusqu'aux verdicts.
- Tag `sauvegarde-2026-12-25-soir`. Reprendre : REPRISE.md, premier bloc.
