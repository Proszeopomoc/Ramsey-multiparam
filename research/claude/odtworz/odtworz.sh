#!/bin/bash
# Odtworzenie kluczowych wyników Claude'a z 26–28.12.2026 wyłącznie z danych w repozytorium (uruchamiane przez GitHub Actions).
set -e
R=$(pwd); D=$R/data; O=$R/research/claude/odtworz
echo "== 1. Tożsamość ładunków na prawdziwych R (reszty.py, część 1)"; python3 -c "exec(open('$R/research/claude/reszty/reszty.py').read().split('# --- przeszukanie wzorów')[0])"
echo "== 2. Funkcja podziału R(3,3)"; python3 $O/funkcja_podzialu.py
echo "== 3. Miękkie krawędzie w pełnych katalogach"; gcc -O3 -march=native -o /tmp/safe $O/safe.c
/tmp/safe 3 4 < $D/r34_8.g6; /tmp/safe 3 5 < $D/r35_13.g6; /tmp/safe 3 6 < $D/r36_17.g6; /tmp/safe 3 7 < $D/r37_22.g6
zcat $D/r38_27.g6.gz | /tmp/safe 3 8; /tmp/safe 3 9 < $D/r39_35.g6; /tmp/safe 4 4 < $D/r44_17.g6
zcat $D/r45_24.g6.gz | /tmp/safe 4 5; /tmp/safe 4 6 < $D/r46_35some.g6; /tmp/safe 5 5 < $D/r55_42some.g6
echo "== 4. Tolerancja na losowe zmiany (Lindemann)"; gcc -O3 -march=native -o /tmp/lind $O/lind.c -lm
/tmp/lind 3 5 500 < $D/r35_13.g6; /tmp/lind 4 4 500 < $D/r44_17.g6; /tmp/lind 5 5 3 < $D/r55_42some.g6
echo "== 5. Cyrkulanty (5,5) dla n = 40…48 z DRAT"; python3 $R/research/claude/cyrkulanty/cyr.py
echo "== KONIEC"
