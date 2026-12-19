set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
if [ "${FULL:-0}" = 1 ]; then
  bash go.sh 969lin 990lin 985lin 969plus 969minus 990plus 990minus 985plus 985minus 998plus 998minus
fi
$py validate.py >validation.txt
$py validate_init.py >validate_init.txt
$py analyze.py >scores.txt
$py forecast.py >forecast.txt
$py contam.py >contam.txt
$py trajectory.py >trajectory.txt
$py balance.py >balance.txt
$py integration.py >integration.txt
$py returncheck.py >return.txt
