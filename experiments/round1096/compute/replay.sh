set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
for file in freeze.sha256 ordered.sha256 shift.sha256 winner.sha256; do shasum -a 256 -c "$file";done
"$py" validate.py
"$py" algebra.py >algebra.txt
"$py" ordered.py >ordered.txt
"$py" checks.py >checks.txt
"$py" anisotropy.py >anisotropy.txt
"$py" score.py >summary.txt
"$py" review.py >review.txt
"$py" speed.py >speed.txt
"$py" micro.py >micro.txt
