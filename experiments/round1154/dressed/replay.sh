set -eu
shasum -a 256 -c freeze.sha256
shasum -a 256 -c long.sha256
sh run.sh
../../round408/clocks/.venv/bin/python resonance.py >resonance.log
sh long.sh
../../round408/clocks/.venv/bin/python verify.py
