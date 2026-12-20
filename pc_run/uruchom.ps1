# Silnik Rubika na PC: dokladne r* dla (3,7) - szukamy od grafow z malych wysp, glebokosc $D, 6 procesow naraz.
param([int]$D = 7, [int]$Rownolegle = 6)
$ErrorActionPreference = "Stop"
$dir = $PSScriptRoot
$grafy = Get-Content "$dir\r37_male_wyspy.g6" | Where-Object { $_.Trim() -ne "" }
$indeksy = Get-Content "$dir\r37_male_wyspy_indeksy.txt" | Where-Object { $_.Trim() -ne "" }
$out = "$dir\wyniki_d$D"; New-Item -ItemType Directory -Force $out | Out-Null
$start = Get-Date; $jobs = @()
for ($i = 0; $i -lt $grafy.Count; $i++) {
  while (($jobs | Where-Object { -not $_.HasExited }).Count -ge $Rownolegle) { Start-Sleep -Milliseconds 500 }
  $in = "$out\g$($indeksy[$i]).g6"; Set-Content -Path $in -Value $grafy[$i] -Encoding ascii
  $jobs += Start-Process -FilePath "$dir\silnik.exe" -ArgumentList "3 7 $D" -RedirectStandardInput $in `
     -RedirectStandardOutput "$out\g$($indeksy[$i]).txt" -RedirectStandardError "$out\g$($indeksy[$i]).err" -NoNewWindow -PassThru
}
$jobs | ForEach-Object { $_.WaitForExit() }
$sek = [int]((Get-Date) - $start).TotalSeconds
"glebokosc $D gotowa w $sek s" | Tee-Object -FilePath "$out\CZAS.txt"
