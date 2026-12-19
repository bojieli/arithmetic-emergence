#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
shasum -a 256 -c protocol.sha256
for v in base axis mixed sixth; do
 export STENCIL="$v"
 for m in angles angular speeds transition ward; do
  python3 -B "$m.py" > "${v}_$m.txt"
 done
done
python3 -B oblique.py > sixth_oblique.txt
python3 -B -c 'import stencil,curl; curl.install(); import ward' > sixth_curlward.txt
python3 -B -c 'import sys,wrong_index; sys.modules["curl"]=wrong_index;import oblique' > wrong_index.txt
python3 -B curlcheck.py > sixth_curlcheck.txt
shasum -a 256 -c output.sha256
