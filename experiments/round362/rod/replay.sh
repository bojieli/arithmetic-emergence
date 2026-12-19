#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum protocol.md match.md rays.md aliases.md *.py replay.sh >source.sha256
for f in graph.py optics.py rays.py aliases.py; do
 if [ -f "$f" ]; then python3 -B "$f" > "${f%.py}.txt";fi
done
sha256sum *.txt *.json >results.sha256
