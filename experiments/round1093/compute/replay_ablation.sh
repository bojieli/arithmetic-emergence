set -eu
cd "$(dirname "$0")"
shasum -a 256 -c mechanism.sha256
../../round408/clocks/.venv/bin/python ablate.py > ablate.txt
