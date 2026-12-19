set -eu
cd "$(dirname "$0")"
py=../../round417/relational/.venv/bin/python
shasum -a 256 -c freeze.sha256
shasum -a 256 -c long.sha256
"$py" scores.py 80 100 140 160 | diff - predictions.log
"$py" scores.py 120 240 | diff - scale.log
"$py" ablate.py | diff - ablate.log
"$py" timing.py | diff - timing.log
"$py" compare.py
