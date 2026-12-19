#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for n in protocol reduction; do shasum -a 256 -c "$n.sha256"; done
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py trace.cpp common.hpp R14?.tsv cutref.json "$tmp/"
(cd "$tmp"; python3 build.py)
for f in rest.cpp launch.cpp; do cmp "$f" "$tmp/$f"; done
if [ "${1:-}" = --score ];then
  cp *.dat "$tmp/"
else
  (cd "$tmp"; python3 acquire.py > run.log && python3 refine.py > refine.log)
  for f in *.dat refined.json; do cmp "$f" "$tmp/$f"; done
fi
(cd "$tmp"; python3 predict.py && python3 score.py > score.log && python3 reduction.py)
for f in focal.json broad.json results.json moments.json; do cmp "$f" "$tmp/$f"; done
echo 'Results reproduced.'
