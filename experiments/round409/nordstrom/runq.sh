#!/bin/bash
# usage: runq.sh <gpu> <queuefile>   ; each line: name  <14..18 solver args>
set -u
g=$1; q=$2
cd "$(dirname "$0")"
while read -r name rest; do
  [ -z "$name" ] && continue
  case "$name" in \#*) continue;; esac
  [ -s "$name.dat" ] && continue
  echo "START $name $(date +%T)" >&2
  CUDA_VISIBLE_DEVICES=$g ./flyby $rest > "$name.tmp" 2> "$name.err"
  rc=$?
  echo "END $name rc=$rc $(date +%T) $(tail -1 $name.err)" >&2
  if [ $rc -eq 0 ]; then mv "$name.tmp" "$name.dat"; echo "$rest" > "$name.args"; fi
done < "$q"
