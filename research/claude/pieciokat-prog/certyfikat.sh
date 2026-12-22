#!/bin/sh
# Autor: Claude, 22.12.2026. Certyfikat UNSAT dla progu pięciokąta: CNF z prog.py -> CaDiCaL z dowodem DRAT -> drat-trim.
# Użycie (z katalogu głównego repo): sh research/claude/pieciokat-prog/certyfikat.sh s t n CADICAL DRAT_TRIM
# CaDiCaL: github.com/arminbiere/cadical, drat-trim: github.com/marijnheule/drat-trim.
set -e
s=$1; t=$2; n=$3; CAD=$4; DT=$5
D=$(dirname "$0"); W=${TMPDIR:-/tmp}/piec_$s$t$n; mkdir -p "$W"
python3 - "$D/prog.py" "$s" "$t" "$n" "$W/f.cnf" <<'E'
import sys
src=open(sys.argv[1]).read().split("S = Glucose4")[0].replace('open(f"p{s}{t}_n{n}.cnf","w")','open(OUT,"w")')
OUT=sys.argv[5]; sys.argv=['prog.py',sys.argv[2],sys.argv[3],sys.argv[4],'--cnf']; exec(src)
E
echo "CNF: $(head -1 "$W/f.cnf")  sha256 $(sha256sum "$W/f.cnf" | cut -c1-16)"
set +e; "$CAD" -q --no-binary "$W/f.cnf" "$W/f.drat"; r=$?; set -e
echo "CaDiCaL: kod $r (20 = UNSAT), dowód $(du -h "$W/f.drat" | cut -f1)"
"$DT" "$W/f.cnf" "$W/f.drat" -t 50000 > "$W/dt.txt" 2>&1 || true
echo "drat-trim: $(tr -d "\r" < "$W/dt.txt" | grep -E "^s ") ($(tr -d "\r" < "$W/dt.txt" | grep "verification time" | sed "s/c verification time: //"))"
