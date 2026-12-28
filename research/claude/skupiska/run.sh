#!/bin/bash
# Skupiska rozwiązań na katalogach Ramseya (Claude, 28.12.2026). Uruchamia .github/workflows/skupiska.yml.
set -e
R=$(pwd); D=$R/data; M=$D/mckay; T=/tmp/sk; mkdir -p $T
LABELG=$(command -v nauty-labelg || command -v labelg); COMPLG=$(command -v nauty-complg || command -v complg)
gcc -O3 -march=native -o $T/flips $R/research/claude/skupiska/flips.c
jedna() { # nazwa S T plik [diag]
  local nm=$1 S=$2 TT=$3 f=$4 dg=$5
  case $f in *.gz) zcat $f > $T/k.g6;; *) cp $f $T/k.g6;; esac
  $T/flips $S $TT $T/i.txt $T/f.g6 < $T/k.g6 2>/dev/null
  $LABELG -q $T/k.g6 $T/kk.g6; $LABELG -q $T/f.g6 $T/fk.g6
  if [ -n "$dg" ]; then
    $COMPLG -q $T/k.g6 $T/kd.g6; $LABELG -q $T/kd.g6 $T/kdk.g6
    $COMPLG -q $T/f.g6 $T/fd.g6; $LABELG -q $T/fd.g6 $T/fdk.g6
    echo "$nm: $(python3 $R/research/claude/skupiska/skupiska.py $T/kk.g6 $T/i.txt $T/fk.g6 $T/kdk.g6 $T/fdk.g6)"
  else
    echo "$nm: $(python3 $R/research/claude/skupiska/skupiska.py $T/kk.g6 $T/i.txt $T/fk.g6)"
  fi
}
echo "== Warstwy n dla rodzin z pełnymi katalogami (R(3,4)=9, R(3,5)=14, R(3,6)=18, R(4,4)=18)"
for n in $(seq 3 8);  do jedna "(3,4) n=$n" 3 4 $M/r34_$n.g6; done
for n in $(seq 3 13); do jedna "(3,5) n=$n" 3 5 $M/r35_$n.g6; done
for n in $(seq 3 17); do f=$M/r36_$n.g6; [ -f $f ] || f=$f.gz; jedna "(3,6) n=$n" 3 6 $f; done
for n in $(seq 3 17); do f=$M/r44_$n.g6; [ -f $f ] || f=$f.gz; jedna "(4,4) n=$n" 4 4 $f; done
echo "== Warstwy brzegowe n = R-1"
jedna "(3,7) n=22" 3 7 $D/r37_22.g6
jedna "(3,8) n=27" 3 8 $D/r38_27.g6.gz
jedna "(3,9) n=35" 3 9 $D/r39_35.g6
jedna "(4,5) n=24" 4 5 $D/r45_24.g6.gz
jedna "(4,6) n=35 (katalog niepełny)" 4 6 $D/r46_35some.g6
jedna "(5,5) n=42 (328 klas z dokładnością do dopełnienia)" 5 5 $D/r55_42some.g6 diag
echo "== KONIEC"
