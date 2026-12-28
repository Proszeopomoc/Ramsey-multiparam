#!/bin/bash
# Kalibracja pięciokątów na 328 klasach (5,5,42) (Claude, 28.12.2026). Uruchamia .github/workflows/piec.yml (zadanie kalibracja).
set -e
R=$(pwd); W=$R/research/claude/piec_kalibracja
gcc -O3 -march=native -o /tmp/pent $W/pent.c
/tmp/pent < $R/data/r55_42some.g6 2>/tmp/szk.g6 | tee /tmp/pent_out.txt | tail -1
echo "liczba pięciokątów min/max: $(grep -o 'pięciokątów [0-9]*' /tmp/pent_out.txt | awk '{print $2}' | sort -n | sed -n '1p;$p' | tr '\n' ' ')"
grep -o 'rozłącznych [0-9]*' /tmp/pent_out.txt | sort | uniq -c
cmp /tmp/szk.g6 $W/szkielety.g6 && echo "szkielety zgodne z zapisanymi w repo"
