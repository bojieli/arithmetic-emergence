#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
job=$(ssh -o BatchMode=yes cloudml 'mktemp -d /tmp/r359-source.XXXXXXXX')
printf '%s\n' "$job" > cloud_path.txt
(cd ../..; COPYFILE_DISABLE=1 tar -cf - round352/dimension/study.py round359/source/*.py round359/source/protocol.*) | ssh cloudml "cd $job && tar xf - 2>/dev/null"
ssh cloudml "cd $job/round359/source && bash -s" <<'REMOTE'
set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
hostname > machine.txt
python3 -c 'import numpy,scipy;print(numpy.__version__,scipy.__version__)' >> machine.txt
sha256sum -c protocol.sha256
python3 -B shell.py > summary.txt
if test -f check.py; then python3 -B check.py > checks.txt; fi
sha256sum *.py ../../round352/dimension/study.py *.txt > cloud.sha256
REMOTE
ssh cloudml "cd $job/round359/source && tar cf - *.txt cloud.sha256" | tar xf -
shasum -a 256 -c cloud.sha256
