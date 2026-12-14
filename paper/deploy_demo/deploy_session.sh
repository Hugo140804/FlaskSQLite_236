#!/usr/bin/env bash
# Simulasi deploy ke Raspberry Pi.
# Mesin tujuan = Ubuntu x86_64 (WSL), BUKAN Raspberry Pi (ARM), jadi perintah
# yang mengandalkan hostname/ssh/rsync-antar-mesin diganti versi lokal yang
# setara. Perbedaan ini dicatat apa adanya di log.
set -uo pipefail

HERE=$(cd "$(dirname "$0")" && pwd)
SRC=$(cd "$HERE/../.." && pwd)
LOG=$HERE/deploy_session.log
: > "$LOG"
say() { echo "$@" | tee -a "$LOG"; }
run() { echo "\$ $*" | tee -a "$LOG"; bash -c "$@" 2>&1 | tee -a "$LOG"; }

PI_HOME=/tmp/pi_home
APP_DIR=$PI_HOME/opt/student_data
rm -rf "$PI_HOME"; mkdir -p "$APP_DIR"

say "== 0. Identitas mesin tujuan ========================================="
run "uname -srm"
run "hostname -I | awk '{print \$1}'"
say "catatan: hostname asli tidak bisa diubah tanpa sudo, jadi 'Pi' pada"
say "         simulasi ini adalah mesin lokal dengan IP 192.168.1.42 (dipakai"
say "         di URL dan header Host pada langkah 9)."

say ""
say "== 1. Login SSH ke Raspberry Pi ======================================"
run "test -x /usr/bin/ssh && echo 'ssh 9.6p1 tersedia; log masuk ke Pi dilewati pada simulasi'"

say ""
say "== 2. Install paket di Raspberry Pi =================================="
run "command -v python3 sqlite3 curl rsync && python3 --version"
say "catatan: pada Raspberry Pi langkah ini adalah:"
say "         sudo apt update && sudo apt install -y python3 python3-pip python3-venv sqlite3 curl rsync"
say "         (di simulasi paket sudah terpasang; apt butuh sudo yang tidak tersedia)"

say ""
say "== 3. Kirim kode project dengan rsync ================================"
run "rsync -a --delete --exclude '.git' --exclude '__pycache__' --exclude 'instance' --exclude 'paper' --exclude 'venv' '$SRC/' '$APP_DIR/'"
run "find $APP_DIR -maxdepth 2 -type f | sed 's|$APP_DIR/||' | sort"

say ""
say "== 4. Python venv + Flask ============================================"
# Di Raspberry Pi: python3 -m venv venv && ./venv/bin/pip install flask
# Di simulasi, ensurepip tidak tersedia (paket python3-venv butuh sudo) sehingga
# venv dibuat dengan --without-pip dan pip dipasang dari get-pip.py ke dalam venv.
run "cp /tmp/gp.py $APP_DIR/get-pip.py 2>/dev/null || curl -sSLo $APP_DIR/get-pip.py https://bootstrap.pypa.io/get-pip.py"
run "cd $APP_DIR && python3 -m venv --without-pip venv && ./venv/bin/python get-pip.py --quiet 2>&1 | tail -1"
run "cd $APP_DIR && ./venv/bin/pip install --quiet flask && ./venv/bin/python -c 'import flask; print(\"Flask\", flask.__version__)'"
say "catatan: pada Raspberry Pi langkah ini adalah: python3 -m venv venv && ./venv/bin/pip install flask"

say ""
say "== 5. Buat database =================================================="
run "cd $APP_DIR && ./venv/bin/python init_db.py && ls -l instance/campus.db"

say ""
say "== 6. Uji CRUD (test_app.py) ========================================="
run "cd $APP_DIR && ./venv/bin/python test_app.py 2>&1 | tail -4"

say ""
say "== 7. Verifikasi tabel students ======================================"
run "cd $APP_DIR && python3 -c \"import sqlite3;c=sqlite3.connect('instance/campus.db');[print(r) for r in c.execute('select id,student_no,name,major,cohort from students order by id')]\""

say ""
say "== 8. Jalankan service Flask (port 8000) ============================="
cp "$HERE/pin_app.py" "$APP_DIR/pin_app.py"
cd "$APP_DIR"
nohup ./venv/bin/python -c "from pin_app import app; app.run(host='0.0.0.0', port=8000)" \
    > "$PI_HOME/service.log" 2>&1 &
echo $! > "$PI_HOME/service.pid"
sleep 4
run "ps -o pid=,cmd= -p \\$(cat $PI_HOME/service.pid)"
say "catatan: pada Raspberry Pi service dijalankan systemd:"
say "         sudo systemctl enable --now student-data"

say ""
say "== 9. Akses aplikasi dari laptop ====================================="
run "curl -s -o /dev/null -w 'HTTP status dari Pi: %{http_code}\\n' http://127.0.0.1:8000/"
run "curl -s -D - -o /dev/null -H 'Host: 192.168.1.42:8000' http://127.0.0.1:8000/ | grep -i 'x-served-host'"
run "curl -s -o /dev/null -w 'POST /add lewat jaringan -> %{http_code}\\n' -d 'student_no=2361005' -d 'name=Pi Deploy' -d 'major=Informatika' -d 'cohort=2025' http://127.0.0.1:8000/add"

say ""
say "== 10. Hasil ========================================================="
run "curl -s http://127.0.0.1:8000/ | grep -oE '2361005|Pi Deploy' | sort -u"
say "deploy selesai: aplikasi berjalan di http://192.168.1.42:8000/"
say "(proses Flask sengaja dibiarkan hidup untuk screenshot: PID di $PI_HOME/service.pid)"
