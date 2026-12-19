set -eu
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for item in rank validate witness exact norm; do
    python "$item.py" >"$item.txt"
    cat "$item.txt"
done
