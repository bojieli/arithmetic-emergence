set -eu
py=../../round408/clocks/.venv/bin/python
export VECLIB_MAXIMUM_THREADS=1
"$py" find.py >find.txt
"$py" cell.py >cell.txt
"$py" bloch.py >bloch.txt
"$py" randomwalk.py >randomwalk.txt
