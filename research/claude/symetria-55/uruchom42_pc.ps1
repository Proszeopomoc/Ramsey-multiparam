# Automorfizmy rzędu pierwszego dla kolorowań (5,5) na 42 wierzchołkach: trudne typy (p, k) na PC.
# 4 wątki, limit 30 min na typ, całość najwyżej 8 h. Wyniki w wyniki42_pc\, życie w ZYCIE.txt.
$ErrorActionPreference = 'Continue'
$G = Split-Path -Parent $MyInvocation.MyCommand.Path
$Cad = Join-Path $G '..\pc-pieciokat\cadical.exe'
$W = Join-Path $G 'wyniki42_pc'; New-Item -ItemType Directory -Force $W | Out-Null
$koniec = (Get-Date).AddHours(8)
$typy = @('13:1','11:1','7:6','7:5','7:1','5:8','5:7','5:6','5:5','5:4','5:3','5:2','5:1') + (14..1 | % { "3:$_" }) + (20..1 | % { "2:$_" })
$listy = @(@(),@(),@(),@()); for ($i=0; $i -lt $typy.Count; $i++) { $listy[$i % 4] += $typy[$i] }
$blok = {
  param($G,$Cad,$W,$lista,$koniec)
  foreach ($pk in $lista) {
    if ((Get-Date) -gt $koniec) { break }
    $p,$k = $pk.Split(':'); $cnf = Join-Path $W "p${p}_k${k}.cnf"; $out = Join-Path $W "p${p}_k${k}.txt"
    python (Join-Path $G 'gen_sym_cnf.py') 5 5 42 $p $k $cnf | Out-Null
    $t = [int][Math]::Min(1800, ($koniec - (Get-Date)).TotalSeconds)
    $t0 = Get-Date
    $pr = Start-Process -FilePath $Cad -ArgumentList '-q',$cnf -RedirectStandardOutput $out -NoNewWindow -PassThru
    if (-not $pr.WaitForExit([int]($t*1000))) { Stop-Process -Id $pr.Id -Force; Add-Content -Encoding ascii $out "s UNKNOWN (limit $t s)" }
    $s = (Get-Content $out | ? { $_ -like 's *' } | Select -First 1)
    $sek = [int]((Get-Date) - $t0).TotalSeconds
    "{""n"":42,""p"":$p,""k"":$k,""stale"":$(42-[int]$p*[int]$k),""wynik"":""$s"",""czas_s"":$sek,""drat"":""brak (PC)""}" | Out-File -Append -Encoding utf8 (Join-Path $W 'wyniki.jsonl')
    Remove-Item $cnf
  }
}
foreach ($l in $listy) { Start-Job $blok -ArgumentList $G,$Cad,$W,$l,$koniec | Out-Null }
"start $(Get-Date -Format s), koniec najpóźniej $($koniec.ToString('s')), typów $($typy.Count)" | Out-File -Encoding utf8 (Join-Path $W 'START.txt')
while ((Get-Job -State Running).Count -gt 0) {
  "$(Get-Date -Format s) zadania: $((Get-Job -State Running).Count) cadical: $((Get-Process cadical -ErrorAction SilentlyContinue).Count)" | Out-File -Append -Encoding utf8 (Join-Path $W 'ZYCIE.txt')
  Start-Sleep 300
}
"$(Get-Date -Format s) KONIEC" | Out-File -Append -Encoding utf8 (Join-Path $W 'ZYCIE.txt')
