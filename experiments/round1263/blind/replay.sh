set -eu
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH"
shasum -a 256 -c freeze.sha256
if test "${1:-}" = full; then python -B run.py >run.log; fi
python -B score.py >summary.txt
shasum -a 256 -c checks.sha256
