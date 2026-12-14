import build_report as br
from build_report import STUDENT, e, img, log, placeholder


def code(path, lang="python"):
    return br.code(path, lang)


def run_section():
    return f"""
<div class="section">
  <h2>4. Screenshot Hasil Eksekusi Project</h2>
  <p>
    Semua tangkapan layar di bawah diambil dari aplikasi yang <strong>benar-benar
    berjalan</strong> (<code>python app.py</code>) di
    <code>http://127.0.0.1:5000</code> memakai headless Chrome, lalu diverifikasi
    juga lewat <code>curl</code> dan unit test. Data pada screenshot berasal dari
    <code>schema.sql</code> ditambah satu mahasiswa baru.
  </p>

  <h3>4.1 Persiapan database</h3>
  {log("init_db.txt", "Output: python init_db.py - database instance/campus.db dibuat")}

  <h3>4.2 Daftar mahasiswa (READ)</h3>
  {img("01-list.png", "Halaman utama: tabel students (No, Student No, Name, Major, Cohort, Actions). "
                       "Kolom Cohort = Lab 02.")}

  <h3>4.3 Pencarian nama (Lab 03)</h3>
  {img("02-search.png", "GET /?q=ung - WHERE name LIKE '%ung%' hanya menampilkan Bunga Lestari "
                        "(parameterized query).")}

  <h3>4.4 Form tambah mahasiswa (CREATE)</h3>
  {img("03-form-add.png", "GET /add - form tambah dengan field student_no, name, major, cohort.")}

  <h3>4.5 Form edit mahasiswa (UPDATE)</h3>
  {img("04-form-edit.png", "GET /edit/2 - form terisi otomatis (pre-fill) dari database, "
                           "student_no readonly karena UNIQUE.")}

  <h3>4.6 Flash message setelah CREATE (Lab 04)</h3>
  {img("06-add-success.png", "Setelah POST /add: 'Student Dewi Anggraini was added.' "
                             "Data langsung muncul di tabel (4 students).")}

  <h3>4.7 Validasi UNIQUE student_no (HTTP 400)</h3>
  {img("07-add-duplicate.png", "POST /add dengan student_no 2361001 yang sudah ada: flash error "
                               "'Student number 2361001 already exists.' dan data lama dipertahankan.")}

  <h3>4.8 Uji SQL injection (slide 11)</h3>
  {img("05-injection.png", "GET /?q=' OR '1'='1 - hasil 0 baris ('No students yet'), bukan seluruh tabel. "
                           "Input diperlakukan sebagai teks biasa karena placeholder ?.")}

  <h3>4.9 Unit test &amp; uji HTTP</h3>
  {log("unit-tests.txt", "python test_app.py - 15 test lulus (CRUD, search, parameterized query, UI).")}
  {log("http-checks.txt", "Uji tiap route lewat curl: status 200/302/400/405 sesuai harapan.")}
  {log("routes.txt", "Daftar route aplikasi beserta method yang diizinkan.")}
</div>
"""


def repo_section():
    s = STUDENT
    return f"""
<div class="section">
  <h2>5. Repository GitHub</h2>
  <table class="grid">
    <tr><th>Keterangan</th><th>Isi</th></tr>
    <tr><td>Nama repository</td><td>{e(s['repo_name'])}</td></tr>
    <tr><td>URL</td><td>{e(s['repo'])}</td></tr>
    <tr><td>Branch utama</td><td><code>main</code></td></tr>
    <tr><td>Status</td><td>Public, terkait project Pertemuan 14</td></tr>
  </table>
  <p>Clone project:</p>
  <pre class="code bash">git clone {e(s['repo'])}.git
cd FlaskSQLite_236
pip install flask
python init_db.py
python app.py</pre>

  <h3>5.1 Riwayat commit (asli dari project)</h3>
  {log("git-log.txt", "git log --oneline dari repository project.")}

  <h3>5.2 Bukti push ke GitHub</h3>
  <p>Commit terakhir berhasil dikirim ke <code>origin/main</code>:</p>
  {log("git-push.txt", "Output git push: 361810a..476e544 main -> main (repository tersinkron).")}

  <h3>5.3 Halaman repository</h3>
  {placeholder(
      "Browser: halaman repository GitHub",
      ["Buka " + s['repo'],
       "Screenshot seluruh halaman repo (nama repo, daftar file, commit terakhir)"],
      "Bukti repository publik berisi kode project. (Headless browser tidak bisa "
      "login GitHub, jadi halaman ini diambil manual.)")}
</div>
"""
