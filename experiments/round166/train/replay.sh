#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256 factorial.sha256
if [ "${1:-}" != scores ];then
 python3 run.py >run.log
 python3 extra.py >extra.log
fi
python3 score.py >score.log
python3 summarize.py >summary.log
python3 factorial.py >factorial.log
if [ "${1:-}" = scores ];then shasum -a 256 -c replay.sha256; fi
