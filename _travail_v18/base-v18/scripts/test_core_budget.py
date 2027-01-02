#!/usr/bin/env python3
"""Régressions du budget : fichier complet, seuil, octets UTF-8 et refus sans écriture."""
from __future__ import annotations

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import build_core as bc
import read_route as rr
import validate_structure as structure


B = bc.CORE_BUDGET_BYTES


# D140 : les exemples de trace ne disent plus « aucun bloquant ». Les interdictions légitimes
# (« Ne déclare jamais « aucun bloquant » ») et le signal de parcours.py restent permis.
D140_INTERDITS = [
    ("arrêt : aucun défaut bloquant", "D140"),
    ("DÉFAUT DOMINANT RESTANT: aucun bloquant", "D140"),
]

class BudgetTests(unittest.TestCase):
    def test_below_limit_accepted(self):
        self.assertEqual(bc.check_budget(b"x" * (B - 1)), B - 1)

    def test_exact_limit_accepted(self):
        self.assertEqual(bc.check_budget(b"x" * B), B)

    def test_one_byte_over_limit_refused(self):
        with self.assertRaisesRegex(bc.CoreError, f"CORE BUDGET FAILED.*{B + 1}"):
            bc.check_budget(b"x" * (B + 1))

    def test_utf8_bytes_counted_instead_of_characters(self):
        text = "é" * (B // 2 + 1)
        self.assertLess(len(text), B)
        with self.assertRaisesRegex(bc.CoreError, f"{2 * (B // 2 + 1)} octets UTF-8"):
            bc.check_budget(text.encode("utf-8"))

    def test_complete_file_includes_content_outside_generated_section(self):
        text = bc.BEGIN + "\npetit noyau\n" + bc.END
        raw = text.encode() + b"x" * (B + 1 - len(text.encode()))
        with self.assertRaises(bc.CoreError):
            bc.check_budget(raw)

    def test_structural_validation_refuses_both_layouts(self):
        with tempfile.TemporaryDirectory() as tmp:
            for layout in ("SKILL.md", "copie/SKILL.md"):
                with self.subTest(layout=layout):
                    skill = Path(tmp) / layout
                    skill.parent.mkdir(parents=True, exist_ok=True)
                    skill.write_bytes(b"x" * (B + 1))
                    with patch.object(bc, "SKILL", skill):
                        errors = []
                        structure.check_noyau({}, errors)
                    self.assertTrue(any("CORE BUDGET FAILED" in e for e in errors), errors)

    def test_oversized_compilation_preserves_previous_skill(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = Path(tmp) / "SKILL.md"
            before = bc.BEGIN + "\nancien\n" + bc.END
            skill.write_bytes(before.encode())
            with patch.object(bc, "SKILL", skill), patch.object(bc, "compile_core", return_value="x" * (B + 1)), patch.object(rr, "non_utf8", return_value=[]), patch.object(sys, "argv", ["build_core.py"]), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(bc.main(), 1)
            self.assertEqual(skill.read_bytes(), before.encode())

    def test_check_refuses_oversized_file_without_rewriting(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = Path(tmp) / "SKILL.md"
            text = bc.BEGIN + "\nx\n" + bc.END
            raw = text.encode() + b"x" * (B + 1 - len(text.encode()))
            skill.write_bytes(raw)
            with patch.object(bc, "SKILL", skill), patch.object(bc, "compile_core", return_value="x\n"), patch.object(rr, "non_utf8", return_value=[]), patch.object(sys, "argv", ["build_core.py", "--check"]), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(bc.main(), 1)
            self.assertEqual(skill.read_bytes(), raw)

    def test_missing_skill_is_governed_failure(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = io.StringIO()
            with patch.object(bc, "SKILL", Path(tmp) / "absent.md"), patch.object(rr, "non_utf8", return_value=[]), patch.object(sys, "argv", ["build_core.py", "--check"]), contextlib.redirect_stdout(output):
                self.assertEqual(bc.main(), 1)
            self.assertIn("NOYAU : erreur", output.getvalue())

    def test_unknown_option_cannot_compile_or_write(self):
        with patch.object(sys, "argv", ["build_core.py", "--inconnu"]), patch.object(bc, "compile_core") as compile_core, contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as result:
                bc.main()
            self.assertEqual(result.exception.code, 2)
            compile_core.assert_not_called()


class DeferredKnowledgeTests(unittest.TestCase):
    def test_current_registry_compiles_and_serves_all_details(self):
        compiled = bc.compile_core()
        self.assertIn("python3 scripts/read_route.py --mode MODE", compiled)
        self.assertNotIn("| Cohérence de rayon |", compiled)

    def test_missing_deferred_block_cannot_compile(self):
        real = bc.blocs_regles

        def missing(kinds=None):
            blocks = real(kinds)
            blocks.pop("COMP-VOCABULAIRE", None)
            return blocks

        with patch.object(bc, "blocs_regles", side_effect=missing):
            with self.assertRaisesRegex(bc.CoreError, "bloc COMP-VOCABULAIRE absent"):
                bc.compile_core()

    def test_existing_wrong_route_cannot_hide_deferred_knowledge(self):
        with patch.dict(bc.DETAILS, {"COMP-VOCABULAIRE": "SAVOIR/TYPE"}):
            with self.assertRaisesRegex(bc.CoreError, "COMP-VOCABULAIRE.*bloc complet"):
                bc.compile_core()

    def test_missing_deferred_route_cannot_compile(self):
        with patch.dict(bc.DETAILS, {"COMP-VOCABULAIRE": "SAVOIR/ABSENT"}):
            with self.assertRaisesRegex(bc.CoreError, "COMP-VOCABULAIRE.*indisponible"):
                bc.compile_core()

    def test_marker_must_match_registry(self):
        # Un bloc compilé porte la balise « noyau », un bloc servi par sa route la balise « différé ».
        real = bc.blocs_regles
        for bid, wrong in (("ROLE", "différé"), ("COMP-VOCABULAIRE", "noyau")):
            def swapped(kinds=None, bid=bid, wrong=wrong):
                blocks = real(kinds)
                if kinds is not None:
                    kinds[bid] = wrong
                return blocks
            with self.subTest(bloc=bid), patch.object(bc, "blocs_regles", side_effect=swapped):
                with self.assertRaisesRegex(bc.CoreError, f"balise contraire au registre.*{bid}"):
                    bc.compile_core()

    def test_unclassified_block_cannot_disappear(self):
        with patch.object(bc, "COMMUN", bc.COMMUN - {"ROLE"}):
            with self.assertRaisesRegex(bc.CoreError, "chaque bloc"):
                bc.compile_core()

    def test_block_cannot_be_both_common_and_deferred(self):
        with patch.dict(bc.DETAILS, {"ROLE": "DIRECTION/START"}):
            with self.assertRaisesRegex(bc.CoreError, "chaque bloc"):
                bc.compile_core()

    def test_removing_block_from_both_registries_does_not_orphan_source(self):
        registry = [(title, [item for item in items if item != "COMP-VOCABULAIRE"])
                    for title, items in bc.NOYAU]
        details = {key: value for key, value in bc.DETAILS.items() if key != "COMP-VOCABULAIRE"}
        with patch.object(bc, "NOYAU", registry), patch.object(bc, "DETAILS", details):
            with self.assertRaisesRegex(bc.CoreError, "bloc source non classé.*COMP-VOCABULAIRE"):
                bc.compile_core()

    def test_readable_detail_without_activation_cannot_compile(self):
        real = bc.blocs_regles
        original_extract = rr.extract

        def without_relay(kinds=None):
            return {bid: [line.replace("`SAVOIR/INTEGRITY/REPASSE`", "renvoi supprimé") for line in body]
                    for bid, body in real(kinds).items()}

        with patch.object(bc, "blocs_regles", side_effect=without_relay):
            def without_charge_relay(lines, index):
                body = original_extract(lines, index)
                return [line.replace("`SAVOIR/INTEGRITY/REPASSE`", "renvoi supprimé") for line in body] \
                    if lines[index].startswith("## DIRECTION/CHARGE") else body

            with patch.object(rr, "extract", side_effect=without_charge_relay):
                with self.assertRaisesRegex(bc.CoreError, "BOUCLE-REPASSE.*renvoi.*absent"):
                    bc.compile_core()



# D136 : anciennes formulations retirées du lot 1, avec la décision qui les remplace.
# Les fichiers d'historique (CHANGELOG.md, maintenance/) ne sont pas contrôlés.
D136_INTERDITS = [
    ("marque les contenus d’exemple", "D72, règle 1"),
    ("numéro d’exemple", "D72, règle 1"),
    ("marqués « exemple »", "D72, règle 1"),
    ("avec des exemples marqués", "D72, règle 1"),
    ("sinon exemples marqués", "D72, règle 1"),
    ("contenus d’exemple marqués", "D72, règle 1"),
    ("un emplacement illustratif", "D72, règle 1"),
    ("Le marquage est discret dans l’interface", "D72, règle 1"),
    ("détails d’exemple", "D72, règle 1"),
    ("exemple à remplacer", "D72, règle 1"),
    ("emplacement marqué", "D72"),
    ("Diverger sur image", "D130"),
    ("divergence sur image", "D130"),
    ("entre deux esquisses", "D130"),
    ("le choix se fait à la vue", "D130"),
    ("comparer sur image", "D130"),
]
D136_HORS_CONTROLE = {"CHANGELOG.md", "maintenance"}


class D136AlignementTests(unittest.TestCase):
    """D136 : aucune ancienne formulation du lot 1 ne reste dans les fichiers actifs."""

    def fichiers_actifs(self):
        racine = Path(__file__).resolve().parents[1]
        for chemin in sorted(racine.rglob("*")):
            if not chemin.is_file() or chemin.suffix not in {".md", ".py", ".json", ".html", ".svg", ".txt"}:
                continue
            relatif = chemin.relative_to(racine)
            if relatif.parts[0] in D136_HORS_CONTROLE or "__pycache__" in relatif.parts:
                continue
            if chemin.resolve() == Path(__file__).resolve():
                continue  # ce fichier porte lui-même la liste
            yield relatif, chemin.read_text(encoding="utf-8", errors="replace")

    def test_anciennes_formulations_absentes(self):
        restes = []
        for relatif, texte in self.fichiers_actifs():
            bas = texte.lower()
            # D136 : la seule mention permise réserve les détails d'exemple au produit fictif déclaré.
            bas = bas.replace("des détails d’exemple ne sont permis que pour un produit fictif déclaré", "")
            for formule, decision in D136_INTERDITS:
                if formule.lower() in bas:
                    restes.append(f"{relatif} : « {formule} » (remplacée par {decision})")
        self.assertEqual(restes, [], "\n".join(restes))

    def test_gardes_du_noyau_sont_des_chaines(self):
        import ast
        source = (Path(__file__).resolve().parent / "validate_structure.py").read_text(encoding="utf-8")
        arbre = ast.parse(source)
        listes = [n.value for n in ast.walk(arbre) if isinstance(n, ast.Assign)
                  and any(isinstance(c, ast.Name) and c.id == "CORE_FLOOR" for c in n.targets)]
        self.assertEqual(len(listes), 1)
        fautes = []
        for element in listes[0].elts:
            aiguille = element.elts[0] if isinstance(element, ast.Tuple) and element.elts else None
            if not (isinstance(aiguille, ast.Constant) and isinstance(aiguille.value, str)):
                fautes.append(ast.unparse(aiguille) if aiguille is not None else ast.unparse(element))
        self.assertEqual(fautes, [], "garde CORE-01 qui n'est pas une chaîne littérale : " + "; ".join(fautes))

    def test_observation_a_taille_reelle_dans_le_noyau(self):
        skill = (Path(__file__).resolve().parents[1] / "SKILL.md").read_text(encoding="utf-8")
        noyau = skill[skill.find("<!-- noyau:compilé début -->"):skill.find("<!-- noyau:compilé fin -->")]
        self.assertIn("Observe à taille réelle et au zoom, pas seulement en vignette.", noyau)



# D137 : fiche de direction en sept lignes (D133) et dessin honnête sans photo (D134).
D137_INTERDITS = [
    ("vaut mieux qu’un aplat ou qu’un dessin", "D137, décision 6"),
    ("Neuf ou sept lignes : en attente de décision", "D137, décision 3"),
    ("six dernières lignes", "D137, décision 3"),
    ("ligne " + chr(96) + "NIVEAU" + chr(96), "D137, décision 3"),
    ("ligne " + chr(96) + "REGISTRE" + chr(96), "D137, décision 3"),
    ("Ligne " + chr(96) + "MOUVEMENT" + chr(96) + " de la direction déclarée", "D137, décision 3"),
    ("ni un dessin du produit réel", "D161"),
    ("jamais un dessin du produit réel", "D161"),
    ("imitation d’un emballage", "D161"),
]
D137_LIGNES = ["MATIÈRE", "HONNÊTETÉ", "GESTE FORT", "SYSTÈME", "VOIX", "DÉCLINAISON", "MOBILE"]
D137_PHRASE_D6 = "Sans photo utilisable, la matière peut être un dessin honnête en code, la typographie ou une forme liée à l’idée, jamais un dessin posé par défaut (D134, ligne " + chr(96) + "HONNÊTETÉ" + chr(96) + ")."


def _bloc(texte, debut, fin):
    i = texte.find(debut)
    j = texte.find(fin, i + 1)
    return texte[i:j] if i >= 0 and j > i else ""


class D137DirectionTests(unittest.TestCase):
    """D137 : sept lignes dans le cœur et le détail, dessin honnête sans photo."""

    racine = Path(__file__).resolve().parents[1]

    def noyau(self):
        skill = (self.racine / "SKILL.md").read_text(encoding="utf-8")
        return skill[skill.find("<!-- noyau:compilé début -->"):skill.find("<!-- noyau:compilé fin -->")]

    def detail(self):
        d = (self.racine / "design" / "direction" / "diriger.md").read_text(encoding="utf-8")
        return _bloc(d, "<!-- différé:début DIR-DECLARATION -->", "<!-- différé:fin DIR-DECLARATION -->")

    def test_sept_lignes_dans_le_noyau(self):
        noyau = self.noyau()
        self.assertEqual(noyau.count("**Déclarer la direction**"), 1)
        ligne = next(l for l in noyau.splitlines() if "**Déclarer la direction**" in l)
        positions = [ligne.find(chr(96) + nom + chr(96)) for nom in D137_LIGNES]
        self.assertTrue(all(p >= 0 for p in positions), ligne)
        self.assertEqual(positions, sorted(positions), ligne)
        self.assertIn("après le choix de l’idée et avant le premier rendu", ligne)
        self.assertNotIn("l’expression attendue : sobre, affirmée ou expressive", noyau)

    def test_detail_garde_les_definitions_et_les_sept_lignes(self):
        detail = self.detail()
        self.assertIn("DIRECTION — un nom court tiré du sujet", detail)
        self.assertIn("VISION — la thèse en une phrase", detail)
        self.assertIn("et grâce à quoi", detail)
        code = detail[detail.find(chr(96) * 3 + "text"):]
        rubriques = [l.split(" — ")[0] for l in code.splitlines() if " — " in l and l.split(" — ")[0].isupper()]
        self.assertEqual(rubriques, ["DIRECTION", "VISION"] + D137_LIGNES)
        for attendu in ["au moins deux dimensions du registre", "deux marqueurs visibles sur la capture",
                        "qu’on la prenne pour la capture réelle d’une marque soignée",
                        "l’expression attendue : sobre, affirmée ou expressive",
                        "son traitement", "comment la construire",
                        "rayons, filets, icônes, gris, espacements", "390 px", "sans divergence, avant le premier build"]:
            self.assertIn(attendu, detail)

    def test_dessin_honnete_sans_photo(self):
        d = (self.racine / "design" / "direction" / "diriger.md").read_text(encoding="utf-8")
        plafond = _bloc(d, "<!-- différé:début MOY-PLAFOND -->", "<!-- différé:fin MOY-PLAFOND -->")
        self.assertIn(D137_PHRASE_D6, plafond)
        self.assertIn("seulement si, au zoom", self.detail())
        images = (self.racine / "design" / "savoir" / "images-et-sources.md").read_text(encoding="utf-8")
        self.assertIn("### Construire une atmosphère", images)
        self.assertIn("fond secondaire", images)


    def test_d161_dessin_honnete_garde_les_protections(self):
        d = (self.racine / "design" / "direction" / "diriger.md").read_text(encoding="utf-8")
        plafond = _bloc(d, "<!-- différé:début MOY-PLAFOND -->", "<!-- différé:fin MOY-PLAFOND -->")
        honnetete = [l for l in self.detail().splitlines() if l.startswith("HONNÊTETÉ — ")]
        self.assertEqual(honnetete, [
            "HONNÊTETÉ — dans un dessin : trait simple, aplats, aucune imitation de l’emballage réel ou d’un objet réel ; "
            "mention visible « dessin » seulement si, au zoom, il peut encore passer pour le réel ; "
            "photo absente dans " + chr(96) + "## Manque" + chr(96) + ".",
        ])
        for attendu in ["jamais un dessin posé par défaut (D134, ligne " + chr(96) + "HONNÊTETÉ" + chr(96) + ").",
                        "il ne se dessine qu’en dessin simplifié, déclaré dans " + chr(96) + "HONNÊTETÉ" + chr(96)
                        + ", jamais présenté comme le vrai sujet.",
                        "s’il reste absent, composer sans lui et le signaler dans " + chr(96) + "## Manque" + chr(96)]:
            with self.subTest(plafond=attendu):
                self.assertIn(attendu, plafond)
        for attendu in ["trait simple, aplats",
                        "aucune imitation de l’emballage réel ou d’un objet réel",
                        "mention visible « dessin » seulement si, au zoom, il peut encore passer pour le réel",
                        "photo absente dans " + chr(96) + "## Manque" + chr(96) + "."]:
            with self.subTest(detail=attendu):
                self.assertIn(attendu, honnetete[0])


    def test_anciennes_formulations_d137_absentes(self):
        restes = []
        racine = self.racine
        for chemin in sorted(racine.rglob("*")):
            if not chemin.is_file() or chemin.suffix not in {".md", ".py", ".json", ".html", ".svg", ".txt"}:
                continue
            relatif = chemin.relative_to(racine)
            if relatif.parts[0] in D136_HORS_CONTROLE or "__pycache__" in relatif.parts:
                continue
            if chemin.resolve() == Path(__file__).resolve():
                continue
            bas = chemin.read_text(encoding="utf-8", errors="replace").lower()
            for formule, decision in D137_INTERDITS:
                if formule.lower() in bas:
                    restes.append(f"{relatif} : « {formule} » (remplacée par {decision})")
        self.assertEqual(restes, [], "\n".join(restes))


    def _sortie(self, *args):
        import subprocess
        out = subprocess.run([sys.executable, str(Path(__file__).resolve().parent / "read_route.py"), *args],
                             capture_output=True)
        self.assertEqual(out.returncode, 0, out.stderr.decode("utf-8", "replace"))
        return out.stdout

    def test_d138_plafonds_en_octets(self):
        skill = (Path(__file__).resolve().parents[1] / "SKILL.md").read_bytes()
        self.assertEqual(len(skill), 32702)
        self.assertLessEqual(len(skill), 33000)
        plafonds = {
            ("--tronc", "DIRECTION"): 39000,
            ("--etape", "ESQUISSES"): 27000,
            ("--etape", "CONSTRUCTION"): 29000,
            ("--tronc", "STANDARD"): 7800,
            ("--tronc", "ITER"): 6300,
            ("--tronc", "LITE"): 8900,
            ("--tronc", "SYSTÈME"): 8600,
        }
        tailles = {args: len(self._sortie(*args)) for args in plafonds}
        for args, plafond in plafonds.items():
            with self.subTest(lecture=" ".join(args)):
                self.assertLess(tailles[args], plafond, f"{' '.join(args)} : {tailles[args]} octets, plafond {plafond}")
        somme = len(skill) + tailles[("--tronc", "DIRECTION")] + tailles[("--etape", "ESQUISSES")] + tailles[("--etape", "CONSTRUCTION")]
        self.assertLess(somme, 126000, f"somme DIRECTION {somme} octets")
        self.assertEqual(rr.TRONC_BUDGET, 40000)

    def test_d138_blocs_a_la_demande(self):
        bt = chr(96)
        esq = self._sortie("--etape", "ESQUISSES").decode("utf-8")
        con = self._sortie("--etape", "CONSTRUCTION").decode("utf-8")
        for route in ("BIBLIOTHEQUE/SUPPORT", "BIBLIOTHEQUE/GRID", "BIBLIOTHEQUE/SCENE"):
            self.assertIn(f"======== {route} ", esq)
        self.assertIn("======== SAVOIR/STATE ", con)
        self.assertIn("Avant les esquisses", esq)
        for absent in ("SUPPORT/FREE_FIELD", "GRID/RADIAL", "SCENE/INSTRUMENT"):
            self.assertNotIn(f"### {bt}{absent}{bt}", esq)
        self.assertIn("Test de support", esq)
        self.assertIn("Contrat de grille", esq)
        self.assertIn("Test de scène", esq)
        self.assertNotIn("### Vocabulaire perceptuel", con)
        self.assertNotIn("| Cohérence de rayon |", con)
        self.assertIn("Cohérence de rayon", con)
        self.assertIn("Typographie fine", con)
        self.assertIn("### États pertinents", con)
        direct = {
            "BIBLIOTHEQUE/SUPPORT": f"### {bt}SUPPORT/FREE_FIELD{bt}",
            "BIBLIOTHEQUE/GRID": f"### {bt}GRID/RADIAL{bt}",
            "BIBLIOTHEQUE/SCENE": f"### {bt}SCENE/INSTRUMENT{bt}",
            "SAVOIR/STATE": "### Vocabulaire perceptuel",
        }
        for loc, needle in direct.items():
            with self.subTest(route=loc):
                self.assertIn(needle, self._sortie(loc).decode("utf-8"))
        etapes = rr.etapes()
        self.assertEqual(etapes["ESQUISSES"][1], ["BIBLIOTHEQUE/TENSION", "BIBLIOTHEQUE/SUPPORT", "BIBLIOTHEQUE/GRID", "BIBLIOTHEQUE/SCENE", "BIBLIOTHEQUE/SIGNATURE", "SAVOIR/STYLE", "SAVOIR/CRAFT/CFT-02"])
        self.assertIn("SAVOIR/STATE", etapes["CONSTRUCTION"][1])



    def test_d139_profils_style_a_la_demande(self):
        bt = chr(96)
        esq = self._sortie("--etape", "ESQUISSES").decode("utf-8")
        for route in ("SAVOIR/STYLE", "SAVOIR/CRAFT/CFT-02", "BIBLIOTHEQUE/TENSION"):
            self.assertIn(f"======== {route} ", esq)
        self.assertNotIn(f"| {bt}STYLE/RAW_BRUTALISM{bt} |", esq)
        self.assertNotIn("### Dials", esq)
        self.assertNotIn("### Styles visuels, culturels et multi-médias", esq)
        self.assertIn("ou si un profil est tiré ou imposé", esq)
        self.assertIn("Taxonomie transversale", esq)
        self.assertIn("Test de style", esq)
        self.assertIn("### Vocabulaire à rendre observable", esq)
        self.assertIn("CFT-02", esq)
        self.assertIn("DENSITY: respiration", esq)
        direct = self._sortie("SAVOIR/STYLE").decode("utf-8")
        self.assertIn(f"| {bt}STYLE/RAW_BRUTALISM{bt} |", direct)
        self.assertIn("Ne jamais imiter un défaut d’accessibilité", direct)
        self.assertIn("### Dials", direct)
        self.assertIn("### Styles visuels, culturels et multi-médias", direct)
        import parcours
        (_, _), (profil, _) = parcours.tirage_structure()
        self.assertTrue(profil.startswith("STYLE/"), profil)
        source = (Path(__file__).resolve().parent / "parcours.py").read_text(encoding="utf-8")
        self.assertIn("dans SAVOIR/STYLE", source)
        self.assertNotIn("choisis-les dans l'étape ESQUISSES", source)
        self.assertIn("STYLE-PROFILS", rr.A_LA_DEMANDE)
        self.assertIn("STYLE-DIALS", rr.A_LA_DEMANDE)
        self.assertIn("STYLE-MEDIAS", rr.A_LA_DEMANDE)



    def test_d140_exemples_sans_aucun_bloquant(self):
        racine = Path(__file__).resolve().parents[1]
        for rel in ("references/examples.md", "guides/3-maitriser.md"):
            texte = (racine / rel).read_text(encoding="utf-8")
            self.assertNotIn("aucun défaut bloquant", texte, rel)
            self.assertNotIn("aucun bloquant", texte, rel)
            self.assertIn("verdict machine recopié", texte, rel)

    def test_d140_signal_de_verdict(self):
        import json
        import os
        import parcours
        trace = (
            "RUN: DIRECTION · décision : x · risque : y · preuve : z · arrêt : verdict machine recopié\n"
            "DIRECTION DÉCLARÉE ET THÈSE: a\n"
            "MODAL, TRAME ET PARTI: b\n"
            "PLAFOND, ESSAIS ET CONTENUS MARQUÉS: c\n"
            "DÉFAUT DOMINANT RESTANT: aucun bloquant ; reste\n"
            "PROCHAINE PREUVE: d\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            dossier = Path(tmp)
            fichier = dossier / "trace.md"
            fichier.write_text(trace, encoding="utf-8")
            _, signaux = parcours.controle_trace(trace, fichier)
            self.assertTrue(any("non vérifié" in s for s in signaux), signaux)
            page = dossier / "index.html"
            page.write_text("<html></html>", encoding="utf-8")
            rec = dossier / "parcours-index"
            rec.mkdir()
            emp = parcours.empreinte_page(page)
            (rec / "recette.json").write_text(json.dumps({"empreinte": emp, "checks": [{"check": "x", "status": "RETURN"}]}), encoding="utf-8")
            (dossier / "porte-verdict-index.json").write_text(json.dumps({"page": "index.html", "empreinte": emp, "bloquants": [], "alertes": [], "non_verifie": []}), encoding="utf-8")
            (dossier / "fini-verdict-index.json").write_text(json.dumps({"page": "index.html", "empreinte": emp, "BLOQUANT": [], "ALERTE": []}), encoding="utf-8")
            _, signaux = parcours.controle_trace(trace, fichier)
            self.assertTrue(any("verifier" in s and "bloquant" in s for s in signaux), signaux)
            (rec / "recette.json").write_text(json.dumps({"empreinte": emp, "checks": [{"check": "x", "status": "WARN"}]}), encoding="utf-8")
            _, signaux = parcours.controle_trace(trace, fichier)
            self.assertFalse(any("bloquant" in s and "verifier" in s for s in signaux), signaux)
            page.write_text("<html><body>modif</body></html>", encoding="utf-8")
            _, signaux = parcours.controle_trace(trace, fichier)
            self.assertTrue(any("périmé" in s for s in signaux), signaux)



    def test_anciennes_formulations_d140_absentes(self):
        restes = []
        racine = Path(__file__).resolve().parents[1]
        for rel in ("references/examples.md", "guides/3-maitriser.md"):
            bas = (racine / rel).read_text(encoding="utf-8")
            for formule, decision in D140_INTERDITS:
                if formule in bas:
                    restes.append(f"{rel} : « {formule} » (remplacée par {decision})")
        self.assertEqual(restes, [], " | ".join(restes))



class D145OutilsControleFinal(unittest.TestCase):
    """D145 : outils du contrôle final copiés, repli fermé, contrat en panne, alertes non bloquantes."""

    OUTILS = ("porte.py", "fini.py", "contrat.py", "mesure.py", "horloge.py")

    def racine(self):
        return Path(__file__).resolve().parents[1]

    def test_cinq_outils_presents_et_dans_les_deux_manifestes(self):
        import json
        racine = self.racine()
        manifeste = json.loads((racine / "scripts/package_manifest.json").read_text(encoding="utf-8"))
        for nom in self.OUTILS:
            self.assertTrue((racine / "scripts" / nom).is_file(), nom)
            self.assertIn(f"scripts/{nom}", manifeste["local"], nom)
            self.assertIn(f"scripts/{nom}", manifeste["github"], nom)
        self.assertEqual(len(manifeste["local"]), 164)
        self.assertEqual(len(manifeste["github"]), 170)
        autres = [p for p in racine.rglob("fini.py") if "__pycache__" not in p.parts]
        self.assertEqual(autres, [racine / "scripts" / "fini.py"])

    def test_a_faire_lot2_deplace_et_conserve(self):
        racine = self.racine()
        self.assertFalse((racine / "A-FAIRE-lot2.md").exists())
        garde = racine.parent / "A-FAIRE-lot2.md"
        self.assertTrue(garde.is_file(), garde)
        self.assertIn("porte.py", garde.read_text(encoding="utf-8"))

    def test_pas_de_repli_tmp_v18(self):
        texte = (self.racine() / "scripts/porte.py").read_text(encoding="utf-8")
        self.assertNotIn("/tmp/v18/scripts", texte)

    def _copie_porte(self, dossier, avec_voisin):
        import shutil
        scripts = self.racine() / "scripts"
        for nom in ("porte.py", "mesure.py", "horloge.py", "parcours.py"):
            shutil.copy2(scripts / nom, dossier / nom)
        if avec_voisin:
            shutil.copy2(scripts / "check_render.py", dossier / "check_render.py")

    def test_sans_voisin_ni_option_sortie_2(self):
        import os, subprocess, tempfile
        with tempfile.TemporaryDirectory() as tmp:
            dossier = Path(tmp)
            self._copie_porte(dossier, False)
            page = dossier / "page.html"
            page.write_text("<!doctype html><html><body><p>x</p></body></html>", encoding="utf-8")
            env = os.environ.copy()
            env.pop("DG_V18_SCRIPTS", None)
            r = subprocess.run([sys.executable, str(dossier / "porte.py"), str(page), "--mode", "app"], capture_output=True, text=True, env=env)
            self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
            self.assertIn("NON VÉRIFIÉ", r.stdout + r.stderr)

    def test_variable_ignoree_si_voisin_present(self):
        import os, subprocess, tempfile
        with tempfile.TemporaryDirectory() as tmp:
            etranger = Path(tmp) / "etranger"
            etranger.mkdir()
            (etranger / "check_render.py").write_text("from pathlib import Path\nPath(__file__).with_name('appele').write_text('oui')\nraise SystemExit(2)\n", encoding="utf-8")
            page = Path(tmp) / "page.html"
            page.write_text("<!doctype html><html><body><p>x</p></body></html>", encoding="utf-8")
            env = os.environ.copy()
            env["DG_V18_SCRIPTS"] = str(etranger)
            porte = self.racine() / "scripts/porte.py"
            r = subprocess.run([sys.executable, str(porte), str(page), "--mode", "app", "--v18", str(etranger)], capture_output=True, text=True, env=env)
            self.assertFalse((etranger / "appele").exists(), r.stdout + r.stderr)
            self.assertNotEqual(r.returncode, 2, r.stdout + r.stderr)

    def test_contrat_import_casse_sortie_2(self):
        import os, subprocess, tempfile
        contrat = self.racine() / "scripts/contrat.py"
        with tempfile.TemporaryDirectory() as tmp:
            faux = Path(tmp)
            (faux / "numpy.py").write_text("raise ImportError('numpy absent')\n", encoding="utf-8")
            page = faux / "page.html"
            page.write_text("<!doctype html><html><head><style>:root{--a:#111}</style></head><body><h1>Titre</h1></body></html>", encoding="utf-8")
            env = os.environ.copy()
            env["PYTHONPATH"] = str(faux)
            r = subprocess.run([sys.executable, str(contrat), str(page)], capture_output=True, text=True, env=env)
            self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
            self.assertIn("PANNE", r.stdout + r.stderr)

    def test_alertes_mobiles_restent_code_0(self):
        import json, shutil, subprocess, tempfile
        fini = self.racine() / "scripts/fini.py"
        fixture = self.racine().parent / "lot2-fixtures" / "fini-mobile-piege.html"
        with tempfile.TemporaryDirectory() as tmp:
            copie = Path(tmp) / fixture.name
            shutil.copy2(fixture, copie)
            r = subprocess.run([sys.executable, str(fini), str(copie), "--json"], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            d = json.loads(r.stdout)
            v = json.loads((Path(tmp) / f"fini-verdict-{copie.stem}.json").read_text(encoding="utf-8"))
            self.assertEqual(len(v.get("empreinte", "")), 64)
        regles = {x["regle"] for x in d["ALERTE"]}
        self.assertTrue({"image réduite en bande à 390 px", "action d'en-tête masquée à 390 px", "lien d'évitement qui dépasse"} <= regles, regles)
        self.assertEqual(d["BLOQUANT"], [])

class D146SeuilsPorte(unittest.TestCase):
    """D146 : défauts de porte.py, 5 tailles et 4 couleurs, sans medianes.py ni refs.py."""

    def racine(self):
        return Path(__file__).resolve().parents[1]

    def restes(self, dossier):
        import os
        trouves = []
        for racine, _, fichiers in os.walk(dossier):
            for nom in fichiers:
                if nom.startswith(".porte-") and nom.endswith(".json"):
                    trouves.append(str(Path(racine) / nom))
        return trouves

    def test_defauts_cinq_tailles_quatre_couleurs(self):
        import ast, json
        racine = self.racine()
        arbre = ast.parse((racine / "scripts/porte.py").read_text(encoding="utf-8"))
        valeurs = []
        for n in arbre.body:
            if isinstance(n, ast.Assign) and any(
                isinstance(t, ast.Tuple) and [getattr(e, "id", None) for e in t.elts]
                == ["PLAFOND_TAILLES", "PLAFOND_COULEURS", "PLAFOND_AXES"]
                for t in n.targets
            ):
                valeurs.append(ast.literal_eval(n.value))
        self.assertEqual(valeurs, [(5, 4, None)])
        manifeste = json.loads((racine / "scripts/package_manifest.json").read_text(encoding="utf-8"))
        for nom in ("medianes.py", "refs.py", "convergence.md"):
            self.assertFalse((racine / "scripts" / nom).exists(), nom)
            for cle in ("local", "github"):
                self.assertFalse(any(Path(x).name == nom and (nom != "convergence.md" or x.startswith("scripts/")) for x in manifeste[cle]), (cle, nom))

    def test_rendu_sans_medianes_ni_refs_alertes_code_0(self):
        import json, os, subprocess, tempfile
        racine = self.racine()
        try:
            import playwright.sync_api  # noqa: F401
        except Exception:
            self.assertEqual(self.restes(racine), [])
            self.skipTest("Playwright indisponible : rendu de porte.py écarté")

        with tempfile.TemporaryDirectory() as tmp:
            dossier = Path(tmp)
            self.assertFalse(dossier.resolve().is_relative_to(racine.resolve()))
            blocage = dossier / "blocage"
            blocage.mkdir()
            journal = dossier / "imports.txt"
            (blocage / "sitecustomize.py").write_text(
                "import sys\n"
                "class Bloque:\n"
                "    def find_spec(self, nom, chemin=None, cible=None):\n"
                "        if nom.split('.')[0] in ('medianes', 'refs'):\n"
                "            with open(" + repr(str(journal)) + ", 'a', encoding='utf-8') as f:\n"
                "                f.write(nom + chr(10))\n"
                "            raise ImportError('D146 : ' + nom + ' indisponible')\n"
                "        return None\n"
                "sys.meta_path.insert(0, Bloque())\n",
                encoding="utf-8",
            )
            page = dossier / "index.html"
            lignes = [
                (32, "#111111"), (14, "#222222"), (16, "#333333"),
                (18, "#442200"), (22, "#003333"), (26, "#111111"),
            ]
            texte = "".join(
                f'<p style="font-size:{taille}px;color:{couleur}">Note de la maison numero {i}.</p>'
                for i, (taille, couleur) in enumerate(lignes)
            )
            page.write_text(
                '<!doctype html><html lang="fr"><head><meta charset="utf-8">'
                '<meta name="viewport" content="width=device-width,initial-scale=1"><title>Essai</title></head>'
                '<body style="margin:0;padding:16px;background:#fff;color:#111;font-family:sans-serif"><main>'
                '<h1 style="font-size:32px">Le café du jour</h1>' + texte + "</main></body></html>",
                encoding="utf-8",
            )
            sortie = dossier / "verdict.json"
            env = os.environ.copy()
            env.pop("DG_V18_SCRIPTS", None)
            env["PYTHONDONTWRITEBYTECODE"] = "1"
            env["PYTHONPATH"] = str(blocage) + (os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
            try:
                r = subprocess.run(
                    [sys.executable, "-B", str(racine / "scripts/porte.py"), str(page), "--mode", "app", "--sortie", str(sortie)],
                    capture_output=True, text=True, env=env, cwd=dossier, timeout=90,
                )
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
                d = json.loads(sortie.read_text(encoding="utf-8"))
                self.assertEqual(d["bloquants"], [], r.stdout)
                self.assertIn("390 px, premier écran : 6 tailles de texte (plafond 5)", d["alertes"])
                self.assertIn("390 px, premier écran : 5 couleurs de texte (plafond 4)", d["alertes"])
                self.assertFalse(journal.exists(), journal.read_text(encoding="utf-8") if journal.exists() else "")
                self.assertTrue((dossier / ".porte-index.json").is_file())
            finally:
                for f in self.restes(dossier):
                    Path(f).unlink()
            self.assertEqual(self.restes(dossier), [])
        self.assertEqual(self.restes(racine), [])


class D147VerdictMachine(unittest.TestCase):
    """D147 : ligne de verdict machine, lue pour la page de la trace."""

    TRACE = (
        "RUN: DIRECTION · décision : x · risque : y · preuve : z · arrêt : verdict machine recopié\n"
        "DIRECTION DÉCLARÉE ET THÈSE: a\n"
        "MODAL, TRAME ET PARTI: b\n"
        "PLAFOND, ESSAIS ET CONTENUS MARQUÉS: c\n"
        "DÉFAUT DOMINANT RESTANT: aucun bloquant ; reste\n"
        "PROCHAINE PREUVE: d\n"
    )

    def racine(self):
        return Path(__file__).resolve().parents[1]

    def page(self, dossier, nom="index.html"):
        p = dossier / nom
        p.write_text("<!doctype html><html><body><p>x</p></body></html>\n" + self.TRACE, encoding="utf-8")
        return p

    def ecrire(self, chemin, data):
        import json
        chemin.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

    def propres(self, dossier, stem="index"):
        import parcours
        page = dossier / f"{stem}.html"
        emp = parcours.empreinte_page(page)
        rec = dossier / f"parcours-{stem}"
        rec.mkdir(exist_ok=True)
        self.ecrire(rec / "recette.json", {"empreinte": emp, "checks": [{"check": "x", "status": "PASS"}]})
        self.ecrire(dossier / f"porte-verdict-{stem}.json", {"page": f"{stem}.html", "empreinte": emp, "bloquants": [], "alertes": [], "non_verifie": []})
        self.ecrire(dossier / f"fini-verdict-{stem}.json", {"page": f"{stem}.html", "empreinte": emp, "BLOQUANT": [], "ALERTE": [], "QUESTION": []})
        return emp

    def lancer(self, fichier):
        import subprocess
        return subprocess.run(
            [sys.executable, "-B", str(self.racine() / "scripts/parcours.py"), "trace", str(fichier)],
            capture_output=True, text=True,
        )

    def sortie(self, fichier):
        r = self.lancer(fichier)
        return r, r.stdout + r.stderr

    def test_bloquant_porte_ou_fini_signale(self):
        import tempfile
        import parcours
        for outil in ("porte", "fini"):
            with tempfile.TemporaryDirectory() as tmp:
                dossier = Path(tmp)
                page = self.page(dossier)
                emp = self.propres(dossier)
                if outil == "porte":
                    self.ecrire(dossier / "porte-verdict-index.json", {"page": "index.html", "empreinte": emp, "bloquants": [{"check": "x"}], "alertes": [], "non_verifie": []})
                else:
                    self.ecrire(dossier / "fini-verdict-index.json", {"page": "index.html", "empreinte": emp, "BLOQUANT": [{"regle": "inachevé"}], "ALERTE": [], "QUESTION": []})
                _, signaux = parcours.controle_trace(page.read_text(encoding="utf-8"), page)
                self.assertTrue(any(outil in s and "bloquant" in s for s in signaux), (outil, signaux))
                r, texte = self.sortie(page)
                self.assertEqual(r.returncode, 0, texte)

    def test_alertes_seulement_sans_signal_bloquant(self):
        import tempfile
        import parcours
        with tempfile.TemporaryDirectory() as tmp:
            dossier = Path(tmp)
            page = self.page(dossier)
            emp = self.propres(dossier)
            self.ecrire(dossier / "porte-verdict-index.json", {"page": "index.html", "empreinte": emp, "bloquants": [], "alertes": ["6 tailles"], "non_verifie": []})
            self.ecrire(dossier / "fini-verdict-index.json", {"page": "index.html", "empreinte": emp, "BLOQUANT": [], "ALERTE": [{"regle": "bloc vide"}], "QUESTION": []})
            _, signaux = parcours.controle_trace(page.read_text(encoding="utf-8"), page)
            self.assertFalse(any("bloquant" in s and ("porte" in s or "fini" in s) for s in signaux), signaux)
            r, texte = self.sortie(page)
            self.assertEqual(r.returncode, 0, texte)
            self.assertIn("Verdict machine", texte)
            self.assertNotIn("non vérifié", texte.split("Verdict machine", 1)[1].splitlines()[0])

    def test_porte_sans_numpy_non_verifie(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            dossier = Path(tmp)
            page = self.page(dossier)
            emp = self.propres(dossier)
            self.ecrire(dossier / "porte-verdict-index.json", {
                "page": "index.html", "empreinte": emp, "bloquants": [], "alertes": [],
                "non_verifie": ["habillage de gabarit et typographie fine (parcours.py finition : ImportError)"],
            })
            r, texte = self.sortie(page)
            self.assertEqual(r.returncode, 0, texte)
            ligne = next(l for l in texte.splitlines() if l.startswith("Verdict machine"))
            self.assertIn("non vérifié", ligne)

    def test_etats_seuls_ne_rendent_pas_non_verifie(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            dossier = Path(tmp)
            page = self.page(dossier)
            emp = self.propres(dossier)
            self.ecrire(dossier / "porte-verdict-index.json", {
                "page": "index.html", "empreinte": emp, "bloquants": [], "alertes": [],
                "non_verifie": ["états : etats.py n'a pas tourné (ModuleNotFoundError)"],
            })
            r, texte = self.sortie(page)
            self.assertEqual(r.returncode, 0, texte)
            ligne = next(l for l in texte.splitlines() if l.startswith("Verdict machine"))
            self.assertNotIn("non vérifié", ligne)

    def test_verdict_absent_ou_perime_non_verifie(self):
        import os, tempfile
        with tempfile.TemporaryDirectory() as tmp:
            dossier = Path(tmp)
            page = self.page(dossier)
            self.propres(dossier)
            (dossier / "fini-verdict-index.json").unlink()
            r, texte = self.sortie(page)
            ligne = next(l for l in texte.splitlines() if l.startswith("Verdict machine"))
            self.assertIn("non vérifié", ligne)
            self.propres(dossier)
            self.ecrire(dossier / "porte-verdict-index.json", {"page": "index.html", "empreinte": "0" * 64, "bloquants": [], "alertes": [], "non_verifie": []})
            r, texte = self.sortie(page)
            ligne = next(l for l in texte.splitlines() if l.startswith("Verdict machine"))
            self.assertIn("non vérifié", ligne)

    def test_autre_page_plus_recente_ne_perime_pas(self):
        import os, tempfile
        with tempfile.TemporaryDirectory() as tmp:
            dossier = Path(tmp)
            page = self.page(dossier)
            self.propres(dossier)
            autre = dossier / "autre.html"
            autre.write_text("<html></html>", encoding="utf-8")
            futur = page.stat().st_mtime + 100
            os.utime(autre, (futur, futur))
            r, texte = self.sortie(page)
            ligne = next(l for l in texte.splitlines() if l.startswith("Verdict machine"))
            self.assertNotIn("non vérifié", ligne)
            self.assertNotIn("périmé", texte)

    def test_code_0_et_six_lignes(self):
        import tempfile
        import parcours
        with tempfile.TemporaryDirectory() as tmp:
            dossier = Path(tmp)
            page = self.page(dossier)
            self.propres(dossier)
            r, texte = self.sortie(page)
            self.assertEqual(r.returncode, 0, texte)
            echecs, _ = parcours.controle_trace(page.read_text(encoding="utf-8"), page)
            self.assertEqual(echecs, [])
            self.assertEqual(len(parcours.LIGNES_TRACE), 6)

    def test_formule_verdict_machine(self):
        racine = self.racine()
        for rel in ("references/examples.md", "guides/3-maitriser.md"):
            texte = (racine / rel).read_text(encoding="utf-8")
            self.assertIn("verdict machine recopié", texte, rel)
            self.assertNotIn("verdict de verifier recopié", texte, rel)

    def test_aide_seuils_sans_medianes(self):
        texte = (self.racine() / "scripts/porte.py").read_text(encoding="utf-8")
        aide = next(l for l in texte.splitlines() if '"--seuils"' in l)
        self.assertNotIn("medianes.py", aide)
        doc = texte.splitlines()[23]
        self.assertNotIn("medianes.py", doc)
        self.assertNotIn("refs.py", doc)



class D150EmpreinteEtBloquants(unittest.TestCase):
    """D150 : empreinte de la page et de ses fichiers liés ; bloquants gardés si une sortie manque."""

    TRACE = (
        "RUN: DIRECTION · décision : x · risque : y · preuve : z · arrêt : verdict machine recopié\n"
        "DIRECTION DÉCLARÉE ET THÈSE: a\n"
        "MODAL, TRAME ET PARTI: b\n"
        "PLAFOND, ESSAIS ET CONTENUS MARQUÉS: c\n"
        "DÉFAUT DOMINANT RESTANT: aucun bloquant ; reste\n"
        "PROCHAINE PREUVE: d\n"
    )

    def racine(self):
        return Path(__file__).resolve().parents[1]

    def ecrire(self, chemin, data):
        import json
        chemin.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

    def preparer_verdicts(self, dossier, page, stem="index"):
        import parcours
        emp = parcours.empreinte_page(page)
        rec = dossier / f"parcours-{stem}"
        rec.mkdir(exist_ok=True)
        self.ecrire(rec / "recette.json", {"empreinte": emp, "checks": [{"check": "x", "status": "PASS"}]})
        self.ecrire(dossier / f"porte-verdict-{stem}.json", {"page": page.name, "empreinte": emp, "bloquants": [], "alertes": [], "non_verifie": []})
        self.ecrire(dossier / f"fini-verdict-{stem}.json", {"page": page.name, "empreinte": emp, "BLOQUANT": [], "ALERTE": [], "QUESTION": []})
        return emp

    def lancer_trace(self, fichier):
        import subprocess
        r = subprocess.run(
            [sys.executable, "-B", str(self.racine() / "scripts/parcours.py"), "trace", str(fichier)],
            capture_output=True, text=True,
        )
        return r, r.stdout + r.stderr

    def ligne_verdict(self, texte):
        return next(l for l in texte.splitlines() if l.startswith("Verdict machine"))

    def test_edition_css_seul_meme_date_perime(self):
        import os, tempfile
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            css = d / "style.css"
            css.write_text("body { color: #111; }\n", encoding="utf-8")
            page = d / "index.html"
            page.write_text('<!doctype html><link rel="stylesheet" href="style.css?v=1"><body><p>ok</p></body>\n' + self.TRACE, encoding="utf-8")
            self.preparer_verdicts(d, page)
            st = css.stat()
            css.write_text("body { color: #222; }\n", encoding="utf-8")
            os.utime(css, (st.st_atime, st.st_mtime))
            r, texte = self.lancer_trace(page)
            self.assertEqual(r.returncode, 0, texte)
            ligne = self.ligne_verdict(texte)
            self.assertIn("non vérifié (page modifiée depuis le contrôle)", ligne)

    def test_edition_js_seul_meme_date_perime(self):
        import os, tempfile
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            js = d / "app.js"
            js.write_text("console.log(1);\n", encoding="utf-8")
            page = d / "index.html"
            page.write_text('<!doctype html><script src="app.js"></script><body></body>\n' + self.TRACE, encoding="utf-8")
            self.preparer_verdicts(d, page)
            st = js.stat()
            js.write_text("console.log(2);\n", encoding="utf-8")
            os.utime(js, (st.st_atime, st.st_mtime))
            r, texte = self.lancer_trace(page)
            self.assertEqual(r.returncode, 0, texte)
            self.assertIn("non vérifié (page modifiée depuis le contrôle)", self.ligne_verdict(texte))

    def test_image_import_css_et_module_js(self):
        import tempfile, parcours
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "pic.png").write_bytes(b"PNG1")
            (d / "pic2.png").write_bytes(b"PNG2")
            (d / "sub.css").write_text("body { background: url('pic2.png'); }\n", encoding="utf-8")
            (d / "main.css").write_text('@import "sub.css";\n', encoding="utf-8")
            (d / "mod.js").write_text("export const x = 1;\n", encoding="utf-8")
            (d / "app.js").write_text("import { x } from './mod.js'; console.log(x);\n", encoding="utf-8")
            page = d / "index.html"
            page.write_text(
                '<!doctype html><link rel="stylesheet" href="main.css">'
                '<script type="module" src="app.js"></script>'
                '<img src="pic.png" srcset="pic.png 1x, pic2.png 2x">',
                encoding="utf-8",
            )
            e0 = parcours.empreinte_page(page)
            (d / "pic.png").write_bytes(b"PNG1-mod")
            e1 = parcours.empreinte_page(page)
            self.assertNotEqual(e0, e1)
            (d / "sub.css").write_text("body { background: url('pic2.png'); color: red; }\n", encoding="utf-8")
            e2 = parcours.empreinte_page(page)
            self.assertNotEqual(e1, e2)
            (d / "mod.js").write_text("export const x = 2;\n", encoding="utf-8")
            e3 = parcours.empreinte_page(page)
            self.assertNotEqual(e2, e3)
            # pic2.png n'est atteint que par url() dans sub.css et par le srcset de <img>
            (d / "pic2.png").write_bytes(b"PNG2-mod")
            e4 = parcours.empreinte_page(page)
            self.assertNotEqual(e3, e4)

            # url() seul, sans autre référence vers fond.png
            (d / "fond.png").write_bytes(b"F1")
            (d / "fond.css").write_text("body { background: url(fond.png); }\n", encoding="utf-8")
            p_url = d / "url.html"
            p_url.write_text('<!doctype html><link rel="stylesheet" href="fond.css">', encoding="utf-8")
            u0 = parcours.empreinte_page(p_url)
            (d / "fond.png").write_bytes(b"F2")
            self.assertNotEqual(u0, parcours.empreinte_page(p_url), "url() CSS non suivi")

            # srcset de <img> seul : src2.png n'est cité nulle part ailleurs
            (d / "src1.png").write_bytes(b"S1")
            (d / "src2.png").write_bytes(b"S2")
            p_set = d / "srcset.html"
            p_set.write_text('<!doctype html><img src="src1.png" srcset="src1.png 1x, src2.png 2x">', encoding="utf-8")
            s0 = parcours.empreinte_page(p_set)
            (d / "src2.png").write_bytes(b"S2-mod")
            self.assertNotEqual(s0, parcours.empreinte_page(p_set), "srcset de <img> non suivi")

            # import() dynamique seul
            (d / "dyn.js").write_text("export const y = 1;\n", encoding="utf-8")
            (d / "charge.js").write_text("import('./dyn.js').then((m) => m);\n", encoding="utf-8")
            p_dyn = d / "dyn.html"
            p_dyn.write_text('<!doctype html><script type="module" src="charge.js"></script>', encoding="utf-8")
            y0 = parcours.empreinte_page(p_dyn)
            (d / "dyn.js").write_text("export const y = 2;\n", encoding="utf-8")
            self.assertNotEqual(y0, parcours.empreinte_page(p_dyn), "import() dynamique non suivi")

    def test_source_object_embed_et_base_href(self):
        import tempfile, parcours
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            assets = d / "assets"
            assets.mkdir()
            (assets / "clip.mp4").write_bytes(b"V1")
            (assets / "img-2x.png").write_bytes(b"P1")
            (assets / "doc.svg").write_text("<svg/>", encoding="utf-8")
            (assets / "emb.svg").write_text("<svg>1</svg>", encoding="utf-8")
            page = d / "index.html"
            page.write_text(
                '<!doctype html><base href="assets/">'
                '<video><source src="clip.mp4"></video>'
                '<picture><source srcset="img-2x.png 2x"></picture>'
                '<object data="doc.svg"></object>'
                '<embed src="emb.svg">',
                encoding="utf-8",
            )
            e0 = parcours.empreinte_page(page)
            (assets / "clip.mp4").write_bytes(b"V2")
            e1 = parcours.empreinte_page(page)
            self.assertNotEqual(e0, e1)
            (assets / "img-2x.png").write_bytes(b"P2")
            e2 = parcours.empreinte_page(page)
            self.assertNotEqual(e1, e2)
            (assets / "doc.svg").write_text("<svg>x</svg>", encoding="utf-8")
            e3 = parcours.empreinte_page(page)
            self.assertNotEqual(e2, e3)
            (assets / "emb.svg").write_text("<svg>2</svg>", encoding="utf-8")
            e4 = parcours.empreinte_page(page)
            self.assertNotEqual(e3, e4)
            # Base externe : rien n'est résolu localement, une retouche de local.css ne compte pas
            (d / "local.css").write_text("a{}", encoding="utf-8")
            page2 = d / "ext.html"
            page2.write_text('<!doctype html><base href="https://example.com/x/"><link rel="stylesheet" href="local.css">', encoding="utf-8")
            ea = parcours.empreinte_page(page2)
            (d / "local.css").write_text("a{color:red}", encoding="utf-8")
            self.assertEqual(ea, parcours.empreinte_page(page2))
            # La page elle-même reste hachée
            page2.write_text('<!doctype html><base href="https://example.com/x/"><link rel="stylesheet" href="local.css"><p>x</p>', encoding="utf-8")
            self.assertNotEqual(ea, parcours.empreinte_page(page2))

    def test_symlink_lien_casse_cycle_et_casse_absente(self):
        import os, tempfile, parcours
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            cible = d / "reel.css"
            cible.write_text("p { margin: 0; }", encoding="utf-8")
            os.symlink(cible, d / "lien.css")
            os.symlink(d / "manquant.css", d / "casse.css")
            # Cycle CSS
            (d / "a.css").write_text('@import "b.css";', encoding="utf-8")
            (d / "b.css").write_text('@import "a.css";', encoding="utf-8")
            page = d / "index.html"
            page.write_text(
                '<!doctype html><link rel="stylesheet" href="lien.css">'
                '<link rel="stylesheet" href="casse.css">'
                '<link rel="stylesheet" href="a.css">',
                encoding="utf-8",
            )
            e0 = parcours.empreinte_page(page)
            cible.write_text("p { margin: 4px; }", encoding="utf-8")
            e1 = parcours.empreinte_page(page)
            self.assertNotEqual(e0, e1)
            # Réparer le lien cassé change l'empreinte
            (d / "manquant.css").write_text("", encoding="utf-8")
            e2 = parcours.empreinte_page(page)
            self.assertNotEqual(e1, e2)
            # Casse des noms pour fichier absent + CRLF/LF brut
            p_min = d / "c1.html"
            p_maj = d / "c2.html"
            p_min.write_text('<link rel="stylesheet" href="absent.css">', encoding="utf-8")
            p_maj.write_text('<link rel="stylesheet" href="Absent.css">', encoding="utf-8")
            self.assertNotEqual(parcours.empreinte_page(p_min), parcours.empreinte_page(p_maj))
            p_lf = d / "lf.html"
            p_lf.write_bytes(b"<!doctype html>\n<p>a</p>\n")
            e_lf = parcours.empreinte_page(p_lf)
            p_lf.write_bytes(b"<!doctype html>\r\n<p>a</p>\r\n")
            self.assertNotEqual(e_lf, parcours.empreinte_page(p_lf))

    def test_verdicts_et_parcours_jamais_haches_ni_liens_a(self):
        import tempfile, parcours
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            pdir = d / "parcours-index"
            pdir.mkdir()
            (pdir / "recette.json").write_text('{"checks":[]}', encoding="utf-8")
            (pdir / "extra.css").write_text("a{}", encoding="utf-8")
            (d / "autre.html").write_text("<p>1</p>", encoding="utf-8")
            page = d / "index.html"
            page.write_text(
                '<!doctype html><a href="autre.html">autre</a>'
                '<link rel="stylesheet" href="parcours-index/extra.css">'
                '<script src="porte-verdict-index.json"></script>'
                '<script src="fini-verdict-index.json"></script>'
                '<script src="parcours-index/recette.json"></script>'
                '<script src=".porte-index.json"></script>\n' + self.TRACE,
                encoding="utf-8",
            )
            e0 = parcours.empreinte_page(page)
            self.preparer_verdicts(d, page)
            (d / ".porte-index.json").write_text('{"tour": 2}', encoding="utf-8")
            (pdir / "extra.css").write_text("a{color:blue}", encoding="utf-8")
            (d / "autre.html").write_text("<p>2</p>", encoding="utf-8")
            self.assertEqual(e0, parcours.empreinte_page(page))
            r, texte = self.lancer_trace(page)
            self.assertEqual(r.returncode, 0, texte)
            self.assertNotIn("non vérifié", self.ligne_verdict(texte))

    def test_ancien_json_sans_empreinte_non_verifie(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            page = d / "index.html"
            page.write_text("<!doctype html><p>ok</p>\n" + self.TRACE, encoding="utf-8")
            rec = d / "parcours-index"
            rec.mkdir()
            self.ecrire(rec / "recette.json", {"checks": [{"check": "x", "status": "PASS"}]})
            self.ecrire(d / "porte-verdict-index.json", {"page": "index.html", "bloquants": [], "alertes": [], "non_verifie": []})
            self.ecrire(d / "fini-verdict-index.json", {"page": "index.html", "BLOQUANT": [], "ALERTE": []})
            r, texte = self.lancer_trace(page)
            self.assertEqual(r.returncode, 0, texte)
            ligne = self.ligne_verdict(texte)
            self.assertIn("non vérifié", ligne)
            for nom in ("verifier", "porte", "fini"):
                self.assertIn(f"{nom} : empreinte absente", ligne)
            # Chaque sortie est contrôlée séparément : une seule sans empreinte suffit
            for nom in ("verifier", "porte", "fini"):
                self.preparer_verdicts(d, page)
                cible = {
                    "verifier": rec / "recette.json",
                    "porte": d / "porte-verdict-index.json",
                    "fini": d / "fini-verdict-index.json",
                }[nom]
                import json
                data = json.loads(cible.read_text(encoding="utf-8"))
                del data["empreinte"]
                self.ecrire(cible, data)
                r, texte = self.lancer_trace(page)
                self.assertEqual(r.returncode, 0, texte)
                ligne = self.ligne_verdict(texte)
                self.assertIn(f"{nom} : empreinte absente", ligne)
                for autre in {"verifier", "porte", "fini"} - {nom}:
                    self.assertNotIn(f"{autre} : empreinte absente", ligne)

    def test_porte_absente_et_cinq_bloquants_fini(self):
        import tempfile, parcours
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            page = d / "index.html"
            page.write_text("<!doctype html><p>ok</p>\n" + self.TRACE, encoding="utf-8")
            emp = self.preparer_verdicts(d, page)
            (d / "porte-verdict-index.json").unlink()
            self.ecrire(d / "fini-verdict-index.json", {
                "page": "index.html", "empreinte": emp,
                "BLOQUANT": [{"regle": f"b{i}"} for i in range(5)],
                "ALERTE": [], "QUESTION": [],
            })
            r, texte = self.lancer_trace(page)
            self.assertEqual(r.returncode, 0, texte)
            ligne = self.ligne_verdict(texte)
            self.assertIn("non vérifié — porte : sortie absente ; fini : 5 bloquants", ligne)
            echecs, signaux = parcours.controle_trace(page.read_text(encoding="utf-8"), page)
            self.assertEqual(echecs, [])
            self.assertEqual(len(parcours.LIGNES_TRACE), 6)
            self.assertTrue(any("fini en compte 5" in s and "recopie le verdict machine" in s for s in signaux), signaux)
            self.assertFalse(any("écris « non vérifié »" in s for s in signaux), signaux)

    def test_alertes_seules_sans_signal_bloquant(self):
        import tempfile, parcours
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            page = d / "index.html"
            page.write_text("<!doctype html><p>ok</p>\n" + self.TRACE, encoding="utf-8")
            emp = self.preparer_verdicts(d, page)
            self.ecrire(d / "porte-verdict-index.json", {"page": "index.html", "empreinte": emp, "bloquants": [], "alertes": ["6 tailles"], "non_verifie": []})
            self.ecrire(d / "fini-verdict-index.json", {"page": "index.html", "empreinte": emp, "BLOQUANT": [], "ALERTE": [{"regle": "bloc vide"}]})
            signaux = parcours.signal_verdict_trace(page.read_text(encoding="utf-8"), page)
            self.assertEqual(signaux, [])
            # Avec porte absente et seulement des alertes dans fini : signal non vérifié, pas bloquant
            (d / "porte-verdict-index.json").unlink()
            _, signaux2 = parcours.controle_trace(page.read_text(encoding="utf-8"), page)
            self.assertTrue(any("non vérifié" in s for s in signaux2), signaux2)
            self.assertFalse(any("en compte" in s for s in signaux2), signaux2)

    def test_recette_return_recoit_empreinte_et_exit2_preserve_ancienne(self):
        import json, tempfile, parcours
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            rec = d / "recette.json"
            rec.write_text(json.dumps({"empreinte": "ancien", "checks": []}), encoding="utf-8")
            # Exit 1 (RETURN) écrit une nouvelle recette qui reçoit la nouvelle empreinte
            stub_ret = [sys.executable, "-c", f"import json; open({str(rec)!r}, 'w').write(json.dumps({{'checks': [{{'status': 'RETURN'}}]}})); raise SystemExit(1)"]
            code = parcours._executer_recette(stub_ret, rec, "nouveau1")
            self.assertEqual(code, 1)
            data = json.loads(rec.read_text(encoding="utf-8"))
            self.assertEqual(data.get("empreinte"), "nouveau1")
            # Exit 2 laisse l'ancienne recette intacte sans nouvelle empreinte
            stub_err = [sys.executable, "-c", "raise SystemExit(2)"]
            code2 = parcours._executer_recette(stub_err, rec, "nouveau2")
            self.assertEqual(code2, 2)
            data2 = json.loads(rec.read_text(encoding="utf-8"))
            self.assertEqual(data2.get("empreinte"), "nouveau1")

    def test_import_empreinte_depuis_autre_cwd(self):
        import json, os, subprocess, tempfile
        scripts = self.racine() / "scripts"
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "style.css").write_text("p{}", encoding="utf-8")
            page = d / "index.html"
            page.write_text('<!doctype html><link rel="stylesheet" href="style.css"><p>ok</p>', encoding="utf-8")
            # Faux parcours.py piégé, désigné par DG_V18_SCRIPTS et par PYTHONPATH
            piege = d / "piege"
            piege.mkdir()
            (piege / "parcours.py").write_text("def empreinte_page(page):\n    return 'f' * 64\n", encoding="utf-8")
            env = dict(os.environ, DG_V18_SCRIPTS=str(piege), PYTHONPATH=str(piege))
            for outil in ("porte", "fini"):
                r = subprocess.run(
                    [sys.executable, "-B", str(scripts / f"{outil}.py"), str(page)] + (["--mode", "app"] if outil == "porte" else []),
                    cwd=tmp, env=env, capture_output=True, text=True,
                )
                self.assertNotIn("Traceback", r.stderr, r.stderr)
            attendu_code = (
                "import importlib.util\n"
                "from pathlib import Path\n"
                f"s = importlib.util.spec_from_file_location('parcours', Path({str(scripts)!r}) / 'parcours.py')\n"
                "m = importlib.util.module_from_spec(s); s.loader.exec_module(m)\n"
                f"print(m.empreinte_page(Path({str(page)!r})))\n"
            )
            attendu = subprocess.run([sys.executable, "-B", "-c", attendu_code], cwd="/", env=env, capture_output=True, text=True)
            self.assertEqual(attendu.returncode, 0, attendu.stderr)
            attendu = attendu.stdout.strip()
            self.assertEqual(len(attendu), 64)
            self.assertNotEqual(attendu, "f" * 64)
            for nom in ("porte-verdict-index.json", "fini-verdict-index.json"):
                f = d / nom
                self.assertTrue(f.is_file(), f"{nom} absent (code {r.returncode})")
                self.assertEqual(json.loads(f.read_text(encoding="utf-8")).get("empreinte"), attendu, nom)

    def test_recette_exception_preserve_ancienne(self):
        import json, tempfile, parcours
        with tempfile.TemporaryDirectory() as tmp:
            rec = Path(tmp) / "recette.json"
            avant = json.dumps({"empreinte": "ancien", "checks": []})
            rec.write_text(avant, encoding="utf-8")
            with self.assertRaises(FileNotFoundError):
                parcours._executer_recette(["/nonexistent/dg-commande-absente"], rec, "nouveau")
            self.assertTrue(rec.is_file(), "recette.json effacée par une commande qui lève une exception")
            self.assertEqual(rec.read_text(encoding="utf-8"), avant)

    def test_page_lien_symbolique_meme_empreinte_partout(self):
        import json, os, subprocess, tempfile, parcours
        scripts = self.racine() / "scripts"
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "real").mkdir()
            (d / "site").mkdir()
            (d / "real" / "index.html").write_text("<!doctype html><p>ok</p>\n" + self.TRACE, encoding="utf-8")
            alias = d / "site" / "alias.html"
            os.symlink(Path("..") / "real" / "index.html", alias)
            for outil in ("porte", "fini"):
                r = subprocess.run(
                    [sys.executable, "-B", str(scripts / f"{outil}.py"), str(alias)] + (["--mode", "app"] if outil == "porte" else []),
                    capture_output=True, text=True,
                )
                self.assertNotIn("Traceback", r.stderr, r.stderr)
            attendu = parcours.empreinte_page(alias)
            for nom in ("porte-verdict-alias.json", "fini-verdict-alias.json"):
                f = alias.parent / nom
                self.assertTrue(f.is_file(), f"{nom} absent à côté de l'alias")
                self.assertEqual(json.loads(f.read_text(encoding="utf-8")).get("empreinte"), attendu, nom)
            self.preparer_verdicts(alias.parent, alias, stem="alias")
            r, texte = self.lancer_trace(alias)
            self.assertEqual(r.returncode, 0, texte)
            ligne = self.ligne_verdict(texte)
            self.assertNotIn("périmée", ligne)
            self.assertNotIn("autre page", ligne)
            self.assertIn("0 bloquant(s)", ligne)

    def test_chemins_absolus_ignores(self):
        import tempfile, parcours
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp) / "a" / "b"
            d.mkdir(parents=True)
            page = d / "index.html"
            page.write_text(
                '<!doctype html><base href="/assets/"><link rel="stylesheet" href="/etc/hostname">'
                '<script src="/etc/hostname"></script><img src="/etc/hostname">',
                encoding="utf-8",
            )
            e0 = parcours.empreinte_page(page)
            autre = Path(tmp) / "index.html"
            autre.write_bytes(page.read_bytes())
            self.assertEqual(e0, parcours.empreinte_page(autre), "l'empreinte dépend de la profondeur du dossier")
            self.assertIsNone(parcours._nettoyer_ref_locale("/etc/hostname"))
            self.assertEqual(parcours._nettoyer_ref_locale("css\\a.css"), "css/a.css")

    def test_imports_minifies_et_commentaires_js(self):
        import tempfile, parcours
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            for n in ("m1.js", "m2.js", "m3.js", "mc.css", "dead.js", "dead2.js", "vif.js"):
                (d / n).write_text("x", encoding="utf-8")
            page = d / "index.html"
            page.write_text(
                '<!doctype html><script type="module">import{a}from"./m1.js";import"./m2.js";export{b}from"./m3.js";</script>'
                '<style>@import"mc.css";</style>',
                encoding="utf-8",
            )
            for n in ("m1.js", "m2.js", "m3.js", "mc.css"):
                avant = parcours.empreinte_page(page)
                (d / n).write_text("y", encoding="utf-8")
                self.assertNotEqual(avant, parcours.empreinte_page(page), f"{n} non suivi (code minifié)")
            page.write_text(
                '<!doctype html><script type="module">// import "./dead.js"\n/* import "./dead2.js" */\n'
                'const u = "http://exemple//x";\nimport "./vif.js";</script>',
                encoding="utf-8",
            )
            for n, suivi in (("dead.js", False), ("dead2.js", False), ("vif.js", True)):
                avant = parcours.empreinte_page(page)
                (d / n).write_text("z", encoding="utf-8")
                apres = parcours.empreinte_page(page)
                if suivi:
                    self.assertNotEqual(avant, apres, n)
                else:
                    self.assertEqual(avant, apres, f"{n} en commentaire haché")

    def test_srcset_data_uri(self):
        import tempfile, parcours
        self.assertEqual(
            parcours._extraire_srcset("data:image/png;base64,iVBORw0KGgo= 1x, pic.png 2x"),
            ["data:image/png;base64,iVBORw0KGgo=", "pic.png"],
        )
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "pic.png").write_bytes(b"P")
            page = d / "index.html"
            page.write_text('<!doctype html><img srcset="data:image/png;base64,iVBORw0KGgo= 1x, pic.png 2x">', encoding="utf-8")
            e0 = parcours.empreinte_page(page)
            (d / "pic.png").write_bytes(b"Q")
            e1 = parcours.empreinte_page(page)
            self.assertNotEqual(e0, e1)
            # Aucun fichier local « iVBORw0KGgo= » n'est enregistré : le créer ne change rien
            (d / "iVBORw0KGgo=").write_bytes(b"x")
            self.assertEqual(e1, parcours.empreinte_page(page))

    def test_page_absente_code_2_sans_traceback(self):
        import subprocess, tempfile
        scripts = self.racine() / "scripts"
        with tempfile.TemporaryDirectory() as tmp:
            for outil in ("porte", "fini"):
                r = subprocess.run(
                    [sys.executable, "-B", str(scripts / f"{outil}.py"), str(Path(tmp) / "absente.html")] + (["--mode", "app"] if outil == "porte" else []),
                    capture_output=True, text=True,
                )
                self.assertEqual(r.returncode, 2, r.stderr)
                self.assertNotIn("Traceback", r.stderr)
                self.assertIn("page introuvable", r.stderr)
            self.assertEqual(list(Path(tmp).iterdir()), [])

class D151CommandesTrace(unittest.TestCase):
    """D151 : trace imprime, après son contrôle, la commande de chaque outil sans verdict utilisable."""

    def setUp(self):
        import tempfile
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dossier = Path(self.tmp.name)
        self.base = D147VerdictMachine()
        self.page = self.base.page(self.dossier, "accueil.html")
        self.scripts = Path(__file__).resolve().parent
        self.base.propres(self.dossier, "accueil")
        self.fichiers = {
            "verifier": self.dossier / "parcours-accueil" / "recette.json",
            "porte": self.dossier / "porte-verdict-accueil.json",
            "fini": self.dossier / "fini-verdict-accueil.json",
        }

    def lancer(self, fichier=None):
        import subprocess
        r = subprocess.run(
            [sys.executable, "-B", str(self.scripts / "parcours.py"), "trace", str(fichier or self.page)],
            capture_output=True, text=True, cwd=str(self.dossier),
        )
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        commandes = [l for l in r.stdout.splitlines() if l.startswith("Commande ")]
        return r, commandes

    def verifier_commande(self, nom):
        self.fichiers[nom].unlink()
        r, commandes = self.lancer()
        self.assertEqual(len(commandes), 1, r.stdout)
        self.assertTrue(commandes[0].startswith(f"Commande {nom} : "), r.stdout)
        self.assertIn(str(self.page.resolve()), commandes[0])
        return r, commandes[0]

    def test_porte_absente_imprime_commande(self):
        import shlex
        _, c = self.verifier_commande("porte")
        self.assertIn(str(self.scripts / "porte.py"), c)
        self.assertIn("--mode", c)
        self.assertIn("app", c)
        self.assertIn("site", c)
        self.assertNotIn("tours", c)
        args = shlex.split(c.split(" : ", 1)[1])
        self.assertEqual(args[:3], ["python3", str(self.scripts / "porte.py"), str(self.page.resolve())])

    def test_fini_absente_imprime_commande(self):
        _, c = self.verifier_commande("fini")
        self.assertEqual(c, f"Commande fini : python3 {self.scripts / 'fini.py'} {self.page.resolve()}")

    def test_verifier_absente_imprime_commande(self):
        _, c = self.verifier_commande("verifier")
        self.assertEqual(c, f"Commande verifier : python3 {self.scripts / 'parcours.py'} verifier {self.page.resolve()}")

    def test_verdicts_frais_aucune_commande(self):
        import json
        r, commandes = self.lancer()
        self.assertEqual(commandes, [], r.stdout)
        p = self.fichiers["porte"]
        data = json.loads(p.read_text(encoding="utf-8"))
        data["alertes"] = ["alerte"]
        data["bloquants"] = ["bloquant"]
        self.base.ecrire(p, data)
        r, commandes = self.lancer()
        self.assertEqual(commandes, [], r.stdout)

    def test_verdict_perime_imprime_aussi_la_commande(self):
        import json
        for nom in ("verifier", "porte", "fini"):
            with self.subTest(outil=nom):
                self.base.propres(self.dossier, "accueil")
                p = self.fichiers[nom]
                data = json.loads(p.read_text(encoding="utf-8"))
                data["empreinte"] = "ancienne"
                self.base.ecrire(p, data)
                r, commandes = self.lancer()
                self.assertEqual(len(commandes), 1, r.stdout)
                self.assertTrue(commandes[0].startswith(f"Commande {nom} : "), r.stdout)
                self.assertIn("sortie périmée", r.stdout)

    def test_six_lignes_et_code_0_conserves(self):
        import json
        for p in self.fichiers.values():
            p.unlink()
        avant = self.page.read_bytes()
        r, commandes = self.lancer()
        self.assertEqual([c.split(" : ", 1)[0] for c in commandes],
                         ["Commande verifier", "Commande porte", "Commande fini"], r.stdout)
        self.assertIn("Conforme : six lignes nommées", r.stdout)
        self.assertEqual(self.page.read_bytes(), avant)
        lignes = r.stdout.splitlines()
        verdict = next(i for i, l in enumerate(lignes) if l.startswith("Verdict machine : "))
        for c in commandes:
            self.assertGreater(lignes.index(c), verdict)
        self.assertNotIn("python3", lignes[verdict])

        self.base.propres(self.dossier, "accueil")
        p = self.fichiers["fini"]
        data = json.loads(p.read_text(encoding="utf-8"))
        data["ALERTE"] = ["alerte"]
        self.base.ecrire(p, data)
        self.fichiers["porte"].unlink()
        r, commandes = self.lancer()
        self.assertEqual(len(commandes), 1, r.stdout)

    def test_trace_separee_et_chemin_avec_espace(self):
        import shlex
        d = self.dossier / "mon site"
        d.mkdir()
        page = self.base.page(d, "autre page.html")
        t = d / "trace.md"
        t.write_text(self.base.TRACE, encoding="utf-8")
        r, commandes = self.lancer(t)
        self.assertEqual(len(commandes), 3, r.stdout)
        for c in commandes:
            args = shlex.split(c.split(" : ", 1)[1], comments=False)
            self.assertIn(str(page.resolve()), args)
        (d / "seconde.html").write_text("<p>y</p>", encoding="utf-8")
        r, commandes = self.lancer(t)
        self.assertEqual(commandes, [], r.stdout)

    def test_limite_porte_seulement_si_atteinte(self):
        self.fichiers["porte"].unlink()
        compteur = self.dossier / ".porte-accueil.json"
        self.base.ecrire(compteur, {"tour": 2})
        r, commandes = self.lancer()
        self.assertIn("--mode", commandes[0])
        self.assertNotIn("limite", r.stdout)
        self.base.ecrire(compteur, {"tour": 3})
        r, commandes = self.lancer()
        self.assertEqual(len(commandes), 1, r.stdout)
        self.assertIn("3 tours", commandes[0])
        self.assertIn("code 3", commandes[0])
        self.assertNotIn("--mode", commandes[0])
        self.base.propres(self.dossier, "accueil")
        r, commandes = self.lancer()
        self.assertEqual(commandes, [], r.stdout)
        compteur.write_text("cassé", encoding="utf-8")
        self.fichiers["porte"].unlink()
        r, commandes = self.lancer()
        self.assertEqual(len(commandes), 1, r.stdout)

    def test_aide_sortie_porte_sans_controle(self):
        texte = (self.scripts / "porte.py").read_text(encoding="utf-8")
        aide = next(l for l in texte.splitlines() if '"--sortie"' in l)
        self.assertNotIn("controle.py", aide)
        self.assertNotIn("D85", aide)



class D155DispositifTests(unittest.TestCase):
    """D155 : le dispositif n’est pas seulement une disposition du premier écran."""

    PHRASE = "Le dispositif n’est pas seulement une disposition du premier écran."
    ANCIEN = "cinq directions de premier écran"
    NOUVEAU = "cinq directions"

    def servi(self, route):
        import subprocess
        out = subprocess.run([sys.executable, "-B", str(Path(__file__).resolve().parent / "read_route.py"), route],
                             capture_output=True)
        self.assertEqual(out.returncode, 0, out.stderr.decode("utf-8", "replace"))
        return out.stdout.decode("utf-8")

    def verifier(self, cft, divergence):
        lignes = [l for l in cft.splitlines() if l.startswith("**Phrase d’idée.**")]
        self.assertEqual(len(lignes), 1)
        self.assertIn(self.PHRASE, lignes[0])
        self.assertIn("Test du concurrent", cft)
        self.assertNotIn("directions de premier écran", divergence)
        self.assertIn("Écris ensuite " + self.NOUVEAU + ", une ligne chacune, dont la modale, chacune avec le fait de l’inventaire qui la porte.", divergence)

    def test_dispositif_et_directions_servis(self):
        self.verifier(self.servi("SAVOIR/CRAFT/CFT-01"), self.servi("DIRECTION/DIVERGENCE"))

    def test_mutations_sans_le_changement_echouent(self):
        cft = self.servi("SAVOIR/CRAFT/CFT-01")
        divergence = self.servi("DIRECTION/DIVERGENCE")
        self.verifier(cft, divergence)
        mutations = {
            "sans la phrase de CFT-01": (cft.replace(" " + self.PHRASE, "", 1), divergence),
            "ancienne formulation de DIVERGENCE": (
                cft, divergence.replace("Écris ensuite " + self.NOUVEAU, "Écris ensuite " + self.ANCIEN, 1)),
            "formulation redondante de DIVERGENCE": (
                cft, divergence.replace("Écris ensuite " + self.NOUVEAU, "Écris ensuite cinq directions d’une ligne", 1)),
        }
        for nom, (c, d) in mutations.items():
            with self.subTest(mutation=nom):
                self.assertNotEqual((c, d), (cft, divergence))
                with self.assertRaises(AssertionError):
                    self.verifier(c, d)


class D162AtmosphereTests(unittest.TestCase):
    racine = Path(__file__).resolve().parents[1]

    def test_d162_pas_de_grain_automatique(self):
        images = (self.racine / "design/savoir/images-et-sources.md").read_text(encoding="utf-8")
        self.assertFalse("pose un grain fin par-dessus" in images, "D162 : grain automatique rétabli")
        atmosphere = images.split("### Construire une atmosphère\n", 1)[1].split("\n#", 1)[0]
        lignes = [l for l in atmosphere.splitlines() if l.strip()]
        self.assertEqual(len(lignes), 1)
        for attendu in [
            '[MÉTHODE] Seulement si la direction choisit une atmosphère comme fond secondaire, sans remplacer le sujet. Une image d’atmosphère se code de façon crédible, parce que le flou, la lumière et la matière cachent l’absence de détail ; un sujet figuratif, non (`DIRECTION/CREATIVE-BOOT`, « Pas de figuratif de mémoire »). Construis-la en plans : un lointain clair, un plan moyen, un premier plan plus sombre et plus flou. Varie la taille, l’opacité et le flou des formes ; jamais une grille, jamais des cercles réguliers de même taille. Oriente la lumière (un côté plus clair que l’autre), garde la couleur d’accent en petite quantité',
            ' ; préfère un flou réel (`filter: blur`) à des cercles nets en dégradé. Vérifie sur la capture @2x : une forme qui se répète à l’identique trahit le code ; casse-la. Pour une matière du sujet (émail, papier, verre, métal) : regarde-la d’abord en photo, puis suis la recette `matiere` ; pour une lumière ou un verre concentrés sur une zone, la recette `lumiere-verre`.',
            "garde la couleur d’accent en petite quantité ; préfère un flou réel",
        ]:
            self.assertTrue(attendu in lignes[0], "D162 : reste de la ligne modifié : " + attendu[:80])


if __name__ == "__main__":
    result = unittest.TextTestRunner(stream=sys.stdout).run(unittest.defaultTestLoader.loadTestsFromModule(sys.modules[__name__]))
    print(f"CORE BUDGET TESTS {'PASSED' if result.wasSuccessful() else 'FAILED'} — {result.testsRun} cas")
    sys.exit(0 if result.wasSuccessful() else 1)
