#!/bin/bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=${PYTHON:-python3}
law=$1; job=$2; h=$3; dt=$4; T=$5; dr=$6
export SPLIT_RADIUS="$law"
case "$job" in
 *240) D=240;;
 *300) D=300;;
 *200) D=200;;
 *) exit 11;;
esac
f=${law}_${job}_${h}_${T}_${dr}
test ! -e "$f.txt"
"$py" init.py "$law" "$job" "$h" "$dr" "$T" | ./move "$h" "$dr" "$dt" "$T" "$D" | "$py" reduce.py "$h" "$T" "$job" "$f" > "$f.tmp"
test "$(wc -l < "$f.tmp")" -eq "$(((T+1)*3*(1+(D>0))))"
mv -- "$f.tmp" "$f.txt"
