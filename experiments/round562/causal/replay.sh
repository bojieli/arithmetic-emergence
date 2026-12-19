set -eu
cd "$(dirname "$0")"
py=../../round408/clocks/.venv/bin/python
"$py" -B symbol.py >symbol.txt
"$py" -B nonlinear.py >nonlinear.txt
