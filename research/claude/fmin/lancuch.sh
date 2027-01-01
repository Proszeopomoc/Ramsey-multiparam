#!/bin/bash
# lancuch.sh s t n T : wszystkie (z dokładnością do izomorfizmu) kolorowania K_n z <= T zakazanymi klikami
s=$1;t=$2;N=$3;k=$(( s<t ? s : t )); T[$N]=$4
for((n=N;n>1;n--));do T[$((n-1))]=$(( n>k ? T[n]*(n-k)/n : 0 )); done
W=$(mktemp -d); echo "@" > $W/1   # K_1
C="${LABELG:-labelg} -q"
for((n=2;n<=N;n++));do ./rozsz $s $t ${T[$n]} < $W/$((n-1)) | $C | LC_ALL=C sort -u -S 4G > $W/$n
 echo "   n=$n T=${T[$n]} klas=$(wc -l < $W/$n)" >&2; done
wc -l < $W/$N; cp $W/$N ostatnie.g6; rm -r $W
