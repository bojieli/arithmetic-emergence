#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 masked.sha256 causal.sha256
python3 run.py >run.log
python3 masked.py >masked.log
python3 causal.py >causal.log
shasum -a 256 -c replay.sha256
python3 summary.py >summary.txt
