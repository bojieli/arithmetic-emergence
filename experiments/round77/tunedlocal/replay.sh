#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
shasum -a 256 -c bank.sha256
python3 generate.py
if [ "${1-}" = "--gpu" ]; then
 for task in 0 1 2; do for sign in 1 -1 0; do sh launch.sh "$task" "$sign" 2>"$task.$sign.log"; done; done
fi
python3 run.py >run.log
python3 templates.py >templates.log
python3 bank.py >bank.log
python3 summary.py
