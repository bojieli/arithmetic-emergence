set -eu
sh refresh.sh
PY=../../round408/clocks/.venv/bin/python
$PY audit.py >audit.txt
$PY compare_selected.py >trajectory.txt
$PY autocorr.py >autocorr.txt
cat validation.txt
