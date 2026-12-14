"""Copy runtime evidence into paper/logs/ for the report.

    python paper/collect_deploy_logs.py
"""
import os
import shutil

PAPER = os.path.dirname(os.path.abspath(__file__))
LOGS = os.path.join(PAPER, "logs")
DEMO = os.path.join(PAPER, "deploy_demo")

for name in ("deploy_session.log", "deploy_http_proof.txt"):
    src = os.path.join(DEMO, name)
    dst = os.path.join(LOGS, name)
    shutil.copyfile(src, dst)
    print("copied", name, os.path.getsize(dst), "bytes")
