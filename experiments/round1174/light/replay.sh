#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c detectors.sha256 audit.sha256 frozen.sha256
if [[ -s axial.archive ]];then
 shasum -a 256 -c axial.sha256
 python -B nominal.py |tee nominal.log
fi
for k in 1 2;do
 if [[ $k = 1 ]];then tag=axial;else tag=heavy;fi
 if [[ -s k$k$tag.sha256 ]];then
  shasum -a 256 -c k${k}rest.sha256 k$k$tag.sha256
  python -B receiver.py "$k" |tee k$k-receivers.log
  python -B ../../round1170/light/certify.py "$k"
 fi
done
python -B diagnostic.py 1 > diagnostic1.log
python -B diagnostic.py 2 > diagnostic2.log
