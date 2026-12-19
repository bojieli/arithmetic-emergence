#!/bin/sh
set -eu
cd "$(dirname "$0")"
for x in protocol calibration reciprocal constraint holdout; do shasum -a 256 -c "$x.sha256"; done
python3 -B tests.py > tests.txt
for x in support double; do python3 -B "$x.py" > "$x.txt"; done
python3 -B reciprocal.py > action.txt
python3 -B constraint.py > ward.txt
python3 -B initial.py > initial-blind.txt
python3 -B holdout.py > blind.txt
python3 -B detector.py > new.txt
python3 -B score.py > scores.txt
echo 'Neutral checks passed'
