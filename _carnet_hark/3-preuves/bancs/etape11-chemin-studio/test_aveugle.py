import subprocess, sys, tempfile, json
from pathlib import Path
d = Path(tempfile.mkdtemp()); A = d/"a"; B = d/"b"
for x, m in ((A, "page A"), (B, "page B")):
    (x/"livrable").mkdir(parents=True); (x/"livrable/index.html").write_text(m)
cle = d/"cle.json"; py = [sys.executable, str(Path(__file__).with_name("aveugle.py"))]
ok = True
def run(*a): return subprocess.run(py + list(a), capture_output=True, text=True)
r = run("tirer", "p1", str(A), str(B), "--cle", str(cle)); ok &= r.returncode == 0 and "A" not in r.stdout.replace("ARRÊT", "")
ok &= run("tirer", "p1", str(A), str(B), "--cle", str(cle)).returncode == 2           # pas de second tirage
r = run("envoyer", "p1", "--cle", str(cle), "--quoi", "livrable/index.html", "--vers", str(d/"envoi")); ok &= r.returncode == 0
k = json.loads(cle.read_text())["p1"]
ok &= (d/"envoi/p1/X/index.html").read_text() == Path(k["X"], "livrable/index.html").read_text()
(d/"rem.txt").write_text("trop tiède"); run("ecrire", "p1", "--cle", str(cle), "--etiquette", "Y", "--fichier", "remarques-1.txt", "--depuis", str(d/"rem.txt"))
ok &= Path(k["Y"], "remarques-1.txt").read_text() == "trop tiède" and not Path(k["X"], "remarques-1.txt").exists()
ok &= "X =" in run("reveler", "p1", "--cle", str(cle)).stdout
tir = set()
for g in range(20):
    c2 = d/f"c{g}.json"; run("tirer", "p", str(A), str(B), "--cle", str(c2), "--graine", str(g)); tir.add(json.loads(c2.read_text())["p"]["bras"]["X"])
ok &= tir == {"A", "B"}                                                            # le tirage varie
# Défaut 9 : étiquettes au choix (--lettres P Q)
r_pq = run("tirer", "p2", str(A), str(B), "--cle", str(cle), "--graine", "7", "--lettres", "P", "Q")
r_env = run("envoyer", "p2", "--cle", str(cle), "--quoi", "livrable/index.html", "--vers", str(d/"envoi"))
r_ec = run("ecrire", "p2", "--cle", str(cle), "--etiquette", "Q", "--fichier", "note.txt", "--depuis", str(d/"rem.txt"))
r_rev = run("reveler", "p2", "--cle", str(cle))
ok &= (r_pq.returncode == 0 and r_env.returncode == 0 and r_ec.returncode == 0
       and (d/"envoi/p2/P/index.html").is_file() and (d/"envoi/p2/Q/index.html").is_file()
       and "P =" in r_rev.stdout and "Q =" in r_rev.stdout)
ok &= run("tirer", "p3", str(A), str(B), "--cle", str(cle), "--lettres", "P", "P").returncode == 2
print("Recette aveugle.py", "RÉUSSIE" if ok else "ÉCHEC"); sys.exit(0 if ok else 1)
