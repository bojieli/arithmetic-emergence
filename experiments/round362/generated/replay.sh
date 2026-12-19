#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256 source.sha256
if [ "${1:-}" = scores ];then
 sha256sum -c archive.sha256
else
 g++ -O3 -std=c++17 field.cpp -o field
 python3 run.py >run.log
 python3 score.py >scores.log
 python3 digest.py
 python3 local.py >local.log
fi
python3 cross.py >cross.log
python3 verify.py
