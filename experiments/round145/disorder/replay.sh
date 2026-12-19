#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 gain.sha256
if [ "${1:-}" != --score ];then
 python3 run_noise.py
 python3 gain.py
fi
python3 score_noise.py >score.log
python3 gain_score.py >gain.log
shasum -a 256 -c replay.sha256
