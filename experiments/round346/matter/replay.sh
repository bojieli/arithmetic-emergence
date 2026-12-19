#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c screen.sha256 follow.sha256 peaks.sha256 long.sha256 front.sha256 source.sha256
if [ "${1:-}" = scores ];then
 shasum -a 256 -c archive.sha256
else
 python3 run.py >screen.log
 python3 follow.py >follow.log
 python3 peaks.py >peaks.log
 python3 long.py >long.log
 python3 volume.py >volume.log
 python3 front.py >front.log
fi
python3 bound.py >bounds.json
python3 score.py >summary.log
cat bounds.json summary.log
