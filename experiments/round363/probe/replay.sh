#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum -c protocol.sha256 source.sha256
if [ "${1:-}" = scores ];then
 sha256sum -c archive.sha256
else
 g++ -O3 -std=c++17 -march=native -ffast-math -fopenmp-simd grid.cpp -o grid
 python3 run.py >run.log
 python3 extend.py >extra.log
 python3 symmetric.py >symmetric.log
 python3 distance.py >distance.log
 python3 refine.py >refine.log
fi
python3 score.py >scores.log
python3 compare.py >compare.log
python3 symcheck.py >symcheck.log
python3 distance_score.py >distance_score.log
python3 refine_score.py >refine_score.log
python3 validation.py >validation.log
python3 checkdistance.py >distance_counts.log
python3 verify.py
cat distance_score.log refine_score.log
