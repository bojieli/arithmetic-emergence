#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
py=../../round408/clocks/.venv/bin/python
sha256sum -c freeze.sha256
if test "${1:-}" = full; then
 clang++ -O3 -std=c++17 -mcpu=native delay.cpp -o delay
 "$py" jobs.py >run.log
fi
"$py" score.py >results.log
