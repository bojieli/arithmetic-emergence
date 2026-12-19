#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c <<'HASH'
78a350d1e2736221ce253061436d76d83626858ab633e7ba7b22490f33a47c04  forecast.txt
1a20213b329a3560e87690c3f05ce484f1387c0212085f4c8e447119f9b70337  second.txt
60442a72fe5cca0c05e737a0fa6c898684031b48bbbb29a85117b272dcea7d0d  transforecast.txt
6b2f60bfef3010bf40efe896c5b87cab8b228de5809cfe58a7525f7b36538c50  fastproject.txt
HASH
if [ "${STATIC:-0}" = 1 ]; then
 for x in pencil neutral blind basis transfer weaktest weakfine soft modulation weakmulti balance oddweak fast fasttest;do python "$x.py" >"$x.txt";done
fi
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
for x in forecast:forecast predict:second transforecast:transforecast fastproject:fastproject;do
 python "${x%:*}.py" >"$tmp/${x#*:}"
 cmp "$tmp/${x#*:}" "${x#*:}.txt"
done
for x in loss compare holdout transfercheck weakfft weakproject weakcompare oddcompare spectral_summary fastverify;do
 python "$x.py" >"$x.txt"
done
tail -1 holdout.txt
grep MAE transfercheck.txt
grep npz weakcompare.txt
