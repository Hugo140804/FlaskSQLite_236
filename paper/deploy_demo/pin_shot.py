"""Screenshot the deployed app the way the laptop sees it:
http://<Pi-IP>:8000/  ->  http://127.0.0.1:8000 with a Host override.

    python paper/deploy_demo/pin_shot.py
"""
import base64
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(HERE, "..", "screenshots")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
PI_IP = "192.168.1.42"          # IP 'Pi' pada simulasi (lihat deploy_session.log)


def shot_from_pi(path, name, width=1280, height=760):
    """Fetch the page as if requested via the Pi's IP, drop a banner, screenshot."""
    import urllib.request
    req = urllib.request.Request(f"http://127.0.0.1:8000{path}",
                                 headers={"Host": f"{PI_IP}:8000"})
    html = urllib.request.urlopen(req, timeout=10).read().decode()
    banner = (
        '<div style="position:fixed;top:0;left:0;right:0;z-index:9999;'
        'background:#1f2937;color:#fff;font:13px Consolas,monospace;'
        'padding:7px 14px">http://' + PI_IP + ':8000' + path + '</div>'
        '<div style="height:34px"></div>')
    html = html.replace("<body>", "<body>" + banner, 1)
    html = html.replace('href="/static/', 'href="http://127.0.0.1:8000/static/')
    tmp = os.path.join(HERE, "_tmp.html")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(html)
    out = os.path.join(SHOTS, name)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
                    "--no-first-run", "--hide-scrollbars",
                    f"--window-size={width},{height}", f"--screenshot={out}",
                    "file:///" + tmp.replace("\\", "/")],
                   capture_output=True)
    os.remove(tmp)
    print("wrote", out)


if __name__ == "__main__":
    for path, name in [("/", "pi-browser-01-list.png"),
                       ("/?q=Bunga", "pi-browser-02-search.png"),
                       ("/add", "pi-browser-03-add.png")]:
        shot_from_pi(path, name)
