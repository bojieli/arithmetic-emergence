set -eu
cd "$(dirname "$0")"
p=../../round408/clocks/.venv/bin/python
shasum -c freeze.sha256
shasum -c late.sha256
sh run.sh >run.log
"$p" evaluate.py >results.log
sh late.sh >late.log
"$p" late.py >long.log
