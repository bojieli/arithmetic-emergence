#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256 isolate.sha256
if [ "${1:-}" != scores ]; then
 python3 make.py
 python3 run.py >run.log
 python3 isolate.py >iso.log
 python3 swap.py >swap.log
fi
python3 compare.py >compare.log
python3 outgoing.py >out.log
shasum -a 256 -c replay.sha256
