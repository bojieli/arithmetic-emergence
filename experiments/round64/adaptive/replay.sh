#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
python3 generate.py
if [ "${1-}" = "--gpu" ]; then
 for task in 1 35 27; do sh launch.sh "$task" 2>"$task.log"; done
fi
python3 run.py >run.log
python3 summary.py
python3 reversibility.py
