#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c freeze.sha256 delay.sha256 late.sha256 input.sha256
for mode in base fine;do
 python -B analyze.py "$mode" >"$mode.log"
 python -B late.py "$mode" >"$mode-late.log"
done
python -B verify.py base fine|tee verified.log
python -B figure.py
shasum -a 256 -c spatial.sha256 slow.sha256 slow1.sha256
for mode in half both;do
 if [[ -s $mode.sha256 ]];then
  shasum -a 256 -c "$mode.sha256"
  python -B analyze.py "$mode" >"$mode.log"
  python -B late.py "$mode" >"$mode-late.log"
  python -B verify.py "$mode" >"$mode-verified.log"
 fi
done
python -B slow.py base fine middle half >slow.log
for mode in both midtime;do
 if [[ -s slow-$mode.sha256 ]];then
  shasum -a 256 -c "slow-$mode.sha256"
  python -B slow.py "$mode" >"slow-$mode.log"
 fi
done
