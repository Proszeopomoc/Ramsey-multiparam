#!/bin/bash
# Claude, 29.12.2026: lawiny w temperaturze zero na brzegach i warstwach niżej (uruchamia lawiny.yml).
set -e
gcc -O3 -march=native -o /tmp/law research/claude/lawiny/lawiny.c
D=data; M=data/mckay
z() { f=$3; case $f in *.gz) gunzip -c $f > /tmp/w.g6; f=/tmp/w.g6;; esac; /tmp/law $1 $2 $f $4 $5; }
echo "== brzegi"
z 3 5 $D/r35_13.g6 1 78; z 3 6 $D/r36_17.g6 7 40; z 3 7 $D/r37_22.g6 191 20; z 3 8 $D/r38_27.g6.gz 3000 5
z 3 9 $D/r39_35.g6 1 300; z 4 4 $D/r44_17.g6 1 136; z 4 5 $D/r45_24.g6.gz 3000 5; z 4 6 $D/r46_35some.g6 37 30
z 5 5 $D/r55_42some.g6 328 20
echo "== warstwy niżej"
for n in 8 9 10 11 12; do z 3 5 $M/r35_$n.g6 2000 5; done
for n in 12 13 14 15 16; do f=$(ls $M/r36_$n.g6* | head -1); z 3 6 $f 2000 5; done
for n in 12 13 14 15 16; do f=$(ls $M/r44_$n.g6* | head -1); z 4 4 $f 2000 5; done
