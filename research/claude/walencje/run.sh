#!/bin/bash
# Wartościowości i dwa mechanizmy zamarzania (Claude, 28.12.2026). Uruchamia .github/workflows/walencje.yml.
set -e
R=$(pwd); D=$R/data; M=$D/mckay; W=$R/research/claude/walencje
gcc -O3 -march=native -o /tmp/mech $W/mechanizm.c
echo "== Rozkład stopni a okno (walencje.py)"; python3 $W/walencje.py $D
echo "== Mechanizmy zamarzania (mechanizm.c)"
r(){ printf "%-16s" "$1"; case $6 in *.gz) zcat $6;; *) cat $6;; esac | /tmp/mech $2 $3 $4 $5; }
r "(5,2) n=4"  5 2 4 1   $W/k4.g6
r "(3,3) n=5"  3 3 3 3   $W/c5.g6
r "(3,4) n=8"  3 4 4 6   $D/r34_8.g6
r "(3,5) n=13" 3 5 5 9   $D/r35_13.g6
r "(3,6) n=17" 3 6 6 14  $D/r36_17.g6
r "(3,7) n=22" 3 7 7 18  $D/r37_22.g6
r "(3,8) n=27" 3 8 8 23  $D/r38_27.g6.gz
r "(3,9) n=35" 3 9 9 28  $D/r39_35.g6
r "(4,4) n=15" 4 4 9 9   $M/r44_15.g6
r "(4,4) n=16" 4 4 9 9   $M/r44_16.g6
r "(4,4) n=17" 4 4 9 9   $D/r44_17.g6
r "(4,5) n=24" 4 5 14 18 $D/r45_24.g6.gz
r "(4,6) n=35" 4 6 18 25 $D/r46_35some.g6
r "(5,5) n=42" 5 5 25 25 $D/r55_42some.g6
echo "== KONIEC"
