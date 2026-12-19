set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c inputs.sha256
../../round408/clocks/.venv/bin/python -B disk.py
shasum -a 256 -c transfer.sha256
../../round408/clocks/.venv/bin/python -B transfer.py
shasum -a 256 -c results.sha256
../../round408/clocks/.venv/bin/python -B adapted_disk.py
shasum -a 256 -c adapted.sha256
