#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
python3 generate.py
if [ "${1-}" = "--gpu" ]; then
 for i in 0 1;do sh launch.sh "$i" 2>"$i.log";done
fi
python3 run.py >run.log
python3 signs.py
python3 reflection.py
