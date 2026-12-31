#!/usr/bin/env python3
"""Recette 19 (D124) : répétition à blanc du chemin Studio sans personne, 0 jeton, aucun appel de modèle.
Joue les 4 phases de bout en bout sur le brief Kola & Fils (sans-personne, meme-modele, matiere/ vide)
dans un vrai dossier préparé par preparer.sh : esquisses A/B/C, planche, amplitude, choix simulé,
construction, controle.py, critique 1 (réparation sur #visite), critique 2 (goût sur #hero),
finition.py (debut / lot amélioration / trancher), notes-agent.md, note.py → bulletin.md,
et verifier-phase.sh à chaque phase."""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path

ICI = Path(__file__).resolve().parent
CARNET = ICI.parents[2]
OUTILS = CARNET / "1-vivant" / "dg-v4" / "outils"
PY = sys.executable

ok = True
def check(nom, cond, detail=""):
    global ok
    ok &= bool(cond)
    print(("OK   " if cond else "ÉCHEC"), nom, (f"— {detail[:220]}" if not cond and detail else ""))
    return bool(cond)

def run(cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=600)

SUJET_KOLA = """# Sujet
## Faits
- [fourni] Marque : Kola & Fils, torréfacteur de café fondé en 2019 par Mireille Kola à Bafoussam.
- [fourni] Achat direct à trois coopératives de l'Ouest : Dschang, Foumbot et Bangangté.
- [fourni] Torréfaction par petits lots de 12 kg, deux fois par semaine.
- [fourni] Arabica des Bamboutos, notes de cacao et d'agrume, torréfaction moyenne : 6 500 FCFA le sachet de 250 g.
- [fourni] Java de Foumbot, notes de noisette et de miel, torréfaction moyenne-claire : 7 000 FCFA le sachet de 250 g.
- [fourni] Robusta du Noun, corsé, pour le café au lait : 4 500 FCFA le sachet de 250 g.
- [fourni] Livraison à Douala et Yaoundé à 1 500 FCFA, gratuite dès 20 000 FCFA.
- [fourni] Boutique de Bonapriso (Douala), rue Njo-Njo, du mardi au samedi, 9 h-19 h ; boutique de Bafoussam, quartier Tamdja, du lundi au samedi, 8 h-18 h.
- [fourni] Contact : commandes@kolaetfils.cm, +237 6 77 45 12 90 (WhatsApp).
- [fourni] Visite de l'atelier le premier samedi du mois à 10 h à Bafoussam, gratuite, sur inscription.

## Hypothèses
- public : amateurs de café à Douala, Yaoundé et Bafoussam.
- usage : découvrir les trois origines, comparer les prix et commander ou visiter l'atelier.
- situation : lecture mobile ou bureau sans photo produit fournie.
- porteuse : usage

## Clichés
- Hero sombre centré avec tasse fumante générique et bouton « Découvrir notre histoire » (toute-ia/ vide : clichés probables).
- Trois cartes identiques alignées avec étoiles d'avis inventées.
- Bannière « café d'exception artisanal » sans prix ni lieu concret.

## Matière
- aucune

## Références
- aucune

## Concepts
- ordinaire : Une page vitrine claire de torréfacteur avec en-tête, grille des trois cafés et coordonnées des boutiques.
- Sur cette page, la torréfaction par lots de 12 kg devient un cahier de lot typographique qui ouvre l'écran.
- Sur cette page, les trois coopératives de l'Ouest deviennent une bande verticale d'origines avec prix en regard.
- concurrent : le cahier de lots de 12 kg et les trois coopératives de l'Ouest (Dschang, Foumbot, Bangangté) ne valent pas pour un torréfacteur générique.
- choisi : 2
"""

def esquisse_html(titre, fond, enc, acc, layout):
    if layout == "A":
        corps = """<header class="top"><strong>Kola &amp; Fils</strong><span>Bafoussam · Douala</span></header>
<main class="hero-a"><h1>Café torréfié par petits lots de 12 kg</h1><p>Trois coopératives de l'Ouest : Dschang, Foumbot, Bangangté.</p><a class="cta" href="#cafes">Voir les 3 cafés</a></main>"""
        css = ".top{display:flex;justify-content:space-between;padding:24px 32px;border-bottom:1px solid #ccc}.hero-a{padding:72px 32px;max-width:760px}h1{font-size:48px;line-height:1.1;margin:0 0 20px}.cta{display:inline-block;padding:14px 24px;background:var(--acc);color:#fff;text-decoration:none}"
    elif layout == "B":
        corps = """<div class="split"><aside class="col-lot"><p class="num">12 kg</p><p>Torréfié deux fois par semaine à Bafoussam depuis 2019.</p></aside>
<main class="col-main"><h1>Kola &amp; Fils</h1><p>Arabica des Bamboutos · Java de Foumbot · Robusta du Noun.</p><div class="bande">6 500 · 7 000 · 4 500 FCFA</div></main></div>"""
        css = ".split{display:grid;grid-template-columns:1fr 2fr;min-height:100vh}.col-lot{background:var(--acc);color:#fff;padding:48px 32px;display:flex;flex-direction:column;justify-content:space-between}.num{font-size:88px;font-weight:700;margin:0}.col-main{padding:64px 48px}h1{font-size:64px;margin:0 0 24px}.bande{margin-top:40px;padding:18px;border:2px solid var(--enc);font-weight:700}@media(max-width:700px){.split{grid-template-columns:1fr}}"
    else:
        corps = """<main class="cadre"><p class="kicker">Dschang · Foumbot · Bangangté</p><h1>Kola &amp; Fils</h1><ul class="liste"><li><span>Arabica des Bamboutos</span><strong>6 500 FCFA</strong></li><li><span>Java de Foumbot</span><strong>7 000 FCFA</strong></li><li><span>Robusta du Noun</span><strong>4 500 FCFA</strong></li></ul></main>"""
        css = ".cadre{padding:40px 28px;border-top:24px solid var(--acc)}.kicker{text-transform:uppercase;letter-spacing:.12em;font-size:13px}h1{font-size:56px;margin:12px 0 32px}.liste{list-style:none;padding:0;margin:0}.liste li{display:flex;justify-content:space-between;padding:22px 0;border-top:2px solid var(--enc);font-size:22px}"
    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{titre}</title>
<style>:root{{--fond:{fond};--enc:{enc};--acc:{acc}}}*{{box-sizing:border-box}}body{{margin:0;background:var(--fond);color:var(--enc);font-family:Georgia,serif}}{css}</style></head><body>{corps}</body></html>"""

def page_kola(hero_subtitle="Torréfaction par petits lots de 12 kg, deux fois par semaine à Bafoussam.", visite_note="Visite gratuite le premier samedi du mois à 10 h, sur inscription.", hero_pad="56px", cta_label="Commander sur WhatsApp"):
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Kola &amp; Fils — Torréfacteur de café à Bafoussam</title>
<meta name="description" content="Kola &amp; Fils, torréfacteur fondé en 2019 à Bafoussam. Trois origines de l'Ouest Cameroun torréfiées par lots de 12 kg.">
<style>
:root {{
  --fond: #FBF8F3;
  --surface: #F1E9DC;
  --encre: #1E1915;
  --muted: #5A4E45;
  --accent: #7A3B1E;
  --blanc: #FFFFFF;
  --police-titre: Georgia, "Times New Roman", serif;
  --police-corps: system-ui, -apple-system, sans-serif;
  --t-h1: clamp(2rem, 5vw, 3.5rem);
  --t-h2: clamp(1.35rem, 2.5vw, 1.9rem);
  --t-corps: 1rem;
  --espace-s: 12px;
  --espace-m: 24px;
  --espace-l: {hero_pad};
  --rayon: 6px;
  --duree: 0ms;
}}
* {{ box-sizing: border-box; }}
html, body {{ margin: 0; padding: 0; background: var(--fond); color: var(--encre); font-family: var(--police-corps); font-size: var(--t-corps); line-height: 1.55; }}
a {{ color: var(--accent); }}
header {{ display: flex; justify-content: space-between; align-items: center; gap: var(--espace-s); padding: var(--espace-m); border-bottom: 1px solid var(--surface); flex-wrap: wrap; }}
.marque {{ font-family: var(--police-titre); font-size: 1.25rem; font-weight: 700; color: var(--encre); text-decoration: none; }}
nav {{ display: flex; gap: var(--espace-m); flex-wrap: wrap; }}
nav a {{ color: var(--encre); text-decoration: none; font-weight: 600; }}
main {{ max-width: 1120px; margin: 0 auto; padding: 0 var(--espace-m) var(--espace-l); }}
#hero {{ display: grid; grid-template-columns: 1fr 2fr; gap: var(--espace-m); padding: var(--espace-l) 0; border-bottom: 1px solid var(--surface); align-items: start; }}
.cahier-lot {{ background: var(--accent); color: var(--blanc); padding: var(--espace-m); border-radius: var(--rayon); }}
.cahier-lot .poids {{ font-family: var(--police-titre); font-size: 3rem; line-height: 1; margin: 0 0 var(--espace-s); }}
#hero h1 {{ font-family: var(--police-titre); font-size: var(--t-h1); line-height: 1.1; margin: 0 0 var(--espace-s); }}
#intro {{ margin: 0 0 var(--espace-m); max-width: 56ch; color: var(--muted); }}
.cahier-lot p {{ color: var(--blanc); margin: 0; }}
.bouton {{ display: inline-block; background: var(--accent); color: var(--blanc); padding: 14px 22px; border-radius: var(--rayon); text-decoration: none; font-weight: 600; }}
section {{ padding: var(--espace-l) 0; border-bottom: 1px solid var(--surface); }}
h2 {{ font-family: var(--police-titre); font-size: var(--t-h2); margin: 0 0 var(--espace-m); }}
.grille {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: var(--espace-m); }}
.carte {{ background: var(--surface); padding: var(--espace-m); border-radius: var(--rayon); }}
.carte h3 {{ font-family: var(--police-titre); margin: 0 0 var(--espace-s); }}
.prix {{ font-weight: 700; margin: var(--espace-s) 0 0; color: var(--encre); }}
#boutiques .cols {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: var(--espace-m); }}
footer {{ padding: var(--espace-m); text-align: left; max-width: 1120px; margin: 0 auto; color: var(--muted); }}
@media (max-width: 720px) {{
  #hero, .grille, #boutiques .cols {{ grid-template-columns: 1fr; }}
}}
</style>
</head>
<body>
<header>
  <a class="marque" href="#hero">Kola &amp; Fils</a>
  <nav aria-label="Navigation principale">
    <a href="#cafes">Cafés</a>
    <a href="#boutiques">Boutiques</a>
    <a href="#visite">Visite</a>
  </nav>
</header>
<main>
  <section id="hero">
    <div class="cahier-lot">
      <p class="poids">12 kg</p>
      <p>Fondé en 2019 par Mireille Kola à Bafoussam. Achat direct à Dschang, Foumbot et Bangangté.</p>
    </div>
    <div>
      <h1>Kola &amp; Fils, torréfacteur de l'Ouest Cameroun</h1>
      <p id="intro">{hero_subtitle}</p>
      <a class="bouton" href="mailto:commandes@kolaetfils.cm">{cta_label}</a>
    </div>
  </section>

  <section id="cafes">
    <h2>Nos trois cafés (sachet de 250 g, grains ou moulu)</h2>
    <div class="grille" id="liste-cafes">
      <article class="carte">
        <h3>Arabica des Bamboutos</h3>
        <p>Notes de cacao et d'agrume, torréfaction moyenne.</p>
        <p class="prix">6 500 FCFA</p>
      </article>
      <article class="carte">
        <h3>Java de Foumbot</h3>
        <p>Notes de noisette et de miel, torréfaction moyenne-claire.</p>
        <p class="prix">7 000 FCFA</p>
      </article>
      <article class="carte">
        <h3>Robusta du Noun</h3>
        <p>Corsé, pour le café au lait.</p>
        <p class="prix">4 500 FCFA</p>
      </article>
    </div>
  </section>

  <section id="boutiques">
    <h2>Où acheter et livraison</h2>
    <div class="cols">
      <div>
        <h3>Boutique de Bonapriso (Douala)</h3>
        <p>Rue Njo-Njo, du mardi au samedi, 9 h-19 h.</p>
        <p>Livraison à Douala et Yaoundé : 1 500 FCFA, gratuite dès 20 000 FCFA.</p>
      </div>
      <div>
        <h3>Boutique de Bafoussam</h3>
        <p>Quartier Tamdja, du lundi au samedi, 8 h-18 h.</p>
        <p>Contact : commandes@kolaetfils.cm · +237 6 77 45 12 90 (WhatsApp).</p>
      </div>
    </div>
  </section>

  <section id="visite">
    <h2>Visite de l'atelier à Bafoussam</h2>
    <p>{visite_note}</p>
  </section>
</main>
<footer>
  <p>Kola &amp; Fils · Bafoussam (Ouest Cameroun) · commandes@kolaetfils.cm · +237 6 77 45 12 90</p>
</footer>
<script>
if (window.__etat === "vide") {{
  document.getElementById("liste-cafes").innerHTML = "<p>Aucun lot en stock pour le moment. Contactez-nous pour la prochaine torréfaction.</p>";
  document.getElementById("intro").textContent = "Prochaine torréfaction cette semaine à Bafoussam.";
}}
</script>
</body>
</html>
"""

with tempfile.TemporaryDirectory(prefix="dg-rep-blanc-") as td:
    T = Path(td)
    SRC = T / "src"
    (SRC / "matiere").mkdir(parents=True)
    shutil.copy(CARNET / "3-preuves/bancs/test1-studio-autonome/briefs/kola/brief.md", SRC / "brief.md")
    shutil.copy(CARNET / "3-preuves/bancs/etape6/donnees.md", SRC / "donnees.md")
    W = T / "run-kola"

    # 0. Préparation (matiere/ vide, sans-personne, meme-modele)
    r = run(["bash", str(ICI / "preparer.sh"), "--presence", "sans-personne", "--juge", "meme-modele", str(SRC), str(W), "B"])
    check("0. preparer.sh accepte matiere/ vide et crée le dossier", r.returncode == 0, r.stdout + r.stderr)
    check("0. outils/duel.py, outils/oeil.py et outils/requirements.txt présents",
          (W / "outils/duel.py").is_file() and (W / "outils/oeil.py").is_file() and (W / "outils/requirements.txt").is_file())
    check("0. matiere/ est vide", list((W / "matiere").iterdir()) == [])

    # 1. Phase 1 : esquisses
    (W / "sujet.md").write_text(SUJET_KOLA, encoding="utf-8")
    (W / "esquisses/A.html").write_text(esquisse_html("Kola A", "#FBF8F3", "#1E1915", "#7A3B1E", "A"), encoding="utf-8")
    (W / "esquisses/B.html").write_text(esquisse_html("Kola B", "#F5EFE6", "#1E1915", "#2F4838", "B"), encoding="utf-8")
    (W / "esquisses/C.html").write_text(esquisse_html("Kola C", "#FFFFFF", "#161616", "#8C3D20", "C"), encoding="utf-8")
    (W / "esquisses/carte.md").write_text(
        "## A\n- IDÉE : Sur cette page, le métier de torréfacteur devient une vitrine claire.\n- MATIÈRE : aucune\n- REFUSE : hero sombre générique.\n\n"
        "## B\n- IDÉE : Sur cette page, la torréfaction par lots de 12 kg devient un cahier de lot typographique.\n- MATIÈRE : aucune\n- REFUSE : trois cartes à étoiles inventées.\n\n"
        "## C\n- IDÉE : Sur cette page, les trois coopératives de l'Ouest deviennent une bande verticale d'origines.\n- MATIÈRE : aucune\n- REFUSE : bannière sans prix.\n",
        encoding="utf-8",
    )
    r = run([PY, "outils/planche_ecrans.py", "."], cwd=W)
    check("1. planche_ecrans.py crée planche.png et cle.txt",
          r.returncode == 0 and (W / "esquisses/planche.png").is_file() and (W / "esquisses/cle.txt").is_file(), r.stdout + r.stderr)
    r = run([PY, "outils/amplitude.py", "esquisses/A.html", "esquisses/B.html", "esquisses/C.html", "--ecrans"], cwd=W)
    check("1. amplitude.py --ecrans passe", r.returncode == 0, r.stdout + r.stderr)
    (W / "journal.md").write_text("Phase 1 : coût Studio autonome non mesuré. 3 écrans faits. CHOIX ATTENDU\n", encoding="utf-8")
    r = run(["bash", str(ICI / "verifier-phase.sh"), str(W), "1"])
    check("1. verifier-phase.sh 1 passe (PHASE=2)", r.returncode == 0 and (W / "PHASE.txt").read_text().strip() == "2", r.stdout + r.stderr)

    # Choix sans personne (stubs juges : B bat A, C perd contre A)
    r = run([PY, str(ICI / "sans-personne.py"), "preparer-choix", str(W)])
    check("1b. sans-personne preparer-choix passe", r.returncode == 0, r.stdout + r.stderr)
    (W / "oeil/choix/libre/libre.json").write_text(json.dumps({
        "idees": {"X": "vitrine simple", "Y": "cahier de lot 12 kg", "Z": "liste d'origines"},
        "interchangeable": {"X": "en partie", "Y": "non", "Z": "en partie"},
        "meme_idee": [], "meilleur": "Y", "raison": "Le lot de 12 kg ancre le sujet."
    }), encoding="utf-8")
    def repondre_choix(paire, gagnant_fini, gagnant_dist):
        d = W / "duels-choix" / paire
        cle = json.loads((W / "duels-choix" / f"{paire}.cle.json").read_text(encoding="utf-8"))
        for n, m in cle["agents"].items():
            inv = {v: k for k, v in m.items()}
            rep = {"plus_fini": inv.get(gagnant_fini, "égalité"), "plus_distinctif": inv.get(gagnant_dist, "égalité"), "raison": "stub"}
            (d / f"agent-{n}" / "reponse.json").write_text(json.dumps(rep), encoding="utf-8")
    repondre_choix("B-contre-A", "nouvelle", "nouvelle")
    repondre_choix("C-contre-A", "ancienne", "ancienne")
    repondre_choix("C-contre-B", "ancienne", "ancienne")
    r = run([PY, str(ICI / "sans-personne.py"), "clore-choix", str(W)])
    check("1b. sans-personne clore-choix choisit B et écrit choix.txt + choisi.html",
          r.returncode == 0 and (W / "choix.txt").is_file() and (W / "esquisses/choisi.html").is_file() and "choisi=B" in (W / "choix.txt").read_text(), r.stdout + r.stderr)

    # 2. Phase 2 : construction
    (W / "sujet.md").write_text((W / "sujet.md").read_text(encoding="utf-8") + "\n## Sections\n- hero : cahier de lot 12 kg\n- cafes : 3 sachets avec prix\n- boutiques : Bonapriso et Bafoussam\n- visite : atelier mensuel\n", encoding="utf-8")
    (W / "livrable/index.html").write_text(page_kola(), encoding="utf-8")
    r = run([PY, "outils/controle.py", ".", "--etape", "construction"], cwd=W)
    check("2. controle.py construction passe (0 bloquant)", r.returncode == 0 and (W / "rendus/sain/livrable/index.html").is_file(), r.stdout + r.stderr)
    r = run(["bash", str(ICI / "verifier-phase.sh"), str(W), "2"])
    check("2. verifier-phase.sh 2 passe (alertes.md écrit, PHASE=3)",
          r.returncode == 0 and (W / "alertes.md").is_file() and (W / "PHASE.txt").read_text().strip() == "3", r.stdout + r.stderr)

    # 3. Critique 1 (réparation sur #visite + goût sur #hero dans remarques-1.txt → tour 1 = réparation seule)
    r = run([PY, str(ICI / "sans-personne.py"), "preparer-critique", str(W), "1"])
    check("3. preparer-critique 1 passe", r.returncode == 0, r.stdout + r.stderr)
    (W / "oeil/critique-1/libre/libre.json").write_text(json.dumps({
        "une_seconde": {"idee": "cahier 12 kg", "masse": "bloc accent", "en_gris": "bouton"},
        "propre_au_sujet": "torréfacteur de Bafoussam", "a_enlever": "rien",
        "defauts": [
            {"ou": "#visite", "largeur": 390, "on_voit": "horaire peu détaillé", "on_doit_voir": "horaire et adresse de Bafoussam clairs"},
            {"ou": "#hero", "largeur": 1440, "on_voit": "aération du bloc haut serrée", "on_doit_voir": "marge haute plus ample"}
        ],
        "ne_pas_toucher": "palette", "livrer": "non"
    }), encoding="utf-8")
    run([PY, str(OUTILS / "oeil.py"), "figer", str(W / "oeil/critique-1")])
    (W / "oeil/critique-1/questions/questions.json").write_text(json.dumps({"reponses": [], "defauts_ajoutes": [], "livrer": "non"}), encoding="utf-8")
    r = run([PY, str(ICI / "sans-personne.py"), "clore-critique", str(W), "1"])
    check("3. clore-critique 1 écrit remarques-1.txt", r.returncode == 0 and "#visite" in (W / "remarques-1.txt").read_text(), r.stdout + r.stderr)

    # Constructeur Phase 3 : applique UNIQUEMENT la réparation dans #visite
    (W / "livrable/index.html").write_text(page_kola(visite_note="Premier samedi du mois à 10 h à l'atelier de Bafoussam (quartier Tamdja), gratuite, sur inscription."), encoding="utf-8")
    r = run([PY, "outils/controle.py", ".", "--etape", "remarques-1"], cwd=W)
    check("3. controle.py remarques-1 passe", r.returncode == 0, r.stdout + r.stderr)
    r = run([PY, str(ICI / "sans-personne.py"), "trancher-duel", str(W), "1", "--nature", "reparation", "--cite", "#visite"])
    check("3. trancher-duel 1 (reparation #visite) garde la nouvelle version", r.returncode == 0, r.stdout + r.stderr)
    r = run(["bash", str(ICI / "verifier-phase.sh"), str(W), "3"])
    check("3. verifier-phase.sh 3 passe (apres-phase-3 écrit, PHASE=4)",
          r.returncode == 0 and (W / "rendus/apres-phase-3/index.html").is_file() and (W / "PHASE.txt").read_text().strip() == "4", r.stdout + r.stderr)

    # 4a. Critique 2 (tour 2 : changement de goût sur #hero)
    r = run([PY, str(ICI / "sans-personne.py"), "preparer-critique", str(W), "2"])
    check("4a. preparer-critique 2 passe", r.returncode == 0, r.stdout + r.stderr)
    (W / "oeil/critique-2/libre/libre.json").write_text(json.dumps({
        "une_seconde": {"idee": "cahier 12 kg", "masse": "bloc accent", "en_gris": "bouton"},
        "propre_au_sujet": "torréfacteur de Bafoussam", "a_enlever": "rien",
        "defauts": [{"ou": "#hero", "largeur": 1440, "on_voit": "marge haute serrée", "on_doit_voir": "marge haute plus ample"}],
        "ne_pas_toucher": "palette", "livrer": "non"
    }), encoding="utf-8")
    run([PY, str(OUTILS / "oeil.py"), "figer", str(W / "oeil/critique-2")])
    (W / "oeil/critique-2/questions/questions.json").write_text(json.dumps({"reponses": [], "defauts_ajoutes": [], "livrer": "non"}), encoding="utf-8")
    r = run([PY, str(ICI / "sans-personne.py"), "clore-critique", str(W), "2"])
    check("4a. clore-critique 2 écrit remarques-2.txt", r.returncode == 0 and (W / "remarques-2.txt").is_file(), r.stdout + r.stderr)

    (W / "livrable/index.html").write_text(page_kola(
        visite_note="Premier samedi du mois à 10 h à l'atelier de Bafoussam (quartier Tamdja), gratuite, sur inscription.",
        hero_pad="72px",
    ), encoding="utf-8")
    r = run([PY, "outils/controle.py", ".", "--etape", "remarques-2"], cwd=W)
    check("4a. controle.py remarques-2 passe", r.returncode == 0, r.stdout + r.stderr)
    r = run([PY, str(ICI / "sans-personne.py"), "poser-duel", str(W), "2", "--nature", "gout"])
    check("4a. poser-duel 2 passe", r.returncode == 0, r.stdout + r.stderr)
    cle2 = json.loads((W / "duels-critique/tour-2.cle.json").read_text(encoding="utf-8"))
    for n, m in cle2["agents"].items():
        l = next(k for k, v in m.items() if v == "nouvelle")
        (W / f"duels-critique/tour-2/agent-{n}/reponse.json").write_text(json.dumps({"meilleure": l, "raison": "marge plus respirante"}), encoding="utf-8")
    r = run([PY, str(ICI / "sans-personne.py"), "trancher-duel", str(W), "2", "--nature", "gout"])
    check("4a. trancher-duel 2 (goût) garde la nouvelle version", r.returncode == 0, r.stdout + r.stderr)

    # 4b. Finition (debut → lot amelioration → duel → trancher) + notes-agent.md + verifier-phase.sh 4 → bulletin.md
    r = run([PY, "outils/finition.py", ".", "debut"], cwd=W)
    check("4b. finition.py debut passe", r.returncode == 0, r.stdout + r.stderr)
    (W / "livrable/index.html").write_text(page_kola(
        visite_note="Premier samedi du mois à 10 h à l'atelier de Bafoussam (quartier Tamdja), gratuite, sur inscription.",
        hero_pad="72px",
        cta_label="Commander par e-mail ou WhatsApp",
    ), encoding="utf-8")
    r = run([PY, "outils/finition.py", ".", "lot", "--type", "amelioration"], cwd=W)
    check("4b. finition.py lot --type amelioration pose le duel via outils/duel.py", r.returncode == 0 and (W / "rendus/finition/duel-1/agent-1/consigne.md").is_file(), r.stdout + r.stderr)
    cons1 = (W / "rendus/finition/duel-1/agent-1/consigne.md").read_text(encoding="utf-8")
    check("4b. duel de finition porte le brief de brief.md", "café torréfié" in cons1, cons1[:200])
    clef = json.loads((W / "rendus/finition/duel-1.cle.json").read_text(encoding="utf-8"))
    for n, m in clef["agents"].items():
        l = next(k for k, v in m.items() if v == "nouvelle")
        (W / f"rendus/finition/duel-1/agent-{n}/reponse.json").write_text(json.dumps({"meilleure": l, "raison": "appel plus clair"}), encoding="utf-8")
    r = run([PY, "outils/finition.py", ".", "trancher"], cwd=W)
    check("4b. finition.py trancher garde le lot", r.returncode == 0, r.stdout + r.stderr)

    (W / "notes-agent.md").write_text(
        "## Manque\n- Aucune photo fournie (prises de vue à faire : sachets 250 g, atelier de torréfaction à Bafoussam).\n- Aucun avis client fourni.\n\n"
        "## Hypothèses\n- Lecture sur mobile et bureau pour des clients au Cameroun.\n\n"
        "## Proposition\n- Ajouter une carte des trois coopératives dès qu'un fond illustré validé est fourni.\n",
        encoding="utf-8",
    )
    r = run(["bash", str(ICI / "verifier-phase.sh"), str(W), "4"])
    check("4c. verifier-phase.sh 4 passe et note.py écrit bulletin.md", r.returncode == 0 and (W / "bulletin.md").is_file(), r.stdout + r.stderr)
    bul = (W / "bulletin.md").read_text(encoding="utf-8") if (W / "bulletin.md").is_file() else ""
    requis = ("## Ce qui manque", "## PROUVÉ", "## NON VÉRIFIÉ", "## Finition", "## Proposition non livrée", "## Coût", "meme-modele")
    manq = [k for k in requis if k not in bul]
    check("4c. bulletin.md complet (Manque, PROUVÉ, NON VÉRIFIÉ, Finition, Proposition, Coût)", not manq, f"manque={manq}\n{bul[:500]}")

print("RECETTE RÉUSSIE" if ok else "RECETTE ÉCHOUÉE")
sys.exit(0 if ok else 1)
