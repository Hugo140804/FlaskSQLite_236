$d = 'D:\Semester 3\Pemrograman multiplatform\Pertemuan 14\student_data'
$c = 'C:\Program Files\Google\Chrome\Application\chrome.exe'
$shots = "$d\paper\screenshots"
$curl = 'C:\Windows\System32\curl.exe'
$base = 'http://127.0.0.1:5000/'

function Save-Shot([string]$htmlFile, [string]$png) {
    # Rewrite relative /static/... links so the CSS loads from file://
    $h = Get-Content -Raw $htmlFile
    $h = $h -replace 'href="/static/', ('href="' + $base + 'static/')
    $h = $h -replace 'href="/', ('href="' + $base)
    Set-Content -Path $htmlFile -Value $h -Encoding UTF8
    & $c --headless=new --disable-gpu --no-sandbox --hide-scrollbars `
        --window-size=1280,620 --screenshot="$png" `
        ("file:///" + ($htmlFile -replace '\\', '/')) 2>$null | Out-Null
}

# --- 06: flash success setelah ADD (session dibaca lewat cookie jar) ---
$jar = Join-Path $env:TEMP 'shot_jar.txt'
Remove-Item $jar -ErrorAction SilentlyContinue
& $curl -s -o NUL --cookie-jar $jar --cookie $jar `
    --data-urlencode 'student_no=2361004' `
    --data-urlencode 'name=Dewi Anggraini' `
    --data-urlencode 'major=Sistem Informasi' `
    --data-urlencode 'cohort=2025' "${base}add" | Out-Null
& $curl -s -o "$shots\06-add-success.html" --cookie $jar $base | Out-Null
Save-Shot "$shots\06-add-success.html" "$shots\06-add-success.png"

# --- 07: flash error duplikat (halaman 400, jar baru) ---
$jar2 = Join-Path $env:TEMP 'shot_jar2.txt'
Remove-Item $jar2 -ErrorAction SilentlyContinue
& $curl -s -o "$shots\07-add-duplicate.html" --cookie $jar2 --cookie-jar $jar2 `
    --data-urlencode 'student_no=2361001' `
    --data-urlencode 'name=Duplikat' `
    --data-urlencode 'major=Informatika' `
    --data-urlencode 'cohort=2023' "${base}add" | Out-Null
Save-Shot "$shots\07-add-duplicate.html" "$shots\07-add-duplicate.png"

Get-ChildItem $shots -Filter *.png | Select-Object Name, Length
