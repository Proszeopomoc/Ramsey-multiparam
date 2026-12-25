#!/bin/bash
# Automorfizmy rzędu pierwszego p ≥ 3 dla kolorowań (5,5) na n = 42 wierzchołkach.
# Dla każdego typu (p, k): CNF (gen_sym_cnf.py, ten sam kod co sym55.py), CaDiCaL z limitem czasu i dowodem DRAT, a przy UNSAT weryfikacja drat-trim.
# Użycie: bash uruchom42.sh LIMIT_S "p:k p:k ..."
LIM=$1; shift
D=$(cd "$(dirname "$0")" && pwd); W=/tmp/s42; mkdir -p $W
for pk in $1; do
  p=${pk%:*}; k=${pk#*:}; f=$W/n42_p${p}_k${k}
  python3 $D/gen_sym_cnf.py 5 5 42 $p $k $f.cnf > /dev/null
  t0=$(date +%s)
  timeout $LIM /tmp/cadical/build/cadical -q $f.cnf $f.drat > $f.out 2>&1; rc=$?
  t1=$(date +%s); st=$(grep '^s ' $f.out | head -1)
  ver=""
  if echo "$st" | grep -q UNSAT; then ver=$(timeout 1200 /tmp/drat-trim/drat-trim $f.cnf $f.drat 2>&1 | tr -d '\r' | grep -E '^s ' | head -1); fi
  [ -z "$st" ] && st="brak wyniku (limit ${LIM}s)"
  echo "{\"n\":42,\"p\":$p,\"k\":$k,\"stale\":$((42-p*k)),\"wynik\":\"$st\",\"czas_s\":$((t1-t0)),\"drat\":\"$ver\"}" | tee -a $D/wyniki42.jsonl
  rm -f $f.drat
done
