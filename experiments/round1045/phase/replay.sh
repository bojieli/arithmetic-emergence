set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
"$py" phase.py > scores.txt
for tag in cadence spectrum side remove;do
 "$py" "$tag.py" > "$tag.txt"
done
"$py" prediction.py > prediction.replay
shasum -c predictions.sha256
