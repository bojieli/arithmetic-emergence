set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
shasum -a 256 -c protocol.sha256 extra.sha256 code.sha256
for s in run aliases verify; do python3 -B "$s.py"; done
