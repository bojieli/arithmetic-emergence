set -eu
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH"
shasum -a 256 -c design.sha256
if test "${1:-}" = full; then python -B run.py >weak.log; fi
python -B evaluate.py >predictions.txt
if test "${1:-}" = initial; then shasum -a 256 forecast*.npy predictions.txt >forecast.sha256; fi
shasum -a 256 -c forecast.sha256
if test "${1:-}" = full || test "${1:-}" = initial; then python -B run.py strong >strong.log; fi
python -B evaluate.py strong >results.txt
cat results.txt
