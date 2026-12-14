"""Build paper/Laporan_Pertemuan14_StudentData.html from the real project files.

    python paper/build_report.py
    # lalu print ke PDF (lihat make_pdf.ps1)

Semua kode disisipkan dari file aslinya, screenshot & log dari hasil eksekusi
nyata di folder paper/screenshots dan paper/logs.
"""

import base64
import html
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER = os.path.join(ROOT, "paper")
sys.path.insert(0, PAPER)

STUDENT = {
    "name": "Khansa Hugo Agustian",
    "nim": "20250140236",
    "kelas": "C",
    "prodi": "Pemrograman Multiplatform",
    "kampus": "Universitas Bina Sarana Informatika (UBSI)",
    "mata_kuliah": "Pemrograman Multiplatform",
    "pertemuan": "Pertemuan 14 - Implementing Databases in Web Applications with Flask and SQLite",
    "repo": "https://github.com/Hugo140804/FlaskSQLite_236",
    "repo_name": "Hugo140804/FlaskSQLite_236",
}

e = html.escape


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n").rstrip("\n")


def code(path, lang="python"):
    return (f'<div class="file"><div class="fname">{e(path)}</div>'
            f'<pre class="code {lang}">{e(read(path))}</pre></div>')


def img(name, caption, width="100%"):
    path = os.path.join(PAPER, "screenshots", name)
    with open(path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode()
    return (f'<figure><img src="data:image/png;base64,{b64}" '
            f'style="width:{width}" alt="{e(caption)}">'
            f'<figcaption>{e(caption)}</figcaption></figure>')


def log(name, caption):
    return (f'<figure class="logshot"><div class="term">{e(read(os.path.join("paper", "logs", name)))}</div>'
            f'<figcaption>{e(caption)}</figcaption></figure>')


def placeholder(title, steps, note):
    items = "".join(f"<li>{e(s)}</li>" for s in steps)
    return (f'<div class="ph"><div class="ph-title">Screenshot: {e(title)}</div>'
            f'<div class="ph-note">{e(note)}</div>'
            f'<ol class="ph-steps">{items}</ol>'
            f'<div class="ph-blank">tempel screenshot di sini</div></div>')


def main():
    from _report_css import CSS
    from _report_sections1 import cover, identity_section
    from _report_sections2 import code_section, deploy_section
    from _report_sections3 import run_section, repo_section

    body = "".join([
        cover(),
        identity_section(),
        code_section(),
        deploy_section(),
        run_section(),
        repo_section(),
    ])
    doc = (f'<!DOCTYPE html><html lang="id"><head><meta charset="utf-8">'
           f'<title>Laporan Pertemuan 14 - Student Data - {STUDENT["name"]}</title>'
           f'<style>{CSS}</style></head><body>{body}</body></html>')
    out = os.path.join(PAPER, "Laporan_Pertemuan14_StudentData.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(doc)
    print("wrote", out, len(doc), "chars")


if __name__ == "__main__":
    main()
