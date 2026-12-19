set -eu
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH"
shasum -a 256 -c design.sha256
if test "${1:-}" = full; then python -B simulate.py >verify.log; fi
python -B score.py >summary.txt
python -B audit.py >audit.log
shasum -a 256 -c checks.sha256
