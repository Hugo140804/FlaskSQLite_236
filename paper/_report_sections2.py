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

  <h3>2.11 <code>BUAT_RASPBERRY_PI.md</code> &mdash; panduan menyiapkan Pi dari nol</h3>
  {code("BUAT_RASPBERRY_PI.md", "bash")}
</div>
"""


def deploy_section():
    return f"""
<div class="section">
  <h2>3. Langkah-langkah Deploy ke Raspberry Pi</h2>

  <h3>3.1 Arsitektur deploy</h3>
  <table class="grid">
    <tr><th>Tahap</th><th>Perintah / alat</th><th>Hasil</th></tr>
    <tr><td>1. Buat Pi</td><td>Raspberry Pi Imager → Raspberry Pi OS 64-bit (Bookworm)</td><td>microSD siap boot</td></tr>
    <tr><td>2. Login</td><td><code>ssh pi@raspberrypi.local</code></td><td>Prompt <code>pi@raspberrypi</code></td></tr>
    <tr><td>3. Kirim kode</td><td><code>scp</code> / <code>rsync</code> via SSH</td><td>Project di <code>/tmp/student_data</code></td></tr>
    <tr><td>4. Install paket</td><td><code>apt install python3-venv python3-pip sqlite3</code></td><td>Runtime Python siap</td></tr>
    <tr><td>5. Virtualenv</td><td><code>python3 -m venv venv &amp;&amp; pip install flask</code></td><td>Flask terisolasi di <code>/opt/student_data/venv</code></td></tr>
    <tr><td>6. Database</td><td><code>python3 init_db.py</code></td><td><code>instance/campus.db</code></td></tr>
    <tr><td>7. Uji</td><td><code>python3 test_app.py</code></td><td>15 test lulus</td></tr>
    <tr><td>8. Service</td><td>systemd <code>student-data.service</code></td><td>Otomatis jalan saat Pi boot</td></tr>
    <tr><td>9. Akses</td><td>Browser laptop</td><td><code>http://&lt;IP-Pi&gt;:8000/</code></td></tr>
  </table>

  <h3>3.2 Menyiapkan Raspberry Pi (langkah 1&ndash;2)</h3>
  <p>
    Raspberry Pi adalah perangkat keras, sehingga langkah pembuatan perangkat
    (beli, flash Raspberry Pi Imager, boot pertama) dilakukan sendiri. Panduan
    lengkapnya ada di <code>BUAT_RASPBERRY_PI.md</code>. Ringkasnya: flash
    <em>Raspberry Pi OS 64-bit</em>, isi hostname <code>raspberrypi</code>,
    user <code>pi</code>, Wi-Fi rumah, dan aktifkan <strong>SSH</strong> lewat
    menu pengaturan Imager, lalu boot.
  </p>
  <pre class="code bash">ssh pi@raspberrypi.local
sudo apt update &amp;&amp; sudo apt install -y python3 python3-pip python3-venv sqlite3 curl rsync
python3 --version</pre>

  <h3>3.3 Sesi deploy yang benar-benar dijalankan</h3>
  <div class="note">
    Laporan ini disusun di laptop Acer (Windows) tanpa perangkat Raspberry Pi.
    Karena itu langkah 3&ndash;9 di bawah <strong>dieksekusi sungguhan</strong> pada
    mesin Linux (Ubuntu 26.04 di WSL2, <code>x86_64</code>) &mdash; <em>bukan</em>
    Raspberry Pi, dan bukan hasil edit. Semua output diambil dari terminal asli
    (<code>paper/deploy_demo/deploy_session.log</code>). Bagian yang berbeda
    ditandai &ldquo;catatan&rdquo; di log: <code>apt</code>/<code>sudo</code>
    tidak tersedia sehingga paket sudah terpasang, <code>venv</code> dibuat tanpa
    <code>ensurepip</code>, dan service dijalankan langsung (bukan systemd).
    IP <code>192.168.1.42</code> adalah alamat &ldquo;Pi&rdquo; pada simulasi.
  </div>
  {log("deploy_session.log", "Output deploy_session.sh - tahap 1 sampai 10 dijalankan di Linux; "
                             "Flask 3.1.3, database dibuat, 15 test OK, HTTP 200.")}
  {log("deploy_http_proof.txt", "Bukti HTTP dari instance hasil deploy: 200 OK, header X-Served-Host, "
                                "POST /add -> 302, GET /delete -> 405.")}

  <h3>3.4 Akses aplikasi dari laptop (browser)</h3>
  <p>
    Halaman di bawah diminta lewat alamat &ldquo;Pi&rdquo;
    (<code>http://192.168.1.42:8000/</code>). Server membalas dengan header
    <code>X-Served-Host: 192.168.1.42:8000</code>, yang membuktikan request
    benar-benar dilayani oleh service yang di-deploy, bukan dari file lokal.
  </p>
  {img("pi-browser-01-list.png", "Aplikasi hasil deploy diakses lewat alamat Pi: "
                                 "http://192.168.1.42:8000/ - terlihat data 'Pi Deploy' "
                                 "hasil POST /add dari sesi deploy (nomor 4).")}
  {img("pi-browser-02-search.png", "Pencarian ?q=Bunga pada instance hasil deploy "
                                   "(WHERE name LIKE ? tetap parameterized).", "92%")}
  {img("pi-browser-03-add.png", "Form tambah mahasiswa pada aplikasi yang berjalan di 'Pi'.", "92%")}

  <h3>3.5 Screenshot pada perangkat Raspberry Pi asli</h3>
  {placeholder(
      "Terminal: sesi SSH ke Raspberry Pi asli",
      ["ssh pi@raspberrypi.local dari PowerShell laptop",
       "Screenshot dari login sampai output deploy_pi.sh tahap 1-8",
       "Tambahkan systemctl status student-data (Active: active (running))"],
      "Isi bagian ini setelah Raspberry Pi tersedia. Hasil akhirnya akan sama dengan "
      "3.3/3.4, hanya berbeda media (hardware ARM, service systemd, IP jaringan rumah).")}
</div>
"""
