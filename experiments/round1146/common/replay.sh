#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c freeze.sha256 transfer.sha256 alternative.sha256 interpolate.sha256 space.sha256 intermediate.sha256
if [[ "${SOLVE:-0}" = 1 ]];then
 c++ -std=c++17 -O3 solve.cpp -o solve
 python -B common.py joint slow fast centroid causal >search.log
 python -B tight.py >tight.log
 python -B strict.py >strict.log
fi
python -B verify.py >verified.txt
python -B surrogate.py >surrogate.log
python -B alternative.py base rest axial wide >base-means.log
python -B test.py time rest axial wide >time.log
python -B alternative.py time rest axial wide >time-means.log
if test -f ../../round1138/spatial/compact/axial-modes.npz && test -f ../../round1138/spatial/compact/rest-modes.npz;then
 python -B spatial.py space >space.log
 python -B intermediate.py half rest axial >half-axial.log
fi
if test -f ../../round1147/wide/compact/wide-modes.npz && test -f ../../round1147/wide/compact/rest-modes.npz;then
 python -B spatial.py long >long.log
 python -B intermediate.py half rest axial wide >half-wide.log
fi
if test -f ../../round1148/space/compact/rest-modes.npz && test -f ../../round1148/space/compact/axial-modes.npz && test -f ../../round1148/space/compact/wide-modes.npz;then
 python -B intermediate.py middle rest axial wide >middle-wide.log
fi
if test -f ../../round1150/wide/compact/rest-modes.npz && test -f ../../round1150/wide/compact/wide-modes.npz && test -f ../../round1152/axial/compact/axial-modes.npz;then
 python -B spatial.py joint >joint.log
fi
shasum -a 256 -c origins.sha256 refit.sha256
python -B origins.py middle >origins.log
python -B origincheck.py middle >origincheck.log
if [[ "${SOLVE:-0}" = 1 ]];then
 for group in middle time half joint;do
  if [[ $group == half && ! -f half-wide.csv || $group == joint && ! -f joint.csv ]];then continue;fi
  python -B refit.py "$group" >"refit-$group.log"
 done
fi
python -B support.py >support.log
for group in half joint;do
 if [[ -s nest-$group.csv ]];then
  python -B origins.py "$group" >"origin-$group.log"
  if grep -q 'gaps 0' "origin-$group.log";then python -B origincheck.py "$group" >"check-$group.log";fi
 fi
done
if [[ -s ../../round1161/pair/compact/rest-modes.npz && -s ../../round1161/pair/compact/axial-modes.npz && -s ../../round1161/wide/compact/wide-modes.npz ]];then
 if [[ "${SOLVE:-0}" = 1 ]];then bash monitor1161.sh;fi
 if [[ -s check-midtime.log ]];then python -B midcheck.py midtime;fi
fi
if [[ "${SOLVE:-0}" = 1 && -s midtime.csv ]];then python -B shiftmid.py >shiftmid.log;fi
