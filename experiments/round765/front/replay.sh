set -eu
py=../../round408/clocks/.venv/bin/python
"$py" read.py >inspect.txt
"$py" fit.py >fits.txt
"$py" finite.py >finite.txt
"$py" control.py >control.txt
"$py" prediction.py >prediction.txt
