#!/usr/bin/env python3
"""Recette finition.py + note.py (pièce 9, D87). Dossiers temporaires, aucun agent, 0 jeton. Lente (~6 min) : chaque lot rend la page."""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path
O = Path(__file__).resolve().parent; T = Path(tempfile.mkdtemp()); ok = True
sys.path.insert(0, str(O)); import finition
DON = "# Données\n- Terrific Coffee, Douala, Bonapriso.\n- Café de Melong, paquet de 250 g : 3 500 FCFA.\n- Ouvert du mardi au samedi, de 9 h à 19 h.\n"
TEXTE = "".join(f"<section id=\"s{i}\"><h2>Le geste du matin</h2><p>Le grain est moulu devant vous, puis versé lentement sur le filtre. "
                "On prend le temps de laisser l'eau mouiller la mouture avant de verser le reste.</p></section>" for i in range(8))
PAGE = """<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Terrific Coffee, Bonapriso</title><meta name="description" content="Café de Melong à Bonapriso, Douala.">
<style>:root{--fond:#F3ECE1;--encre:#221A14;--brique:#7A2E1F;--texte:system-ui,sans-serif}body{margin:0;background:var(--fond);color:var(--encre);font:17px/1.5 var(--texte)}
main{max-width:40rem;margin:0 auto;padding:24px 20px}h1{font-size:2.4rem;line-height:1.15TITRE}.vide{VIDECSS}
.btn{display:inline-block;padding:12px 18px;background:BOUTON;color:#fff;text-decoration:none}</style></head>
<body><main><h1>Terrific Coffee, Bonapriso</h1><p>Café de Melong, paquet de 250&nbsp;g&nbsp;: <strong>PRIX</strong>.</p>
<p>Ouvert du mardi au samedi, de 9&nbsp;h à 19&nbsp;h.</p><p><a class="btn" href="https://wa.me/">Commander sur WhatsApp</a></p>VIDE
TEXTE<!--COMMENT--></main></body></html>"""
VIDE = ['fini|bloc vide|390|div.vide', 'fini|bloc vide|1440|div.vide']


def dossier(nom):
    D = T / nom; (D / "livrable").mkdir(parents=True); (D / "donnees.md").write_text(DON, encoding="utf-8"); return D
def page(D, titre="", bouton="var(--brique)", prix="3&nbsp;500&nbsp;FCFA", vide=True, comment="", videcss="height:160px"):
    h = (PAGE.replace("VIDECSS", videcss).replace("TITRE", titre).replace("BOUTON", bouton).replace("PRIX", prix).replace("VIDE", '<div class="vide"></div>' if vide else "")
         .replace("TEXTE", TEXTE).replace("<!--COMMENT-->", f"<!--{comment}-->"))
    (D / "livrable/index.html").write_text(h, encoding="utf-8")
def f(D, *args):
    r = subprocess.run([sys.executable, O / "finition.py", D, *args], capture_output=True, text=True, timeout=1800)
    return r.returncode, r.stdout + r.stderr
def lot(D, typ, *cites):
    return f(D, "lot", "--type", typ, *sum((["--cite", c] for c in cites), []))
def etat(D): return json.loads((D / "rendus/finition/finition.json").read_text())
def verif(nom, cond, sortie=""):
    global ok; ok &= bool(cond); print("OK   " if cond else "ÉCHEC", nom, flush=True)
    if not cond: print(sortie[-1500:])
def livre(D): return (D / "livrable/index.html").read_text()

# 1. Bruit : horloge et animation figées → deux rendus identiques
P = T / "horloge.html"
P.write_text("<!doctype html><html><head><meta charset='utf-8'><style>@keyframes t{to{transform:translateX(200px)}}.a{width:40px;height:40px;background:red;animation:t 3s infinite}</style></head>"
             "<body><p id='h'></p><div class='a'></div><script>setInterval(()=>{document.getElementById('h').textContent='Ouvert, il est '+new Date().toTimeString().slice(0,8)},50)</script></body></html>")
c1 = finition.captures(P, T / "h1"); import time; time.sleep(1.5); c2 = finition.captures(P, T / "h2")
verif("bruit : même version rendue deux fois (horloge, animation) = 0 %", all(finition.ecart(c1[w], c2[w]) == 0 for w in finition.LARGEURS))

# 2. Page longue, dossier A (palier sans-juge) : réparation valide, titre resserré, bloquant, 4e lot, revenir, note
A = dossier("a"); (A / "juge.txt").write_text("sans-juge\n"); page(A)
c, o = f(A, "debut", "--mode", "simple"); verif("début : v0 gardée, bruit mesuré", c == 0 and (A / "rendus/finition/v0/plein-390.png").exists(), o)
page(A, vide=False); c, o = lot(A, "reparation", *VIDE)
verif("réparation : constat cité disparu, dans sa zone → gardée (v1)", c == 0 and etat(A)["courante"] == 1, o)
page(A, vide=False, titre=";letter-spacing:-0.02em"); c, o = lot(A, "amelioration")
e = etat(A)["lots"][-1]
verif("titre resserré sur page longue : compte comme un changement (pas d'arrêt), mis en proposition (sans-juge)",
      c == 1 and e["issue"] == "proposition" and any(v > 0 for v in e["ecart"].values()) and "letter-spacing" not in livre(A), o + str(e.get("ecart")))
page(A, vide=False, prix="4&nbsp;900&nbsp;FCFA"); c, o = lot(A, "reparation", *VIDE)
verif("lot avec bloquant (faux prix) : annulé, v1 remise", c == 1 and etat(A)["lots"][-1]["issue"] == "annulé" and "3&nbsp;500" in livre(A), o)
c, o = lot(A, "reparation", *VIDE); verif("4e lot : refusé (3 lots au plus)", c == 3, o)
c, o = f(A, "revenir", "v0"); verif("revenir v0 : la page d'origine revient", c == 0 and 'class="vide"' in livre(A), o)
f(A, "revenir", "v1")
(A / "notes-agent.md").write_text("## Manque\n- Photo de la boutique à prendre.\n## Hypothèses\n- Public : voisins du quartier.\n- PROUVÉ : tout est parfait.\n", encoding="utf-8")
r = subprocess.run([sys.executable, O / "note.py", A], capture_output=True, text=True); n = (A / "bulletin.md").read_text() if (A / "bulletin.md").exists() else ""
verif("note générée : ordre fixe, lot annulé en ÉCHEC, proposition citée, ligne « PROUVÉ » de l'agent retirée",
      r.returncode == 0 and n.index("## Ce qui manque") < n.index("## PROUVÉ") < n.index("## NON VÉRIFIÉ") < n.index("## ÉCHEC")
      and "Lot 3 de finition annulé" in n and "propositions/lot-2" in n and "Photo de la boutique" in n
      and "## Retiré du texte de l'agent" in n and "tout est parfait" not in n.split("## Retiré")[0], r.stdout + n)
page(A, vide=False, bouton="#123456")
r = subprocess.run([sys.executable, O / "note.py", A], capture_output=True, text=True)
verif("note sur une version non jugée : refusée (code 1)", r.returncode == 1, r.stdout)

# 3. Dossier B : arrêt sur captures identiques, réparation requalifiée, alerte qui n'annule pas
B = dossier("b"); page(B); f(B, "debut", "--mode", "simple")
page(B, comment="rien"); c, o = lot(B, "amelioration")
verif("amélioration sans changement visible : arrêt", c == 3 and etat(B)["arret"], o)
page(B, titre=";letter-spacing:-0.02em"); c, o = lot(B, "amelioration")
verif("après l'arrêt : plus d'amélioration", c == 3 and len(etat(B)["lots"]) == 1, o)
page(B, titre=";letter-spacing:-0.02em"); c, o = lot(B, "reparation", *VIDE)
verif("réparation dont le constat reste : requalifiée en amélioration (refusée après l'arrêt)",
      c == 1 and etat(B)["lots"][-1]["type"] == "amelioration" and "letter-spacing" not in livre(B), o)
page(B, videcss="height:0;border-top:3px solid #123456"); c, o = lot(B, "reparation", *VIDE)
t = json.loads((B / "tribunal.json").read_text())
verif("réparation dans sa zone qui introduit une alerte (couleur en dur) : gardée, l'alerte reste au tribunal",
      c == 0 and etat(B)["lots"][-1]["issue"] == "gardé" and any(x["niveau"] == "ALERTE" and x["statut"] == "introduit" for x in t["constats"])
      and not any(x["niveau"] == "BLOQUANT" for x in t["constats"]), o + str([x["cle"] for x in t["constats"] if x["statut"] == "introduit"]))
E = dossier("e"); (E / "juge.txt").write_text("sans-juge\n"); page(E); f(E, "debut", "--mode", "simple")
page(E, vide=False, bouton="#123456"); c, o = lot(E, "reparation", *VIDE)
verif("réparation qui touche aussi hors de sa zone (bouton recoloré) : requalifiée, mise en proposition (sans-juge)",
      c == 1 and etat(E)["lots"][-1]["type"] == "amelioration" and 'class="vide"' in livre(E), o)

# 4. Dossier C : point pour l'œil cité (requalifié → duel non éprouvé), puis D105/D115 (gagne deux fois / ordre / recalé)
C = dossier("c"); (C / "brief.md").write_text("Brief Kola Studio D124.\n", encoding="utf-8"); (C / "brief.txt").unlink(missing_ok=True); page(C); f(C, "debut", "--mode", "simple")
def repondre(D, prefere):
    w = etat(D)["attente"]; cle = json.loads(Path(str(D / w["duel"]) + ".cle.json").read_text())
    for i, (n, m) in enumerate(sorted(cle["agents"].items())):
        l = next(k for k, v in m.items() if v == prefere[i])
        ((D / w["duel"]) / f"agent-{n}" / "reponse.json").write_text(json.dumps({"meilleure": l, "raison": "test"}))
page(C, vide=False); c, o = lot(C, "reparation", "oeil|regard|390|h1")
verif("D105 : réparation qui cite l'œil → requalifiée en amélioration, duel posé même sans juge éprouvé",
      c == 0 and etat(C)["lots"][-1]["type"] == "amelioration" and etat(C)["attente"], o)
verif("D124 : finition.py lit brief.md et le transmet au duel",
      "Brief Kola Studio D124." in ((C / etat(C)["attente"]["duel"]) / "agent-1" / "consigne.md").read_text(encoding="utf-8"))
repondre(C, ["nouvelle", "nouvelle"]); c, o = f(C, "trancher")
verif("D105 : juge non éprouvé, gagne dans les deux ordres → gardée (étiquette NON VÉRIFIÉ)",
      c == 0 and etat(C)["courante"] == 1 and any("NON VÉRIFIÉ" in r for r in etat(C)["lots"][-1]["raisons"]), o)
(C / "juge-statut.json").write_text('{"statut": "eprouve"}')
page(C, vide=False, titre=";letter-spacing:-0.02em"); c, o = lot(C, "amelioration")
repondre(C, ["ancienne", "nouvelle"]); c, o = f(C, "trancher")
verif("D105 : avis qui change avec l'ordre → l'avant reste, amélioration en proposition",
      c == 1 and "letter-spacing" not in livre(C) and etat(C)["courante"] == 1, o)
(C / "juge-statut.json").write_text('{"statut": "recale"}')
page(C, vide=False, bouton="#1F4E7A"); c, o = lot(C, "amelioration")
verif("D115 : juge recalé → aucun duel, amélioration en proposition (design non jugé)",
      c == 1 and not etat(C)["attente"] and "#1F4E7A" not in livre(C) and any("design non jugé" in r for r in etat(C)["lots"][-1]["raisons"]), o)


# Défaut 2 : finition.json stocke des chemins relatifs → trancher fonctionne après déplacement du dossier
M1 = T / "depl-orig"; M2 = T / "depl-final"
(M1 / "livrable").mkdir(parents=True)
(M1 / "livrable/index.html").write_text("<!doctype html><html lang='fr'><head><meta charset='utf-8'><title>T</title></head><body><main><h1>Titre</h1><p>Texte.</p></main></body></html>", encoding="utf-8")
(M1 / "rendus/finition/v0/livrable").mkdir(parents=True)
shutil.copy2(M1 / "livrable/index.html", M1 / "rendus/finition/v0/livrable/index.html")
(M1 / "rendus/finition/v0/tribunal.json").write_text(json.dumps({"constats": []}), encoding="utf-8")
Pm = M1 / "rendus/finition/propositions/lot-1"; (Pm / "livrable").mkdir(parents=True)
shutil.copy2(M1 / "livrable/index.html", Pm / "livrable/index.html")
(Pm / "tribunal.json").write_text(json.dumps({"constats": []}), encoding="utf-8")
Dm = M1 / "rendus/finition/duel-1"; (Dm / "agent-1").mkdir(parents=True); (Dm / "agent-2").mkdir(parents=True)
Path(str(Dm) + ".cle.json").write_text(json.dumps({"question": "duel", "agents": {"1": {"B": "ancienne", "C": "nouvelle"}, "2": {"D": "nouvelle", "E": "ancienne"}}}), encoding="utf-8")
(Dm / "agent-1/reponse.json").write_text(json.dumps({"meilleure": "C"}), encoding="utf-8")
(Dm / "agent-2/reponse.json").write_text(json.dumps({"meilleure": "D"}), encoding="utf-8")
(M1 / "rendus/finition/finition.json").write_text(json.dumps({
    "mode": "studio", "courante": 0, "bruit": {"390": 0.01, "1440": 0.01},
    "versions": [{"n": 0, "type": "initiale"}],
    "lots": [{"n": 1, "declare": "amelioration", "cite": [], "type": "amelioration", "issue": "duel en attente", "raisons": []}],
    "attente": {"lot": 1, "duel": "rendus/finition/duel-1", "proposition": "rendus/finition/propositions/lot-1"},
    "arret": None
}), encoding="utf-8")
shutil.move(str(M1), str(M2))
c_m, o_m = f(M2, "trancher")
verif("défaut 2 : trancher après déplacement du dossier (chemins relatifs dans finition.json)",
      c_m == 0 and "gardé" in o_m and not etat(M2)["attente"], o_m)

shutil.rmtree(T, ignore_errors=True)
print("Recette finition.py + note.py", "RÉUSSIE" if ok else "ÉCHOUÉE"); sys.exit(0 if ok else 1)
