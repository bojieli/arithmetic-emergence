#!/bin/sh
set -eu
cd "$(dirname "$0")"
for study in protocol validation scale slower; do shasum -a 256 -c "$study.sha256"; done
if [ "${1:-}" != --score ];then
 python3 run.py
 python3 validation.py
 python3 scale.py
 python3 slower.py
fi
python3 score.py primary >primary.log
python3 validate.py >validation.log
python3 fine.py scale >fine.log
python3 score.py scale >conservative.log
python3 late.py slower >slower.log
python3 twist.py >signed.log
python3 floor.py >floor.log
python3 errors.py primary holdout phases scale >errors.log
shasum -a 256 -c replay.sha256
