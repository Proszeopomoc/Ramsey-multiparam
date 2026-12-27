#!/bin/bash
# $1=n, kolejne k; limit czasu na jedno k
n=$1; shift; lim=$1; shift
for k in "$@"; do
  python3 /tmp/def/gen.py $n $k /tmp/def/n${n}k$k.cnf
  s=$(date +%s); r=$(timeout $lim /tmp/cadical/build/cadical -q /tmp/def/n${n}k$k.cnf /tmp/def/n${n}k$k.drat | grep '^s '); e=$?
  v=""; [[ "$r" == *UNSAT* ]] && v=$(/tmp/drat-trim/drat-trim /tmp/def/n${n}k$k.cnf /tmp/def/n${n}k$k.drat -t 3000 | grep '^s ')
  echo "n=$n k=$k ${r:-TIMEOUT} $v czas=$(( $(date +%s)-s ))s" >> /tmp/def/wyniki.txt
  rm -f /tmp/def/n${n}k$k.drat
done
