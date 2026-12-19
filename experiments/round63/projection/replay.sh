#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
python3 generate.py
if [ "${1-}" = "--gpu" ]; then
 sh launch.sh 1 2>pre.log
 sh launch.sh 0 2>main.log
fi
python3 run.py >run.log
python3 summary.py
python3 algebra.py
python3 compare.py
python3 decomposition.py
