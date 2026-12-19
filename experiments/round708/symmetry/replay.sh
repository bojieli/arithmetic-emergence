set -eu
py=../../round408/clocks/.venv/bin/python
"$py" ../../round705/split/prepare.py >balance.log
"$py" audit.py >audit.txt
"$py" checks.py >checks.txt
