#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
py=../../round408/clocks/.venv/bin/python
shasum -a256 -c freeze.sha256
for f in interim/[wmp]p[23]??;do
 test -f "$f" || continue
 a=uniform_${f#interim/}_.04_1080_2.txt
 test -f "$a" || continue
 head -n "$(wc -l < "$f" |tr -d ' ')" "$a" |cmp - "$f"
done
"$py" score.py >latest.log
for f in 931/retarded 937/accelerations 943/center 940/transfer 952/endpoints;do
 (cd ../../round$f
 file=evaluate
 case $f in 940/*) file=score;;952/*) file=measure; "$py" radius.py >radius.log;; esac
 "$py" "$file.py" >matrix.log)
done
(cd ../..;sh round941/intrinsic/prospective.sh pairs >round941/intrinsic/matrix.log)
