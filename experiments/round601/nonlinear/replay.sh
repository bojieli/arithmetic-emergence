set -eu
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
for task in gap proof bound shape; do "$py" "$task.py" >"$task.txt"; done
sh pulse.sh
"$py" readout.py >readout.txt
sh shape.sh
"$py" project.py >project.txt
