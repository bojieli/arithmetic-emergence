set -eu
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH"
shasum -a 256 -c design.sha256
if test "${1:-}" = full; then python -B generate.py >runs.log; fi
python -B score.py >replication.log
python -B summary.py >summary.txt
python -B verify.py >verify.log
shasum -a 256 -c checks.sha256
