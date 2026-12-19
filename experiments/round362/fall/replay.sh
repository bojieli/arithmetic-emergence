#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
job=$(ssh -o BatchMode=yes cloudml 'mktemp -d /tmp/r362-fall.XXXXXXXX')
printf '%s\n' "$job" > cloud_path.txt
COPYFILE_DISABLE=1 tar -cf - *.py *.cpp protocol.* | ssh cloudml "cd $job && tar xf - 2>/dev/null"
ssh cloudml "cd $job && bash -s" <<'REMOTE'
set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
hostname > machine.txt
python3 -c 'import numpy,scipy;print(numpy.__version__,scipy.__version__)' >> machine.txt
sha256sum -c protocol.sha256
c++ -O3 -fPIC -shared propagate.cpp -o libprop.so
python3 -B fall.py > summary.txt
python3 -B score.py > score.txt
python3 -B linear.py > linear.txt
sha256sum *.cpp *.py *.txt > cloud.sha256
REMOTE
ssh cloudml "cd $job && tar cf - *.txt cloud.sha256" | tar xf -
shasum -a 256 -c cloud.sha256
