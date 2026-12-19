set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
while [ "$(wc -c <998minus.dat)" -lt 12493000 ]; do sleep 2;done
$py forecast.py >forecast.txt
$py returncheck.py >return.txt
sed -n '/point 998/,$p' forecast.txt >R998forecast.txt
shasum -a 256 protocol.md forecast.py setup.py solve.cpp analyze.py returncheck.py 998plus.dat 998minus.dat R998forecast.txt return.txt >R998freeze.sha256
$py trajectory.py >trajectory.txt
$py balance.py >balance.txt
