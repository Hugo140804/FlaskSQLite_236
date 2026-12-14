$ErrorActionPreference = 'Stop'
$root = 'D:\Semester 3\Pemrograman multiplatform\Pertemuan 14\student_data'
$paper = Join-Path $root 'paper'
$chrome = 'C:\Program Files\Google\Chrome\Application\chrome.exe'

# 1. git log (bukti repository)
$log = "$ git log --oneline --decorate --graph`n"
$log += (git -C $root log --oneline --decorate --graph | Out-String)
$log += "`n$ git remote -v`n"
$log += (git -C $root remote -v | Out-String)
$log = $log -replace "`r`n", "`n"
[IO.File]::WriteAllText((Join-Path $paper 'logs\git-log.txt'), $log, (New-Object Text.UTF8Encoding $false))
Write-Host "wrote logs/git-log.txt"

# 2. Build HTML report
Set-Location $paper
python build_report.py
if ($LASTEXITCODE -ne 0) { throw "build_report.py failed" }

# 3. Print HTML -> PDF via headless Chrome
$html = Join-Path $paper 'Laporan_Pertemuan14_StudentData.html'
$pdf = Join-Path $paper 'Laporan_Pertemuan14_StudentData.pdf'
$profile = Join-Path $env:TEMP ('chrome_pdf_' + (Get-Random))
if (Test-Path $pdf) { Remove-Item $pdf -Force }
$uri = 'file:///' + ($html -replace '\\', '/')
$args = @(
    '--headless=new', '--disable-gpu', '--no-sandbox', '--no-first-run',
    "--user-data-dir=`"$profile`"", '--no-pdf-header-footer',
    "--print-to-pdf=`"$pdf`"", "`"$uri`""
) -join ' '
$proc = Start-Process -FilePath $chrome -ArgumentList $args -PassThru -Wait `
    -WindowStyle Hidden -RedirectStandardError "$env:TEMP\chrome_pdf_err.txt"
Remove-Item $profile -Recurse -Force -ErrorAction SilentlyContinue
if (-not (Test-Path $pdf)) {
    Get-Content "$env:TEMP\chrome_pdf_err.txt" -Tail 3 | Write-Host
    throw "PDF tidak terbentuk"
}
Write-Host ("PDF: {0:N1} KB" -f ((Get-Item $pdf).Length / 1KB))
