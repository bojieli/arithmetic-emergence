set -eu
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH"
shasum -a 256 -c inputs.sha256 revised.sha256
if test "${1:-}" = full; then python -B simulate.py; fi
python -B score.py >summary.txt
python -B measured.py >measured.txt
shasum -a 256 -c checks.sha256
