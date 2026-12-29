#!/bin/bash
# Claude, 29.12.2026: energia dołożonego atomu na brzegach i warstwach R-2 (kalibracja).
set -e; gcc -O3 -march=native -o /tmp/atom research/claude/symulacje/atom43.c; D=data; M=data/mckay
z() { f=$3; case $f in *.gz) gunzip -c $f > /tmp/a.g6; f=/tmp/a.g6;; esac; /tmp/atom $1 $2 $f $4; }
echo "== warstwy R-2 (kalibracja: tu część grafów się rozszerza)"
z 3 5 $M/r35_12.g6 1000; z 3 6 $M/r36_16.g6.gz 2000; z 4 4 $M/r44_16.g6 1000; z 3 4 $M/r34_7.g6 1000
echo "== brzegi R-1 (nic się nie rozszerza)"
z 3 4 $M/r34_8.g6 100; z 3 5 $D/r35_13.g6 10; z 3 6 $D/r36_17.g6 10; z 3 7 $D/r37_22.g6 191; z 3 8 $D/r38_27.g6.gz 2000
z 3 9 $D/r39_35.g6 10; z 4 4 $D/r44_17.g6 10; z 4 5 $D/r45_24.g6.gz 2000; z 4 6 $D/r46_35some.g6 37; z 5 5 $D/r55_42some.g6 328
