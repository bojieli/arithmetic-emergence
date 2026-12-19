set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
clang++ -O3 -std=c++17 ensemble.cpp -o ensemble
for job in batch mid refine filtered; do
    "$py" -B "$job.py"
done
"$py" -B floworig.py > floworig.txt
"$py" -B score.py > scores.txt
"$py" -B spectra.py > scan.txt
"$py" -B proof.py > proof.txt
