#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c screen.sha256 train.sha256 hold.sha256 matched.sha256 phase.sha256
if [ "${1:-}" = scores ]; then
  shasum -a 256 -c replay.sha256
else
  python3 screen.py >screen.log
  python3 run.py >train.log
  python3 held.py >held.log
  python3 matched.py >matched.log
  python3 phase.py >phase.log
fi
python3 score.py >training-scores.log
python3 assess.py >summary.log
python3 check_phase.py >challenge.log
cat summary.log challenge.log
