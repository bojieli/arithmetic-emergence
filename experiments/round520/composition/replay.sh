set -eu
export OPENBLAS_NUM_THREADS=1
for test in graph exact source recover phase;do
    python3 "$test.py" >"$test.txt"
done
python3 verify.py
