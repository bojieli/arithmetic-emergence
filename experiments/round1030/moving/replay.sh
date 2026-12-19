set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
shasum -c method.sha256
(cd ../../round1027/rate && shasum -c freeze.sha256)
"$py" apply.py > latest.txt
for script in diagnose envelope both;do "$py" "$script.py" > "$script.txt";done
