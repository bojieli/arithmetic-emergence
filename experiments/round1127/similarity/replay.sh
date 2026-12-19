set -eu
cd "$(dirname "$0")"
p=../../round408/clocks/.venv/bin/python
shasum -c freeze.sha256
shasum -c sweep.sha256
sh run.sh
sh mix.sh >mix.log
"$p" audit.py >audit.log
"$p" sweep.py >sweep.log
