set -eu
cd "$(dirname "$0")"
shasum -c freeze.sha256
shasum -c spread.sha256
sh run.sh
python3 extra.py >extra.log
p=../../round408/clocks/.venv/bin/python
"$p" calc.py >calc.log
"$p" test.py >test.log
"$p" spread.py >spread.log
