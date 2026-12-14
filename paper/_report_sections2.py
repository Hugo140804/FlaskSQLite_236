import build_report as br
from build_report import STUDENT, e, code, img, log, placeholder


def code_section():
    return f"""
<div class="section">
  <h2>2. Kode Lengkap Project</h2>
  <p>Seluruh kode di bawah ini disalin langsung (verbatim) dari file project yang
  dijalankan dan diuji di Bab 4.</p>

  <h3>2.1 <code>schema.sql</code> &mdash; struktur tabel (slide 6 + Lab 02)</h3>
  {code("schema.sql", "sql")}

  <h3>2.2 <code>app.py</code> &mdash; route CRUD + koneksi database (slide 7&ndash;11)</h3>
  {code("app.py")}

  <h3>2.3 <code>init_db.py</code> &mdash; membuat database</h3>
  {code("init_db.py")}

  <h3>2.4 <code>templates/base.html</code> &mdash; layout + flash message</h3>
  {code("templates/base.html", "html")}

  <h3>2.5 <code>templates/index.html</code> &mdash; daftar, pencarian, aksi</h3>
  {code("templates/index.html", "html")}

  <h3>2.6 <code>templates/form.html</code> &mdash; form tambah/edit</h3>
  {code("templates/form.html", "html")}

  <h3>2.7 <code>static/style.css</code> &mdash; styling</h3>
  {code("static/style.css", "css")}

  <h3>2.8 <code>test_app.py</code> &mdash; 15 unit test</h3>
  {code("test_app.py")}

  <h3>2.9 <code>test.sh</code> &mdash; uji route dengan curl</h3>
  {code("test.sh", "bash")}

  <h3>2.10 <code>deploy_pi.sh</code> &mdash; deploy otomatis ke Raspberry Pi</h3>
  {code("deploy_pi.sh", "bash")}
</div>
"""


def deploy_section():
    return f"""
<div class="section">
  <h2>3. Langkah-langkah Deploy ke Raspberry Pi</h2>

  <div class="warn">
    <strong>Catatan kejujuran:</strong> Raspberry Pi tidak tersedia/terjangkau dari
    komputer yang dipakai untuk menyusun laporan ini, sehingga langkah 1&ndash;4
    <em>belum dieksekusi di perangkat fisik</em>. Yang sudah dibuat dan diuji adalah
    script deploy-nya (<code>deploy_pi.sh</code>, diuji sintaks &amp; langkahnya di Linux/WSL)
    beserta panduan lengkapnya. Kotak kuning menandai screenshot yang perlu diambil
    sendiri saat Raspberry Pi tersedia.
  </div>

  <h3>3.1 Arsitektur deploy</h3>
  <table class="grid">
    <tr><th>Tahap</th><th>Perintah / alat</th><th>Hasil</th></tr>
    <tr><td>1. Kirim kode</td><td><code>rsync</code> / <code>scp</code> via SSH</td><td>Folder project di <code>/tmp/student_data</code></td></tr>
    <tr><td>2. Install paket</td><td><code>apt install python3-venv python3-pip sqlite3</code></td><td>Runtime Python siap</td></tr>
    <tr><td>3. Virtualenv</td><td><code>python3 -m venv venv &amp;&amp; pip install flask</code></td><td>Flask terisolasi di <code>/opt/student_data/venv</code></td></tr>
    <tr><td>4. Database</td><td><code>python3 init_db.py</code></td><td><code>instance/campus.db</code></td></tr>
    <tr><td>5. Uji</td><td><code>python3 test_app.py</code></td><td>15 test lulus</td></tr>
    <tr><td>6. Service</td><td>systemd <code>student-data.service</code></td><td>Otomatis jalan saat Pi boot</td></tr>
    <tr><td>7. Akses</td><td>Browser laptop</td><td><code>http://&lt;IP-Pi&gt;:8000/</code></td></tr>
  </table>

  <h3>3.2 Langkah 1 &mdash; Koneksi SSH ke Raspberry Pi</h3>
  <p>Dijalankan dari laptop:</p>
  <pre class="code bash">ping -c 3 raspberrypi.local
ssh pi@raspberrypi.local</pre>
  {placeholder(
      "Terminal: login SSH ke Raspberry Pi",
      ["Jalankan: ping -c 3 raspberrypi.local",
       "Jalankan: ssh pi@raspberrypi.local",
       "Screenshot terminal yang menampilkan prompt 'pi@raspberrypi:~ $'"],
      "Bukti koneksi berhasil ke perangkat Raspberry Pi.")}

  <h3>3.3 Langkah 2 &mdash; Install paket di Raspberry Pi</h3>
  <pre class="code bash">sudo apt update
sudo apt install -y python3 python3-pip python3-venv sqlite3 curl rsync
python3 --version</pre>
  {placeholder(
      "Terminal: instalasi paket selesai",
      ["Jalankan perintah di atas di dalam SSH Pi",
       "Screenshot sampai output 'python3 --version' menampilkan versi Python"],
      "Bukti paket sistem terpasang di Raspberry Pi.")}

  <h3>3.4 Langkah 3 &mdash; Kirim kode project ke Pi</h3>
  <pre class="code bash">rsync -av --exclude '.git' --exclude '__pycache__' --exclude 'instance' \\
      ./ pi@raspberrypi.local:/tmp/student_data/</pre>
  {placeholder(
      "Terminal: proses rsync / scp",
      ["Jalankan perintah rsync dari folder student_data",
       "Screenshot daftar file yang dikirim (app.py, schema.sql, templates/, static/)"],
      "Bukti kode project sampai di Raspberry Pi.")}

  <h3>3.5 Langkah 4 &mdash; Jalankan script deploy</h3>
  <pre class="code bash">ssh pi@raspberrypi.local 'bash /tmp/student_data/deploy_pi.sh'</pre>
  <p>Script melakukan 8 tahap: paket, salin ke <code>/opt/student_data</code>, venv +
  Flask, <code>init_db.py</code>, <code>test_app.py</code>, service systemd, restart,
  dan cek HTTP status.</p>
  {placeholder(
      "Terminal: output deploy_pi.sh tahap 1 sampai 8",
      ["Hasil script dari '== 1. Paket sistem ==' sampai '== 8. Hasil =='",
       "Pastikan terlihat 'HTTP status dari Pi: 200'"],
      "Bukti deploy otomatis berjalan sukses di Raspberry Pi.")}

  <h3>3.6 Langkah 5 &mdash; Verifikasi database &amp; service</h3>
  <pre class="code bash">sqlite3 /opt/student_data/instance/campus.db \\
  "SELECT id, student_no, name, major, cohort FROM students;"
sudo systemctl status student-data --no-pager</pre>
  {placeholder(
      "Terminal: isi tabel students + status service",
      ["Isi tabel siswa (3+ baris)",
       "Status service 'Active: active (running)'"],
      "Bukti database terbentuk dan service Flask berjalan.")}

  <h3>3.7 Langkah 6 &mdash; Akses aplikasi dari laptop</h3>
  <p>Buka <code>http://&lt;IP-RaspberryPi&gt;:8000/</code> di browser laptop.</p>
  {placeholder(
      "Browser: aplikasi terbuka dari Raspberry Pi",
      ["Buka http://192.168.x.x:8000/ (IP Raspberry Pi) di browser",
       "Screenshot halaman Student Data beserta address bar"],
      "Bukti aplikasi dapat diakses lewat jaringan dari perangkat lain.")}
</div>
"""
