#!/usr/bin/env bash
# Deploy Student Data (Flask + SQLite) ke Raspberry Pi.
#
# Pemakaian, dijalankan DARI KOMPUTER LAPTOP (bukan di Pi):
#   sudo apt install rsync                               # sekali saja
#   scp -r student_data pi@raspberrypi.local:/tmp/        # atau rsync di bawah
#   ssh pi@raspberrypi.local 'bash /tmp/student_data/deploy_pi.sh'
#
# Atau langsung dari folder ini:
#   rsync -av --exclude '.git' --exclude '__pycache__' --exclude 'instance' \
#         ./ pi@raspberrypi.local:/tmp/student_data/
#   ssh pi@raspberrypi.local 'bash /tmp/student_data/deploy_pi.sh'
#
# Script ini idempoten: boleh dijalankan ulang untuk update kode.
set -euo pipefail

APP_DIR=${APP_DIR:-/opt/student_data}
APP_USER=${APP_USER:-pi}
PORT=${PORT:-8000}
PY=$(command -v python3)

echo "== 1. Paket sistem ==================================================="
sudo apt update
sudo apt install -y python3 python3-pip python3-venv sqlite3 curl rsync

echo "== 2. Salin kode ke $APP_DIR ========================================="
SRC=$(cd "$(dirname "$0")" && pwd)
sudo mkdir -p "$APP_DIR"
sudo rsync -a --delete \
    --exclude '.git' --exclude '__pycache__' --exclude 'instance' \
    --exclude 'paper' --exclude 'docs' \
    "$SRC"/ "$APP_DIR"/
sudo chown -R "$APP_USER":"$APP_USER" "$APP_DIR"

echo "== 3. Virtualenv + Flask ============================================="
cd "$APP_DIR"
[ -d venv ] || "$PY" -m venv venv
./venv/bin/pip install --upgrade pip
./venv/bin/pip install flask

echo "== 4. Buat database instance/campus.db =============================="
"$PY" init_db.py

echo "== 5. Uji CRUD (harus OK) ============================================"
./venv/bin/python test_app.py

echo "== 6. Cek aplikasi bisa dijalankan ==================================="
(./venv/bin/python -c "from app import app; print('routes:', [r.rule for r in app.url_map.iter_rules()])")

echo "== 7. systemd service ================================================"
sudo tee /etc/systemd/system/student-data.service >/dev/null <<EOF
[Unit]
Description=Student Data Flask app (Pertemuan 14)
After=network.target

[Service]
User=$APP_USER
WorkingDirectory=$APP_DIR
Environment=FLASK_APP=app
ExecStart=$APP_DIR/venv/bin/python -c "from app import app; app.run(host='0.0.0.0', port=$PORT)"
Restart=always

[Install]
WantedBy=multi-user.target
EOF
sudo systemctl daemon-reload
sudo systemctl enable student-data
sudo systemctl restart student-data
sleep 2
sudo systemctl --no-pager status student-data || true

echo "== 8. Hasil =========================================================="
IP=$(hostname -I | awk '{print $1}')
echo "Aplikasi berjalan di: http://$IP:$PORT/"
curl -s -o /dev/null -w "HTTP status dari Pi: %{http_code}\n" "http://127.0.0.1:$PORT/"
echo "Log: sudo journalctl -u student-data -f"
