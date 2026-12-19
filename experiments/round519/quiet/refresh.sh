set -eu
sh pull.sh
PY=../../round408/clocks/.venv/bin/python
$PY score.py >score.txt
$PY box_score.py >box_score.txt
$PY single_score.py >single.txt
$PY susceptibility.py >forward_compare.txt
$PY test_new.py >validation.txt
$PY repeat.py >repeat.txt
$PY events.py >events.txt
