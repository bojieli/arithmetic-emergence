#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c point.sha256 hold.sha256
if [ "${1:-}" = "--fresh" ]; then
 python3 point_acquire.py >point_acquire.log
 python3 hold.py --fresh >hold.log
else
 python3 hold.py >hold.log
fi
python3 score.py >run.log
python3 alias.py >alias.log
shasum -a 256 -c replay.sha256
