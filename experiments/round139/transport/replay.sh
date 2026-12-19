#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 wide.sha256 focus.sha256 validation.sha256
python3 run.py
python3 score.py >score.txt
python3 wide.py
python3 timing.py wide >wide.txt
python3 focus.py
python3 focused_score.py >focus.txt
python3 assess.py >joint.txt
python3 validation.py
python3 hold.py >hold.txt
shasum -a 256 -c replay.sha256
