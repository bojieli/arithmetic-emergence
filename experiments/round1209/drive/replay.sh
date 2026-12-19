#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
py=../../round408/clocks/.venv/bin/python
sha256sum -c freeze.sha256
if test "${1:-}" = full; then
 "$py" buildextra.py
 "$py" buildlag.py
 for var in drive common dense lag;do clang++ -O3 -mcpu=native -std=c++17 "$var.cpp" -o "$var"; done
 "$py" run.py >run.log
 "$py" -c 'from run import *; from denseonly import dense; [dense(p) for p in jobs if p[1]==12 and p[2] in ("rest","full","square") and p[3]==.125]' >extra.log
 "$py" common.py full >common.log
 "$py" lag.py full >lag.log
fi
"$py" score.py >results.log
"$py" sensitivity.py
"$py" common.py >common_replay.log
"$py" lag.py >lag_replay.log
