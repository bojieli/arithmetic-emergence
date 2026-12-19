set -eu
cd "$(dirname "$0")"
shasum -c freeze.sha256
shasum -c scaling.sha256
sh run.sh
sh fixed.sh
sh short.sh
p=../../round408/clocks/.venv/bin/python
"$p" score.py >results.log
"$p" scaling.py >scaling.log
