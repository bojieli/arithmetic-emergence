set -eu
python3 phases.py
python3 diagnostics.py
shasum -a 256 tanh*.dat null*.dat base*.dat replay.sh >raw.sha256
shasum -a 256 *.json >replay.sha256
sh replay.sh
