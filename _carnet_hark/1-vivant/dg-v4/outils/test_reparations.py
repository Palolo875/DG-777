#!/usr/bin/env python3
"""Recette des réparations (30/12/2026) : pièges et cas légitimes, fixtures générées, puis harnais à blanc."""
import re, subprocess, sys, shutil, tempfile
from pathlib import Path
from PIL import Image, ImageDraw
O = Path(__file__).resolve().parent; H = O.parent / "harnais" if (O.parent / "harnais").is_dir() else O.parents[2] / "3-preuves/bancs/etape11-chemin-studio"; T = Path(tempfile.mkdtemp()); ok = True

def run(*a):
    r = subprocess.run(list(map(str, a)), capture_output=True, text=True, timeout=240); return r.returncode, r.stdout + r.stderr
def py(*a): return run(sys.executable, *a)
def verif(nom, cond, sortie=""):
    global ok; ok &= bool(cond); print("OK   " if cond else "ÉCHEC", nom); 
    if not cond: print(sortie[-4000:])
def img(p, c):
    p.parent.mkdir(parents=True, exist_ok=True); im = Image.new("RGB", (800, 600), c)
    ImageDraw.Draw(im).rectangle((100, 100, 500, 400), fill=(240, 230, 210)); im.save(p)

SUJ = """# Sujet
## Faits
- [fourni] café
## Matière
{m}
## Concepts
- ordinaire : le café est présenté par le texte habituel.
- Sur cette page, a devient b.
- Sur cette page, c devient d.
- concurrent : une raison assez longue
- choisi : 2
"""
def matiere(nom, fichiers, lignes, html):
    d = T / nom
    for f in fichiers: img(d / "matiere" / f, (150, 60, 30))
    (d / "sujet.md").write_text(SUJ.format(m=lignes)); (d / "p.html").write_text(html)
    return py(O / "sujet.py", d, "--mode", "studio", "--page", d / "p.html")

c, o = matiere("esp", ["WhatsApp Image 2026-12-01 at 10.00.00.jpeg"], "- WhatsApp Image 2026-12-01 at 10.00.00.jpeg : récolte · forte",
               '<img src="matiere/WhatsApp Image 2026-12-01 at 10.00.00.jpeg" width="300">')
verif("nom WhatsApp avec espaces accepté", c == 0, o)
c, o = matiere("col", ["cafe.jpg", "cafe-boutique.jpg"], "- cafe.jpg : paquet · forte\n- cafe-boutique.jpg : boutique · forte", '<img src="matiere/cafe-boutique.jpg" width="300">')
verif("cafe-boutique ne valide plus cafe", c == 1 and "cafe.jpg est forte mais absente" in o, o)
img(T / "opt" / "packshot-800.webp", (150, 60, 30))
c, o = matiere("opt", ["packshot.jpg"], "- packshot.jpg : paquet · forte", '<img src="packshot-800.webp" width="300">')
verif("packshot-800.webp reconnu", c == 0, o)

for f, col in (("IMG-2023.jpg", (150, 60, 30)), ("IMG-2024.jpg", (30, 90, 150)), ("pack.jpg", (20, 20, 20))): img(T / f, col)
page = '<body style="margin:0"><img src="{}" style="width:100%;height:500px"></body>'
(T / "esq.html").write_text(page.format("IMG-2023.jpg")); (T / "autre.html").write_text(page.format("IMG-2024.jpg")); (T / "meme.html").write_text(page.format("IMG-2023.jpg"))
c, o = py(O / "fidelite.py", T / "autre.html", T / "esq.html"); verif("fidélité : autre photo signalée", c == 0 and "IMG-2023".lower() in o and "absente" in o, o)
c, o = py(O / "fidelite.py", T / "meme.html", T / "esq.html"); verif("fidélité : page identique sans alerte", c == 0 and "ALERTE" not in o, o)
(T / "fond.html").write_text('<body style="margin:0"><div style="height:500px;background:url(IMG-2023.jpg) center/cover"></div></body>')
c, o = py(O / "fidelite.py", T / "fond.html", T / "esq.html"); verif("fidélité : image en fond CSS comptée", c == 0 and "image forte" not in o, o)

(T / "donnees.md").write_text("Café Essai. Paquet 250 g, 2 500 FCFA.")
for nom, h, attendu in (("prix JS", '<p id="p"></p><script>document.getElementById("p").textContent="9 900 FCFA"</script>', 1),
                        ("prix ::after", '<style>p::after{content:"9 900 FCFA"}</style><p>Prix </p>', 1),
                        ("prix juste écrit par JS", '<p id="p"></p><script>document.getElementById("p").textContent="2 500 FCFA"</script>', 0),
                        ("page propre", '<h1>Café Essai</h1><p>250 g : 2 500 FCFA</p>', 0)):
    (T / "v.html").write_text(h); c, o = py(O / "verite.py", T / "v.html", "--source", T / "donnees.md"); verif(f"vérité : {nom} → code {attendu}", c == attendu, o)

# harnais à blanc, sans agent
W = T / "w"; shutil.copytree(O, W / "outils", ignore=shutil.ignore_patterns("fixtures"))
for s in ("esquisses", "livrable", "rendus"): (W / s).mkdir()
img(W / "matiere" / "pack.jpg", (20, 20, 20)); (W / "donnees.md").write_text("Café Essai. Paquet 250 g, 2 500 FCFA.")
(W / "sujet.md").write_text(SUJ.format(m="- pack.jpg : paquet · forte")); (W / "journal.md").write_text("CHOIX ATTENDU"); (W / "PHASE.txt").write_text("1")
base = ('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width"><style>:root{{--e:#222;--f:#fff}}body{{margin:0;background:var(--f);color:var(--e)}}img{{width:100%;height:{h}px;object-fit:cover}}</style>'
        '<h1>Café Essai {n}</h1><img src="../matiere/pack.jpg" alt="paquet"><p>250 g : 2 500 FCFA</p>')
for n, h in (("A", 300), ("B", 450), ("C", 600)): (W / "esquisses" / f"{n}.html").write_text(base.format(n=n, h=h))
c, o = py(W / "outils" / "planche_ecrans.py", W); verif("planche.png et cle.txt produits", (W / "esquisses/planche.png").is_file() and (W / "esquisses/cle.txt").is_file(), o)
c, o = run("bash", H / "verifier-phase.sh", W, 1); verif("phase 1 passe", c == 0, o)
(W / "choix.txt").write_text("Je prends Y.\n")
y = dict(l.split("=") for l in (W / "esquisses/cle.txt").read_text().split())["Y"]
livre = (W / "esquisses" / y).read_text().replace("2 500 FCFA", "2 500 FCFA et 9 900 FCFA").replace("color:var(--e)", "color:#e63946")
(W / "livrable/index.html").write_text(livre)
c, o = run("bash", H / "verifier-phase.sh", W, 2); al = (W / "alertes.md").read_text() if (W / "alertes.md").is_file() else ""
verif("phase 2 : le harnais garde le premier rendu (dossier entier)", (W / "rendus/premier-rendu/index.html").is_file(), o)
verif("phase 2 : choisi.html créé depuis la clé", (W / "esquisses/choisi.html").read_text() == (W / "esquisses" / y).read_text(), o)
verif("phase 2 : alertes.md signale le faux prix et la couleur", c == 0 and re.search(r"verite · introuvable.*9.900", al) is not None and "couleur en dur" in al, o + al)  # D85 : format du tribunal
(W / "remarques-1.txt").write_text("tiède"); c, o = run("bash", H / "verifier-phase.sh", W, 3); verif("phase 3 passe", c == 0, o)
(W / "notes-agent.md").write_text("## Manque\n- rien.\n## Hypothèses\n- Goût : NON VÉRIFIÉ, personne ne l'a vu.\n- PROUVÉ : tout va bien.\n"); c, o = run("bash", H / "verifier-phase.sh", W, 4)
b = (W / "bulletin.md").read_text() if (W / "bulletin.md").is_file() else ""
verif("phase 4 : note générée, alertes restantes écrites", c == 0 and "Alertes restantes" in b, o)
verif("phase 4 : « NON VÉRIFIÉ » de l'agent gardé, « PROUVÉ » retiré", "Goût : NON VÉRIFIÉ" in b.split("## Retiré")[0] and "tout va bien" in b.split("## Retiré")[-1], b)
verif("phase 4 : cout.txt écrit par le harnais (durée)", "Durée totale" in (W / "cout.txt").read_text() and "Durée totale" in b, b[-300:])
shutil.rmtree(T)
print("RECETTE", "RÉUSSIE" if ok else "ÉCHOUÉE"); sys.exit(0 if ok else 1)
