# Deploy ke Raspberry Pi

Panduan langkah-demi-langkah memindahkan app **Student Data** (Flask + SQLite)
ke Raspberry Pi, supaya bisa diakses dari perangkat lain di jaringan yang sama.

Asumsi:

- Raspberry Pi OS (Bookworm/Bullseye) + koneksi jaringan.
- Pi sudah punya **SSH aktif** dan user default `pi` (ganti sesuai kebutuhan).
- Nama host `raspberrypi.local` (mDNS) atau pakai IP Pi. Cek IP: `hostname -I` di Pi.
- Perintah di bawah dijalankan **dari laptop**, bukan di dalam Pi.

---

## 1. Cek koneksi ke Raspberry Pi

```bash
ping -c 3 raspberrypi.local
ssh pi@raspberrypi.local            # login pertama, ganti password bila diminta
```

Screenshot yang dibutuhkan: hasil `ssh pi@raspberrypi.local` berisi prompt `pi@raspberrypi:~ $`.

## 2. Siapkan Raspberry Pi

Masih di dalam SSH Pi:

```bash
sudo apt update
sudo apt install -y python3 python3-pip python3-venv sqlite3 curl rsync
python3 --version
```

Screenshot yang dibutuhkan: output `apt install` selesai dan `python3 --version`.

## 3. Kirim kode project ke Pi

Dari laptop, di dalam folder `student_data`:

```bash
rsync -av --exclude '.git' --exclude '__pycache__' --exclude 'instance' \
      ./ pi@raspberrypi.local:/tmp/student_data/
```

Screenshot yang dibutuhkan: daftar file yang ditransfer `rsync` (baris `app.py`,
`schema.sql`, `templates/...`, `static/...`).

## 4. Jalankan script deploy otomatis

```bash
ssh pi@raspberrypi.local 'bash /tmp/student_data/deploy_pi.sh'
```

Script `deploy_pi.sh` melakukan 8 langkah: install paket, menyalin kode ke
`/opt/student_data`, membuat `venv`, `pip install flask`, `init_db.py`,
menjalankan `test_app.py`, mendaftarkan service **systemd** `student-data`,
lalu mengecek HTTP status dari dalam Pi.

Screenshot yang dibutuhkan: output script dari
`== 1. Paket sistem ==` sampai `HTTP status dari Pi: 200`.

## 5. Cek database di Raspberry Pi

```bash
ls -l /opt/student_data/instance/campus.db
sqlite3 /opt/student_data/instance/campus.db \
  "SELECT id, student_no, name, major, cohort FROM students;"
```

Screenshot yang dibutuhkan: isi tabel `students` (3 baris data contoh).

## 6. Cek service

```bash
sudo systemctl status student-data --no-pager
sudo journalctl -u student-data -n 20 --no-pager
```

Screenshot yang dibutuhkan: `Active: active (running)`.

## 7. Akses aplikasi dari laptop

Buka di browser laptop (IP Pi dari `hostname -I`):

```
http://<IP-RaspberryPi>:8000/
```

Uji juga dari sisi laptop:

```bash
curl -i http://<IP-RaspberryPi>:8000/
```

Screenshot yang dibutuhkan: halaman **Student Data** terbuka di browser
dengan URL `http://192.168.x.x:8000/`.

## 8. Update kode setelah perubahan

```bash
rsync -av --exclude '.git' --exclude '__pycache__' --exclude 'instance' \
      ./ pi@raspberrypi.local:/tmp/student_data/
ssh pi@raspberrypi.local 'bash /tmp/student_data/deploy_pi.sh'
```

`deploy_pi.sh` menghentikan lalu menyalakan ulang service, jadi tidak perlu
perintah tambahan. Database di `/opt/student_data/instance/` **tidak** ikut
dihapus karena `instance/` di-exclude dari `rsync`.

## 9. (Opsional) Autostart setelah reboot

Service sudah `enable`, jadi otomatis jalan saat Pi menyala. Buktikan dengan:

```bash
ssh pi@raspberrypi.local 'sudo reboot'
# tunggu ~30 detik
curl -I http://<IP-RaspberryPi>:8000/
```

Screenshot yang dibutuhkan: `curl -I` masih mengembalikan `HTTP/1.1 200 OK`
setelah Pi reboot.

---

## Troubleshooting

| Gejala | Penyebab | Solusi |
|---|---|---|
| `ssh: Could not resolve hostname raspberrypi.local` | mDNS tidak jalan / beda jaringan | Pakai IP Pi: `ssh pi@192.168.x.x` |
| `Permission denied (publickey,password)` | SSH key beda / password salah | `ssh-copy-id pi@raspberrypi.local` atau login manual |
| `Address already in use` (port 8000) | Port dipakai proses lain | Ubah `PORT=8080 ssh ... 'PORT=8080 bash ...'` |
| `sqlite3.OperationalError: unable to open database file` | Folder `instance/` tidak ada / hak akses | `sudo mkdir -p /opt/student_data/instance && sudo chown pi:pi /opt/student_data/instance` |
| Halaman tidak terbuka dari laptop | Firewall / beda subnet | Pastikan satu jaringan; cek `sudo ufw status` |
| `ModuleNotFoundError: flask` | Menjalankan `python3` global, bukan venv | Jalankan `./venv/bin/python app.py` atau lewat service |
