set -eu
cd "$(dirname "$0")"
shasum -a 256 -c inputs.sha256
../../round408/clocks/.venv/bin/python -B run.py >scores.csv
../../round408/clocks/.venv/bin/python -B feedback.py >feedback.csv
shasum -a 256 -c checks.sha256
