set -eu
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" measure.py
"$py" summary.py >summary.txt
"$py" follow.py >follow.txt
