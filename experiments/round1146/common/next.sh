#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
for group in half joint;do
 if [[ $group == half ]];then file=half-wide.csv;else file=joint.csv;fi
 until test -s "$file";do sleep 30;done
 shasum -a 256 -c origins.sha256 refit.sha256
 python -B refit.py "$group" >"refit-$group.log"
 python -B origins.py "$group" >"origin-$group.log"
 if grep -q 'gaps 0' "origin-$group.log";then python -B origincheck.py "$group" >"check-$group.log";fi
 tail -4 "refit-$group.log"
done
