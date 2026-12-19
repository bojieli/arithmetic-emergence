set -eu
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH"
shasum -a 256 -c design.sha256
if test "${1:-}" = full; then
 python -B run.py >run.log
 python -B run.py 510 266 >transfer.log
fi
python -B score.py >summary.txt
test "$(wc -l <scores.csv)" -eq 33
shasum -a 256 -c checks.sha256
