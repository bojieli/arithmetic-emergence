#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
shasum -a 256 -c protocol.sha256 pulse.sha256 inputs.sha256
python -B search.py
python -B pulse.py
python -B energy.py
python -B scan.py
python -B validate.py
python -B source.py
python -B certify.py
python -B summarize.py
shasum -a 256 -c verify.sha256
