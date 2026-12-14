from _report_css import CSS
from build_report import STUDENT, e


def cover():
    s = STUDENT
    rows = [
        ("Nama", s["name"]),
        ("NIM", s["nim"]),
        ("Kelas", s["kelas"]),
        ("Program Studi", s["prodi"]),
        ("Mata Kuliah", s["mata_kuliah"]),
        ("Pertemuan", "14"),
        ("Tema", "Implementing Databases in Web Applications with Flask and SQLite"),
    ]
    idrows = "".join(f"<tr><td>{e(k)}</td><td>{e(v)}</td></tr>" for k, v in rows)
    return f"""
<div class="cover">
  <div class="cover-band"></div>
  <div style="margin-top:18mm">
    <span class="badge">Laporan Tugas Pertemuan 14</span>
    <span class="badge">Flask &middot; SQLite &middot; Raspberry Pi</span>
    <h1>Student Data</h1>
    <div class="sub">Implementing Databases in Web Applications with Flask and SQLite</div>

    <div class="idcard">
      <table>{idrows}</table>
    </div>

    <p style="font-size:10pt;color:#374151">
      Repository GitHub: <span class="repo">{e(s['repo'])}</span>
    </p>

    <div class="toc">
      <strong>Isi Laporan</strong>
      <ol>
        <li>Identitas Diri</li>
        <li>Kode Lengkap Project</li>
        <li>Langkah-langkah Deploy ke Raspberry Pi</li>
        <li>Screenshot Hasil Eksekusi Project</li>
        <li>Repository GitHub</li>
      </ol>
    </div>
  </div>
  <div class="cover-band2"></div>
</div>
"""


def identity_section():
    s = STUDENT
    return f"""
<div class="section">
  <h2>1. Identitas Diri</h2>
  <h3>1.1 Data Mahasiswa</h3>
  <table class="grid">
    <tr><th>Keterangan</th><th>Isi</th></tr>
    <tr><td>Nama Lengkap</td><td>{e(s['name'])}</td></tr>
    <tr><td>NIM</td><td>{e(s['nim'])}</td></tr>
    <tr><td>Kelas</td><td>{e(s['kelas'])}</td></tr>
    <tr><td>Program Studi</td><td>{e(s['prodi'])}</td></tr>
    <tr><td>Mata Kuliah</td><td>{e(s['mata_kuliah'])}</td></tr>
    <tr><td>Pertemuan</td><td>14 &mdash; Implementing Databases in Web Applications with Flask and SQLite</td></tr>
    <tr><td>Repository GitHub</td><td>{e(s['repo'])}</td></tr>
    <tr><td>Folder Project</td><td><code>student_data/</code></td></tr>
    <tr><td>Teknologi</td><td>Python 3, Flask 3.1, SQLite (<code>sqlite3</code>), Jinja2, Raspberry Pi OS</td></tr>
  </table>

  <h3>1.2 Ringkasan Tugas</h3>
  <p>
    Membuat aplikasi web <strong>Student Data</strong> dengan Flask dan database SQLite
    sesuai materi Pertemuan 14 (slide 5&ndash;13): struktur folder <code>app.py</code> +
    <code>schema.sql</code> + <code>templates/</code> + <code>instance/campus.db</code>,
    koneksi <code>get_db()</code> dengan <code>g</code> dan <code>teardown_appcontext</code>,
    CRUD lengkap, serta <em>parameterized query</em> (<code>?</code>) agar aman dari SQL injection.
  </p>
  <p>
    Lab Exercise yang dikerjakan:
  </p>
  <table class="grid">
    <tr><th>Lab</th><th>Isi</th><th>Status</th></tr>
    <tr><td>Lab 01</td><td>App Student Data dengan struktur folder slide 5</td><td class="ok">Selesai</td></tr>
    <tr><td>Lab 02</td><td>Kolom <code>cohort INTEGER</code> ditampilkan di home page</td><td class="ok">Selesai</td></tr>
    <tr><td>Lab 03</td><td>Pencarian nama <code>WHERE name LIKE ?</code></td><td class="ok">Selesai</td></tr>
    <tr><td>Lab 04</td><td><code>flash()</code> setelah add, edit, delete</td><td class="ok">Selesai</td></tr>
    <tr><td>Lab 05</td><td>Screenshot tiap operasi CRUD (Bab 4)</td><td class="ok">Selesai</td></tr>
  </table>

  <h3>1.3 Struktur Project</h3>
  <table class="grid">
    <tr><th>File / Folder</th><th>Fungsi</th></tr>
    <tr><td><code>app.py</code></td><td>Route CRUD + <code>get_db()</code>, <code>close_db()</code>, <code>init_db()</code></td></tr>
    <tr><td><code>schema.sql</code></td><td><code>CREATE TABLE students</code> + 3 data contoh</td></tr>
    <tr><td><code>init_db.py</code></td><td>Membuat <code>instance/campus.db</code> di luar Flask shell</td></tr>
    <tr><td><code>templates/base.html</code></td><td>Layout + blok <code>flashes</code></td></tr>
    <tr><td><code>templates/index.html</code></td><td>Tabel data, form pencarian, Edit/Delete</td></tr>
    <tr><td><code>templates/form.html</code></td><td>Form tambah/edit mahasiswa</td></tr>
    <tr><td><code>static/style.css</code></td><td>Styling halaman</td></tr>
    <tr><td><code>test_app.py</code></td><td>15 unit test (unittest) untuk semua kriteria penilaian</td></tr>
    <tr><td><code>test.sh</code></td><td>Uji setiap route lewat curl</td></tr>
    <tr><td><code>deploy_pi.sh</code></td><td>Deploy otomatis ke Raspberry Pi (venv + systemd)</td></tr>
    <tr><td><code>DEPLOY_RASPBERRY_PI.md</code></td><td>Panduan deploy langkah demi langkah</td></tr>
    <tr><td><code>instance/campus.db</code></td><td>Database SQLite (dibuat otomatis)</td></tr>
  </table>
</div>
"""
