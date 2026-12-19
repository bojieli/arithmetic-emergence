#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 self.sha256
if [ "${1:-}" = "--fresh" ]; then
 python3 acquire.py >acquire.log
 python3 self_acquire.py >self_acquire.log
fi
python3 score.py >run.log
python3 self_score.py >self.log
python3 check.py >check.log
shasum -a 256 -c replay.sha256
