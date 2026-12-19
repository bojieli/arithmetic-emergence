set -eu
cd "$(dirname "$0")"
(cd ../../round1080/forecast && shasum -a 256 -c freeze.sha256)
../../round408/clocks/.venv/bin/python audit.py >scores.log
cat scores.log
