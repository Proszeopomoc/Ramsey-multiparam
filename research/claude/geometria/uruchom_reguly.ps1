# Reguły wielomianowe nad F_43 na PC. Wątek A: graf sum (nr 0), limit 6 h. Wątki B i C: rodziny nr 1..84, 10 min na regułę, koniec po 6 h.
param([int]$Wymiar = 0)
$ErrorActionPreference = 'Continue'
$G = Split-Path -Parent $MyInvocation.MyCommand.Path
$Cad = Join-Path $G '..\pc-pieciokat\cadical.exe'
$W = Join-Path $G 'wyniki_reguly'
New-Item -ItemType Directory -Force $W | Out-Null
$koniec = (Get-Date).AddHours(6)
$blok = {
  param($G,$Cad,$W,$lista,$limit,$koniec)
  foreach ($nr in $lista) {
    if ((Get-Date) -gt $koniec) { break }
    $cnf = Join-Path $W "r$nr.cnf"; $out = Join-Path $W "r$nr.txt"
    python (Join-Path $G 'reguly43_pc.py') cnf $nr $cnf
    $t = [int][Math]::Min($limit, ($koniec - (Get-Date)).TotalSeconds)
    # CaDiCaL 1.5.3 dla Windows nie ma opcji limitu czasu: limit przez Wait-Process
    $pr = Start-Process -FilePath $Cad -ArgumentList '-q',$cnf -RedirectStandardOutput $out -NoNewWindow -PassThru
    if (-not $pr.WaitForExit([int]($t*1000))) { Stop-Process -Id $pr.Id -Force; Add-Content -Encoding ascii $out "s UNKNOWN (limit $t s)" }
    python (Join-Path $G 'reguly43_pc.py') verify $nr $out | Out-File -Encoding utf8 (Join-Path $W "r$nr.spr.txt")
    Remove-Item $cnf
  }
}
Start-Job $blok -ArgumentList $G,$Cad,$W,@(0),21300,$koniec | Out-Null
Start-Job $blok -ArgumentList $G,$Cad,$W,@(1..42),600,$koniec | Out-Null
Start-Job $blok -ArgumentList $G,$Cad,$W,@(43..84),600,$koniec | Out-Null
"start $(Get-Date -Format s), koniec $($koniec.ToString('s'))" | Out-File -Encoding utf8 (Join-Path $W 'START.txt')
while ((Get-Job -State Running).Count -gt 0) {
  "$(Get-Date -Format s) zadania: $((Get-Job -State Running).Count) cadical: $((Get-Process cadical -ErrorAction SilentlyContinue).Count)" | Out-File -Append -Encoding utf8 (Join-Path $W 'ZYCIE.txt')
  Start-Sleep 300
}
"$(Get-Date -Format s) KONIEC" | Out-File -Append -Encoding utf8 (Join-Path $W 'ZYCIE.txt')
