set -eu
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
for script in localrank graded constant noise forcing practical; do
    python "$script.py" >"$script.txt"
    tail -12 "$script.txt"
done
