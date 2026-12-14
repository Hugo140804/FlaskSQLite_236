# Student Data — Flask + SQLite (Pertemuan 14)

**Khansa Hugo Agustian — 20250140236 — Kelas C**
Pemrograman Multiplatform, Pertemuan 14: *Implementing Databases in Web Applications with Flask and SQLite*.

Lab **Student Data**: CRUD lengkap dengan `sqlite3` (built-in Python, tanpa `pip install`
tambahan), template Jinja2, dan Lab Exercise 01–04 dari slide 13.

- Repository: <https://github.com/Hugo140804/FlaskSQLite_236>
- Panduan deploy Raspberry Pi: [`DEPLOY_RASPBERRY_PI.md`](DEPLOY_RASPBERRY_PI.md)

## Struktur (slide 5)

```
student_data/
├── app.py                  route + koneksi database (get_db, teardown_appcontext)
├── schema.sql              CREATE TABLE students
├── init_db.py              buat instance/campus.db tanpa Flask shell
├── test_app.py             15 unit test (unittest, stdlib)
├── test.sh                 uji tiap route dengan curl (server harus berjalan)
├── deploy_pi.sh            deploy otomatis ke Raspberry Pi (venv + systemd)
├── DEPLOY_RASPBERRY_PI.md  panduan deploy langkah demi langkah
├── BUAT_RASPBERRY_PI.md    panduan menyiapkan Raspberry Pi dari nol (beli, flash, SSH)
├── capture_screenshots.sh  ambil screenshot halaman via headless Chrome
├── templates/
│   ├── base.html           layout + flash message
│   ├── index.html          daftar + search + tombol Edit/Delete
│   └── form.html           form tambah/edit
├── static/style.css
├── instance/campus.db      dibuat otomatis (tidak di-commit)
└── paper/                  aset laporan PDF (screenshot, log, HTML sumber)
```

## Menjalankan

```powershell
pip install flask
cd student_data
python init_db.py        # sekali saja: buat tabel + 3 data contoh
python app.py            # buka http://127.0.0.1:5000
```

Alternatif sesuai slide 6: `flask --app app shell` lalu `>>> init_db()`.

**Reset data**: jalankan `python init_db.py` lagi — `schema.sql` memakai
`DROP TABLE IF EXISTS`, jadi tabel dibuat ulang dari nol.

## Route (slide 8)

| Operasi | Method | Route | SQL |
|---|---|---|---|
| Read + search | GET | `/`, `/?q=nama` | `SELECT * FROM students [WHERE name LIKE ?] ORDER BY name` |
| Create | GET/POST | `/add` | `INSERT INTO students (student_no,name,major,cohort) VALUES (?,?,?,?)` |
| Update | GET/POST | `/edit/<int:id>` | `UPDATE students SET name=?, major=?, cohort=? WHERE id=?` |
| Delete | POST | `/delete/<int:id>` | `DELETE FROM students WHERE id=?` |

Delete memakai POST (bukan GET) supaya data tidak terhapus hanya karena sebuah
link dibuka: `GET /delete/1` → **405 Method Not Allowed**.

## Lab Exercises (slide 13)

1. **Lab 01** — app Student Data dengan struktur folder slide 5.
2. **Lab 02** — kolom `cohort INTEGER NOT NULL`, tampil di kolom *Cohort*.
3. **Lab 03** — pencarian nama: `WHERE name LIKE ?` dengan parameter `f"%{q}%"`.
4. **Lab 04** — `flash()` setelah add, edit, delete, termasuk pesan error:
   `Student number ... already exists.` (HTTP 400) dan `Student not found.`
5. **Lab 05** — screenshot tiap operasi: lihat folder `paper/screenshots/`.

## SQL injection (slide 11)

Semua nilai dari `request.form` / `request.args` dikirim lewat placeholder `?`:

```python
rows = db.execute(
    "SELECT * FROM students WHERE name LIKE ? ORDER BY name",
    (f"%{q}%",),
).fetchall()
```

Tidak ada f-string / `+` / `.format()` yang menyusun SQL dari input user.
`GET /?q=' OR '1'='1` → **0 baris**, bukan seluruh tabel.

## Pengujian

```powershell
python test_app.py       # 15 test, tidak mengubah instance/campus.db
```

Uji lewat HTTP sungguhan (butuh `curl`; `python app.py` harus sudah jalan):

```bash
bash test.sh             # Windows Git-Bash / Linux / macOS
PY=python3 bash test.sh  # WSL/Linux yang python-nya bernama python3
```

`test.sh` mengubah isi database karena itu langkah 0 menjalankan `init_db.py`
lebih dulu; setelah selesai jalankan `python init_db.py` lagi.

## Catatan implementasi

- `app.secret_key` wajib diisi agar `flash()` bisa menyimpan pesan di session.
- `get_db()` menyimpan koneksi di `g`; `@app.teardown_appcontext` menutupnya
  otomatis setelah response (slide 7), termasuk saat terjadi error.
- `sqlite3.Row` membuat hasil query bisa dibaca dengan nama kolom: `s["name"]`.
- `student_no` bersifat `UNIQUE`, jadi form edit menampilkan field itu `readonly`.
- Slide 12 menyebut Flask-SQLAlchemy sebagai alternatif ORM; project ini memakai
  `sqlite3` tulisan tangan agar fokus pada SQL fundamental (tanpa dependensi tambahan).

## Laporan (PDF)

Laporan tugas ada di [`paper/Laporan_Pertemuan14_StudentData.pdf`](paper/Laporan_Pertemuan14_StudentData.pdf)
(33 halaman): identitas, kode lengkap, langkah deploy Raspberry Pi, screenshot hasil
eksekusi, dan repository GitHub. Isinya di-generate ulang dengan:

```powershell
python paper/make_logs.py                    # log eksekusi lokal -> paper/logs/
bash paper/deploy_demo/deploy_session.sh     # simulasi deploy di Linux (WSL)
bash paper/deploy_demo/http_proof.sh         # bukti HTTP dari instance deploy
python paper/deploy_demo/pin_shot.py         # screenshot browser via alamat Pi
python paper/collect_deploy_logs.py          # kumpulkan log ke paper/logs/
powershell -File paper/make_pdf.ps1          # HTML + PDF (butuh Chrome/Edge)
```

> Raspberry Pi asli belum tersedia saat laporan disusun. Langkah deploy sudah
> dijalankan penuh di Linux (WSL) dan didokumentasikan apa adanya di
> `paper/deploy_demo/deploy_session.log`; yang masih placeholder hanya screenshot
> terminal Pi asli dan halaman repo GitHub. Panduan menyiapkan Pi: `BUAT_RASPBERRY_PI.md`.
