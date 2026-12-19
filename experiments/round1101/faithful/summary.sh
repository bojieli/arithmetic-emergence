#!/bin/bash
set -eu
py=../../round408/clocks/.venv/bin/python
sha256sum -c freeze.sha256
sha256sum -c refine.sha256
sha256sum -c joint.sha256
if [ "${1:-}" = full ];then
  sh replay.sh full
  "$py" refine.py >refine.log
fi
"$py" score.py >scores.log
"$py" theory.py >theory.log
"$py" independent.py >independent.log
"$py" joint.py >joint.log
"$py" margins.py >margins.log
"$py" history.py >history.log
"$py" cross.py >cross.log
