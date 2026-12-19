set -e
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
$py assess.py > past.txt
$py analysis.py > results.txt
$py horizon.py > horizon.txt
$py coupling.py > coupling.txt
$py table.py > table.txt
$py filtered.py > filtered.txt
$py check.py > checks.txt
$py control.py > control.txt
$py highscore.py > highresults.txt
$py mass.py > masses.txt
