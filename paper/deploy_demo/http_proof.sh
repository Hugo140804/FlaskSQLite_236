#!/usr/bin/env bash
# Ambil bukti HTTP dari instance hasil deploy (port 8000) untuk lampiran laporan.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
OUT=$HERE/deploy_http_proof.txt
PI_HOST=192.168.1.42:8000
BASE=http://127.0.0.1:8000
: > "$OUT"
say() { echo "$@" | tee -a "$OUT"; }
run() { echo "\$ $*" | tee -a "$OUT"; bash -c "$@" 2>&1 | tee -a "$OUT"; }

say "# Bukti HTTP dari instance hasil deploy (port 8000), diambil $(date '+%Y-%m-%d %H:%M')"
say "# Request dikirim dengan header Host: $PI_HOST (alamat 'Pi' pada simulasi)"
say ""
run "curl -s -D - -o /dev/null -H 'Host: $PI_HOST' $BASE/ | head -1"
run "curl -s -D - -o /dev/null -H 'Host: $PI_HOST' $BASE/ | grep -i '^x-served-host'"
run "curl -s -o /dev/null -w 'HTTP status dari Pi: %{http_code}\n' $BASE/"
run "curl -s -o /dev/null -w 'POST /add lewat jaringan -> %{http_code}\n' -H 'Host: $PI_HOST' -d 'student_no=2361006' -d 'name=Pi Kilang' -d 'major=Informatika' -d 'cohort=2025' $BASE/add"
run "curl -s -H 'Host: $PI_HOST' $BASE/ | grep -oE '2361005|2361006|Pi Deploy|Pi Kilang' | sort -u"
run "curl -s -o /dev/null -w 'GET /delete/4 (harus 405) -> %{http_code}\n' -H 'Host: $PI_HOST' $BASE/delete/4"
