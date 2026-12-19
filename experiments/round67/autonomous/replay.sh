#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
python3 generate.py
if [ "${1-}" = "--gpu" ]; then
 for task in 0-35 1-35 2-35 3-35 4-35 1-27; do sh launch.sh "${task%-*}" "${task#*-}" 2>"$task.log"; done
fi
python3 run.py >run.log
python3 trigger_check.py
python3 summary.py
