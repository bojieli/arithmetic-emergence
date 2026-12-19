set -eu
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH"
shasum -a 256 -c freeze.sha256
python dump.py >dump.log
python test.py >test.log
python check.py >check.log
