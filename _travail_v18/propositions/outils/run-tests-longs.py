#!/usr/bin/env python3
# Lanceur des tests longs de fin de lot (origine : /workspace/lot1-verif/end6/run.py).
# Chemins fixes, propres à la machine de travail ; les adapter avant de relancer ailleurs :
# - ROOT : racine du dépôt DG-777 ; CWD en dérive et désigne le paquet _travail_v18/base-v18.
# - PY : interpréteur Python de l'environnement virtuel, doté des dépendances des tests.
# - OUT : dossier de sortie existant (journaux .txt et summary.json, écrasés à chaque lancement).
# - PATH : ajoute le dossier bin du même environnement virtuel à celui des sous-processus.
# - /proc : système Linux, utilisé pour observer les processus de navigateur.
import subprocess, time, json, os, pathlib, datetime

ROOT = "/workspace/DG-777"
CWD = ROOT + "/_travail_v18/base-v18"
PY = "/workspace/lot1-verif/venv/bin/python"
OUT = pathlib.Path("/workspace/lot1-verif/end6")
SUITES = [
    ("test_read_route", []),
    ("test_parcours", ["--require-browser"]),
    ("test_audit_regressions", []),
    ("test_check_render", ["--require-browser"]),
    ("test_regard", ["--require-browser"]),
]

def snapshot():
    procs = {}
    for p in os.listdir("/proc"):
        if not p.isdigit():
            continue
        try:
            stat = pathlib.Path(f"/proc/{p}/stat").read_text()
            rest = stat[stat.rfind(")") + 2:].split()
            cmd = pathlib.Path(f"/proc/{p}/cmdline").read_bytes().replace(b"\0", b" ").decode(errors="replace")
            exe = os.readlink(f"/proc/{p}/exe")
            procs[int(p)] = (int(rest[1]), exe, cmd)
        except (OSError, ValueError):
            pass
    return procs

results = []
for name, args in SUITES:
    cmd = [PY, "-u", f"scripts/{name}.py", *args]
    start = time.time()
    env = dict(os.environ, PATH="/workspace/lot1-verif/venv/bin:" + os.environ["PATH"])
    browsers = {}
    with open(OUT / f"{name}.txt", "w") as log:
        p = subprocess.Popen(cmd, cwd=CWD, stdout=log, stderr=subprocess.STDOUT, env=env)
        while p.poll() is None:
            procs = snapshot()
            descendants = {p.pid}
            changed = True
            while changed:
                changed = False
                for pid, (ppid, exe, c) in procs.items():
                    if ppid in descendants and pid not in descendants:
                        descendants.add(pid)
                        changed = True
            for pid in descendants:
                if pid in procs:
                    exe = procs[pid][1]
                    if any(k in pathlib.Path(exe).name.lower() for k in ("chrom", "headless")):
                        browsers[pid] = exe
            time.sleep(0.25)
    status = subprocess.check_output(["git", "status", "--porcelain", "--ignored", "-uall"], cwd=ROOT, text=True)
    status = [l for l in status.splitlines() if "__pycache__" not in l]
    r = dict(suite=name, command=" ".join(cmd), cwd=CWD, exit_code=p.returncode,
             seconds=round(time.time()-start, 2), browser_processes_observed=len(browsers),
             browser_executables=sorted(set(browsers.values())), git_stray=status,
             finished=datetime.datetime.now().astimezone().isoformat())
    results.append(r)
    (OUT / "summary.json").write_text(json.dumps(results, indent=2, ensure_ascii=False))
    print(json.dumps(r, ensure_ascii=False), flush=True)
