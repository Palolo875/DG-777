#!/usr/bin/env python3
"""Sert une route par son code : seulement la section qui la porte.

Résolution, sans table ni registre :
1. le titre unique, dans les fichiers de règles (`agent/`, `design/`, `gouvernance/`, `maintenance/`), qui commence
   par le code (`## SAVOIR/TYPE — …`, ``### `ACTION/RUN-LITE` ``) ;
2. pour un sous-code X/Y/Z, le sous-titre qui commence par Z dans le bloc de X/Y (`### B1b — …`).
Deux titres pour un même code : « locator ambigu ». Les titres placés dans un bloc de code sont ignorés. Un bloc servi
exclut les sous-blocs qui portent leur propre code, servis séparément. Déplacer une section revient à déplacer son texte.
`CHANGELOG` sert la fiche de version (`maintenance/versions.md`).
Les identifiants structurels documentés (GRID/…, OBJECT/…, etc.) sont des raccourcis vers BIBLIOTHEQUE : titre exact,
ou section porteuse si l'identifiant est une ligne de table. Un identifiant absent, ambigu ou présent seulement dans un
bloc de code est refusé.

Recherche de routes par terme : `--trouver TERME` cherche le terme en mots entiers, avec ses alias
(synonymes et traductions stricts d'ALIAS_GROUPS), puis en correspondance partielle, puis mot à mot sur
une même ligne ; enfin, pour une phrase (« quelle police choisir », « le titre écrase la photo »), mot par mot avec
racines, alias et rapprochements de symptômes (SYMPTOM_GROUPS), les routes classées par la rareté des mots qu'elles
portent et par leur proximité sur une même ligne. Une ligne est rattachée à la sous-route la plus précise
(SAVOIR/CRAFT/CFT-03). Les routes sont classées et les premières affichées (`--tout` pour toutes). Quand la requête
nomme un sujet de la carte des sujets (guides, niveau 2), son propriétaire passe en tête.
La casse et les accents sont ignorés, pas le sens. `--sommaire [LOCATOR]` liste les routes et leur rôle,
ou les sous-sections d'une route. `--guides` ajoute les documents d'orientation
(guides, README racine, références de la skill), identifiés séparément. Les marqueurs internes sont exclus.
Aucun résultat ne prouve l'absence du savoir.

`--connexions [Cxx]` expose un sommaire ou une connexion située (`design/savoir/connexions.md`),
avec ses sources résolues et la révision propriétaire. Aucun classement,
diagnostic, choix de pertinence ou génération de snapshot n'est automatisé.
"""
from __future__ import annotations

import argparse
import os
import math
import re
import sys
sys.dont_write_bytecode = True  # les imports entre outils n’écrivent rien dans le paquet
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

FAMILLES = ("DIRECTION", "ACTION", "SAVOIR", "BIBLIOTHEQUE")
PREFIXES = FAMILLES + ("CHANGELOG",)
STRUCTURE_KINDS = ("SUPPORT", "GRID", "SCENE", "OBJECT", "MICRO", "MODIFIER", "LAYER")
STRUCTURE_PARENTS = {kind: ("COMPONENTS" if kind == "LAYER" else kind) for kind in STRUCTURE_KINDS}
HEADING_LOCATOR = re.compile(rf"^#+\s+`?((?:{'|'.join(FAMILLES)})/[A-Za-z0-9_\-]+)`?(?=\s|$)")
CONNECTION_FIELDS = ("Condition et décision", "Sources", "Intervention et effet attendu",
                     "Contre-indication et alternative", "Moyens et limites", "Observation et réexamen")
CONNECTION_HEADING = re.compile(r"^### (C[0-9]{2}) — (.+)$")
LIEN = re.compile(r"\[[^\]]+\]\(([^)\s]+)\)")
SOURCE_LOCATOR = re.compile(rf"(?:{'|'.join(PREFIXES)})(?:/[A-Z0-9_\-]+){{0,2}}")

# Fichiers de règles : tout Markdown de ces dossiers qui porte au moins un titre à code (`## SAVOIR/TYPE — …`).
# Aucun registre : déplacer une section revient à déplacer son texte ; le lecteur la retrouve par son titre.
DOSSIERS_REGLES = ("agent", "design", "gouvernance", "maintenance")
# Documents d'orientation lus par leur fichier : la carte des sujets, les connexions situées, la fiche de version.
CARTE_SUJETS = ROOT / "guides" / "2-comprendre.md"
CONNEXIONS = ROOT / "design" / "savoir" / "connexions.md"
VERSIONS = ROOT / "maintenance" / "versions.md"


class RouteError(Exception):
    """Échec de résolution gouverné."""


def fail(message: str) -> "NoReturn":
    raise SystemExit(f"ROUTE READ FAILED — {message}")


def non_code_lines(lines: list[str]):
    """(index, ligne) hors blocs clôturés ; caractère et longueur préservés."""
    fence = None
    for index, line in enumerate(lines):
        marker = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= fence[1] and not marker[2].strip():
                fence = None
            continue
        if marker and not (marker[1][0] == '`' and '`' in marker[2]):
            fence = (marker[1][0], len(marker[1]))
            continue
        yield index, line


def headings(lines: list[str]) -> list[tuple[int, int, str]]:
    """(index, niveau, ligne) des titres, hors blocs de code (F-RRT-001)."""
    found = []
    for index, line in non_code_lines(lines):
        if line.startswith("#"):
            level = len(line) - len(line.lstrip("#"))
            if level <= 6 and line[level:level + 1] in (" ", ""):
                found.append((index, level, line.strip()))
    return found


def heading_locator(heading: str) -> str | None:
    match = HEADING_LOCATOR.match(heading)
    return match.group(1) if match else None


def block_end(lines: list[str], heads: list[tuple[int, int, str]], start: int) -> int:
    level = next(lvl for idx, lvl, _ in heads if idx == start)
    return next((idx for idx, lvl, _ in heads if idx > start and lvl <= level), len(lines))


_INDEX: dict[tuple, list[tuple[Path, list[str], list[tuple[int, int, str]]]]] = {}


def _candidats() -> list[Path]:
    return sorted(p for d in DOSSIERS_REGLES for p in (ROOT / d).rglob("*.md") if p.is_file())


def index_regles() -> list[tuple[Path, list[str], list[tuple[int, int, str]]]]:
    """(fichier, lignes, titres) de chaque fichier de règles, dans l'ordre des chemins. Mémorisé tant que les fichiers
    des dossiers de règles sont inchangés."""
    candidats = _candidats()
    key = tuple((str(p), p.stat().st_mtime_ns, p.stat().st_size) for p in candidats)
    if key not in _INDEX:
        _INDEX.clear()
        out = []
        for path in candidats:
            lines = path.read_text(encoding="utf-8").splitlines()
            heads = headings(lines)
            if any(heading_locator(t) for _, _, t in heads):
                out.append((path, lines, heads))
        _INDEX[key] = out
    return _INDEX[key]


def regles() -> list[Path]:
    """Fichiers qui portent au moins une route."""
    return [path for path, _, _ in index_regles()]


def sources_normatives() -> list[Path]:
    """Les fichiers de règles : seuls lieux d'une règle servie par une route."""
    return regles()


def documents_orientation() -> list[Path]:
    """Guides et documents de maintenance lus par leur fichier ; ils orientent, ne créent aucune règle."""
    out = sorted((ROOT / "guides").glob("*.md")) + [CONNEXIONS, ROOT / "maintenance" / "README.md", VERSIONS]
    return [p for p in out if p.is_file()]


def fichiers_officiels() -> list[Path]:
    """Fichiers de règles, puis documents d'orientation, sans doublon."""
    seen, out = set(), []
    for path in regles() + documents_orientation():
        if path.resolve() not in seen:
            seen.add(path.resolve())
            out.append(path)
    return out


def blocs_de_route(lines: list[str], heads: list[tuple[int, int, str]]) -> list[tuple[int, int, str]]:
    """(début, fin, code) de chaque titre à code du fichier."""
    return [(i, block_end(lines, heads, i), heading_locator(t)) for i, _, t in heads if heading_locator(t)]


def familles(path: Path) -> set[str]:
    """Familles des routes dont le fichier porte un titre (`DIRECTION`, `SAVOIR`…)."""
    lines = path.read_text(encoding="utf-8").splitlines()
    return {code.split("/", 1)[0] for _, _, code in blocs_de_route(lines, headings(lines))}


def famille_de(path: Path, index: int) -> str | None:
    """Famille de la route la plus intérieure qui contient la ligne `index` du fichier ; None hors route."""
    lines = path.read_text(encoding="utf-8").splitlines()
    around = [(start, code) for start, end, code in blocs_de_route(lines, headings(lines)) if start <= index < end]
    return max(around)[1].split("/", 1)[0] if around else None


def famille(prefix: str) -> str:
    """Texte d'une famille construit à partir de ses routes : chaque bloc de route `PREFIX/…`, à sa place, fichier
    après fichier. CHANGELOG désigne la fiche de version et la maintenance (`maintenance/`)."""
    if prefix == "CHANGELOG":
        paths = [VERSIONS, ROOT / "maintenance" / "evolution.md"]
        return "\n".join(p.read_text(encoding="utf-8") for p in paths if p.is_file())
    if prefix not in FAMILLES:
        raise RouteError(f"famille inconnue : {prefix}")
    chunks = []
    for path, lines, heads in index_regles():
        kept = sorted({i for start, end, code in blocs_de_route(lines, heads) if code.startswith(prefix + "/")
                       for i in range(start, end)})
        if kept:
            chunks.append("\n".join(lines[i] for i in kept))
    return "\n".join(chunks)


def nom(path: Path) -> str:
    """Nom affiché : chemin relatif à la racine du paquet."""
    try:
        return path.resolve().relative_to(ROOT.resolve()).as_posix()
    except ValueError:
        return path.name


def _unique(candidates: list[int], lines: list[str], locator: str) -> int:
    if len(candidates) > 1:
        shown = " | ".join(lines[i].strip() for i in candidates)
        raise RouteError(f"locator ambigu : {locator} ; candidats : {shown}")
    return candidates[0]


def porteurs(locator: str, index=None) -> list[tuple[Path, list[str], int]]:
    """(fichier, lignes, index) de chaque titre qui commence par ce code, dans les fichiers de règles."""
    return [(path, lines, i) for path, lines, heads in (index or index_regles())
            for i, _, text in heads if heading_locator(text) == locator]


def ancre(lines: list[str], index: int) -> str:
    """Ancre d'un titre selon les règles de base de GitHub (minuscules, espaces, ponctuation, suffixe des titres répétés)."""
    seen: dict[str, int] = {}
    for i, _, title in headings(lines):
        title = re.sub(r"^#{1,6}\s+", "", title)
        title = re.sub(r"!?\[([^\]]+)\]\([^)]*\)", r"\1", title)
        title = re.sub(r"<[^>]+>", "", title)
        title = re.sub(r"`+([^`]+)`+", r"\1", title)
        for _ in range(3):
            title = re.sub(r"(\*\*|__|\*|_|~~)(.+?)\1", r"\2", title)
        base = "".join(c for c in title.strip().lower().replace(" ", "-")
                       if c.isalnum() or c in "-_" or unicodedata.category(c).startswith("M"))
        n = seen.get(base, 0)
        seen[base] = n + 1
        if i == index:
            return base if n == 0 else f"{base}-{n}"
    raise RouteError(f"titre absent à la ligne {index + 1}")


def liens_en_codes(text: str, depuis: Path) -> str:
    """Texte où chaque lien vers une section de règle devient son code entre accents graves : un contrôle lit les mêmes
    codes, que le texte humain cite la section par un lien ou par son code."""
    def sub(m: re.Match) -> str:
        cible = m.group(1)
        if "://" in cible or not (cible.partition("#")[0].endswith(".md")):
            return m.group(0)
        try:
            return f"`{code_du_lien(cible, depuis)}`"
        except RouteError:
            return m.group(0)
    return LIEN.sub(sub, text)


def code_du_lien(cible: str, depuis: Path) -> str:
    """Code de la section qu'un lien Markdown relatif désigne (`../design/savoir/typographie.md#…`)."""
    chemin, _, fragment = cible.partition("#")
    path = (depuis.parent / chemin).resolve()
    if path == VERSIONS.resolve():
        return "CHANGELOG"
    if not path.is_file():
        raise RouteError(f"lien vers un fichier absent : {cible}")
    lines = path.read_text(encoding="utf-8").splitlines()
    index = next((i for i, _, _ in headings(lines) if ancre(lines, i) == fragment), None)
    if index is None:
        raise RouteError(f"ancre introuvable : {cible}")
    for path_, idx, code in route_heads():
        if path_ == path and idx == index:
            return code
    raise RouteError(f"le lien ne désigne pas une route : {cible}")


def parse_connections(text: str) -> tuple[str, dict[str, dict[str, str]]]:
    """Index dérivé : une révision et des entrées explicites, sans inférence de pertinence."""
    lines = text.splitlines()
    heads = headings(lines)
    starts = [i for i, _, h in heads if h == "## Connexions situées"]
    if len(starts) != 1:
        raise RouteError("index des connexions situé absent ou multiple")
    start, end = starts[0], block_end(lines, heads, starts[0])
    child_heads = [(i, h) for i, level, h in heads if start < i < end and level == 3]
    intro_end = child_heads[0][0] if child_heads else end
    revisions = re.findall(r"^\*\*Base de sources :\*\* `([^`]+)`\.$", "\n".join(lines[start:intro_end]), re.M)
    if len(revisions) != 1:
        raise RouteError("révision de l’index absente ou multiple")
    entries: dict[str, dict[str, str]] = {}
    for index, heading in child_heads:
        match = CONNECTION_HEADING.fullmatch(heading)
        if not match:
            if heading.startswith("### C"):
                raise RouteError(f"identifiant de connexion mal formé : {heading}")
            continue
        key, title = match.groups()
        if key in entries:
            raise RouteError(f"connexion en double : {key}")
        body = "\n".join(lines[index + 1:block_end(lines, heads, index)]).strip()
        fields: dict[str, str] = {}
        matches = list(re.finditer(r"^\*\*([^*\n]+)\.\*\*\s*", body, re.M))
        for number, field in enumerate(matches):
            name = field.group(1)
            if name not in CONNECTION_FIELDS or name in fields:
                raise RouteError(f"champ inconnu ou répété dans {key} : {name}")
            next_start = matches[number + 1].start() if number + 1 < len(matches) else len(body)
            fields[name] = body[field.end():next_start].strip()
        missing = [name for name in CONNECTION_FIELDS if not fields.get(name)]
        if missing:
            raise RouteError(f"connexion {key} incomplète : {', '.join(missing)}")
        locators = re.findall(r"`([^`]+)`", fields["Sources"])
        if not locators or any(not SOURCE_LOCATOR.fullmatch(value) for value in locators):
            raise RouteError(f"sources de connexion absentes ou non propriétaires : {key}")
        if len(locators) != len(set(locators)):
            raise RouteError(f"source répétée dans {key}")
        entries[key] = {"title": title, "body": body, **fields}
    if not entries:
        raise RouteError("index des connexions vide")
    return revisions[0], entries


def connection_sources(entry: dict[str, str]) -> list[tuple[str, Path, int, str]]:
    """Retourne les propriétaires retrouvables ; aucune lecture sémantique automatique."""
    sources = []
    for locator in re.findall(r"`([^`]+)`", entry["Sources"]):
        if locator in FAMILLES:
            raise RouteError(f"source trop large : {locator} désigne une famille, pas une section")
        path, lines, index = resolve(locator)
        sources.append((locator, path, index + 1, lines[index]))
    return sources


def connections(text: str | None = None) -> tuple[str, dict[str, dict[str, str]]]:
    """Refuse un index périmé ou non résolu avant de l’exposer."""
    if text is None:
        if not CONNEXIONS.is_file():
            raise RouteError(f"connexions absentes : {nom(CONNEXIONS)}")
        text = CONNEXIONS.read_text(encoding="utf-8")
    revision, entries = parse_connections(text)
    if not VERSIONS.is_file():
        raise RouteError("fiche de version absente : maintenance/versions.md")
    versions = re.findall(r"^\*\*Révision :\*\*\s*`([^`]+)`", VERSIONS.read_text(encoding="utf-8"), re.M)
    if len(versions) != 1 or revision != versions[0]:
        raise RouteError("révision des connexions différente de la fiche de version ; réexaminer les sources")
    for entry in entries.values():
        connection_sources(entry)
    return revision, entries


def resolve(locator: str, index=None) -> tuple[Path, list[str], int]:
    """Renvoie (fichier, lignes, index du titre servi). Sans table : (1) le titre unique qui commence par le code,
    dans les fichiers de règles ; (2) pour `X/Y/Z`, le sous-titre qui commence par Z dans le bloc de `X/Y`.
    `index` (forme d'index_regles) remplace les fichiers de règles, pour un témoin."""
    locator = locator.strip()
    if locator == "CHANGELOG":
        if not VERSIONS.is_file():
            raise RouteError("fiche de version absente : maintenance/versions.md")
        lines = VERSIONS.read_text(encoding="utf-8").splitlines()
        titles = [i for i, level, _ in headings(lines) if level == 1]
        return VERSIONS, lines, _unique(titles, lines, locator)
    parts = locator.split("/")
    if len(parts) == 2 and parts[0] in STRUCTURE_PARENTS:
        locator = f"BIBLIOTHEQUE/{STRUCTURE_PARENTS[parts[0]]}/{parts[1]}"
    elif len(parts) == 3 and parts[0] == "BIBLIOTHEQUE" and parts[1] in STRUCTURE_PARENTS:
        locator = f"BIBLIOTHEQUE/{STRUCTURE_PARENTS[parts[1]]}/{parts[2]}"
    if locator.split("/", 1)[0] not in FAMILLES or locator.count("/") < 1:
        raise RouteError(f"locator inconnu : {locator}")
    carriers = porteurs(locator, index)  # 1. titre qui commence par le code
    if len(carriers) > 1:
        raise RouteError(f"locator ambigu : {locator} porté par " + ", ".join(f"{nom(p)}:{i + 1}" for p, _, i in carriers))
    if carriers:
        return carriers[0]
    parent, _, leaf = locator.rpartition("/")
    if parent.count("/") >= 1:  # 2. sous-locator X/Y/Z
        path, lines, parent_index = resolve(parent, index)
        heads = headings(lines)
        end = block_end(lines, heads, parent_index)
        kind = next((k for k, p in STRUCTURE_PARENTS.items() if parent == f"BIBLIOTHEQUE/{p}"), None)
        structure_id = f"{kind}/{leaf}"
        names = [leaf, structure_id] if kind else [leaf]
        pattern = re.compile(rf"^#+\s+`?(?:{'|'.join(re.escape(n) for n in names)})`?(?=\s|$)")
        sub = [idx for idx, _, text in heads if parent_index < idx < end and pattern.match(text)]
        if sub:
            return path, lines, _unique(sub, lines, locator)
        if kind:
            # Les objets et micro-interfaces sont parfois des lignes, pas des titres.
            # Renvoyer alors leur section porteuse, sans inventer un sous-bloc.
            row_pattern = re.compile(rf"^\s*\|\s*`{re.escape(structure_id)}`\s*\|")
            rows = [i for i, line in non_code_lines(lines) if parent_index < i < end and row_pattern.match(line)]
            if len(rows) > 1:
                raise RouteError(f"identifiant structurel ambigu : {structure_id}")
            if rows:
                return path, lines, parent_index
    raise RouteError(f"locator inconnu : {locator}")


def non_utf8(root: Path) -> list[str]:
    """Fichiers Markdown du package illisibles en UTF-8, nommés avant toute lecture."""
    bad = []
    for path in sorted(root.rglob("*.md")):
        if any(part in {".build", "dist", "__pycache__", ".git", ".dist.previous"} for part in path.relative_to(root).parts):
            continue
        try:
            path.read_bytes().decode("utf-8")
        except UnicodeDecodeError as exc:
            bad.append(f"{path.relative_to(root)} (octet {exc.start})")
    return bad


CONCEPT_MARKER = re.compile(r"^\s*<!-- (?:concept:[A-Z0-9\-]+|(?:noyau|différé):(?:début|fin) [A-Z0-9\-]+) -->\s*$")


def served_lines(lines: list[str], index: int) -> list[tuple[int, str]]:
    """(index source, texte servi), avec les mêmes exclusions pour lecture et recherche."""
    heads = headings(lines)
    titles = {idx: text for idx, _, text in heads}
    end = block_end(lines, heads, index)
    served, skip_until = [], -1
    for i in range(index, end):
        if i < skip_until:
            continue
        head = titles.get(i)
        own = heading_locator(head) if head and i != index else None
        if own:
            served.append((i, f"> `{own}` : servi séparément"))
            skip_until = block_end(lines, heads, i)
            continue
        if CONCEPT_MARKER.match(lines[i]):
            continue
        served.append((i, lines[i]))
    return served


def extract(lines: list[str], index: int) -> list[str]:
    """Bloc du titre servi, sans les sous-blocs porteurs de leur propre locator."""
    return [text for _, text in served_lines(lines, index)]


CORE_START = re.compile(r"^\s*<!-- noyau:début ([A-Z0-9\-]+) -->\s*$")
CORE_END = re.compile(r"^\s*<!-- noyau:fin ([A-Z0-9\-]+) -->\s*$")


def core_blocks(lines: list[str]) -> dict[int, str]:
    """Index des seuls blocs dont le texte complet est réellement dans la skill.

    Un marqueur source ne prouve pas que le bloc a été chargé. Sans skill, ou si
    son texte est périmé, le lecteur sert le texte propriétaire en entier.
    """
    compiled = ""
    for skill in (ROOT / "SKILL.md",):
        if skill.is_file():
            text = skill.read_text(encoding="utf-8")
            begin, end = text.find("<!-- noyau:compilé début -->"), text.find("<!-- noyau:compilé fin -->")
            if 0 <= begin < end:
                compiled = text[begin:end]
            break
    block_of, current, positions = {}, None, []
    for i, line in enumerate(lines):
        start, end = CORE_START.match(line), CORE_END.match(line)
        if start:
            current = start.group(1)
            positions = []
        elif end:
            if current == end.group(1):
                body = "\n".join(lines[k] for k in positions if not CONCEPT_MARKER.match(lines[k])).strip()
                if body and body in compiled:
                    block_of.update((k, current) for k in positions)
            current = None
        elif current:
            positions.append(i)
    return block_of


def mode_row(mode: str) -> list[str]:
    """Vue d'une seule ligne de CHARGE, sans classification ni règle concurrente."""
    _, lines, index = resolve("DIRECTION/CHARGE")
    served = extract(lines, index)
    header = [line for line in served if line.startswith("| Mode |")]
    rows = [line for line in served if line.startswith(f"| **{mode}** |")]
    if len(header) != 1 or len(rows) != 1:
        raise RouteError(f"table de chargement ambiguë ou incomplète pour {mode}")
    return [header[0], "|---|---|---|", rows[0]]


def marqueurs_de_vague(texte: str) -> dict:
    """Liste datée des marqueurs de vague (`SAVOIR/TOOLS/CONVERGENCE`) : ligne « [VEILLE AAAA-MM] **Marqueurs de vague** »,
    écrite « Vague N : a, b, c. », puis son échéance de revue. Seule lecture de cette liste : la commande de regard et le
    validateur de la carte passent par elle."""
    ligne = next((l for l in texte.splitlines() if l.startswith("[VEILLE ") and "**Marqueurs de vague**" in l), "")
    marqueurs = [{"vague": vague, "nom": nom.strip()}
                 for vague, liste in re.findall(r"Vague (\d+) : ([^.]+)\.", ligne) for nom in liste.split(",") if nom.strip()]
    polices = re.search(r"Polices d’affichage de gabarit : ([^;.]+)", ligne)
    ech = re.findall(r"À revoir avant (\d{4}-\d{2})", ligne)
    veille = re.findall(r"^\[VEILLE (\d{4}-\d{2})\]", ligne)
    return {"marqueurs": marqueurs, "echeance": ech[-1] if ech else None, "veille": veille[0] if veille else None,
            "polices": [x.strip() for x in polices.group(1).split(",") if x.strip()] if polices else []}


TRONC_BUDGET = 40_000
TRONC = re.compile(r"\*\*Tronc[^*]*\*\*\s*:\s*(.+?)\.(?:\s|$)")


def tronc_routes(mode: str) -> list[str]:
    """Routes du tronc de la ligne d'un mode : lues à chaque run de ce mode, sous un budget de caractères.
    Le tronc est écrit dans la table DIRECTION/CHARGE elle-même ; aucune table concurrente n'est créée ici."""
    row = mode_row(mode)[2]
    cells = [c.strip() for c in row.strip().strip("|").split(" | ")]
    if len(cells) < 2:
        raise RouteError(f"ligne de chargement illisible pour {mode}")
    found = TRONC.search(cells[1])
    if not found:
        raise RouteError(f"tronc absent de la ligne {mode} (« **Tronc** : … ») dans DIRECTION/CHARGE")
    routes = re.findall(r"`([A-Z]+(?:/[A-Za-z0-9_\-]+)+)`", found.group(1))
    if not routes:
        raise RouteError(f"tronc vide pour {mode}")
    return routes


# Étapes d'un mode : des lectures servies comme le tronc, mais à un moment nommé du run (« **Étape NOM, quand** : … »).
# Elles vivent dans la même ligne de DIRECTION/CHARGE ; seul le mode DIRECTION en déclare aujourd'hui.
ETAPE_MODE = "DIRECTION"


def etapes(mode: str = ETAPE_MODE) -> dict[str, tuple[str, list[str]]]:
    """Étapes déclarées dans la ligne du mode : nom → (moment, routes)."""
    row = mode_row(mode)[2]
    sortie = {}
    for nom, moment, corps in re.findall(r"\*\*Étape ([A-ZÉ]+)(?:, ([^*]+))?\*\*\s*:\s*(.+?)\.(?:\s|$)", row):
        sortie[nom] = (moment.strip(), re.findall(r"`([A-Z]+(?:/[A-Za-z0-9_\-]+)+)`", corps))
    return sortie


# D138 : blocs différés lus à la demande. Ils restent servis par leur route
# (lecture directe) ; le tronc et les étapes ne les servent pas. Les routes
# elles-mêmes restent listées dans l'étape : seules leurs sous-sections sortent.
A_LA_DEMANDE = frozenset({"COMP-VOCABULAIRE", "SUPPORT-ENTREES", "GRID-ENTREES", "SCENE-ENTREES", "STYLE-PROFILS", "STYLE-DIALS", "STYLE-MEDIAS"})
DEMANDE_MARK = re.compile(r"^\s*<!-- différé:(début|fin) ([A-Z0-9\-]+) -->\s*$")


def lignes_a_la_demande(lines: list[str]) -> set[int]:
    """Index source des lignes intérieures aux blocs différés lus à la demande."""
    out, current = set(), None
    for i, line in enumerate(lines):
        m = DEMANDE_MARK.match(line)
        if m and m.group(1) == "début" and m.group(2) in A_LA_DEMANDE:
            current = m.group(2)
            continue
        if m and m.group(1) == "fin" and current == m.group(2):
            current = None
            continue
        if current:
            out.add(i)
    return out


def fold_obligatoire(lines: list[str], index: int) -> list[str]:
    """Comme fold_core, sans les blocs différés lus à la demande."""
    bloques = lignes_a_la_demande(lines)
    if not bloques:
        return fold_core(lines, index)
    block_of = core_blocks(lines)
    out, seen = [], set()
    for i, text in served_lines(lines, index):
        if i in bloques:
            continue
        name = block_of.get(i)
        if name is None:
            out.append(text)
        elif name not in seen:
            seen.add(name)
            first = next((lines[k] for k in sorted(k for k, n in block_of.items() if n == name)
                          if lines[k].strip() and not CONCEPT_MARKER.match(lines[k])), "")
            section = core_section(first)
            where = f", section {section.split('.')[0]}" if section else ""
            words = re.sub(r"[*`" + ">]", "", first).strip()
            out.append(f"> [Déjà dans le noyau de la skill{where} : « {words[:60]}… » ; --complet l'affiche]")
    return out


def etape_text(nom: str, mode: str = ETAPE_MODE) -> tuple[str, list[tuple[str, str]], int]:
    """Moment, texte servi de chaque route de l'étape (blocs du noyau repliés) et total."""
    connues = etapes(mode)
    if nom not in connues:
        raise RouteError(f"étape inconnue : {nom} ; étapes de {mode} dans DIRECTION/CHARGE : {', '.join(connues) or 'aucune'}")
    moment, routes = connues[nom]
    if not routes:
        raise RouteError(f"étape vide : {nom}")
    chunks = []
    for locator in routes:
        _, lines, index = resolve(locator)
        chunks.append((locator, "\n".join(fold_obligatoire(lines, index))))
    return moment, chunks, sum(len(text) for _, text in chunks)


# Routes bloquantes : si la ligne d'un mode les cite, elles sont dans son tronc. Le budget se règle
# sur l'explicatif, jamais en sortant une contrainte bloquante du tronc (le tronc optimise le risque, pas la taille).
BLOQUANTES: tuple[str, ...] = ("ACTION/GATE-A",)


def bloquantes_hors_tronc(mode: str) -> list[str]:
    """Routes bloquantes citées dans la ligne du mode mais absentes de son tronc."""
    row = mode_row(mode)[2]
    tronc = set(tronc_routes(mode))
    return [r for r in BLOQUANTES if f"`{r}`" in row and r not in tronc]


SOMMAIRE_TRONC_MAX = 4000  # caractères ; le sommaire se lit d'abord, le corps au moment où une route sert


def _premiere_phrase(texte: str) -> str:
    """La première phrase porteuse : ni titre, ni tableau, ni phrase de quelques mots, ni phrase sur la sous-section."""
    for ligne in texte.splitlines():
        ligne = ligne.strip()
        if not ligne or ligne.startswith(("#", "<!--", "|", ">", "```")):
            continue
        for phrase in re.split(r"(?<=[.!?])\s", re.sub(r"[*`]", "", ligne)):
            if len(phrase) >= 30 and "sous-section" not in phrase:
                return phrase if len(phrase) <= 220 else phrase[:217].rsplit(" ", 1)[0] + "…"
    return ""


def sommaire_tronc(chunks: list[tuple[str, str]]) -> list[str]:
    """Une ligne par route du tronc : code, taille et sa première phrase, lues à leur lieu. Rien n'est recopié ici."""
    lignes = ["", "SOMMAIRE DU TRONC — à quoi sert chaque route, avant de les lire en entier plus bas"]
    for locator, text in chunks:
        lignes.append(f"- {locator} ({len(text) // 100 / 10:.1f} k) : {_premiere_phrase(text)}")
    return lignes


def tronc_text(mode: str) -> tuple[list[tuple[str, str]], int]:
    """Texte servi de chaque route du tronc (blocs du noyau repliés, comme une lecture ordinaire) et total."""
    chunks = []
    for locator in tronc_routes(mode):
        _, lines, index = resolve(locator)
        chunks.append((locator, "\n".join(fold_obligatoire(lines, index))))
    return chunks, sum(len(text) for _, text in chunks)


def core_section(first_line: str) -> str | None:
    """Section de la skill compilée (« 7. Gestes de finition ») qui contient cette ligne de bloc."""
    for skill in (ROOT / "SKILL.md",):
        if skill.is_file():
            section = None
            for line in skill.read_text(encoding="utf-8").splitlines():
                if line.startswith("### "):
                    section = line[4:].strip()
                if first_line and line.strip() == first_line.strip():
                    return section
    return None


def fold_core(lines: list[str], index: int) -> list[str]:
    """Texte servi où chaque bloc compilé dans le noyau de la skill devient une ligne de renvoi :
    l'agent a déjà ce bloc en contexte. La lecture complète reste disponible (--complet)."""
    block_of = core_blocks(lines)
    out, seen = [], set()
    for i, text in served_lines(lines, index):
        name = block_of.get(i)
        if name is None:
            out.append(text)
        elif name not in seen:
            seen.add(name)
            first = next((lines[k] for k in sorted(k for k, n in block_of.items() if n == name)
                          if lines[k].strip() and not CONCEPT_MARKER.match(lines[k])), "")
            section = core_section(first)
            # Renvoi court : il remplace souvent une ligne d'invariant à peine plus longue que lui.
            where = f", section {section.split('.')[0]}" if section else ""
            words = re.sub(r"[*`>]", "", first).strip()
            out.append(f"> [Déjà dans le noyau de la skill{where} : « {words[:60]}… » ; --complet l'affiche]")
    return out

def _fold(text: str) -> str:
    """Minuscules sans accents, pour une recherche tolérante."""
    return "".join(c for c in unicodedata.normalize("NFKD", text) if not unicodedata.combining(c)).casefold()


def find(term: str, include_guides: bool = False) -> list[tuple[str | None, str, int, str]]:
    """(locator le plus précis ou None, fichier, ligne, texte) pour chaque ligne contenant le terme."""
    query = _fold(term.strip())
    if not query:
        raise RouteError("terme de recherche vide")
    return _scan(lambda folded: query in folded, include_guides)


_BLOCS: dict[tuple, list[tuple[Path, set[int], str]]] = {}


def sous_routes(locators) -> set[str]:
    """Sous-locators lisibles des routes (SAVOIR/CRAFT/CFT-03…), pour rattacher une ligne à la section la plus précise."""
    # Seuls les sous-titres écrits « CODE — titre » ou réduits au code (`CFT-03 — …`, `B1b — …`) : un mot capitalisé en
    # tête d'un titre ordinaire (« PASS technique ≠ … ») n'est pas un code.
    return {sub for locator in locators for _, title, sub, _ in outline(locator)
            if sub and re.match(rf"`?{re.escape(sub.rsplit('/', 1)[-1] if sub.count('/') > 1 else sub)}`?(?: — |$)", title)}


_AMBIGUS: dict[tuple, list[str]] = {}


def route_blocks(strict: bool = True) -> list[tuple[Path, set[int], str]]:
    """(fichier, lignes servies, locator) de chaque route titrée par un code et de ses sous-routes lisibles.
    Mémorisés tant que les fichiers de règles sont inchangés. Un code porté par deux titres est refusé (`strict`) ;
    sinon il n'est rattaché à aucune ligne, pour que les contrôles le signalent sans s'arrêter."""
    index = index_regles()
    key = tuple((str(p), p.stat().st_mtime_ns, p.stat().st_size) for p, _, _ in index)
    if key not in _BLOCS:
        _BLOCS.clear()
        _AMBIGUS.clear()
        heads = {code for _, lines, hs in index for _, _, code in blocs_de_route(lines, hs)}
        uniques, ambigus = set(), []
        for locator in sorted(heads):
            try:
                resolve(locator)
                uniques.add(locator)
            except RouteError as exc:
                ambigus.append(str(exc))
        blocks = []
        for locator in sorted(uniques | sous_routes(uniques)):
            path, lines, start = resolve(locator)
            indices = {i for i, line in served_lines(lines, start) if line == lines[i]}
            blocks.append((path, indices, locator, start))
        _BLOCS[key], _AMBIGUS[key] = blocks, ambigus
    if strict and _AMBIGUS[key]:
        raise RouteError(_AMBIGUS[key][0])
    return [(p, ind, loc) for p, ind, loc, _ in _BLOCS[key]]


def route_heads() -> list[tuple[Path, int, str]]:
    """(fichier, index du titre, code) de chaque route et sous-route lisible, sans arrêt sur un code ambigu."""
    route_blocks(strict=False)
    return [(p.resolve(), start, loc) for blocks in _BLOCS.values() for p, _, loc, start in blocks]


def _scan(match, include_guides: bool = False) -> list[tuple[str | None, str, int, str]]:
    """Lignes dont la forme repliée satisfait match, avec la route la plus précise qui les sert."""
    blocks = route_blocks()
    results = []
    sources = sources_normatives()
    if include_guides:
        sources += [p for p in fichiers_officiels() if p not in sources]
        sources += guide_extras()
    for path in sources:
        name = nom(path)
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines()):
            if not CONCEPT_MARKER.match(line) and match(_fold(line)):
                around = [b for b in blocks if b[0] == path and number in b[1]]
                best = min(around, key=lambda b: len(b[1]))[2] if around else None
                results.append((best, name, number + 1, line.strip()))
    return results


# Synonymes stricts et traductions : une requête sur un terme cherche aussi les autres termes du groupe.
# Chaque groupe garde au moins un terme présent dans les sources (test_read_route).
ALIAS_GROUPS = (
    ("premier écran", "premier contact", "premier regard", "hero", "above the fold", "first screen"),
    ("désactivé", "disabled", "inactif"),
    ("mode sombre", "thème sombre", "dark mode"),
    ("lecteur d'écran", "lecteur d’écran", "screen reader", "technologies d’assistance", "technologies d'assistance"),
    ("ombre", "ombres", "shadow"),
    ("espacement", "spacing"),
    ("graphique", "chart", "diagramme"),
    ("tarif", "tarifs", "prix", "pricing"),
    ("clavier", "keyboard"),
    ("taille des cibles", "cible tactile", "target size", "cible", "cibles"),
    ("tendance", "trend"),
    ("hiérarchie", "hierarchy"),
    ("témoignage", "témoignages", "testimonial", "avis client"),
    ("capture", "captures", "screenshot", "capture d'écran"),
    ("cartes", "cards"),
    ("pied de page", "footer", "colophon", "fin de page"),
    ("séquence", "enchaînement des sections"),
    ("transition", "transitions", "divider"),
    ("texte sur image", "texte sur photo", "overlay"),
    ("confidentialité", "vie privée", "privacy", "donnée personnelle", "données personnelles"),
    ("preuve sociale", "social proof", "réputation", "logos"),
    ("microcopie", "microcopy", "rédaction", "copywriting"),
    ("design system", "système de design", "token", "tokens"),
    ("multilingue", "multilingual", "localisation", "traduction", "i18n"),
    ("placeholder", "lorem", "lorem ipsum", "faux texte"),
    ("icône", "icônes", "icon", "pictogramme"),
    ("grain", "noise", "bruit"),
    ("navigation", "menu"),
    ("police", "polices", "font", "fonte", "typographie"),
    ("couleur", "couleurs", "color", "colour"),
    ("grille", "grid"),
    ("mouvement", "motion", "animation"),
    ("arrondi", "coins arrondis", "radius", "rayon"),
    ("contraste", "contrast"),
    ("mobile", "responsive", "petit écran"),
    ("état vide", "empty state", "empty"),
    ("tabulaire", "tabular", "chiffres tabulaires"),
    ("densité", "density"),
    # Vocabulaire courant d'un débutant, d'un designer ou en anglais (moitié de réglage
    # du second jeu de trouvabilité ; l'autre moitié sert de témoin).
    ("accessibilité", "accessible", "accessibility", "handicap", "wcag", "a11y"),
    ("erreur", "erreurs", "error", "plante"),
    ("mise en page", "layout"),
    ("titre", "titres", "headline", "heading"),
    ("retour à la ligne", "line break", "line breaks", "césure", "orphelin"),
    ("style", "styles", "look"),
    ("tableau", "tableaux", "table", "dashboard", "tableau de bord"),
    ("identité de marque", "logo", "logotype", "charte graphique", "marque verbale", "brand identity"),
    ("affiche", "poster", "imprimé", "print"),
    ("carte géographique", "carte interactive", "maplibre"),
    ("e-mail", "email", "courriel", "newsletter"),
    ("panier", "checkout", "e-commerce", "fiche produit"),
    ("token", "tokens", "variable", "variables"),
    ("test utilisateur", "usability", "utilisabilité", "test d’usage", "test d'usage"),
    ("fort enjeu", "médical", "santé", "healthcare", "high-stakes", "paiement"),
    ("péremption", "dépassé", "dépassée", "obsolète", "outdated"),
    ("fictif", "fictive", "fake", "inventé", "inventés"),
    ("largeur", "largeurs", "viewport", "widths", "breakpoint"),
    ("dérogation", "override", "known issue"),
    ("réponse", "answer", "compte rendu"),
    ("chargement", "charger", "load"),
)
# Rapprochements de symptômes : mots courants d'un défaut perçu et vocabulaire des sources qui le traite.
# Plus larges que des synonymes, ils servent seulement la recherche par phrase, jamais la recherche d'un terme.
# Chaque groupe garde au moins un terme présent dans les sources (test_read_route).
SYMPTOM_GROUPS = (
    ("écrase", "étouffe", "noie", "lutte", "concurrence", "rivalise", "dispute", "réclame"),
    ("photo", "photographie", "image", "illustration", "visuel"),
    ("collé", "serré", "tassé", "disloqué", "éparpillé"),
    ("décentré", "décalé", "désaligné"),
    ("pâle", "délavé", "terne", "disparaît"),
    ("coupé", "tronqué", "rogné", "déborde"),
    ("saute", "bouge", "tremble"),
    ("saccadé", "haché"),
    ("générique", "banal", "fade", "interchangeable"),
    ("ressort", "émerge"),
    ("bouton", "cible", "cliquable", "tactile"),
    ("marge", "espacement", "vide", "gouttière"),
    ("lent", "lenteur", "performance", "poids"),
    ("sombre", "thème", "dark"),
)
STOPWORDS = {"le", "la", "les", "un", "une", "des", "de", "du", "d", "l", "et", "ou", "en", "a", "au", "aux", "sur",
             "pour", "par", "avec", "dans", "the", "of", "and", "to", "for"}
TOP_ROUTES = 8


def aliases(term: str) -> list[str]:
    """Termes à chercher : la requête puis les autres membres de ses groupes, sans doublon replié."""
    query = _fold(term.strip())
    terms = [term.strip()]
    for group in ALIAS_GROUPS:
        if query in {_fold(g) for g in group}:
            terms += [g for g in group if _fold(g) not in {_fold(x) for x in terms}]
    return terms


def _word(term: str) -> re.Pattern:
    """Mot ou expression entière, pluriel simple admis (s, x, es)."""
    return re.compile(r"(?<![a-z0-9])" + re.escape(_fold(term)) + r"(?:e?s|x)?(?![a-z0-9])")


def search(term: str, include_guides: bool = False) -> tuple[str, list[str], list[tuple[str | None, str, int, str]]]:
    """(mode, termes cherchés, lignes). Mots entiers et alias d'abord ; sinon correspondance partielle ;
    sinon, pour une phrase, ses mots significatifs ; sinon tous les mots sur une même ligne. La phrase passe avant
    les mots séparés : une ligne longue contient presque toutes les combinaisons de mots (L7-01)."""
    terms = aliases(term)
    if not _fold(term.strip()):
        raise RouteError("terme de recherche vide")
    phrase = phrase_words(term)

    def enough(found):  # une phrase continue vers le mode suivant tant qu'aucune ligne trouvée n'est dans une route
        return found and (not phrase or any(r[0] is not None for r in found))
    patterns = [_word(t) for t in terms]
    results = _scan(lambda folded: any(p.search(folded) for p in patterns), include_guides)
    if enough(results):
        return "mots entiers", terms, results
    folded_terms = [_fold(t) for t in terms]
    results = _scan(lambda folded: any(f in folded for f in folded_terms), include_guides)
    if enough(results):
        return "correspondance partielle", terms, results
    if phrase:
        results = _scan(lambda folded: any(m(folded) for _, m in phrase), include_guides)
        if results:
            return "mots de la phrase", [w for w, _ in phrase], results
    words = [w for w in re.split(r"[^a-z0-9]+", _fold(term)) if len(w) > 1 and w not in STOPWORDS]
    if len(words) > 1:
        word_patterns = [re.compile(r"(?<![a-z0-9])" + re.escape(w)) for w in words]
        results = _scan(lambda folded: all(p.search(folded) for p in word_patterns), include_guides)
        if results:
            return "mots séparés sur une même ligne", words, results
    return "aucun", terms, []


# Recherche par phrase : mots de liaison et mots de question ignorés, en français et en anglais.
PHRASE_STOPWORDS = STOPWORDS | {
    "quel", "quelle", "quels", "quelles", "que", "qui", "quoi", "comment", "pourquoi", "quand", "combien", "est", "sont",
    "mon", "ma", "mes", "ton", "ta", "tes", "son", "sa", "ses", "notre", "nos", "votre", "vos", "leur", "leurs",
    "je", "tu", "il", "elle", "on", "nous", "vous", "ils", "ce", "cet", "cette", "ces", "ca", "cela", "se", "ne", "pas",
    "plus", "tres", "trop", "bien", "sans", "sous", "entre", "faire", "fait", "mettre", "avoir", "etre", "veut", "dire",
    "a", "an", "is", "are", "how", "what", "which", "why", "when", "my", "your", "i", "you", "it", "do", "does",
    "should", "can", "with", "without", "on", "in", "from", "into", "use", "using", "make", "best", "this", "that"}


def phrase_patterns(term: str) -> list[tuple[str, list[re.Pattern]]]:
    """Mots significatifs d'une phrase, chacun avec ses motifs : sa racine (pluriel retiré, fin de mot longue
    tronquée) en début de mot, ses alias en mots entiers et ses rapprochements de symptômes.
    Vide si la phrase a moins de deux mots significatifs."""
    words = [w for w in re.split(r"[^a-z0-9]+", _fold(term)) if len(w) > 2 and w not in PHRASE_STOPWORDS]
    words = list(dict.fromkeys(words))
    if len(words) < 2:
        return []
    out = []
    for w in words:
        patterns = [re.compile(r"(?<![a-z0-9])" + re.escape(_root(w)))] + [_word(a) for a in aliases(w)[1:]]
        patterns += [re.compile(r"(?<![a-z0-9])" + re.escape(_root(_fold(m)))) for m in symptoms(w)]
        out.append((w, patterns))
    return out


def strict_words(term: str) -> dict[str, object]:
    """Mot significatif → test de ligne sur sa racine et ses alias stricts seulement, sans rapprochement de symptôme :
    sert au bonus de titre, pour qu'un mot large (« visuel ») ne fasse pas monter une route par son titre."""
    out = {}
    for w, _ in phrase_patterns(term):
        ps = [re.compile(r"(?<![a-z0-9])" + re.escape(_root(w)))] + [_word(a) for a in aliases(w)[1:]]
        out[w] = lambda folded, ps=ps: any(p.search(folded) for p in ps)
    return out


def phrase_words(term: str) -> list[tuple[str, object]]:
    """Mots significatifs d'une phrase, chacun avec son test de ligne (voir phrase_patterns)."""
    return [(w, lambda folded, ps=ps: any(p.search(folded) for p in ps)) for w, ps in phrase_patterns(term)]


NEAR = 60  # caractères : deux mots de la phrase aussi proches décrivent ensemble un même fait


def together(line: str, patterns: list[tuple[str, list[re.Pattern]]]) -> int:
    """Plus grand nombre de mots distincts de la phrase réunis dans une fenêtre de NEAR caractères de la ligne."""
    folded = _fold(line)
    hits = sorted((m.start(), w) for w, ps in patterns for p in ps for m in p.finditer(folded))
    best = 0
    for i, (start, _) in enumerate(hits):
        best = max(best, len({w for pos, w in hits[i:] if pos - start <= NEAR}))
    return best


def _root(word: str) -> str:
    """Racine d'un mot replié : pluriel retiré, fin de mot longue tronquée (choisir → chois, lisibilité → lisibili)."""
    root = word[:-1] if word.endswith(("s", "x")) and len(word) > 4 else word
    if len(root) > 6:
        root = root[:max(5, len(root) - 3)]
    return root


def symptoms(word: str) -> list[str]:
    """Autres membres des groupes de symptômes dont un membre partage la racine du mot (écrasent → écrase)."""
    root = _root(_fold(word))
    found = []
    for group in SYMPTOM_GROUPS:
        roots = [_root(_fold(m)) for m in group]
        if any(root.startswith(r) or r.startswith(root) for r in roots if min(len(r), len(root)) >= 4):
            found += [m for m, r in zip(group, roots) if r != root and m not in found]
    return found


def rank_phrase(results: list[tuple[str | None, str, int, str]], term: str) -> list[tuple[str, list[tuple[str | None, str, int, str]]]]:
    """Routes classées pour une phrase : somme, sur les mots de la phrase présents dans la route, de leur rareté
    (un mot présent dans peu de routes compte plus), accrue quand plusieurs mots sont réunis de près sur une ligne ;
    au moins la moitié des mots requise."""
    phrase = phrase_words(term)
    grouped: dict[str, list] = {}
    for r in results:
        if r[0] is not None:
            grouped.setdefault(r[0], []).append(r)
    present = {loc: {w for w, m in phrase if any(m(_fold(line)) for _, _, _, line in lines)} for loc, lines in grouped.items()}
    total = max(len(grouped), 1)
    df = {w: sum(1 for found in present.values() if w in found) for w, _ in phrase}
    need = len(phrase) if len(phrase) <= 2 else (len(phrase) + 1) // 2
    kept = [(loc, lines) for loc, lines in grouped.items() if len(present[loc]) >= need]
    while not kept and need > 1:  # aucune route n'a assez de mots : les meilleures routes partielles
        need -= 1
        kept = [(loc, lines) for loc, lines in grouped.items() if len(present[loc]) >= need]
    strict = strict_words(term)
    titled = {loc: {w for w, _ in phrase if any(line.lstrip().startswith("#") and strict[w](_fold(line)) for _, _, _, line in lines)}
              for loc, lines in kept}

    patterns = phrase_patterns(term)

    def score(item):  # mots réunis de près sur une ligne : le symptôme y est décrit, pas seulement cité
        loc, lines = item
        weight = sum(math.log(1 + total / df[w]) * (2.5 if w in titled[loc] else 1) for w in present[loc])
        weight *= 1 + 0.5 * (max(together(line, patterns) for _, _, _, line in lines) - 1)
        return (-round(weight, 6), -len(present[loc]), -min(len(lines), 5), loc)
    return sorted(kept, key=score)


def topics(text: str | None = None, depuis: Path | None = None) -> dict[str, tuple[str, str, list[str]]]:
    """Carte des sujets (guides, niveau 2) : sujet replié → (sujet, code du propriétaire, codes à voir aussi).
    Les cellules citent les sections par des liens ; le code se lit dans le titre que le lien désigne."""
    depuis = depuis or CARTE_SUJETS
    if text is None:
        if not depuis.is_file():
            return {}
        text = depuis.read_text(encoding="utf-8")
    if "## Carte des sujets" not in text:
        return {}
    section = text.split("## Carte des sujets", 1)[1].split("\n## ", 1)[0]
    found = {}
    for line in section.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 3 and LIEN.match(cells[1]):
            owner = code_du_lien(LIEN.match(cells[1]).group(1), depuis)
            also = [code_du_lien(cible, depuis) for cible in LIEN.findall(cells[2])]
            found[_fold(cells[0])] = (cells[0], owner, also)
    return found


def topic_for(term: str) -> tuple[str, str, list[str]] | None:
    """Entrée de la carte des sujets nommée par la requête ou l'un de ses alias."""
    table = topics()
    return next((table[_fold(t)] for t in aliases(term) if _fold(t) in table), None)


def rank_routes(results: list[tuple[str | None, str, int, str]], terms: list[str],
                owners: list[str] | None = None) -> list[tuple[str, list[tuple[str | None, str, int, str]]]]:
    """Routes classées : propriétaire du sujet dans la carte de lecture, terme dans le nom ou un titre de la route,
    puis citation dans le noyau, puis nombre de lignes. Un terme large (« hiérarchie ») mène d'abord à son propriétaire."""
    owners = owners or []
    fichier = {loc: p for p, _, loc in route_blocks(strict=False)}
    owner_files = {fichier.get(o) for o in owners} - {None}
    skill = ROOT / "SKILL.md"
    core = _fold(skill.read_text(encoding="utf-8")) if skill.is_file() else ""
    folded_terms = [_fold(t) for t in terms]
    grouped: dict[str, list] = {}
    for r in results:
        if r[0] is not None:
            grouped.setdefault(r[0], []).append(r)

    def score(item):
        locator, lines = item
        named = any(f in _fold(locator.replace("-", " ").replace("_", " ")) for f in folded_terms)
        in_heading = any(line.lstrip().startswith("#") for _, _, _, line in lines)
        defines = any(_fold(line).lstrip("|>-*# ").lstrip("*`").startswith(f) for _, _, _, line in lines for f in folded_terms)
        owned = (20 if owners and locator == owners[0] else 8 if locator in owners else 0) + 3 * (fichier.get(locator) in owner_files)
        return (-(owned + 10 * named + 4 * defines + 3 * in_heading + 2 * (_fold(locator) in core) + min(len(lines), 5)), locator)
    return sorted(grouped.items(), key=score)


def summary_rows() -> list[tuple[str, str, int, int, str]]:
    """(locator, fichier, taille servie, sous-sections, rôle) pour chaque route de premier niveau."""
    rows = []
    for path, lines, heads in index_regles():
        for index, _, text in heads:
            locator = heading_locator(text)
            if not locator:
                continue
            body = extract(lines, index)
            end = block_end(lines, heads, index)
            subs = sum(1 for i, _, _ in heads if index < i < end)
            rows.append((locator, nom(path), sum(len(l) + 1 for l in body), subs, _role(body[1:])))
    return rows


def _role(body: list[str]) -> str:
    """Première phrase de prose de la route, sans balisage, tronquée."""
    for line in body:
        s = line.strip()
        if not s or s.startswith(("#", "|", "```", "<!--", "---")):
            continue
        s = re.sub(r"^[>*\-]\s*", "", s)
        s = re.sub(r"\[(REQUIS PAR LE MODULE[^\]]*|MÉTHODE|DURABLE|VEILLE[^\]]*|À ADAPTER)\]\s*", "", s)
        rest = re.sub(r"^\*\*[^*]{1,40}\*\*\s*", "", s)
        s = rest if rest else s
        s = re.sub(r"[*`]", "", s)
        s = re.split(r"(?<=[.;:])\s", s, maxsplit=1)[0]
        return s if len(s) <= 110 else s[:109].rstrip() + "…"
    return ""


def outline(locator: str) -> list[tuple[int, str, str | None, int]]:
    """(niveau relatif, titre, sous-locator lisible ou None, taille) des sous-sections d'une route."""
    path, lines, index = resolve(locator)
    heads = headings(lines)
    end = block_end(lines, heads, index)
    base = next(lvl for i, lvl, _ in heads if i == index)
    rows = []
    for i, lvl, text in heads:
        if not index < i < end:
            continue
        title = text.lstrip("#").strip()
        leaf = re.match(r"`?([A-Za-z0-9][A-Za-z0-9_\-]*(?:/[A-Za-z0-9_\-]+)?)`?", title)
        sub = None
        if leaf and re.search(r"[0-9]|^[A-Z][A-Z_\-/]+$", leaf.group(1)):
            for candidate in (f"{locator}/{leaf.group(1)}", leaf.group(1)):
                try:
                    if resolve(candidate)[2] == i:
                        sub = candidate
                        break
                except (RouteError, SystemExit, StopIteration):
                    pass
        size = sum(len(l) + 1 for l in lines[i:block_end(lines, heads, i)])
        rows.append((lvl - base, title, sub, size))
    return rows


def guide_extras() -> list[Path]:
    """Guides hors du corpus : README racine et références de la skill (dispositions GitHub et Local)."""
    extras = [ROOT / "README.md"] if (ROOT / "README.md").is_file() else []
    for pattern in ("references/*.md",):
        extras += sorted(ROOT.glob(pattern))
    return extras


def _excerpt(line: str, term: str, width: int = 120) -> str:
    offsets = [i for i, char in enumerate(line) for _ in _fold(char)]
    folded = "".join(_fold(char) for char in line)
    match = folded.find(_fold(term.strip()))
    position = offsets[match] if match >= 0 and match < len(offsets) else 0
    start = max(0, position - width // 3)
    piece = line[start:start + width]
    return ("…" if start else "") + piece + ("…" if start + width < len(line) else "")


def _excerpt_any(line: str, terms: list[str]) -> str:
    """Extrait centré sur le premier terme (requête ou alias) présent dans la ligne."""
    folded = _fold(line)
    hit = next((term for term in terms if _fold(term) in folded), terms[0])
    return _excerpt(line, hit)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Charge un locator, trouve la route d’un terme ou expose les connexions situées.")
    parser.add_argument("locator", nargs="?", help="locator, par exemple DIRECTION/START ou SAVOIR/CRAFT/CFT-01")
    parser.add_argument("--trouver", metavar="TERME", help="routes classées où le terme ou ses alias apparaissent (mots entiers, casse et accents ignorés)")
    parser.add_argument("--complet", action="store_true", help="avec un locator : affiche aussi les blocs déjà compilés dans le noyau de la skill")
    parser.add_argument("--tout", action="store_true", help="avec --trouver : toutes les routes trouvées, pas seulement les premières")
    parser.add_argument("--sommaire", nargs="?", const="", metavar="LOCATOR", help="liste des routes avec leur rôle, ou table des matières d’une route")
    parser.add_argument("--guides", action="store_true", help="ajouter les documents d’orientation (guides, README racine, références de la skill) à une recherche --trouver")
    parser.add_argument("--connexions", nargs="?", const="", metavar="Cxx", help="sommaire des connexions situées, ou entrée Cxx")
    parser.add_argument("--mode", type=lambda value: "SYSTÈME" if value == "SYSTEME" else value,
                        choices=("LITE", "ITER", "STANDARD", "DIRECTION", "SYSTÈME"),
                        help="ligne du mode déjà classé dans DIRECTION/CHARGE, sans charger les autres modes ; SYSTEME accepte l’écriture sans accent")
    parser.add_argument("--tronc", type=lambda value: "SYSTÈME" if value == "SYSTEME" else value,
                        choices=("LITE", "ITER", "STANDARD", "DIRECTION", "SYSTÈME"),
                        help=f"routes du tronc de la ligne du mode (lues à chaque run), servies à la suite, avec leur taille ; code 1 au-delà de {TRONC_BUDGET} caractères")
    parser.add_argument("--etape", metavar="NOM", help=f"étape de la ligne {ETAPE_MODE} (ESQUISSES, CONSTRUCTION) : ses routes servies à la suite, au moment qu'elle nomme ; code 1 au-delà de {TRONC_BUDGET} caractères")
    parser.add_argument("--fichier", metavar="CHEMIN", help="avec --tronc ou --etape : écrit la lecture dans ce fichier, à lire une seule fois, et n'affiche que ses routes et leur taille")
    args = parser.parse_args(argv)
    if args.fichier and args.tronc is None and args.etape is None:
        parser.error("--fichier s'emploie avec --tronc MODE ou --etape NOM")
    if sum((args.locator is not None, args.trouver is not None, args.connexions is not None, args.sommaire is not None, args.mode is not None, args.tronc is not None, args.etape is not None)) != 1:
        parser.error("donner soit un locator, soit --trouver TERME, soit --connexions [Cxx], soit --sommaire [LOCATOR], soit --mode MODE, soit --tronc MODE, soit --etape NOM")
    if args.complet and args.locator is None:
        parser.error("--complet exige un locator")
    if args.tout and not args.trouver:
        parser.error("--tout exige --trouver TERME")
    if args.guides and not args.trouver:
        parser.error("--guides exige --trouver TERME")
    if args.trouver is not None and not args.trouver.strip():
        parser.error("terme de recherche vide")
    if args.connexions and not re.fullmatch(r"C[0-9]{2}", args.connexions):
        parser.error("identifiant de connexion attendu : Cxx")
    bad = non_utf8(ROOT)
    if bad:
        fail(f"Markdown non UTF-8 : {', '.join(bad)}")
    if args.etape is not None:
        try:
            moment, chunks, total = etape_text(args.etape.upper())
        except (RouteError, OSError) as exc:
            fail(str(exc))
        tete = [f"ÉTAPE {args.etape.upper()} — {ETAPE_MODE}, {moment} ; source : DIRECTION/CHARGE ; budget {TRONC_BUDGET} caractères",
                "Lis-la une fois, en entier, au moment qu'elle nomme : elle sert à décider, pas à recopier."]
        corps = "".join(f"\n======== {locator} ({len(text)} caractères)\n{text}\n" for locator, text in chunks)
        if args.fichier:
            cible = Path(args.fichier)
            cible.parent.mkdir(parents=True, exist_ok=True)
            cible.write_text("\n".join(tete + sommaire_tronc(chunks)) + "\n" + corps, encoding="utf-8")
            print("\n".join(tete))
            for locator, text in chunks:
                print(f"======== {locator} ({len(text)} caractères) : dans le fichier")  # forme relevée par le journal
            print(f"Étape écrite dans {cible}, précédée de son sommaire : lis ce fichier une fois, en entier ; ne relance pas --etape pendant le run.")
        else:
            print("\n".join(tete))
            print(corps, end="")
        ok = total <= TRONC_BUDGET
        print(f"\nTOTAL DE L'ÉTAPE — {total} caractères pour {len(chunks)} route(s) : budget {'respecté' if ok else 'DÉPASSÉ'}"
              f" ({total * 100 // TRONC_BUDGET} %, marge {TRONC_BUDGET - total} caractères)")
        return 0 if ok else 1
    if args.tronc is not None:
        try:
            chunks, total = tronc_text(args.tronc)
        except (RouteError, OSError) as exc:
            fail(str(exc))
        tete = [f"TRONC — {args.tronc} ; source : DIRECTION/CHARGE ; budget {TRONC_BUDGET} caractères",
                "Le reste de la ligne du mode se lit quand son signal apparaît : python3 scripts/read_route.py --mode " + args.tronc]
        corps = "".join(f"\n======== {locator} ({len(text)} caractères)\n{text}\n" for locator, text in chunks)
        if args.fichier:
            # Le tronc va dans un fichier lu une seule fois : une sortie plus longue que l'affichage de l'outil
            # serait coupée, puis relue en entier, et chaque relecture reste dans le contexte du run.
            cible = Path(args.fichier)
            cible.parent.mkdir(parents=True, exist_ok=True)
            # La ligne du mode ouvre le fichier : un seul geste après le classement donne le tronc et ce qui
            # se charge ensuite selon le signal, sans second appel à --mode.
            ligne = ["", "LIGNE DU MODE (DIRECTION/CHARGE) — ce qui se charge selon le signal", *mode_row(args.tronc)]
            cible.write_text("\n".join(tete + sommaire_tronc(chunks) + ligne) + "\n" + corps, encoding="utf-8")
            print("\n".join(tete))
            for locator, text in chunks:
                print(f"======== {locator} ({len(text)} caractères) : dans le fichier")  # forme relevée par le journal
            print(f"Tronc écrit dans {cible}, précédé de son sommaire et de la ligne du mode : lis ce fichier une fois, en entier ; "
                  "le sommaire dit à quoi sert chaque route ; ne relance pas --tronc pendant le run.")
        else:
            print("\n".join(tete))
            print(corps, end="")
        ok = total <= TRONC_BUDGET
        print(f"\nTOTAL DU TRONC — {total} caractères pour {len(chunks)} route(s) : budget {'respecté' if ok else 'DÉPASSÉ'}"
              f" ({total * 100 // TRONC_BUDGET} %, marge {TRONC_BUDGET - total} caractères)")
        # La marge est l'affaire du mainteneur : `validate_structure.py` la signale, l'agent n'en lit rien ici.
        absentes = bloquantes_hors_tronc(args.tronc)
        if absentes:
            print("ROUTES BLOQUANTES HORS DU TRONC — " + ", ".join(absentes) + " : citées dans la ligne du mode, absentes du tronc")
        return 0 if ok and not absentes else 1
    if args.mode is not None:
        try:
            selected = mode_row(args.mode)
        except (RouteError, OSError) as exc:
            fail(str(exc))
        print(f"CHARGEMENT — {args.mode} ; source : DIRECTION/CHARGE")
        print("Le mode et la protection de niveau restent définis par DIRECTION/START.")
        print("\n".join(selected))
        return 0
    if args.connexions is not None:
        try:
            revision, entries = connections()
            if args.connexions and args.connexions not in entries:
                raise RouteError(f"connexion inconnue : {args.connexions}")
            selected = entries.get(args.connexions)
            resolved = connection_sources(selected) if selected else []
        except (RouteError, OSError) as exc:
            fail(str(exc))
        print(f"CONNEXIONS — orientation dérivée ; SOURCE-VERSION: {revision}")
        print("Pertinence à examiner selon le contexte ; START et CHARGE restent propriétaires.")
        if selected:
            print(f"{args.connexions} — {selected['title']}\n\n{selected['body']}")
            print("\nSOURCES RÉSOLUES — lire le passage propriétaire avant application")
            for locator, path, line, heading in resolved:
                print(f"{locator}: {path.relative_to(ROOT)}:{line} — {heading}")
        else:
            for key, entry in entries.items():
                print(f"{key} — {entry['title']} : {entry['Condition et décision']}")
            print("Lire une entrée : python3 scripts/read_route.py --connexions Cxx")
        print("Effet attendu avant construction ; effet observé seulement après observation réelle.")
        return 0
    if args.sommaire is not None:
        try:
            rows = outline(args.sommaire) if args.sommaire else summary_rows()
        except (RouteError, OSError) as exc:
            fail(str(exc))
        if args.sommaire:
            print(f"SOMMAIRE — {args.sommaire} : {len(rows)} sous-section(s)")
            for level, title, sub, size in rows:
                print(f"{'  ' * max(level - 1, 0)}- {title}  ({size // 100 / 10:.1f} k)" + (f"  → {sub}" if sub else ""))
            print("Lire la route entière : python3 scripts/read_route.py " + args.sommaire)
        else:
            print(f"SOMMAIRE — {len(rows)} routes ; taille servie en milliers de caractères, nombre de sous-sections, rôle")
            current = None
            for locator, name, size, subs, role in rows:
                if name != current:
                    current = name
                    print(f"\n{name}")
                print(f"{locator:<34} {size // 100 / 10:>5.1f} k  {subs:>2} s.-s.  {role}")
            print("\nTable des matières d’une route : python3 scripts/read_route.py --sommaire LOCATOR")
        return 0
    if args.trouver:
        try:
            mode, terms, results = search(args.trouver, args.guides)
        except (RouteError, OSError) as exc:
            fail(str(exc))
        if not results:
            print(f"AUCUNE OCCURRENCE — « {args.trouver} »" + (f" (alias : {', '.join(terms[1:])})" if len(terms) > 1 else "")
                  + " dans le périmètre recherché. Essayer une reformulation ; ce résultat ne prouve pas l’absence du savoir.")
            return 1
        normative = [r for r in results if r[1] in {nom(p) for p in sources_normatives()}]
        guides = [r for r in results if r not in normative]
        topic = topic_for(args.trouver)
        ranked = rank_phrase(normative, args.trouver) if mode == "mots de la phrase" else \
            rank_routes(normative, terms, [topic[1], *topic[2]] if topic else None)
        core_index = {nom(p): core_blocks(p.read_text(encoding="utf-8").splitlines()) for p in sources_normatives()}
        outside = [r for r in normative if r[0] is None]
        shown = ranked if args.tout else ranked[:TOP_ROUTES]
        extra = (f" ; mots : {', '.join(terms)}" if mode == "mots de la phrase" else
                 f" ; alias : {', '.join(terms[1:])}" if len(terms) > 1 and mode != "mots séparés sur une même ligne" else "")
        print(f"TROUVER ({mode}{extra}) : « {args.trouver} » — {len(normative)} ligne(s) normative(s), "
              f"{len(ranked)} route(s) ; {len(guides)} ligne(s) de guide")
        if topic:
            print(f"SUJET « {topic[0]} » (carte des sujets, guides) — propriétaire : {topic[1]}"
                  + (f" ; voir aussi : {', '.join(topic[2])}" if topic[2] else ""))
        if shown or outside:
            print("SOURCES NORMATIVES — routes classées (propriétaire du sujet, nom ou titre, noyau, nombre de lignes)")
            patterns = phrase_patterns(args.trouver) if mode == "mots de la phrase" else []
            for locator, lines in shown:
                print(f"{locator:<34} {len(lines)} ligne(s)")
                if patterns:  # d'abord les lignes qui réunissent le plus de mots de la phrase
                    lines = sorted(lines, key=lambda r: -together(r[3], patterns))
                for _, name, number, line in lines[:2]:
                    mark = " (noyau)" if number - 1 in core_index.get(name, {}) else ""
                    print(f"    {name}:{number:<5}{mark} {_excerpt_any(line, terms)}")
            if len(ranked) > len(shown):
                print(f"… {len(ranked) - len(shown)} autre(s) route(s) : ajouter --tout")
            for _, name, number, line in (outside if args.tout else outside[:3]):
                print(f"(hors route)                       {name}:{number:<5} {_excerpt_any(line, terms)}")
            if len(outside) > 3 and not args.tout:
                print(f"… {len(outside) - 3} autre(s) ligne(s) hors route : ajouter --tout")
        if guides:
            print("GUIDES — orientation, sans autorité normative")
            for _, name, number, line in guides:
                print(f"    {name}:{number:<5} {_excerpt_any(line, terms)}")
        print("Lire une route : python3 scripts/read_route.py LOCATOR ; ses sous-sections : --sommaire LOCATOR ; (noyau) : passage déjà chargé avec la skill")
        return 0
    try:
        path, lines, index = resolve(args.locator)
    except RouteError as exc:
        fail(str(exc))
    print(f"ROUTE: {args.locator.strip()}")
    print(f"OWNER: {path.relative_to(ROOT)}")
    print(f"HEADING: {lines[index].strip()}")
    print("---")
    print("\n".join(extract(lines, index) if args.complet else fold_core(lines, index)))
    return 0


if __name__ == "__main__":
    try:
        import journal_mobilisation  # journal passif, outil d'atelier : n'écrit rien sans DG_JOURNAL
        executer = journal_mobilisation.executer
    except ImportError:  # absent d'une installation sans atelier : le lecteur tourne seul
        executer = lambda _nom, principal, _args: principal()
    try:
        code = executer("read_route", main, sys.argv[1:])
        sys.stdout.flush()
    except BrokenPipeError:  # sortie coupée par le lecteur (| head) : fin silencieuse
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        code = 0
    raise SystemExit(code)
