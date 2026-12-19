#!/bin/sh
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
export OPENBLAS_NUM_THREADS=1
if [ "${1:-}" = full ]; then
 "$P" -B family.py >family.txt
 "$P" -B side.py >side.txt
 "$P" -B radiative.py >radiative.txt
 "$P" -B contour.py 414 W M >contour1.txt
 "$P" -B contour.py 412 P >contour2.txt
 "$P" -B converged.py W >extra1.txt
 "$P" -B converged.py 414 >extra2.txt
 for i in 96 200 414 412; do "$P" -B tangent.py "$i"; done
 for i in 96 200 412; do "$P" -B probe.py "$i"; done
fi
"$P" -B score.py >scores.txt
"$P" -B fixed.py >fixed.txt
"$P" -B bias.py >bias.txt
"$P" -B check.py >check.txt
"$P" -B probecheck.py >probecheck.txt
