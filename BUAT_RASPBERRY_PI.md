# Panduan Membuat Raspberry Pi (dari nol sampai app jalan)

Panduan langkah demi langkah untuk menyiapkan Raspberry Pi sampai aplikasi
**Student Data** (Flask + SQLite) bisa diakses dari laptop.

> **Raspberry Pi adalah perangkat keras.** Langkah 1–5 (beli, flash, boot) harus
> dilakukan sendiri di perangkat fisik. Setelah Pi menyala dan bisa di-SSH,
> langkah 6–9 bisa diikuti persis seperti tertulis di `DEPLOY_RASPBERRY_PI.md`.
> Catatan: proses yang sudah diuji di laptop ini ada di `paper/deploy_demo/`
> (simulasi Linux, bukan Pi asli — lihat `paper/deploy_demo/deploy_session.log`).

---

## 1. Beli / siapkan perangkat

| Komponen | Rekomendasi | Kenapa |
|---|---|---|
| Papan | Raspberry Pi 4 Model B (2 GB) atau Pi 5 (4 GB) | Pi Zero 2 W cukup, tapi lebih lambat |
| microSD | 16–32 GB, Class 10 / A1 | Sistem butuh ± 5 GB |
| Catu daya | Resmi 5 V 3 A (Pi 4) / 27 W USB-C (Pi 5) | Kurang daya = Pi restart sendiri |
| Kabel | HDMI-microHDMI, LAN (opsional) | Kalau tanpa LAN, pakai Wi-Fi |
| Opsional | Case + heatsink | Mencegah throttle saat build |

Estimasi harga: Pi 4 2 GB + microSD + catu daya ± Rp 900 rb – 1,2 juta.

## 2. Flash Raspberry Pi OS ke microSD

Di laptop:

1. Unduh **Raspberry Pi Imager** dari <https://www.raspberrypi.com/software/>.
2. Buka Imager → **Choose Device** = Raspberry Pi 4 / 5.
3. **Choose OS** = *Raspberry Pi OS (64-bit)* — pilih yang **Bookworm / Lite**
   bila Pi akan dipakai headless (tanpa monitor).
4. **Choose Storage** = drive microSD kamu.
5. Klik ikon gerigi ⚙ (**Edit settings**) lalu isi:
   - Hostname: `raspberrypi`
   - Username: `pi` + password yang kamu ingat
   - Wi-Fi: nama & password Wi-Fi rumah (SSID + password)
   - Country: `ID`, timezone `Asia/Jakarta`
   - **Services → Enable SSH → Use password authentication**
6. **Write** → tunggu sampai verifikasi selesai → cabut kartu.

> Kalau lupa mengisi pengaturan Wi-Fi/SSH: setelah flash, buat file kosong
> bernama `ssh` di partisi **boot** (huruf kecil, tanpa ekstensi) dan
> `wpa_supplicant.conf` untuk Wi-Fi.

## 3. Boot pertama

1. Masukkan microSD ke Pi, colok catu daya (dan monitor bila ada).
2. LED hijau berkedip = sedang boot. Boot pertama 1–3 menit.
3. Ambil IP Pi: buka monitor Pi dan jalankan `hostname -I`, atau dari laptop:
   ```powershell
   ping raspberrypi.local
   arp -a | Select-String "192.168"
   ```

## 4. Login SSH dari laptop

Windows 10/11 sudah punya klien SSH bawaan:

```powershell
ssh pi@raspberrypi.local
# atau dengan IP:
ssh pi@192.168.1.42
```

Password: yang kamu isi di Imager. Pindahkan ke mode key (opsional tapi disarankan):

```powershell
ssh-keygen -t ed25519          # sekali saja, Enter terus
type $env:USERPROFILE\.ssh\id_ed25519.pub | ssh pi@raspberrypi.local "mkdir -p ~/.ssh && cat >> ~/.ssh/authorized_keys"
```

## 5. Update sistem (langsung setelah login)

```bash
sudo apt update && sudo apt full-upgrade -y
sudo reboot
```

Sambungkan lagi dengan `ssh pi@raspberrypi.local`.

## 6. Siapkan runtime

```bash
sudo apt install -y python3 python3-pip python3-venv sqlite3 curl rsync
python3 --version          # harus 3.9+
```

## 7. Deploy aplikasi Student Data

Dari laptop, di dalam folder `student_data`:

```powershell
# Windows PowerShell (tanpa rsync): pakai scp
scp -r app.py schema.sql init_db.py test_app.py test.sh templates static deploy_pi.sh pi@raspberrypi.local:/tmp/student_data/
```

Kalau memakai Git Bash / WSL / Linux (rsync lebih rapi):

```bash
rsync -av --exclude '.git' --exclude '__pycache__' --exclude 'instance' \
      ./ pi@raspberrypi.local:/tmp/student_data/
```

Lalu jalankan script deploy di Pi:

```powershell
ssh pi@raspberrypi.local 'bash /tmp/student_data/deploy_pi.sh'
```

Script itu melakukan: install paket → salin ke `/opt/student_data` → venv +
Flask → `init_db.py` → `test_app.py` → service systemd `student-data` → cek HTTP.

## 8. Buka dari laptop

Buka browser: `http://<IP-Pi>:8000/`

Cek dari PowerShell:

```powershell
curl.exe -I http://192.168.1.42:8000/
```

## 9. Screenshot yang dibutuhkan untuk laporan

| File | Isi | Cara |
|---|---|---|
| `pi-01-ssh.png` | Terminal laptop berisi prompt `pi@raspberrypi:~ $` | Screenshot jendela PowerShell |
| `pi-02-packages.png` | Output `apt install ... python3 --version` | Screenshot setelah langkah 6 |
| `pi-03-rsync.png` | Daftar file yang dikirim `scp`/`rsync` | Screenshot setelah langkah 7 |
| `pi-04-deploy.png` | Output `deploy_pi.sh` (tahap 1–8) | Screenshot terminal |
| `pi-05-db-service.png` | `sqlite3 ... SELECT` + `systemctl status` | Screenshot terminal |
| `pi-06-browser.png` | App terbuka di `http://IP-Pi:8000/` | Screenshot browser |

Simpan ke `paper/screenshots/pi-0X-*.png`, lalu jalankan
`python paper/build_report.py` + `paper/make_pdf.ps1` untuk memperbarui PDF.

---

## Troubleshooting Pi

| Gejala | Solusi |
|---|---|
| `ssh: connect to host ... port 22: Connection refused` | SSH belum aktif. Colok monitor, `sudo raspi-config` → Interface → SSH → Enable |
| `raspberrypi.local` tidak resolve | Windows tanpa mDNS. Pakai IP Pi, atau `ping raspberrypi` setelah `arp -a` |
| Wi-Fi tidak tersambung | Cek SSID (huruf besar/kecil & spasi) di Imager; coba SSID non-5G |
| Pi mati tiba-tiba | Catu daya kurang (butuh 5 V 3 A). Ganti adaptor resmi |
| `Address already in use` saat deploy | Port 8000 terpakai: `sudo systemctl stop student-data`, cek `ss -ltnp \| grep 8000` |
| Halaman tidak terbuka dari laptop | Pi & laptop beda jaringan/koneksi Wi-Fi tamu (isolasi klien). Pastikan satu jaringan |
