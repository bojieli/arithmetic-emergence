set -eu
py=../../round408/clocks/.venv/bin/python
"$py" validate.py > validate.txt
"$py" archive.py > archive.txt
"$py" prior.py > prior.txt
"$py" sensitivity.py > sensitivity.txt
