#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c freeze.sha256 scoring.sha256 controls.sha256 bounds.sha256 late.sha256
shasum -a 256 -c vectors.sha256 >input.log
python -B score.py >summary.txt
python -B controls.py >controls.txt
python -B bounds.py >bounds.txt
python -B late.py >late.txt
python -B verify.py |tee verified.txt
shasum -a 256 -c noise.sha256
python -B noise.py >noise.txt
