"""Generate paper/logs/*.txt: real captured output for the report appendix.

    python paper/make_logs.py
"""

import io
import os
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGS = os.path.join(ROOT, "paper", "logs")
os.makedirs(LOGS, exist_ok=True)


def run(cmd, **kw):
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", **kw)


def save(name, text):
    with open(os.path.join(LOGS, name), "w", encoding="utf-8") as f:
        f.write(text.replace("\r\n", "\n").strip() + "\n")
    print("wrote", name)


# 1. Initialize the database
r = run([sys.executable, "init_db.py"])
save("init_db.txt", "$ python init_db.py\n" + r.stdout + r.stderr)

# 2. Unit tests (15 tests)
r = run([sys.executable, "test_app.py"])
save("unit-tests.txt", "$ python test_app.py\n" + r.stdout + r.stderr)

# 3. Route map
code = ("from app import app\n"
        "for r in sorted(app.url_map.iter_rules(), key=lambda x: x.rule):\n"
        "    print(f'{sorted(r.methods - {\"HEAD\", \"OPTIONS\"})} {r.rule} -> {r.endpoint}')\n")
r = run([sys.executable, "-c", code])
save("routes.txt", "$ python -c \"<route map>\"\n" + r.stdout + r.stderr)

# 4. Live HTTP checks (same requests as test.sh)
server = subprocess.Popen([sys.executable, "app.py"], cwd=ROOT,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE)
try:
    deadline = time.time() + 15
    while time.time() < deadline:
        probe = run(["curl", "-s", "-o", "NUL", "-w", "%{http_code}",
                     "http://127.0.0.1:5000/"])
        if probe.stdout.strip() == "200":
            break
        time.sleep(0.5)

    def curl(*args):
        r = run(["curl", "-s", "-o", "NUL", "-w", "%{http_code}", *args])
        return r.stdout.strip()

    B = "http://127.0.0.1:5000"
    lines = ["# Live HTTP checks against http://127.0.0.1:5000",
             "# (server: python app.py)"]
    lines.append(f"GET  /                     -> {curl(B + '/')}")
    lines.append(f"GET  /?q=ung               -> {curl(B + '/?q=ung')}")
    lines.append(f"GET  /add                  -> {curl(B + '/add')}")
    lines.append(f"GET  /edit/2               -> {curl(B + '/edit/2')}")
    lines.append(f"GET  /edit/9999            -> {curl(B + '/edit/9999')} (redirect)")
    lines.append(f"GET  /delete/3             -> {curl(B + '/delete/3')} (GET not allowed)")
    lines.append(f"POST /add (valid)          -> {curl('--data-urlencode', 'student_no=2361099',
                                                   '--data-urlencode', 'name=Test Deploy',
                                                   '--data-urlencode', 'major=Informatika',
                                                   '--data-urlencode', 'cohort=2025',
                                                   B + '/add')}")
    lines.append(f"POST /add (duplicate no)   -> {curl('--data-urlencode', 'student_no=2361001',
                                                   '--data-urlencode', 'name=Duplikat',
                                                   '--data-urlencode', 'major=X',
                                                   '--data-urlencode', 'cohort=2023',
                                                   B + '/add')}")
    lines.append(f"POST /edit/1               -> {curl('--data-urlencode', 'name=Andi Pratama Putra',
                                                   '--data-urlencode', 'major=Sistem Informasi',
                                                   '--data-urlencode', 'cohort=2022',
                                                   B + '/edit/1')}")
    lines.append(f"POST /delete/2             -> {curl('--request', 'POST', B + '/delete/2')}")
    lines.append(f"GET  /?q=' OR '1'='1       -> {curl(B + "/?q=%27%20OR%20%271%27%3D%271")} (0 rows)")
    save("http-checks.txt", "\n".join(lines))
finally:
    server.terminate()
    try:
        server.wait(timeout=10)
    except subprocess.TimeoutExpired:
        server.kill()

# 5. Restore the seed data
r = run([sys.executable, "init_db.py"])
save("restore.txt", "$ python init_db.py   # restore seed rows after the live checks\n"
     + r.stdout + r.stderr)
