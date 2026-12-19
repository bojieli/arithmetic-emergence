set -eu
cd "$(dirname "$0")"
shasum -c frozen.sha256
sh run.sh
sh stable.sh
p=../../round408/clocks/.venv/bin/python
"$p" score.py >score.log
"$p" stable_score.py >stable.log
