set -eu
cd "$(dirname "$0")"
../../round417/relational/.venv/bin/python scores.py 80 100 140 160 > predictions.log
shasum -a 256 build.py budget.py run.py wave.cpp scores.py protocol.md predictions.log *_{80,100,140,160}_1.npz > freeze.sha256
