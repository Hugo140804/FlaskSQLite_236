#!/usr/bin/env bash
# Ambil screenshot halaman Student Data yang sedang berjalan (port 5000/DEMO_PORT).
# Pakai headless Chrome/Edge:  bash capture_screenshots.sh
# Butuh: server mengakses http://127.0.0.1:5000
set -euo pipefail
PORT=${DEMO_PORT:-5000}
OUT=${1:-paper/screenshots}
BASE="http://127.0.0.1:$PORT"

CHROME=${CHROME:-}
for c in \
    "/c/Program Files/Google/Chrome/Application/chrome.exe" \
    "/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" \
    "/usr/bin/chromium" "/usr/bin/google-chrome"; do
    [ -x "$c" ] && CHROME="$c" && break
done
if [ -z "$CHROME" ]; then
    echo "Chrome/Edge tidak ditemukan. Set CHROME=/path/ke/chrome" >&2
    exit 1
fi
echo "Browser: $CHROME"

mkdir -p "$OUT"

shot() {   # shot <nama> <url> [tambahan-url-sebelum]
    local name=$1 url=$2
    shift 2
    for pre in "$@"; do curl -s -o /dev/null "$pre"; done
    "$CHROME" --headless=new --disable-gpu --no-sandbox --hide-scrollbars \
        --window-size=1280,900 --force-device-scale-factor=1 \
        --screenshot="$(pwd)/$OUT/$name.png" "$url" >/dev/null 2>&1
    echo "  -> $OUT/$name.png"
}

curl -s -o /dev/null -w "Server: HTTP %{http_code}\n" "$BASE/"
[ "$(curl -s -o /dev/null -w '%{http_code}' "$BASE/")" = "200" ] || {
    echo "Server belum jalan. Jalankan: python app.py" >&2; exit 1; }

# Siapkan data demo (supaya tabel & flash message terlihat berisi).
curl -s -o /dev/null -X POST "$BASE/delete/1" || true
curl -s -o /dev/null --data-urlencode "student_no=2361001" \
     --data-urlencode "name=Andi Pratama" --data-urlencode "major=Informatika" \
     --data-urlencode "cohort=2023" "$BASE/add"
curl -s -o /dev/null --data-urlencode "student_no=2361004" \
     --data-urlencode "name=Dewi Anggraini" --data-urlencode "major=Sistem Informasi" \
     --data-urlencode "cohort=2025" "$BASE/add"

echo "Screenshot list + flash:"
# Halaman list tidak menyimpan flash, jadi ambil setelah add:
shot 02-list "$BASE/"
shot 03-search "$BASE/?q=ung"
shot 04-form-add "$BASE/add"
shot 05-form-edit "$BASE/edit/2"
shot 06-add-success "$BASE/"
shot 07-injection "$BASE/?q=%27%20OR%20%271%27%3D%271"

# Flash message: kirim POST lalu screenshot halaman tujuan (pakai cookie jar terpisah,
# jadi minta flash lewat halaman /add dengan data duplikat yang merender error).
"$CHROME" --headless=new --disable-gpu --no-sandbox --hide-scrollbars \
    --window-size=1280,600 --force-device-scale-factor=1 \
    --screenshot="$(pwd)/$OUT/08-status-pages.png" "$BASE/add" >/dev/null 2>&1
echo "  -> $OUT/08-status-pages.png"
