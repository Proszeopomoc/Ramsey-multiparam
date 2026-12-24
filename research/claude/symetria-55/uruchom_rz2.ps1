# Autor: Claude, 24.12.2026. Inwolucje (5,5) na PC: kalibracja 42 (21 par) i 43 (21..17 par), po jednym procesie CaDiCaL.
$ErrorActionPreference = "Stop"
$dir = $PSScriptRoot; $out = "$dir\wyniki_rz2"; New-Item -ItemType Directory -Force $out | Out-Null
$exe = "$dir\..\pc-pieciokat\cadical.exe"
$zadania = @(@(42,21), @(43,21), @(43,20), @(43,19), @(43,18), @(43,17))
foreach ($z in $zadania) {
  $n = $z[0]; $k = $z[1]; $cnf = "$out\rz2_n${n}_k$k.cnf"
  if (-not (Test-Path $cnf)) { python "$dir\gen_sym_cnf.py" 5 5 $n 2 $k $cnf --sb | Out-Null }
  Start-Process -FilePath $exe -ArgumentList "-q `"$cnf`"" -WindowStyle Hidden -RedirectStandardOutput "$out\rz2_n${n}_k$k.txt" -RedirectStandardError "$out\rz2_n${n}_k$k.err" -PassThru |
    ForEach-Object { "{0} n={1} k={2} start {3}" -f $_.Id, $n, $k, (Get-Date -Format s) } | Tee-Object -Append "$out\START.txt"
}
