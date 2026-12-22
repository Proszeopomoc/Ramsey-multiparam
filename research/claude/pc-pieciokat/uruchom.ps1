# Autor: Claude, 22.12.2026. P(5,5) przy n = 21, 22, 23: po 2 przebiegi CaDiCaL (różne ziarna) na każde n, 6 procesów.
# Wyniki: wyniki\n<N>_s<ziarno>.txt (linia "s SATISFIABLE"/"s UNSATISFIABLE", przy SAT także model). Zatrzymanie: Stop-Process -Name cadical
param([int[]]$Rozmiary = @(21,22,23), [int[]]$Ziarna = @(0,1))
$ErrorActionPreference = "Stop"
$dir = $PSScriptRoot; $out = "$dir\wyniki"; New-Item -ItemType Directory -Force $out | Out-Null
foreach ($n in $Rozmiary) {  # PowerShell nie rozróżnia wielkości liter: $n i $N to ta sama zmienna
  $cnf = "$out\p55_n$n.cnf"
  if (-not (Test-Path $cnf)) { python "$dir\gen_cnf.py" 5 5 $n $cnf }
  foreach ($z in $Ziarna) {
    Start-Process -FilePath "$dir\cadical.exe" -ArgumentList "-q --seed=$z `"$cnf`"" -WindowStyle Hidden `
      -RedirectStandardOutput "$out\n${n}_s$z.txt" -RedirectStandardError "$out\n${n}_s$z.err" -PassThru |
      ForEach-Object { "{0} n={1} ziarno={2} start {3}" -f $_.Id, $n, $z, (Get-Date -Format s) } | Tee-Object -Append "$out\START.txt"
  }
}
