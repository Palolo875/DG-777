#!/usr/bin/env python3
"""Recette duel.py (pièce 8, D86) : deux agents, deux ordres, clé hors des dossiers, règles de décision, choix D82."""
import json, subprocess, sys, tempfile
from pathlib import Path
O = Path(__file__).resolve().parent; ok = []
def run(*a): return subprocess.run([sys.executable, O / "duel.py", *map(str, a)], capture_output=True, text=True)
def t(nom, cond): ok.append(cond); print(("OK  " if cond else "ÉCHEC ") + nom)
T = Path(tempfile.mkdtemp())
def page(nom, coul):
    p = T / nom; p.write_text(f"<!doctype html><html><head><meta name=viewport content='width=device-width'></head><body style='margin:0;background:{coul}'><main><h1>{nom}</h1><p>texte</p></main></body></html>"); return p
anc, nouv = page("ancienne.html", "#eee"), page("nouvelle.html", "#fde")
D = T / "duel"
r = run("poser", anc, nouv, "--brief", "Test.", "--sortie", D)
t("poser : code 0, deux dossiers d'agents", r.returncode == 0 and (D / "agent-1" / "consigne.md").exists() and (D / "agent-2" / "consigne.md").exists())
cle = json.loads(Path(str(D) + ".cle.json").read_text())
t("clé hors des dossiers des agents", not list(D.rglob("*cle*")))
m1, m2 = cle["agents"]["1"], cle["agents"]["2"]
t("lettres différentes d'un agent à l'autre", set(m1) != set(m2))
t("agent 1 voit l'ancienne d'abord, agent 2 la nouvelle d'abord", list(m1.values()) == ["ancienne", "nouvelle"] and list(m2.values()) == ["nouvelle", "ancienne"])
t("images préfixées par la lettre, 390 et 1440", all((D / f"agent-{n}" / f"{l}-premier-{w}.png").exists() for n, m in (("1", m1), ("2", m2)) for l in m for w in (390, 1440)))
inv = lambda m: {v: k for k, v in m.items()}
def reponses(v1, v2):
    for n, m, v in (("1", m1, v1), ("2", m2, v2)):
        (D / f"agent-{n}" / "reponse.json").write_text(json.dumps({"meilleure": inv(m).get(v, v), "raison": "x"}))
st_ok = T / "eprouve.json"; st_ok.write_text('{"statut": "eprouve"}')
reponses("nouvelle", "nouvelle"); r_ep = run("trancher", D, "--statut", st_ok); d_ep = json.loads((D / "decision.json").read_text())
t("juge éprouvé, nouvelle deux fois → gardée (0), goût vérifié par le juge", r_ep.returncode == 0 and "goût vérifié par le juge" in d_ep["note"] and "NON VÉRIFIÉ" not in d_ep["note"])
reponses("nouvelle", "ancienne"); t("avis qui change avec l'ordre → l'ancienne reste (1)", run("trancher", D, "--statut", st_ok).returncode == 1)
reponses("égalité", "nouvelle"); t("égalité → l'ancienne reste (1)", run("trancher", D, "--statut", st_ok).returncode == 1)
reponses("nouvelle", "nouvelle"); r_ne = run("trancher", D); d_ne = json.loads((D / "decision.json").read_text())
t("D105 : juge non éprouvé, nouvelle deux fois → gardée (0), étiquette NON VÉRIFIÉ", r_ne.returncode == 0 and "goût choisi par un juge non éprouvé, NON VÉRIFIÉ" in d_ne["note"])
rec0 = T / "recale0.json"; rec0.write_text('{"statut": "recale"}')
r_rec = run("trancher", D, "--statut", rec0); d_rec = json.loads((D / "decision.json").read_text())
t("D115 : juge recalé, goût → l'ancienne reste (1), design non jugé", r_rec.returncode == 1 and "design non jugé" in d_rec["note"])
r_sj = run("trancher", D, "--palier", "sans-juge"); d_sj = json.loads((D / "decision.json").read_text())
t("D114 : palier sans-juge, goût → l'ancienne reste (1), design non jugé", r_sj.returncode == 1 and "design non jugé" in d_sj["note"])
oe = T / "oeil.json"; oe.write_text(json.dumps({"defauts_libre": [{"ou": "tranche 1, bouton commander", "on_voit": "bouton sous la ligne de flottaison"}], "defauts_questions": []}))
po_ok = T / "portee-ok.json"; po_ok.write_text('{"BLOQUANT": [], "ALERTE": [], "ZONE": [["css","css","x"]]}')
po_hors = T / "portee-hors.json"; po_hors.write_text('{"BLOQUANT": [], "ALERTE": [["css","css","hors zone déclaré"]], "ZONE": []}')
tr_ok = T / "tr-ok.json"; tr_ok.write_text('{"constats": [{"niveau": "BLOQUANT", "statut": "préexistant"}]}')
tr_bl = T / "tr-bl.json"; tr_bl.write_text('{"constats": [{"niveau": "BLOQUANT", "statut": "introduit"}]}')
cite = "Je répare : tranche 1, bouton Commander remonté au premier écran."
def rep(po, tr, ci=cite, st=None):
    a = ["trancher", D, "--nature", "reparation", "--oeil", oe, "--cite", ci, "--portee", po, "--tribunal", tr]
    return run(*(a + (["--statut", st] if st else []))).returncode
reponses("ancienne", "nouvelle")
t("réparation a+b+c, juge non éprouvé → gardée (0), note goût NON VÉRIFIÉ", rep(po_ok, tr_ok) == 0 and "NON VÉRIFIÉ" in json.loads((D / "decision.json").read_text())["note"])
t("réparation : changement hors zone (même déclaré) → ancienne (1)", rep(po_hors, tr_ok) == 1)
t("réparation : bloquant introduit → ancienne (1)", rep(po_ok, tr_bl) == 1)
t("réparation : aucun défaut de l'œil cité → ancienne (1)", rep(po_ok, tr_ok, ci="J'ai amélioré l'ensemble.") == 1)
reponses("ancienne", "ancienne")
t("réparation, juge éprouvé qui préfère l'ancienne deux fois → ancienne (1)", rep(po_ok, tr_ok, st=st_ok) == 1)
t("réparation, juge non éprouvé qui préfère l'ancienne → gardée quand même (0)", rep(po_ok, tr_ok) == 0)
# choix D82
P = T / "projet"; E = P / "esquisses"; E.mkdir(parents=True)
for l, c in zip("ABC", ("#eee", "#cde", "#edc")):
    (E / f"{l}.html").write_text(page(f"{l}.html", c).read_text())
r = run("choix", P, "--brief", "Test.")
S = P / "duels-choix"
t("choix : trois duels posés (B-A, C-A, C-B), deux agents chacun", r.returncode == 0 and all((S / n / f"agent-{k}" / "consigne.md").exists() for n in ("B-contre-A", "C-contre-A", "C-contre-B") for k in "12"))
def choix_rep(nom, fini, dist):
    c = json.loads(Path(str(S / nom) + ".cle.json").read_text())
    for n, m in c["agents"].items():
        i = {v: k for k, v in m.items()}
        (S / nom / f"agent-{n}" / "reponse.json").write_text(json.dumps({"plus_fini": i.get(fini, fini), "plus_distinctif": i.get(dist, dist)}))
choix_rep("B-contre-A", "égalité", "nouvelle"); choix_rep("C-contre-A", "ancienne", "nouvelle"); choix_rep("C-contre-B", "égalité", "égalité")
run("trancher-choix", P)
cj = json.loads((E / "choix-juge.json").read_text())
t("choix : B bat A deux fois (juge non éprouvé) → B + étiquette NON VÉRIFIÉ", cj["choisi"] == "B" and "goût choisi par un juge non éprouvé, NON VÉRIFIÉ" in cj["note"] and (E / "choisi.html").read_text() == (E / "B.html").read_text())
run("trancher-choix", P, "--statut", st_ok)
cj_ep = json.loads((E / "choix-juge.json").read_text())
t("choix : juge éprouvé → B + goût vérifié par le juge", cj_ep["choisi"] == "B" and "goût vérifié par le juge" in cj_ep["note"] and "NON VÉRIFIÉ" not in cj_ep["note"])
rec = T / "recale.json"; rec.write_text('{"statut": "recale"}')
run("trancher-choix", P, "--statut", rec)
cj_rec = json.loads((E / "choix-juge.json").read_text())
t("choix : juge recalé → A reste + design non jugé", cj_rec["choisi"] == "A" and "design non jugé" in cj_rec["note"])
choix_rep("C-contre-A", "égalité", "nouvelle"); run("trancher-choix", P)
t("choix : B et C battent A, rien ne les départage → A reste", json.loads((E / "choix-juge.json").read_text())["choisi"] == "A")
print(f"{sum(ok)}/{len(ok)}"); print("RECETTE RÉUSSIE" if all(ok) else "RECETTE ÉCHOUÉE"); sys.exit(0 if all(ok) else 1)
