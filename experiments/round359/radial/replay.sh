#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256 source.sha256
if [ "${1:-}" = scores ];then
 sha256sum -c archive.sha256
else
 g++ -O3 -std=c++17 radial.cpp -o radial
 python3 run.py >jobs.log
 python3 follow.py >follow.log
 python3 more.py >more.log
 python3 precision.py >precision.log
fi
python3 score.py >summary.log
python3 verify.py >checks.log
python3 bound.py >bounds.log
cat bounds.log checks.log
