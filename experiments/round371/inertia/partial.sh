#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$1
ssh cloudml2 "cd '$d' && OPENBLAS_NUM_THREADS=1 python3 -" <score.py
