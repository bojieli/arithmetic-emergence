set -eu
py=../../round408/clocks/.venv/bin/python
if [ "${REBUILD:-0}" = 1 ]; then sh run.sh; sh extra.sh; sh algebra.sh; fi
"$py" measure.py > main.txt
"$py" radial.py > radial.txt
"$py" forecast.py > recomputed.txt
diff forecast.txt recomputed.txt
"$py" diagnose.py > diagnostics.txt
"$py" exact.py > exact.txt
"$py" coulomb.py > coulomb.txt
"$py" transfer.py > scores.txt
"$py" gpucheck.py > gpucheck.txt

"$py" inertia.py > inertia.txt
