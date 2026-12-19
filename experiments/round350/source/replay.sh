#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256 source.sha256
if [ "${1:-}" = scores ]; then
  shasum -a 256 -c archive.sha256
else
  python3 run.py >jobs.log
  python3 extend.py >extended.log
  python3 node.py >node.log
fi
python3 score.py >summary.log
python3 moment.py >moment.log
python3 check.py >checks.log
python3 center.py >center.log
cat checks.log center.log
