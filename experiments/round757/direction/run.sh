#!/bin/bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=${PYTHON:-python3}
law=$1; job=$2; h=$3; dt=$4; T=$5; dr=$6
case "$job" in
 pair240) D=240;;
 pair200|raw200) D=200;;
 iso|scale200|scale240) D=0;;
 *) exit 11;;
esac
f=${7}_${law}_${job}_${h}_${T}_${dr}
test ! -e "$f.txt"
"$py" init.py "$law" "$job" "$h" "$dr" "$T" "$7" | ./move "$h" "$dr" "$dt" "$T" "$D" | "$py" reduce.py "$h" "$T" > "$f.tmp"
test "$(wc -l < "$f.tmp")" -eq "$(((T+1)*3*(1+(D>0))))"
mv -- "$f.tmp" "$f.txt"
