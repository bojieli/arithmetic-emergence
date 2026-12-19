#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
python3 check.py protocol.sha256
python3 check.py holdout.sha256
if [ "${1:-}" != scores ];then
 python3 run.py >run.log
 python3 holdout.py >holdout.log
fi
python3 audit.py >audit.log
python3 score.py >score.log
python3 diagnose.py >diagnose.log
python3 scoreheld.py >scoreheld.log
if [ "${1:-}" = scores ];then python3 check.py replay.sha256; fi
